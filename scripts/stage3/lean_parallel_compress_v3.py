#!/usr/bin/env python3
"""
RH Stage 3.5 Verified Dead-Declaration Pruner & Single-Closer Tactic Golfer.

Fixes vs earlier v3:
1. Python 3.9+ compatible (`from __future__ import annotations`).
2. Passes all `lakefile.toml` Lean options (`-DautoImplicit=false`, `-DrelaxedAutoImplicit=false`,
   `-DmaxSynthPendingDepth=3`, `--tstack=400000`, `-j1`) during single-file verification.
3. Matches BOTH spaced `:= by` AND minified `:=by` (`re.compile(r":=\\s*by\\b")`), so minified
   modules are actually tested rather than skipped.
4. Tracks active `namespace` scopes to match qualified dead declaration names from `rh_cone.json`
   (preventing short-name collisions across namespaces) and uses binary-partition delta debugging
   instead of all-or-nothing per-file pruning.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import signal
import subprocess
import tempfile
import time
from pathlib import Path

DECL_START_RE = re.compile(
    r"^(\s*)(?:@\[.*?\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|scoped|local)\s+)*"
    r"(theorem|lemma|def|abbrev|structure|class|inductive|instance|axiom)\s+([A-Za-z0-9_'.«»]+)"
)
BY_SPLIT_RE = re.compile(r":=\s*by\b")

CONT_PREFIXES = ("|", "·", "where", ":=", "deriving", "with", "in", "by")
SAFE_PRUNE_KINDS = {"theorem", "lemma", "def", "abbrev"}

TACTIC_LADDER = [
    "by grind",
    "by aesop",
    "by simp_all",
    "by omega",
    "by ring",
    "by linarith",
    "by positivity",
]


def split_top_blocks(src: str) -> list[tuple[int, int, str | None, str | None, list[str]]]:
    """Return `(start_line, end_line, kind, raw_decl_name, qualified_candidates)` per block."""
    lines = src.splitlines(keepends=True)
    blocks: list[tuple[int, int, str | None, str | None, list[str]]] = []
    ns_stack: list[tuple[str, str]] = []

    def advance_ns(line_slice: list[str]) -> None:
        for ln in line_slice:
            if not ln or ln[0].isspace():
                continue
            st = ln.strip()
            m_ns = re.match(r"^(?:noncomputable\s+)?namespace\s+(\S+)", st)
            if m_ns:
                ns_stack.append(("ns", m_ns.group(1)))
                continue
            m_sec = re.match(r"^(?:noncomputable\s+)?section(?:\s+(\S+))?", st)
            if m_sec:
                ns_stack.append(("sec", m_sec.group(1) or ""))
                continue
            m_end = re.match(r"^end(?:\s+(\S+))?", st)
            if m_end and ns_stack:
                ns_stack.pop()

    n = len(lines)
    i = 0
    while i < n:
        m = DECL_START_RE.match(lines[i])
        if not m:
            j = i + 1
            while j < n and not DECL_START_RE.match(lines[j]):
                j += 1
            advance_ns(lines[i:j])
            blocks.append((i, j, None, None, []))
            i = j
            continue
        indent = len(m.group(1))
        kind = m.group(2)
        raw_name = m.group(3)
        active_ns = ".".join(nm for tag, nm in ns_stack if tag == "ns" and nm)
        if raw_name.startswith("_root_."):
            clean = raw_name[len("_root_."):]
            qual_cands = [clean]
        elif active_ns:
            qual_cands = [f"{active_ns}.{raw_name}", raw_name]
        else:
            qual_cands = [raw_name]

        j = i + 1
        while j < n:
            ln = lines[j]
            stripped = ln.strip()
            if not stripped:
                j += 1
                continue
            cur_indent = len(ln) - len(ln.lstrip(" "))
            if DECL_START_RE.match(ln):
                break
            if cur_indent <= indent and not stripped.startswith(CONT_PREFIXES) and not stripped.startswith("--"):
                if stripped.startswith(
                    ("end", "namespace", "section", "open", "variable", "universe",
                     "attribute", "set_option", "#", "/--", "@[", "import")
                ):
                    break
            j += 1
        blocks.append((i, j, kind, raw_name, qual_cands))
        advance_ns(lines[i:j])
        i = j
    return blocks


def has_attribute_guard(lines: list[str], s: int, e: int) -> bool:
    k = s - 1
    checked = 0
    while k >= 0 and checked < 2:
        st = lines[k].strip()
        if st:
            if st.startswith("@[") or st.startswith("attribute "):
                return True
            checked += 1
        k -= 1
    hdr = "".join(lines[s:min(e, s + 3)])
    if "@[" in hdr or "attribute " in hdr:
        return True
    return False


def verify_single_file(
    repo_root: Path,
    rel_path: Path,
    candidate_text: str,
    lean_bin: str,
    lean_path: str,
    timeout_s: int = 75,
    max_hb: int = 4000000,
) -> tuple[bool, float]:
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".lean", dir=repo_root / rel_path.parent, delete=False, encoding="utf-8"
    ) as tf:
        tf.write(candidate_text)
        tmp_path = Path(tf.name)
    t0 = time.monotonic()
    env = os.environ.copy()
    env["LEAN_PATH"] = lean_path
    proc = None
    try:
        proc = subprocess.Popen(
            [
                lean_bin,
                "--tstack=400000",
                "-j1",
                "-DautoImplicit=false",
                "-DrelaxedAutoImplicit=false",
                "-DmaxSynthPendingDepth=3",
                f"-DmaxHeartbeats={max_hb}",
                str(tmp_path),
            ],
            cwd=repo_root,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        rc = proc.wait(timeout=timeout_s)
        return rc == 0, time.monotonic() - t0
    except subprocess.TimeoutExpired:
        if proc is not None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except OSError:
                pass
            try:
                proc.wait(timeout=5)
            except Exception:
                pass
        return False, time.monotonic() - t0
    finally:
        try:
            tmp_path.unlink()
        except OSError:
            pass


def prune_dead_decls_verified(
    repo_root: Path,
    rel_path: Path,
    src: str,
    dead_full_names: set[str],
    lean_bin: str,
    lean_path: str,
    max_checks: int = 30,
) -> tuple[str, int]:
    if not dead_full_names:
        return src, 0
    lines = src.splitlines(keepends=True)
    blocks = split_top_blocks(src)
    cand_idxs: list[int] = []
    for idx, (s, e, kind, _raw, qual_cands) in enumerate(blocks):
        if (
            kind in SAFE_PRUNE_KINDS
            and any(q in dead_full_names for q in qual_cands)
            and not has_attribute_guard(lines, s, e)
        ):
            cand_idxs.append(idx)
    if not cand_idxs:
        return src, 0

    checks = 0

    def render(drop_set: set[int]) -> str:
        kept: list[str] = []
        for idx, (s, e, _k, _r, _q) in enumerate(blocks):
            if idx not in drop_set:
                kept.extend(lines[s:e])
        return "".join(kept)

    def check_drop(drop_set: set[int]) -> bool:
        nonlocal checks
        checks += 1
        ok, _ = verify_single_file(repo_root, rel_path, render(drop_set), lean_bin, lean_path)
        return ok

    all_drop = set(cand_idxs)
    if check_drop(all_drop):
        return render(all_drop), len(all_drop)

    def maximal_drop(good: set[int], cands: list[int]) -> set[int]:
        if not cands or checks >= max_checks:
            return good
        trial = good | set(cands)
        if check_drop(trial):
            return trial
        if len(cands) == 1:
            return good
        mid = len(cands) // 2
        good = maximal_drop(good, cands[:mid])
        good = maximal_drop(good, cands[mid:])
        return good

    best_drop = maximal_drop(set(), cand_idxs)
    if not best_drop:
        return src, 0
    return render(best_drop), len(best_drop)


def try_tactic_golfing(
    repo_root: Path,
    rel_path: Path,
    src: str,
    lean_bin: str,
    lean_path: str,
    max_golf_attempts: int = 20,
) -> tuple[str, int]:
    lines = src.splitlines(keepends=True)
    blocks = split_top_blocks(src)
    cands = []
    for idx, (s, e, kind, _raw, _qual) in enumerate(blocks):
        if kind in ("theorem", "lemma") and (e - s) >= 4:
            block_txt = "".join(lines[s:e])
            if BY_SPLIT_RE.search(block_txt):
                cands.append((e - s, idx, s, e, block_txt))
    cands.sort(reverse=True)

    golfed = 0
    cur_src = src
    for _len, _idx, _s, _e, block_txt in cands[:max_golf_attempts]:
        if block_txt not in cur_src:
            continue
        m = BY_SPLIT_RE.search(block_txt)
        if not m:
            continue
        head = block_txt[:m.start()]
        # Skip if declaration signature itself hasn't closed before the matched `:= by`
        if "\n" in head and head.count("(") != head.count(")"):
            continue
        sep = ":=" if ":=" in block_txt[m.start():m.end()] and " " not in block_txt[m.start():m.start() + 3] else ":= "
        for closer in TACTIC_LADDER:
            rep = f"{head}{sep}{closer}\n"
            if rep.count("\n") >= block_txt.count("\n"):
                continue
            trial = cur_src.replace(block_txt, rep, 1)
            ok, _dt = verify_single_file(repo_root, rel_path, trial, lean_bin, lean_path, timeout_s=30, max_hb=400000)
            if ok:
                cur_src = trial
                golfed += 1
                break
    return cur_src, golfed


def process_one(args_tuple):
    repo_root, rel_path, dead_full_names, frozen, enable_golf, max_golf, lean_bin, lean_path = args_tuple
    if str(rel_path) in frozen:
        return (str(rel_path), "FROZEN", 0, 0, 0, 0)
    full_path = repo_root / rel_path
    orig = full_path.read_text(encoding="utf-8")
    orig_lines = orig.count("\n")

    working, accepted_pruned = prune_dead_decls_verified(
        repo_root, rel_path, orig, dead_full_names, lean_bin, lean_path
    )
    status = "ACCEPTED_PRUNE" if accepted_pruned > 0 else "UNCHANGED"

    golfed = 0
    if enable_golf:
        working2, golfed = try_tactic_golfing(
            repo_root, rel_path, working, lean_bin, lean_path, max_golf_attempts=max_golf
        )
        if golfed > 0:
            working = working2
            status = "ACCEPTED_BOTH" if accepted_pruned > 0 else "ACCEPTED_GOLF"

    if working != orig:
        full_path.write_text(working, encoding="utf-8")
    return (str(rel_path), status, orig_lines, working.count("\n"), accepted_pruned, golfed)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--cone-json", required=True)
    ap.add_argument("--src-dir", default="src")
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--frozen", default="src/Main.lean,src/Statements.lean,Challenge.lean,VerifyMain.lean")
    ap.add_argument("--golf", action="store_true")
    ap.add_argument("--max-golf-attempts", type=int, default=20)
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    lean_bin = os.environ["LEAN_BIN"]
    lean_path = os.environ["LEAN_PATH"]
    cone = json.loads(Path(args.cone_json).read_text(encoding="utf-8"))
    frozen = {x.strip() for x in args.frozen.split(",") if x.strip()}

    dead_by_mod: dict[str, set[str]] = {}
    for d in cone.get("dead_decls", []):
        mod = d["module"]
        full_name = d["name"]
        # Skip auto-generated auxiliaries that are not standalone top-level declarations
        if any(
            full_name.endswith(sfx) or (sfx + ".") in full_name
            for sfx in (".eq_1", ".eq_2", ".eq_3", ".match_1", ".congr_simp", ".casesOn", ".recOn", ".noConfusion")
        ):
            continue
        dead_by_mod.setdefault(mod, set()).add(full_name)

    src_root = repo / args.src_dir
    files = sorted(src_root.rglob("*.lean"), key=lambda p: p.stat().st_size, reverse=True)
    tasks = []
    for fp in files:
        rel = fp.relative_to(repo)
        mod = ".".join(fp.relative_to(src_root).with_suffix("").parts)
        tasks.append((repo, rel, dead_by_mod.get(mod, set()), frozen, args.golf, args.max_golf_attempts, lean_bin, lean_path))

    t0 = time.monotonic()
    print(f"[stage3.5] LPT scheduling {len(tasks)} files across {args.workers} workers (golf={args.golf})...", flush=True)
    tot_before = tot_after = tot_pruned = tot_golfed = accepted = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for rel_s, status, before, after, pruned, golfed in ex.map(process_one, tasks):
            tot_before += before
            tot_after += after
            tot_pruned += pruned
            tot_golfed += golfed
            if status.startswith("ACCEPTED"):
                accepted += 1
                print(f"  + {rel_s}: {status} ({before} -> {after}, pruned={pruned}, golf={golfed})", flush=True)
    dt = time.monotonic() - t0
    print(
        f"[stage3.5] DONE in {dt:.1f}s: accepted={accepted}/{len(tasks)}, "
        f"pruned_decls={tot_pruned}, golfed_proofs={tot_golfed}, "
        f"lines: {tot_before} -> {tot_after} (saved {tot_before - tot_after} lines)",
        flush=True,
    )


if __name__ == "__main__":
    main()

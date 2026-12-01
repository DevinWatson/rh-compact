#!/usr/bin/env python3
"""
High-Performance Repo-Agnostic Lean 4 Dead-Declaration Pruner & 1-Pass Speculative Tactic Golfer (v4).

Key Performance & Compatibility Features:
1. **1-Pass `lean --json` Speculative Multi-Closer (~25x–50x faster golfing):**
   Replaces ALL candidate multi-line `theorem`/`lemma` bodies in a file simultaneously with
   `by first | omega | ring | positivity | linarith | simp_all | aesop | grind` and runs
   `lean --json` ONCE. Lean recovers at command boundaries and reports exact error line spans;
   any candidate span with zero error diagnostics closed! Files with 0 closable proofs finish
   in 1 `lean` call instead of 140.
2. **`/dev/shm` tmpfs validation:** Writes candidate `.lean` buffers to RAM disk (`/dev/shm`)
   whenever available and `include_str` is absent, eliminating SSD write amplification.
3. **Dynamic `lakefile.toml` option inheritance:** Reads `moreLeanArgs` and `[leanOptions]`
   directly from `lakefile.toml` (works cleanly on both `rh-compact` and `AxiomMath/CFSG`).
4. **Lean 4.35 `module` system & `--exclude-globs` support:** Recognizes `module`,
   `public import`, `public section`, `public`/`meta` declaration modifiers, and glob exclusions
   (e.g. `--exclude-globs 'Certificates/Data/**,*IncludeStr*'`).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import fnmatch
import json
import os
import re
import signal
import subprocess
import tempfile
import time
from pathlib import Path

DECL_START_RE = re.compile(
    r"^(\s*)(?:@\[.*?\]\s*)*(?:(?:public|meta|private|protected|noncomputable|partial|unsafe|scoped|local)\s+)*"
    r"(theorem|lemma|def|abbrev|structure|class|inductive|instance|axiom)\s+([A-Za-z0-9_'.«»]+)"
)
BY_SPLIT_RE = re.compile(r":=\s*by\b")

CONT_PREFIXES = ("|", "·", "where", ":=", "deriving", "with", "in", "by")
SAFE_PRUNE_KINDS = {"theorem", "lemma", "def", "abbrev"}

# Ordered fastest-first so <1ms arithmetic/ring solvers succeed before heavier search tactics
TACTIC_LADDER = [
    "by omega",
    "by ring",
    "by positivity",
    "by linarith",
    "by simp_all",
    "by aesop",
    "by grind",
]
SPECULATIVE_CLOSER = "by first | omega | ring | positivity | linarith | simp_all | aesop | grind"


def parse_lakefile_flags(repo_root: Path) -> tuple[list[str], int]:
    """Extract `moreLeanArgs` and `[leanOptions]` `-D` flags from `lakefile.toml` if present."""
    lf = repo_root / "lakefile.toml"
    extra_args: list[str] = []
    default_hb = 4000000
    if not lf.is_file():
        return ["--tstack=400000", "-j1"], default_hb

    txt = lf.read_text(encoding="utf-8")
    m_more = re.search(r"moreLeanArgs\s*=\s*\[(.*?)\]", txt, flags=re.S)
    if m_more:
        for s in re.findall(r'"([^"]+)"', m_more.group(1)):
            extra_args.append(s)
    if "-j1" not in extra_args and not any(a.startswith("-j") for a in extra_args):
        extra_args.append("-j1")

    in_opts = False
    for raw in txt.splitlines():
        ln = raw.split("#", 1)[0].strip()
        if not ln:
            continue
        if ln.startswith("["):
            in_opts = ln == "[leanOptions]"
            continue
        if in_opts and "=" in ln:
            k, v = [x.strip() for x in ln.split("=", 1)]
            v = v.strip('"')
            if k == "maxHeartbeats":
                try:
                    default_hb = int(v)
                except ValueError:
                    pass
            elif k != "pp.unicode.fun":
                extra_args.append(f"-D{k}={v}")
    return extra_args, default_hb


def choose_temp_dir(repo_root: Path, rel_path: Path, candidate_text: str) -> Path:
    shm = Path("/dev/shm")
    if "include_str" not in candidate_text and shm.is_dir() and os.access(shm, os.W_OK):
        return shm
    return repo_root / rel_path.parent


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
            m_ns = re.match(r"^(?:public\s+|noncomputable\s+)*namespace\s+(\S+)", st)
            if m_ns:
                ns_stack.append(("ns", m_ns.group(1)))
                continue
            m_sec = re.match(r"^(?:public\s+|noncomputable\s+)*section(?:\s+(\S+))?", st)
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
            qual_cands = [raw_name[len("_root_."):]]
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
                    ("end", "namespace", "section", "public section", "open", "variable", "universe",
                     "attribute", "set_option", "#", "/--", "@[", "import", "public import", "meta import")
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
    return "@[" in hdr or "attribute " in hdr


def run_lean_process(
    repo_root: Path,
    rel_path: Path,
    candidate_text: str,
    lean_bin: str,
    lean_path: str,
    base_flags: list[str],
    timeout_s: int = 75,
    max_hb: int = 4000000,
    json_diag: bool = False,
) -> tuple[int, str, float]:
    tdir = choose_temp_dir(repo_root, rel_path, candidate_text)
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".lean", dir=tdir, delete=False, encoding="utf-8"
    ) as tf:
        tf.write(candidate_text)
        tmp_path = Path(tf.name)
    t0 = time.monotonic()
    env = os.environ.copy()
    env["LEAN_PATH"] = lean_path
    cmd = [lean_bin, *base_flags, f"-DmaxHeartbeats={max_hb}"]
    if json_diag:
        cmd.append("--json")
    cmd.append(str(tmp_path))
    proc = None
    try:
        proc = subprocess.Popen(
            cmd,
            cwd=repo_root,
            env=env,
            stdout=subprocess.PIPE if json_diag else subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            text=True,
            start_new_session=True,
        )
        out_s, _ = proc.communicate(timeout=timeout_s)
        return proc.returncode, (out_s or ""), time.monotonic() - t0
    except subprocess.TimeoutExpired:
        if proc is not None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except OSError:
                pass
            try:
                proc.communicate(timeout=5)
            except Exception:
                pass
        return -1, "", time.monotonic() - t0
    finally:
        try:
            tmp_path.unlink()
        except OSError:
            pass


def verify_single_file(
    repo_root: Path,
    rel_path: Path,
    candidate_text: str,
    lean_bin: str,
    lean_path: str,
    base_flags: list[str],
    timeout_s: int = 75,
    max_hb: int = 4000000,
) -> tuple[bool, float]:
    rc, _, dt = run_lean_process(
        repo_root, rel_path, candidate_text, lean_bin, lean_path, base_flags,
        timeout_s=timeout_s, max_hb=max_hb, json_diag=False
    )
    return rc == 0, dt


def prune_dead_decls_verified(
    repo_root: Path,
    rel_path: Path,
    src: str,
    dead_full_names: set[str],
    lean_bin: str,
    lean_path: str,
    base_flags: list[str],
    default_hb: int,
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
        ok, _ = verify_single_file(
            repo_root, rel_path, render(drop_set), lean_bin, lean_path, base_flags, max_hb=default_hb
        )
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


def try_tactic_golfing_speculative(
    repo_root: Path,
    rel_path: Path,
    src: str,
    lean_bin: str,
    lean_path: str,
    base_flags: list[str],
    max_golf_attempts: int = 40,
) -> tuple[str, int]:
    """1-Pass `lean --json` speculative screening across up to `max_golf_attempts` theorems at once."""
    lines = src.splitlines(keepends=True)
    blocks = split_top_blocks(src)

    # Identify candidate block indices
    cand_map: dict[int, tuple[str, str]] = {}  # block_idx -> (head_with_sep, orig_block_txt)
    ranked: list[tuple[int, int]] = []
    for idx, (s, e, kind, _raw, _qual) in enumerate(blocks):
        if kind in ("theorem", "lemma") and (e - s) >= 4:
            bt = "".join(lines[s:e])
            m = BY_SPLIT_RE.search(bt)
            if m:
                head = bt[:m.start()]
                if "\n" in head and head.count("(") != head.count(")"):
                    continue
                sep = ":=" if " " not in bt[m.start():m.start() + 3] else ":= "
                if (head + sep + "by omega\n").count("\n") < bt.count("\n"):
                    ranked.append((e - s, idx))
                    cand_map[idx] = (head + sep, bt)

    if not ranked:
        return src, 0

    ranked.sort(reverse=True)
    active_idxs = {idx for _, idx in ranked[:max_golf_attempts]}

    # Build 1-pass speculative file tracking 1-based line intervals of every replaced theorem
    spec_chunks: list[str] = []
    cur_line = 1
    spans: list[tuple[int, int, int]] = []  # (block_idx, start_1based, end_1based_inclusive)
    for idx, (s, e, _k, _r, _q) in enumerate(blocks):
        if idx in active_idxs:
            head_sep, _orig = cand_map[idx]
            rep = f"{head_sep}{SPECULATIVE_CLOSER}\n"
            n_lines = rep.count("\n")
            spans.append((idx, cur_line, cur_line + n_lines - 1))
            spec_chunks.append(rep)
            cur_line += n_lines
        else:
            seg = "".join(lines[s:e])
            spec_chunks.append(seg)
            cur_line += seg.count("\n")

    spec_text = "".join(spec_chunks)
    rc, json_out, _ = run_lean_process(
        repo_root, rel_path, spec_text, lean_bin, lean_path, base_flags,
        timeout_s=90, max_hb=400000, json_diag=True
    )
    if rc == -1:
        # Timeout on combined speculative pass -> fall back to top-5 individual probe
        winners = [idx for _, idx in ranked[:5]]
    else:
        err_lines: list[int] = []
        for raw_ln in json_out.splitlines():
            raw_ln = raw_ln.strip()
            if not raw_ln.startswith("{"):
                continue
            try:
                msg = json.loads(raw_ln)
            except Exception:
                continue
            if msg.get("severity") == "error":
                pos = msg.get("pos") or {}
                end_pos = msg.get("endPos") or pos
                l_start = int(pos.get("line", 0))
                l_end = int(end_pos.get("line", l_start))
                for l_no in range(l_start, max(l_start, l_end) + 1):
                    err_lines.append(l_no)

        err_set = set(err_lines)
        winners = [
            b_idx for (b_idx, s1, e1) in spans
            if not any(ln_no in err_set for ln_no in range(s1, e1 + 1))
        ]
        if not winners:
            # 0 theorems closed -> finished entire file in 1 single `lean` invocation!
            return src, 0

    # Resolve the exact fastest single tactic for each winning candidate & verify `rc == 0`
    golfed = 0
    cur_src = src
    for b_idx in winners:
        head_sep, orig_bt = cand_map[b_idx]
        if orig_bt not in cur_src:
            continue
        for closer in TACTIC_LADDER:
            rep = f"{head_sep}{closer}\n"
            trial = cur_src.replace(orig_bt, rep, 1)
            ok, _ = verify_single_file(
                repo_root, rel_path, trial, lean_bin, lean_path, base_flags,
                timeout_s=30, max_hb=400000
            )
            if ok:
                cur_src = trial
                golfed += 1
                break
    return cur_src, golfed


def process_one(args_tuple):
    (repo_root, rel_path, dead_full_names, frozen, enable_golf,
     max_golf, lean_bin, lean_path, base_flags, default_hb) = args_tuple
    if str(rel_path) in frozen:
        return (str(rel_path), "FROZEN", 0, 0, 0, 0)
    full_path = repo_root / rel_path
    orig = full_path.read_text(encoding="utf-8")
    orig_lines = orig.count("\n")

    working, accepted_pruned = prune_dead_decls_verified(
        repo_root, rel_path, orig, dead_full_names, lean_bin, lean_path, base_flags, default_hb
    )
    status = "ACCEPTED_PRUNE" if accepted_pruned > 0 else "UNCHANGED"

    golfed = 0
    if enable_golf:
        working2, golfed = try_tactic_golfing_speculative(
            repo_root, rel_path, working, lean_bin, lean_path, base_flags, max_golf_attempts=max_golf
        )
        if golfed > 0:
            working = working2
            status = "ACCEPTED_BOTH" if accepted_pruned > 0 else "ACCEPTED_GOLF"

    if working != orig:
        full_path.write_text(working, encoding="utf-8")
    return (str(rel_path), status, orig_lines, working.count("\n"), accepted_pruned, golfed)


def is_excluded(rel_str: str, exclude_globs: list[str]) -> bool:
    return any(fnmatch.fnmatch(rel_str, pat) for pat in exclude_globs)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--cone-json", required=True)
    ap.add_argument("--src-dir", default="src")
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--frozen", default="src/Main.lean,src/Statements.lean,Challenge.lean,VerifyMain.lean")
    ap.add_argument("--exclude-globs", default="", help="Comma-separated globs to skip (e.g. 'Certificates/Data/**,*IncludeStr*')")
    ap.add_argument("--golf", action="store_true")
    ap.add_argument("--max-golf-attempts", type=int, default=40)
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    lean_bin = os.environ["LEAN_BIN"]
    lean_path = os.environ["LEAN_PATH"]
    base_flags, default_hb = parse_lakefile_flags(repo)

    cone = json.loads(Path(args.cone_json).read_text(encoding="utf-8"))
    frozen = {x.strip() for x in args.frozen.split(",") if x.strip()}
    exclude_globs = [x.strip() for x in args.exclude_globs.split(",") if x.strip()]

    dead_by_mod: dict[str, set[str]] = {}
    for d in cone.get("dead_decls", []):
        if d.get("aux", False):
            continue
        mod = d["module"]
        full_name = d["name"]
        if any(
            full_name.endswith(sfx) or (sfx + ".") in full_name
            for sfx in (".eq_1", ".eq_2", ".eq_3", ".match_1", ".congr_simp", ".casesOn", ".recOn", ".noConfusion")
        ):
            continue
        dead_by_mod.setdefault(mod, set()).add(full_name)

    src_root = (repo / args.src_dir).resolve()
    files = []
    for fp in sorted(src_root.rglob("*.lean"), key=lambda p: p.stat().st_size, reverse=True):
        if ".lake" in fp.parts or ".git" in fp.parts:
            continue
        rel = fp.relative_to(repo)
        rel_str = str(rel).replace("\\", "/")
        if is_excluded(rel_str, exclude_globs):
            continue
        files.append(fp)

    tasks = []
    for fp in files:
        rel = fp.relative_to(repo)
        mod = ".".join(fp.relative_to(src_root).with_suffix("").parts)
        tasks.append((
            repo, rel, dead_by_mod.get(mod, set()), frozen,
            args.golf, args.max_golf_attempts, lean_bin, lean_path, base_flags, default_hb
        ))

    t0 = time.monotonic()
    print(
        f"[stage3.5-v4] LPT scheduling {len(tasks)} files across {args.workers} workers "
        f"(golf={args.golf}, flags={' '.join(base_flags)})...",
        flush=True,
    )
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
        f"[stage3.5-v4] DONE in {dt:.1f}s: accepted={accepted}/{len(tasks)}, "
        f"pruned_decls={tot_pruned}, golfed_proofs={tot_golfed}, "
        f"lines: {tot_before} -> {tot_after} (saved {tot_before - tot_after} lines)",
        flush=True,
    )


if __name__ == "__main__":
    main()

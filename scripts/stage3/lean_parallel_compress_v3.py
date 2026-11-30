#!/usr/bin/env python3
"""
RH Stage 3.5 No-Rewrite Compression Floor (Pure .lean Output, Zero `;` Stuffing).
- Attribute-safe dead-declaration pruning: skips any decl with `@[...]` on the
  header or preceding line, and skips `instance`/`structure`/`class`/`inductive`/`axiom`.
- Direct `LEAN_BIN --tstack=400000 -j1` with cached `LEAN_PATH` + `os.killpg` cleanup.
- Heartbeat-gated 1-line tactic closer ladder (`by grind`, `by aesop`, `by simp_all`,
  `by omega`, `by ring`, `by linarith`, `by positivity`) on multi-line proofs (>= 4 lines).
"""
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
    r"(theorem|lemma|def|abbrev|structure|class|inductive|instance|axiom)\s+([A-Za-z0-9_'.]+)"
)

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


def split_top_blocks(src: str) -> list[tuple[int, int, str | None, str | None]]:
    lines = src.splitlines(keepends=True)
    blocks: list[tuple[int, int, str | None, str | None]] = []
    n = len(lines)
    i = 0
    while i < n:
        m = DECL_START_RE.match(lines[i])
        if not m:
            j = i + 1
            while j < n and not DECL_START_RE.match(lines[j]):
                j += 1
            blocks.append((i, j, None, None))
            i = j
            continue
        indent = len(m.group(1))
        kind = m.group(2)
        name = m.group(3).split(".")[-1]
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
                if stripped.startswith(("end", "namespace", "section", "open", "variable", "universe", "attribute", "set_option", "#", "/--", "@[", "import")):
                    break
            j += 1
        blocks.append((i, j, kind, name))
        i = j
    return blocks


def has_attribute_guard(lines: list[str], s: int, e: int) -> bool:
    # Check preceding up to 2 non-empty lines for @[...] or attribute [...]
    k = s - 1
    checked = 0
    while k >= 0 and checked < 2:
        st = lines[k].strip()
        if st:
            if st.startswith("@[") or st.startswith("attribute "):
                return True
            checked += 1
        k -= 1
    # Check declaration header itself
    hdr = "".join(lines[s:min(e, s + 3)])
    if "@[" in hdr or "attribute " in hdr:
        return True
    return False


def prune_dead_decls_attr_safe(src: str, dead_short_names: set[str]) -> tuple[str, int]:
    if not dead_short_names:
        return src, 0
    lines = src.splitlines(keepends=True)
    kept = []
    removed = 0
    for s, e, kind, name in split_top_blocks(src):
        if (
            name
            and name in dead_short_names
            and kind in SAFE_PRUNE_KINDS
            and not has_attribute_guard(lines, s, e)
        ):
            removed += 1
            continue
        kept.extend(lines[s:e])
    return "".join(kept), removed


def verify_single_file(
    repo_root: Path,
    rel_path: Path,
    candidate_text: str,
    lean_bin: str,
    lean_path: str,
    timeout_s: int = 60,
    max_hb: int = 400000,
) -> tuple[bool, float]:
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".lean", dir=repo_root / rel_path.parent, delete=False
    ) as tf:
        tf.write(candidate_text)
        tmp_path = Path(tf.name)
    t0 = time.monotonic()
    env = os.environ.copy()
    env["LEAN_PATH"] = lean_path
    proc = None
    try:
        proc = subprocess.Popen(
            [lean_bin, "--tstack=400000", "-j1", f"-DmaxHeartbeats={max_hb}", str(tmp_path)],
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


def try_tactic_golfing(
    repo_root: Path,
    rel_path: Path,
    src: str,
    lean_bin: str,
    lean_path: str,
    max_golf_attempts: int = 10,
) -> tuple[str, int]:
    lines = src.splitlines(keepends=True)
    blocks = split_top_blocks(src)
    cands = []
    for idx, (s, e, kind, name) in enumerate(blocks):
        if kind in ("theorem", "lemma") and (e - s) >= 4:
            block_txt = "".join(lines[s:e])
            if ":= by" in block_txt:
                cands.append((e - s, idx, s, e, block_txt))
    cands.sort(reverse=True)

    golfed = 0
    cur_src = src
    for _len, _idx, _s, _e, block_txt in cands[:max_golf_attempts]:
        if block_txt not in cur_src:
            continue
        head = block_txt.split(":= by", 1)[0]
        for closer in TACTIC_LADDER:
            rep = f"{head}:= {closer}\n"
            trial = cur_src.replace(block_txt, rep, 1)
            ok, _dt = verify_single_file(repo_root, rel_path, trial, lean_bin, lean_path, timeout_s=25, max_hb=200000)
            if ok:
                cur_src = trial
                golfed += 1
                break
    return cur_src, golfed


def process_one(args_tuple):
    repo_root, rel_path, dead_names, frozen, enable_golf, lean_bin, lean_path = args_tuple
    if str(rel_path) in frozen:
        return (str(rel_path), "FROZEN", 0, 0, 0, 0)
    full_path = repo_root / rel_path
    orig = full_path.read_text(encoding="utf-8")
    orig_lines = orig.count("\n")

    working = orig
    status = "UNCHANGED"
    accepted_pruned = 0

    cand, n_pruned = prune_dead_decls_attr_safe(orig, dead_names)
    if cand != orig:
        ok, _ = verify_single_file(repo_root, rel_path, cand, lean_bin, lean_path)
        if ok:
            working = cand
            status = "ACCEPTED_PRUNE"
            accepted_pruned = n_pruned

    golfed = 0
    if enable_golf:
        working2, golfed = try_tactic_golfing(repo_root, rel_path, working, lean_bin, lean_path)
        if golfed > 0:
            working = working2
            status = "ACCEPTED_BOTH" if accepted_pruned > 0 else "ACCEPTED_GOLF"

    if working != orig:
        full_path.write_text(working, encoding="utf-8")
    return (str(rel_path), status, orig_lines, working.count("\n"), accepted_pruned, golfed)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--cone-json", required=True)
    ap.add_argument("--src-dir", default="src")
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--frozen", default="")
    ap.add_argument("--golf", action="store_true")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    lean_bin = os.environ["LEAN_BIN"]
    lean_path = os.environ["LEAN_PATH"]
    cone = json.loads(Path(args.cone_json).read_text(encoding="utf-8"))
    frozen = {x.strip() for x in args.frozen.split(",") if x.strip()}

    dead_by_mod: dict[str, set[str]] = {}
    for d in cone.get("dead_decls", []):
        mod = d["module"]
        short = d["name"].split(".")[-1]
        dead_by_mod.setdefault(mod, set()).add(short)

    src_root = repo / args.src_dir
    files = sorted(src_root.rglob("*.lean"), key=lambda p: p.stat().st_size, reverse=True)
    tasks = []
    for fp in files:
        rel = fp.relative_to(repo)
        mod = ".".join(fp.relative_to(src_root).with_suffix("").parts)
        tasks.append((repo, rel, dead_by_mod.get(mod, set()), frozen, args.golf, lean_bin, lean_path))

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

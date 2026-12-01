#!/usr/bin/env python3
"""Parallel kernel-verified per-declaration compressor for whole-file Stage 2 fallbacks.

Finds every non-frozen file in `src/` that still contains predominantly un-folded
` := ` syntax (whole-file fallbacks from Stage 2) and compresses each declaration
independently using binary-partition delta debugging (`ultra_compress_per_decl_verified`)
against the warm `.olean` cache.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import os
import sys
import time
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SCRIPTS_DIR))
import ultra_compress as uc


def is_fallback_candidate(fp: Path, frozen_names: set[str]) -> bool:
    if fp.name in frozen_names:
        return False
    txt = fp.read_text(encoding="utf-8")
    lines = txt.splitlines()
    space_defeq = sum(1 for l in lines if " := " in l)
    nospace_defeq = sum(1 for l in lines if ":=" in l and " := " not in l)
    return space_defeq >= 3 and space_defeq > nospace_defeq


def worker(args_tuple: tuple[Path, Path, str, str, int, int]) -> tuple[str, int, int, int, int, int, float]:
    repo, rel, lean_bin, lean_path, max_checks, timeout_s = args_tuple
    fp = repo / rel
    orig = fp.read_text(encoding="utf-8")
    before = orig.count("\n")
    t0 = time.monotonic()
    best, kept_c, tot_c, checks = uc.ultra_compress_per_decl_verified(
        orig, repo, rel, lean_bin, lean_path, max_checks=max_checks, timeout_s=timeout_s
    )
    after = best.count("\n")
    if best != orig and after < before:
        fp.write_text(best, encoding="utf-8")
    return (str(rel), before, min(before, after), kept_c, tot_c, checks, time.monotonic() - t0)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--src-dir", default="src")
    ap.add_argument("--workers", type=int, default=20)
    ap.add_argument("--max-checks", type=int, default=55)
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--frozen", default="Main.lean,Statements.lean,Challenge.lean")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    lean_bin = os.environ["LEAN_BIN"]
    lean_path = os.environ["LEAN_PATH"]
    frozen_names = {x.strip() for x in args.frozen.split(",") if x.strip()}

    src_root = repo / args.src_dir
    cands = [
        fp for fp in sorted(src_root.rglob("*.lean"), key=lambda p: p.stat().st_size, reverse=True)
        if is_fallback_candidate(fp, frozen_names)
    ]
    print(f"[fallback-ddmin] Found {len(cands)} whole-file fallback candidates across {src_root}", flush=True)
    tasks = [
        (repo, fp.relative_to(repo), lean_bin, lean_path, args.max_checks, args.timeout)
        for fp in cands
    ]
    t0 = time.monotonic()
    tot_saved = 0
    changed_files = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for rel_s, before, after, kept_c, tot_c, checks, dt in ex.map(worker, tasks):
            saved = before - after
            tot_saved += saved
            if saved > 0:
                changed_files += 1
            print(
                f"  [fallback] {rel_s}: {before} -> {after} (-{saved} lines, "
                f"blocks={kept_c}/{tot_c}, checks={checks}, {dt:.1f}s)",
                flush=True,
            )
    print(
        f"[fallback-ddmin] DONE in {time.monotonic() - t0:.1f}s: "
        f"compressed {changed_files}/{len(cands)} fallback files, saved {tot_saved} lines",
        flush=True,
    )


if __name__ == "__main__":
    main()

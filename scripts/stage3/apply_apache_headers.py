#!/usr/bin/env python3
"""Apply (or strip) zero-line-added Apache-2.0 Section 4(b) modification notices on line 1 of modified `src/` files."""
from __future__ import annotations

import argparse
from pathlib import Path

NOTICE_TAG = " -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)"
FROZEN_REL = {"Main.lean", "Statements.lean"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--mode", choices=["apply", "strip"], default="apply")
    args = ap.parse_args()

    src_root = Path(args.src).resolve()
    touched = 0
    for fp in sorted(src_root.rglob("*.lean")):
        rel = str(fp.relative_to(src_root)).replace("\\", "/")
        if rel in FROZEN_REL:
            continue
        txt = fp.read_text(encoding="utf-8")
        lines = txt.splitlines()
        if not lines:
            continue
        l0 = lines[0]
        if args.mode == "apply":
            if NOTICE_TAG not in l0:
                lines[0] = l0.rstrip() + NOTICE_TAG
                fp.write_text("\n".join(lines) + ("\n" if txt.endswith("\n") else ""), encoding="utf-8")
                touched += 1
        else:
            if NOTICE_TAG in l0:
                lines[0] = l0.replace(NOTICE_TAG, "").rstrip()
                fp.write_text("\n".join(lines) + ("\n" if txt.endswith("\n") else ""), encoding="utf-8")
                touched += 1
    print(f"[apache-headers] mode={args.mode}: updated {touched} files in {src_root} (+0 lines)")


if __name__ == "__main__":
    main()

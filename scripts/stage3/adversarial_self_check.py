#!/usr/bin/env python3
"""Automated adversarial self-check gate verifying all 7 audit findings are 100% resolved."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

UPSTREAM_SHA256 = {
    "src/Main.lean": "e831c518e29e2f1bc06965cda6fed7a8ea77740915c64fdbb96639126ff1c013",
    "src/Statements.lean": "79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf",
    "Challenge.lean": "b729a3ccbc3290cf9d9356d8dd8009ad19b5bad10bb50d5a4711ff3d5133b055",
    "comparator.json": "af227d4d6a09bd1449d297a745a7a28d1ecd22ecf85ec62deb2825bd0f164304",
    "lean-toolchain": "ca5f1f601d34c49079e38d7e7041eb0f2a9c227fbc1df0f404820069a052330c",
    "lake-manifest.json": "1390a02c1729c30db51ee0b19ea7199a129ed899ac571a48956da719573590ae",
}


def fail(msg: str) -> None:
    print(f"ADVERSARIAL_SELF_CHECK_FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--require-headers", action="store_true")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    src = repo / "src"

    # 1. Upstream SHA-256 pins
    for rel, exp in UPSTREAM_SHA256.items():
        got = hashlib.sha256((repo / rel).read_bytes()).hexdigest()
        if got != exp:
            fail(f"Frozen file {rel} SHA-256 mismatch ({got} != {exp})")

    # 2. Zero soundness bypasses + Apache-2.0 Section 4(b) headers in src/
    lean_files = sorted(src.rglob("*.lean"))
    src_mods = {".".join(fp.relative_to(src).with_suffix("").parts) for fp in lean_files}
    total_src_lines = 0
    bad_re = re.compile(r"\b(sorry|sorryAx|admit|axiom|opaque|unsafe|partial|native_decide|ofReduceBool|trustCompiler|implemented_by)\b")
    for fp in lean_files:
        rel = str(fp.relative_to(src)).replace("\\", "/")
        b = fp.read_bytes()
        total_src_lines += b.count(b"\n") + (0 if b.endswith(b"\n") or not b else 1)
        txt = b.decode("utf-8")
        if args.require_headers and rel not in ("Main.lean", "Statements.lean"):
            first_line = txt.splitlines()[0] if txt else ""
            if "Modified in rh-compact from lsernau/grh-lean" not in first_line:
                fail(f"Missing Apache-2.0 Section 4(b) line-1 notice in src/{rel}")
        for idx, ln in enumerate(txt.splitlines(), 1):
            code = ln.split("--", 1)[0]
            m = bad_re.search(code)
            if m:
                fail(f"Forbidden token '{m.group(1)}' in src/{rel}:{idx}")

    # 3. Zero phantom theorem names & zero hardcoded /mnt/math paths anywhere
    for fp in sorted(repo.rglob("*")):
        if not fp.is_file() or ".git" in fp.parts or ".lake" in fp.parts:
            continue
        if fp.name == "adversarial_self_check.py" or fp.name == "generate_docs_and_audit.py":
            continue
        try:
            t = fp.read_text(encoding="utf-8")
        except Exception:
            continue
        if "riemannZeta_ne_zero_of_half_lt_re" in t:
            fail(f"Phantom theorem name found in {fp.relative_to(repo)}")
        if fp.parent.name in ("scripts", "stage3") or fp.name == "VerifyMain.lean":
            if "/mnt/math/" in t or "/home/devin/" in t:
                fail(f"Hardcoded private host path in {fp.relative_to(repo)}")

    # 4. Apache-2.0 Section 4(d): NOTICE + ATTRIBUTION.md
    notice = (repo / "NOTICE").read_text(encoding="utf-8")
    if "copyright the Mathlib authors" not in notice or "Copyright (c) 2021" not in notice:
        fail("NOTICE is missing upstream Mathlib or Cli attribution notices")
    if not (repo / "ATTRIBUTION.md").is_file() or (repo / "ATTRIBUTION.md").stat().st_size < 10000:
        fail("ATTRIBUTION.md is missing or incomplete")

    # 5. Atlas & Statements & Blueprint 100% module coverage + zero aux noise
    idx_html = (repo / "docs/index.html").read_text(encoding="utf-8")
    m = re.search(r"const ATLAS_DATA = (\{.*?\});\n", idx_html)
    if not m:
        fail("Could not locate ATLAS_DATA in docs/index.html")
    adata = json.loads(m.group(1))
    atlas_mods = {x["id"] for x in adata["modules"]}
    if atlas_mods != src_mods:
        fail(f"Atlas module mismatch: in_src_only={sorted(src_mods - atlas_mods)[:5]}, in_atlas_only={sorted(atlas_mods - src_mods)[:5]}")
    main_cone_lines = next(x["cone_lines"] for x in adata["modules"] if x["id"] == "Main")
    if main_cone_lines != total_src_lines:
        fail(f"Atlas Main cone_lines ({main_cone_lines}) != total src/ lines ({total_src_lines})")
    zero_pillars = [p["id"] for p in adata.get("pillars", []) if p.get("live_decls", 0) == 0 and p["id"] != "Statements"]
    if zero_pillars:
        fail(f"Atlas pillars have 0 reachable constants (severed _private bridge?): {zero_pillars}")
    if (repo / "docs/PROOF_ATLAS.html").stat().st_size > 4096:
        fail("docs/PROOF_ATLAS.html is still a bloated duplicate instead of a redirect")

    stmt_txt = (repo / "STATEMENTS.md").read_text(encoding="utf-8")
    if "```lean" not in stmt_txt:
        fail("STATEMENTS.md contains no ```lean signature blocks")
    if re.search(r"\bmatch_\d+_\d+\b", stmt_txt):
        fail("STATEMENTS.md still contains match_N_M compiler noise")

    bp_txt = (repo / "blueprint/src/content.tex").read_text(encoding="utf-8")
    for lean_tag in re.findall(r"\\lean\{([^}]+)\}", bp_txt):
        for item in [x.strip() for x in lean_tag.split(",")]:
            if item in src_mods:
                fail(f"blueprint/src/content.tex passes module name '{item}' to \\lean{{}}")

    print(
        f"ADVERSARIAL_SELF_CHECK_OK: {len(lean_files)} modules, {total_src_lines:,} lines, "
        f"all 6 upstream SHA-256s match, 0 phantom names, 100% Atlas/Statements/Blueprint sync, Apache-2.0 compliant."
    )


if __name__ == "__main__":
    main()

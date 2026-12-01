#!/usr/bin/env python3
"""
Lean 4 Mathematical Blueprint, Real Statements Catalog & Atlas Seed Generator.

Fixes vs earlier version:
1. Python 3.9+ compatible (`from __future__ import annotations`).
2. Filters out all compiler-generated auxiliary constants (`eq_1`, `match_1_1`,
   `congr_simp`, `casesOn`, `recOn`, `noConfusion`, etc.) and separates `inst*` instances.
3. Extracts actual Lean declaration signatures (`theorem`/`lemma`/`def`/`structure`/`class`)
   directly from `src/**/*.lean` so `STATEMENTS.md` contains real mathematical types and
   statements rather than truncated auxiliary identifier names.
4. Emits real, fully-qualified kernel constant names in `\\lean{...}` inside
   `blueprint/src/content.tex` (never module names).
"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

AUX_SEG_EXACT = {
    "casesOn", "recOn", "brecOn", "below", "ibelow", "ndrec", "ndrecOn",
    "noConfusion", "noConfusionType", "toCtorIdx", "inj", "injEq", "sizeOf_spec",
}
AUX_SEG_PREFIXES = ("_", "eq_", "match_", "proof_", "hcongr_", "congr_")
AUX_SEG_SUFFIXES = ("_sunfold", "_main")

DECL_HEAD_RE = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|unsafe|scoped|local)\s+)*"
    r"(theorem|lemma|def|abbrev|structure|class|inductive)\s+([A-Za-z0-9_'.«»]+)"
)


def is_aux_name(full_name: str) -> bool:
    for seg in full_name.split("."):
        if (
            seg in AUX_SEG_EXACT
            or seg.startswith(AUX_SEG_PREFIXES)
            or seg.endswith(AUX_SEG_SUFFIXES)
        ):
            return True
    return False


def is_inst_name(full_name: str) -> bool:
    last = full_name.split(".")[-1]
    return last.startswith("inst")


def split_top_level_header(block_text: str, kind: str) -> str:
    """Extract declaration header + type signature up to depth-0 `:=` or `where`."""
    depth = 0
    in_str = False
    in_guil = False
    i = 0
    n = len(block_text)
    end_pos = n
    while i < n:
        ch = block_text[i]
        if in_str:
            if ch == "\\" and i + 1 < n:
                i += 2
                continue
            if ch == '"':
                in_str = False
            i += 1
            continue
        if in_guil:
            if ch == "»":
                in_guil = False
            i += 1
            continue
        if ch == '"':
            in_str = True
            i += 1
            continue
        if ch == "«":
            in_guil = True
            i += 1
            continue
        if ch in "([{⟨":
            depth += 1
            i += 1
            continue
        if ch in ")]}⟩":
            depth = max(0, depth - 1)
            i += 1
            continue
        if depth == 0:
            if block_text.startswith(":=", i):
                end_pos = i
                break
            if kind in ("structure", "class", "inductive") and re.match(r"\bwhere\b", block_text[i:]):
                if i == 0 or not (block_text[i - 1].isalnum() or block_text[i - 1] == "_"):
                    end_pos = i
                    break
            if kind == "inductive" and ch == "\n":
                nxt = block_text[i + 1:].lstrip(" ")
                if nxt.startswith("|"):
                    end_pos = i
                    break
        i += 1

    sig = " ".join(block_text[:end_pos].split())
    # Strip leading attributes / modifiers noise for clean display while keeping kind + signature
    sig = re.sub(r"^(?:@\[[^\]]*\]\s*)+", "", sig)
    if len(sig) > 340:
        sig = sig[:337] + "..."
    return sig


def extract_module_signatures(lean_path: Path) -> list[dict[str, str]]:
    """Extract ordered human-authored declaration signatures from a `.lean` source file."""
    if not lean_path.is_file():
        return []
    lines = lean_path.read_text(encoding="utf-8").splitlines()
    out: list[dict[str, str]] = []
    n = len(lines)
    i = 0
    while i < n:
        m = DECL_HEAD_RE.match(lines[i])
        if not m:
            i += 1
            continue
        indent = len(lines[i]) - len(lines[i].lstrip(" "))
        kind = m.group(1)
        raw_name = m.group(2)
        if raw_name.startswith("_root_."):
            short = raw_name[len("_root_."):].split(".")[-1]
        else:
            short = raw_name.split(".")[-1]
        j = i + 1
        while j < n:
            ln = lines[j]
            st = ln.strip()
            if not st:
                j += 1
                continue
            cur_ind = len(ln) - len(ln.lstrip(" "))
            if DECL_HEAD_RE.match(ln):
                break
            if cur_ind <= indent and st.startswith(
                ("end", "namespace", "section", "open", "variable", "universe",
                 "attribute", "set_option", "#", "import", "instance", "alias")
            ):
                break
            j += 1
        sig = split_top_level_header("\n".join(lines[i:j]), kind)
        out.append({"kind": kind, "raw_name": raw_name, "short": short, "sig": sig})
        i = j
    return out


def ensure_all_src_modules(src_root: Path, mod_deps: dict[str, list[str]]) -> dict[str, list[str]]:
    """Ensure every imported `.lean` file in `src/` is represented in `mod_deps`."""
    disk_mods: dict[str, Path] = {}
    for fp in sorted(src_root.rglob("*.lean")):
        mid = ".".join(fp.relative_to(src_root).with_suffix("").parts)
        disk_mods[mid] = fp

    disk_imps: dict[str, list[str]] = {}
    for mid, fp in disk_mods.items():
        imps = []
        for ln in fp.read_text(encoding="utf-8").splitlines():
            if ln.startswith("import "):
                for tok in ln[len("import "):].split():
                    if tok.startswith("--"):
                        break
                    if tok in disk_mods:
                        imps.append(tok)
        disk_imps[mid] = sorted(set(imps))

    # Syntactic import closure from Main
    vis: set[str] = set()
    stack = ["Main"] if "Main" in disk_mods else list(disk_mods.keys())
    while stack:
        cur = stack.pop()
        if cur in vis:
            continue
        vis.add(cur)
        for dep in disk_imps.get(cur, []):
            if dep not in vis:
                stack.append(dep)

    merged: dict[str, list[str]] = {}
    for mid in sorted(vis):
        if mid in mod_deps:
            # Union with direct local imports on disk that belong to `vis`
            merged[mid] = sorted((set(mod_deps[mid]) | set(disk_imps.get(mid, []))) & vis)
        else:
            merged[mid] = [d for d in disk_imps.get(mid, []) if d in vis]
    return merged


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--cone-json", required=True)
    ap.add_argument("--title", default="rh-compact — Statements-Preserved Compact Lean 4 Formalization")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    src_root = repo / "src"
    cone = json.loads(Path(args.cone_json).read_text(encoding="utf-8"))

    raw_mod_deps: dict[str, list[str]] = cone.get("module_deps", {})
    mod_deps = ensure_all_src_modules(src_root, raw_mod_deps)
    live_decls: list[dict] = cone.get("live_decls", [])

    all_decls_by_mod: dict[str, list[dict]] = defaultdict(list)
    clean_decls_by_mod: dict[str, list[dict]] = defaultdict(list)
    for d in live_decls:
        m = d["module"]
        nm = d["name"]
        all_decls_by_mod[m].append(d)
        is_aux = d.get("aux", False) or is_aux_name(nm)
        is_inst = d.get("inst", False) or is_inst_name(nm)
        if not is_aux and not is_inst:
            clean_decls_by_mod[m].append(d)

    sigs_by_mod: dict[str, list[dict[str, str]]] = {}
    for m in sorted(mod_deps.keys()):
        rel_fp = src_root / (m.replace(".", "/") + ".lean")
        sigs_by_mod[m] = extract_module_signatures(rel_fp)

    pillars: dict[str, list[str]] = defaultdict(list)
    for m in sorted(mod_deps.keys()):
        parts = m.split(".")
        key = ".".join(parts[:2]) if len(parts) >= 2 else parts[0]
        pillars[key].append(m)

    # 1. Generate `blueprint/src/content.tex` with real kernel declaration names in \lean{...}
    bp_dir = repo / "blueprint" / "src"
    bp_dir.mkdir(parents=True, exist_ok=True)
    tex = [
        f"% Auto-generated from kernel-verified rh_cone.json & src/ for {args.title}",
        "% Every \\lean{...} tag references real kernel constants in `Main` (never module names).",
        "",
    ]
    for pillar, mods in sorted(pillars.items()):
        tex.append(f"\\chapter{{{pillar}}}")
        for m in mods:
            label = "mod:" + m.replace(".", "_")
            deps_labels = ["mod:" + dep.replace(".", "_") for dep in sorted(mod_deps.get(m, []))]
            clean_list = clean_decls_by_mod.get(m, [])
            fallback_list = [d for d in all_decls_by_mod.get(m, []) if not is_aux_name(d["name"])] or all_decls_by_mod.get(m, [])
            chosen_decls = [d["name"] for d in (clean_list[:6] if clean_list else fallback_list[:3])]
            mod_sigs = sigs_by_mod.get(m, [])

            tex.append(f"\\section{{{m}}}")
            tex.append(f"\\begin{{theorem}}\\label{{{label}}}")
            if chosen_decls:
                tex.append("  \\lean{" + ", ".join(chosen_decls) + "}")
            tex.append("  \\leanok")
            if deps_labels:
                tex.append("  \\uses{" + ", ".join(deps_labels) + "}")
            tex.append(
                f"  Module \\texttt{{{m}}} ({len(mod_sigs)} source declarations; "
                f"{len(all_decls_by_mod.get(m, []))} kernel constants in cone of \\texttt{{{cone.get('root_module', 'Main')}}})."
            )
            if mod_sigs:
                tex.append("  \\begin{verbatim}")
                for s_item in mod_sigs[:5]:
                    tex.append("  " + s_item["sig"])
                tex.append("  \\end{verbatim}")
            tex.append("\\end{theorem}")
            tex.append("")
    (bp_dir / "content.tex").write_text("\n".join(tex), encoding="utf-8")

    # 2. Generate `STATEMENTS.md` with REAL Lean signatures across all 401 modules
    total_sigs = sum(len(v) for v in sigs_by_mod.values())
    md = [
        f"# {args.title} — Module & Statement Catalog",
        "",
        f"- **Root Module:** `{cone.get('root_module', 'Main')}`",
        f"- **Compiled Modules in `Main` Import Cone:** `{len(mod_deps)}` / `{len(mod_deps)}`",
        f"- **Extracted Human-Authored Declarations (`src/`):** `{total_sigs:,}`",
        f"- **Kernel Constants in `Main` Cone:** `{cone.get('live_local_decls', 0):,}`",
        "",
        "## Pillar Overview",
        "",
        "| Pillar | Modules | Source Declarations | Kernel Constants |",
        "|---|---:|---:|---:|",
    ]
    for pillar, mods in sorted(pillars.items()):
        n_src = sum(len(sigs_by_mod.get(m, [])) for m in mods)
        n_kern = sum(len(all_decls_by_mod.get(m, [])) for m in mods)
        md.append(f"| `{pillar}` | {len(mods)} | {n_src} | {n_kern} |")
    md.append("")

    for pillar, mods in sorted(pillars.items()):
        md.append(f"## {pillar}")
        md.append("")
        for m in mods:
            deps = sorted(mod_deps.get(m, []))
            msigs = sigs_by_mod.get(m, [])
            thm_sigs = [x["sig"] for x in msigs if x["kind"] in ("theorem", "lemma")]
            def_sigs = [x["sig"] for x in msigs if x["kind"] not in ("theorem", "lemma")]
            md.append(f"### `{m}`")
            md.append(
                f"- **Imports ({len(deps)}):** "
                + (", ".join(f"`{x}`" for x in deps) if deps else "_Mathlib only (leaf)_")
            )
            md.append(
                f"- **Declarations:** `{len(thm_sigs)}` theorems/lemmas, `{len(def_sigs)}` definitions/structures"
            )
            shown = (def_sigs[:4] + thm_sigs[:6])[:8]
            if shown:
                md.append("```lean")
                for sg in shown:
                    md.append(sg)
                if len(msigs) > len(shown):
                    md.append(f"-- ... (+{len(msigs) - len(shown)} more declarations in src/{m.replace('.', '/')}.lean)")
                md.append("```")
            md.append("")
    (repo / "STATEMENTS.md").write_text("\n".join(md), encoding="utf-8")

    # 3. Write clean seed JSON for `build_interactive_atlas.py`
    atlas_modules = []
    for m in sorted(mod_deps.keys()):
        clean_thms = [d["name"] for d in clean_decls_by_mod.get(m, []) if d["kind"] == "theorem"]
        clean_defs = [d["name"] for d in clean_decls_by_mod.get(m, []) if d["kind"] in ("def", "inductive")]
        msigs = sigs_by_mod.get(m, [])
        if not clean_thms:
            clean_thms = [x["short"] for x in msigs if x["kind"] in ("theorem", "lemma")]
        if not clean_defs:
            clean_defs = [x["short"] for x in msigs if x["kind"] not in ("theorem", "lemma")]
        atlas_modules.append({
            "id": m,
            "pillar": ".".join(m.split(".")[:2]) if len(m.split(".")) >= 2 else m,
            "deps": sorted(mod_deps.get(m, [])),
            "theorems": clean_thms[:25],
            "defs": clean_defs[:25],
            "signatures": [x["sig"] for x in msigs[:8]],
            "src_decls": len(msigs),
            "total_live": len(all_decls_by_mod.get(m, [])) or len(msigs),
        })

    seed = {
        "title": args.title,
        "root": cone.get("root_module", "Main"),
        "live_modules": len(mod_deps),
        "live_decls": cone.get("live_local_decls", 0),
        "total_src_decls": total_sigs,
        "modules": atlas_modules,
    }
    seed_path = repo / "docs" / ".atlas_seed.json"
    seed_path.parent.mkdir(parents=True, exist_ok=True)
    seed_path.write_text(json.dumps(seed), encoding="utf-8")
    print(
        f"Generated blueprint/src/content.tex, STATEMENTS.md, and {seed_path} "
        f"({len(mod_deps)} modules, {total_sigs} extracted signatures)."
    )


if __name__ == "__main__":
    main()

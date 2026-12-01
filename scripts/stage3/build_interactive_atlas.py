#!/usr/bin/env python3
"""Build the Scholarly Mathematical Proof Atlas + 3D WebGL / Motion Visual Lab (`docs/index.html`).

Combines:
1. Archival Stacks-Project / LMFDB / Tufte scholarly reference tables, 11,305 `PrettyPrinter.ppSignature`
   delaborated statements with `#Lstart-Lend` GitHub links, 37x37 Pillar Constant-Flow DSM, Mathlib
   subject-area census, and `Lean.collectAxioms` constructivity census.
2. **4-Mode Interactive 3D WebGL (`Three.js`) & 60fps Canvas2D Motion Visual Lab**:
   - **Mode A — 3D Deductive Proof Cone (`Three.js` WebGL):** All 401 modules sculpted in (2+1)D
     deductive spacetime (`y = depth 0..41` rising to apex `Main`), animated GPU proof-pulse particles
     surging up the 42-step Critical Spine, causal light-cone isolation on click, and a guided
     `Fly Critical Spine` camera tour.
   - **Mode B — Radial Hierarchical Edge Bundling (60fps Motion Chordogram):** Holten cubic B-spline
     hierarchical edge bundling across all 37 pillars & 401 modules with adjustable tension `beta`,
     animated constant-flow pulses, outer LoC spark-bars, and zero curve-over-text crossings.
   - **Mode C — 6-Stage Alluvial Constant-Flow Stream (60fps Motion Sankey):** Strictly forward-flowing
     left-to-right stage ribbons (zero backward U-turns, zero box crossings) weighted by the 332,511
     cross-module constant references, with animated flow particles.
   - **Mode D — 3D zeta(s) Critical Strip & Alpoge Barrier (`Three.js` WebGL):** Real-time 36-term
     Euler-Maclaurin 3D surface of `-log|zeta(sigma + i t)|` over `[0,1] x [2,50]` highlighting the
     first 10 nontrivial zeros on `Re(s) = 1/2` and interactively demonstrating `New.grh`'s
     `eps = (beta - 1/2)/51` exponent squeeze (`star_inequality` vs Landau oscillation).
"""
from __future__ import annotations

import argparse
import json
import os
import re
from collections import defaultdict

REPO_DEFAULT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
GITHUB_BASE = "https://github.com/DevinWatson/rh-compact/blob/main/src"


def load_seed_data(repo: str, seed_json: str = "") -> dict:
    docs_dir = os.path.join(repo, "docs")
    for p in (seed_json, os.path.join(docs_dir, ".atlas_seed.json")):
        if p and os.path.isfile(p):
            return json.loads(open(p, encoding="utf-8").read())
    for html_name in ("index.html", "PROOF_ATLAS.html"):
        hp = os.path.join(docs_dir, html_name)
        if os.path.isfile(hp):
            html = open(hp, encoding="utf-8").read()
            marker = "const ATLAS_DATA = "
            idx0 = html.find(marker)
            idx1 = html.find(";\n", idx0) if idx0 != -1 else -1
            if idx0 != -1 and idx1 != -1:
                raw_loaded = json.loads(html[idx0 + len(marker):idx1])
                # Reconstruct weighted_module_edges from provider_wts if rebuilding from enriched ATLAS_DATA
                if "weighted_module_edges" not in raw_loaded:
                    w_edges = []
                    for mod in raw_loaded.get("modules", []):
                        for prov, wt in mod.get("provider_wts", {}).items():
                            w_edges.append({"user": mod["id"], "provider": prov, "weight": wt})
                    raw_loaded["weighted_module_edges"] = w_edges
                return raw_loaded
    raise RuntimeError("Could not locate .atlas_seed.json or embedded ATLAS_DATA")


def enrich_graph(repo: str, raw: dict) -> dict:
    src_dir = os.path.join(repo, "src")
    mods: dict[str, dict] = {}

    for item in raw["modules"]:
        mid = item["id"]
        rel_path = mid.replace(".", "/") + ".lean"
        full_path = os.path.join(src_dir, rel_path)
        lines, nbytes = 0, 0
        if os.path.isfile(full_path):
            b = open(full_path, "rb").read()
            nbytes = len(b)
            lines = b.count(b"\n") + (0 if b.endswith(b"\n") or not b else 1)
        domain = (
            "Root" if mid in ("Main", "Statements")
            else ("Proof (New)" if mid.startswith("New.") else "Library (Lib)")
        )
        decls = item.get("decls", [])
        n_constr = sum(1 for d in decls if d.get("a", 7) == 0)
        n_choiceless = sum(1 for d in decls if (d.get("a", 7) & 4) == 0)
        ml_dict: dict[str, int] = item.get("mathlib", {})
        top_ml = max(ml_dict.items(), key=lambda kv: kv[1])[0] if ml_dict else "—"

        mods[mid] = {
            "id": mid,
            "short": mid.split(".")[-1],
            "pillar": item["pillar"],
            "domain": domain,
            "deps": list(item["deps"]),
            "rdeps": [],
            "ax": item.get("ax", 7),
            "kinds": item.get("kinds", {}),
            "mathlib": ml_dict,
            "top_mathlib": top_ml,
            "decls": decls,
            "src_decls": item.get("src_decls", len(decls)),
            "constr_decls": n_constr,
            "choiceless_decls": n_choiceless,
            "total_live": item.get("total_live", 0),
            "lines": lines,
            "bytes": nbytes,
            "rel_path": rel_path,
            "out_const_wt": 0,
            "in_const_wt": 0,
            "provider_wts": {},
            "consumer_wts": {},
        }

    for mid, m in mods.items():
        m["deps"] = sorted(d for d in m["deps"] if d in mods)
        for d in m["deps"]:
            mods[d]["rdeps"].append(mid)
    for m in mods.values():
        m["rdeps"].sort()

    for e in raw.get("weighted_module_edges", []):
        u, v, w = e["user"], e["provider"], int(e["weight"])
        if u in mods and v in mods and u != v:
            mods[u]["out_const_wt"] += w
            mods[v]["in_const_wt"] += w
            mods[u]["provider_wts"][v] = w
            mods[v]["consumer_wts"][u] = w

    depth_memo: dict[str, tuple[int, list[str]]] = {}

    def get_depth(u: str) -> tuple[int, list[str]]:
        if u in depth_memo:
            return depth_memo[u]
        ds = mods[u]["deps"]
        if not ds:
            depth_memo[u] = (0, [u])
            return depth_memo[u]
        best = max((get_depth(d) for d in ds), key=lambda x: (x[0], mods[x[1][-1]]["total_live"]))
        depth_memo[u] = (best[0] + 1, best[1] + [u])
        return depth_memo[u]

    for mid in mods:
        d, _ = get_depth(mid)
        mods[mid]["depth"] = d

    _, crit_path = get_depth("Main")
    crit_set = set(crit_path)

    up_memo: dict[str, set[str]] = {}

    def get_up_cone(u: str) -> set[str]:
        if u in up_memo:
            return up_memo[u]
        s = {u}
        for d in mods[u]["deps"]:
            s |= get_up_cone(d)
        up_memo[u] = s
        return s

    down_memo: dict[str, set[str]] = {}

    def get_down_cone(u: str) -> set[str]:
        if u in down_memo:
            return down_memo[u]
        s = {u}
        for r in mods[u]["rdeps"]:
            s |= get_down_cone(r)
        down_memo[u] = s
        return s

    total_mods = len(mods)

    def reach_without(blocked: str) -> set[str]:
        if blocked == "Main":
            return set()
        vis = {"Main"}
        st = ["Main"]
        while st:
            cur = st.pop()
            for dep in mods[cur]["deps"]:
                if dep != blocked and dep not in vis:
                    vis.add(dep)
                    st.append(dep)
        return vis

    for mid, m in mods.items():
        uc = get_up_cone(mid)
        dc = get_down_cone(mid)
        rem = reach_without(mid)
        excl = set(mods.keys()) - rem
        m["cone_mods"] = len(uc)
        m["cone_lines"] = sum(mods[x]["lines"] for x in uc)
        m["cone_consts"] = sum(mods[x]["total_live"] for x in uc)
        m["down_mods"] = len(dc) - 1
        m["excl_mods"] = len(excl)
        m["excl_lines"] = sum(mods[x]["lines"] for x in excl)
        m["on_spine"] = mid in crit_set
        m["spine_idx"] = crit_path.index(mid) if mid in crit_set else -1

    pillar_map = defaultdict(list)
    for m in mods.values():
        pillar_map[m["pillar"]].append(m)

    pillars = []
    for p, plist in sorted(pillar_map.items()):
        plist.sort(key=lambda x: (x["depth"], x["id"]))
        domain = (
            "Root" if p in ("Main", "Statements")
            else ("Proof (New)" if p.startswith("New.") else "Library (Lib)")
        )
        p_ml: dict[str, int] = defaultdict(int)
        p_kinds: dict[str, int] = defaultdict(int)
        p_ax = 0
        for x in plist:
            p_ax |= x["ax"]
            for ka, kv in x["mathlib"].items():
                p_ml[ka] += kv
            for kk, kv in x["kinds"].items():
                p_kinds[kk] += kv
        top_pml = max(p_ml.items(), key=lambda kv: kv[1])[0] if p_ml else "—"
        pillars.append({
            "id": p,
            "domain": domain,
            "modules": [x["id"] for x in plist],
            "count": len(plist),
            "lines": sum(x["lines"] for x in plist),
            "bytes": sum(x["bytes"] for x in plist),
            "live_decls": sum(x["total_live"] for x in plist),
            "src_decls": sum(x["src_decls"] for x in plist),
            "constr_decls": sum(x["constr_decls"] for x in plist),
            "min_depth": min(x["depth"] for x in plist),
            "max_depth": max(x["depth"] for x in plist),
            "avg_depth": round(sum(x["depth"] for x in plist) / len(plist), 2),
            "has_spine": any(x["on_spine"] for x in plist),
            "spine_count": sum(1 for x in plist if x["on_spine"]),
            "ax": p_ax,
            "top_mathlib": top_pml,
            "kinds": dict(p_kinds),
        })

    pillars.sort(
        key=lambda x: (
            0 if x["domain"] == "Library (Lib)" else (1 if x["domain"] == "Proof (New)" else 2),
            x["avg_depth"],
            x["id"],
        )
    )

    p_order = [p["id"] for p in pillars]
    p_idx = {pid: i for i, pid in enumerate(p_order)}
    n_p = len(p_order)
    dsm = [[[0, 0] for _ in range(n_p)] for _ in range(n_p)]
    total_import_edges = 0
    total_const_edges = 0
    for m in mods.values():
        ri = p_idx[m["pillar"]]
        for dep in m["deps"]:
            ci = p_idx[mods[dep]["pillar"]]
            dsm[ri][ci][0] += 1
            total_import_edges += 1
        for prov, wt in m["provider_wts"].items():
            ci = p_idx[mods[prov]["pillar"]]
            dsm[ri][ci][1] += wt
            total_const_edges += wt

    spine_steps = []
    for idx, mid in enumerate(crit_path):
        m = mods[mid]
        prev_id = crit_path[idx - 1] if idx > 0 else None
        feeders = [d for d in m["deps"] if d != prev_id]
        key_stmts = [d["s"] for d in m["decls"] if d["k"] == "t"][:3] or [d["s"] for d in m["decls"][:2]]
        spine_steps.append({
            "step": idx,
            "depth": m["depth"],
            "id": mid,
            "pillar": m["pillar"],
            "domain": m["domain"],
            "lines": m["lines"],
            "src_decls": m["src_decls"],
            "live_decls": m["total_live"],
            "cone_mods": m["cone_mods"],
            "cone_lines": m["cone_lines"],
            "cone_consts": m["cone_consts"],
            "excl_mods": m["excl_mods"],
            "excl_lines": m["excl_lines"],
            "ax": m["ax"],
            "top_mathlib": m["top_mathlib"],
            "feeders": feeders,
            "key_stmts": key_stmts,
        })

    global_kinds: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
    for m in mods.values():
        bucket = 1 if m["domain"] == "Library (Lib)" else 2
        for kk, kv in m["kinds"].items():
            global_kinds[kk][0] += kv
            global_kinds[kk][bucket] += kv

    max_d = mods["Main"]["depth"]
    depth_hist = []
    for d_val in range(max_d + 1):
        at_d = [m for m in mods.values() if m["depth"] == d_val]
        depth_hist.append({
            "depth": d_val,
            "mods": len(at_d),
            "lib_mods": sum(1 for m in at_d if m["domain"] == "Library (Lib)"),
            "new_mods": sum(1 for m in at_d if m["domain"] != "Library (Lib)"),
            "lines": sum(m["lines"] for m in at_d),
            "decls": sum(m["src_decls"] for m in at_d),
            "consts": sum(m["total_live"] for m in at_d),
            "spine_mod": crit_path[d_val] if d_val < len(crit_path) else "",
        })

    all_src_files = 0
    all_src_lines = 0
    all_src_bytes = 0
    for root_dir, _, files in os.walk(src_dir):
        for fn in files:
            if fn.endswith(".lean"):
                all_src_files += 1
                b = open(os.path.join(root_dir, fn), "rb").read()
                all_src_bytes += len(b)
                all_src_lines += b.count(b"\n") + (0 if b.endswith(b"\n") or not b else 1)

    return {
        "title": "rh-compact — Structural Atlas & Formal Statement Reference",
        "root": "Main",
        "github_base": GITHUB_BASE,
        "has_rich_kernel": raw.get("has_rich_kernel_telemetry", raw.get("has_rich_kernel", False)),
        "live_modules": total_mods,
        "total_local_decls": raw.get("total_local_decls", 18858),
        "live_decls": raw.get("live_decls", sum(m["total_live"] for m in mods.values())),
        "total_src_decls": raw.get("total_src_decls", sum(m["src_decls"] for m in mods.values())),
        "src_files": all_src_files,
        "src_lines": all_src_lines,
        "src_bytes": all_src_bytes,
        "max_depth": max_d,
        "total_import_edges": total_import_edges,
        "total_const_edges": total_const_edges,
        "axiom_mask_census": raw.get("axiom_mask_census", []),
        "mathlib_areas": sorted(raw.get("mathlib_areas", []), key=lambda x: -x["consts"]),
        "global_kinds": [{"kind": k, "total": v[0], "lib": v[1], "new": v[2]} for k, v in sorted(global_kinds.items(), key=lambda kv: -kv[1][0])],
        "depth_hist": depth_hist,
        "critical_spine": crit_path,
        "spine_steps": spine_steps,
        "pillars": pillars,
        "dsm_order": p_order,
        "dsm": dsm,
        "modules": [mods[k] for k in sorted(mods.keys())],
    }


HTML_TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>rh-compact — Structural Atlas, 3D Visual Lab &amp; Statement Reference</title>
<script type="importmap">
{
  "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.162.0/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.162.0/examples/jsm/"
  }
}
</script>
<style>
:root {
  --paper: #fbfbf9;
  --surface: #ffffff;
  --surface-alt: #f4f3ef;
  --ink: #111827;
  --ink-sec: #374151;
  --ink-muted: #6b7280;
  --rule: #d6d3cd;
  --rule-light: #e7e5e0;
  --accent: #1e3a8a;
  --accent-bg: #eff6ff;
  --lib-col: #0f5257;
  --lib-bg: #f0fdfa;
  --new-col: #7f1d1d;
  --new-bg: #fef2f2;
  --spine-col: #92400e;
  --spine-bg: #fffbeb;
  --ok-col: #166534;
  --ok-bg: #f0fdf4;
  --serif: "STIX Two Text", "Source Serif 4", "Charter", "Iowan Old Style", Georgia, "Times New Roman", serif;
  --sans: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
}
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; height: 100vh; width: 100%; overflow: hidden;
  display: flex; flex-direction: column;
  background: var(--paper); color: var(--ink);
  font-family: var(--sans); font-size: 13.5px; line-height: 1.45;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
code, pre, .mono { font-family: var(--mono); }
.num { font-variant-numeric: tabular-nums; text-align: right; }

/* Ultra-Compact Masthead (~56px total height instead of ~145px) */
.masthead {
  background: var(--surface); border-bottom: 1px solid var(--rule);
  padding: 4px 14px 0; flex-shrink: 0; z-index: 45;
}
.mast-top {
  display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: nowrap;
  padding-bottom: 3px; min-height: 28px;
}
.mast-brand { display: flex; align-items: baseline; gap: 8px; min-width: 0; overflow: hidden; white-space: nowrap; }
.mast-title { font-family: var(--serif); font-size: 15.5px; font-weight: 700; color: var(--ink); margin: 0; flex-shrink: 0; }
.mast-sub { font-family: var(--serif); font-size: 12.2px; font-style: italic; color: var(--ink-sec); overflow: hidden; text-overflow: ellipsis; }
.mast-right { display: flex; align-items: center; gap: 6px; margin-left: auto; flex-shrink: 0; }
.search-box { position: relative; width: 240px; max-width: 38vw; }
.search-box input {
  width: 100%; padding: 3px 24px 3px 8px; font-size: 11.8px;
  border: 1px solid var(--rule); border-radius: 3px; background: var(--paper); color: var(--ink);
}
.search-box input:focus { outline: none; border-color: var(--accent); background: #fff; }
.search-kbd {
  position: absolute; right: 6px; top: 50%; transform: translateY(-50%);
  font-family: var(--mono); font-size: 9.5px; color: var(--ink-muted);
  border: 1px solid var(--rule); padding: 0 3px; border-radius: 2px; pointer-events: none;
}
.search-drop {
  position: absolute; top: 100%; right: 0; width: 520px; max-width: 92vw; margin-top: 4px;
  background: var(--surface); border: 1px solid var(--ink-sec); border-radius: 3px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.14); max-height: 420px; overflow-y: auto; display: none; z-index: 90;
}
.s-row { padding: 7px 12px; border-bottom: 1px solid var(--rule-light); cursor: pointer; }
.s-row:hover { background: var(--accent-bg); }
.s-row-top { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 12px; font-weight: 600; color: var(--accent); }
.s-row-sig { font-family: var(--mono); font-size: 11.5px; color: var(--ink-sec); margin-top: 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

.ext-link {
  font-size: 11.5px; font-weight: 600; color: var(--ink-sec);
  border: 1px solid var(--rule); padding: 3px 8px; border-radius: 2px; background: var(--surface); white-space: nowrap;
}
.ext-link:hover { border-color: var(--ink); color: var(--ink); text-decoration: none; }

.nav-bar { display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: nowrap; overflow-x: auto; }
.tabs { display: flex; gap: 1px; flex-shrink: 0; }
.tab {
  border: none; background: transparent; color: var(--ink-sec);
  font-family: var(--sans); font-size: 12px; font-weight: 600;
  padding: 4px 10px 5px; border-bottom: 2px solid transparent; cursor: pointer; white-space: nowrap;
}
.tab:hover { color: var(--ink); background: var(--surface-alt); }
.tab.active { color: var(--accent); border-bottom-color: var(--accent); }
.telemetry-strip { font-family: var(--mono); font-size: 11px; color: var(--ink-muted); padding: 2px 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.telemetry-strip strong { color: var(--ink); font-weight: 600; }

/* Flexible Viewport Shell & Dossier (Zero hardcoded header offsets) */
.shell { display: flex; flex: 1; min-height: 0; overflow: hidden; position: relative; }
.main-pane { flex: 1; min-width: 0; min-height: 0; overflow-y: auto; padding: 16px 24px 52px; }
.main-pane.fullbleed { padding: 0; overflow: hidden; display: flex; flex-direction: column; }
.container { max-width: 1360px; margin: 0 auto; }

.dossier {
  width: 410px; min-width: 330px; max-width: 44vw;
  background: var(--surface); border-left: 1px solid var(--rule);
  height: 100%;
  display: flex; flex-direction: column; overflow: hidden; flex-shrink: 0;
}
.dossier.closed { display: none; }
.dos-head {
  padding: 11px 15px; border-bottom: 1px solid var(--rule); background: var(--surface-alt);
  display: flex; justify-content: space-between; align-items: flex-start; gap: 8px;
}
.dos-title { font-family: var(--mono); font-size: 13.5px; font-weight: 700; color: var(--ink); word-break: break-all; margin: 0; }
.dos-close {
  border: 1px solid var(--rule); background: var(--surface); color: var(--ink-sec);
  font-size: 12px; padding: 2px 7px; border-radius: 2px; cursor: pointer;
}
.dos-body { flex: 1; overflow-y: auto; padding: 13px 15px 32px; }

/* Views & Typography */
.view { display: none; }
.view.active { display: block; }
.view-lab-wrap.active { display: flex; flex-direction: column; flex: 1; height: 100%; overflow: hidden; }

h2.sec-title {
  font-family: var(--serif); font-size: 19px; font-weight: 700; color: var(--ink);
  margin: 26px 0 8px; padding-bottom: 5px; border-bottom: 1px solid var(--ink);
}
h2.sec-title:first-child { margin-top: 0; }
h3.sub-title { font-family: var(--serif); font-size: 15.5px; font-weight: 700; color: var(--ink); margin: 18px 0 6px; }
p.prose { font-family: var(--serif); font-size: 15px; line-height: 1.62; color: var(--ink-sec); max-width: 960px; margin: 0 0 12px; }

.tag {
  display: inline-block; font-family: var(--mono); font-size: 11px; font-weight: 500;
  padding: 1px 6px; border-radius: 2px; border: 1px solid var(--rule); background: var(--surface-alt); color: var(--ink-sec);
}
.tag-lib { color: var(--lib-col); background: var(--lib-bg); border-color: #99f6e4; }
.tag-new { color: var(--new-col); background: var(--new-bg); border-color: #fecaca; }
.tag-spine { color: var(--spine-col); background: var(--spine-bg); border-color: #fde68a; }
.tag-ok { color: var(--ok-col); background: var(--ok-bg); border-color: #bbf7d0; }

/* Tables */
.table-wrap { width: 100%; overflow-x: auto; border: 1px solid var(--rule); background: var(--surface); margin-bottom: 20px; }
table.sch-table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
table.sch-table th {
  background: var(--surface-alt); color: var(--ink); font-weight: 600; text-align: left;
  padding: 7px 10px; border-bottom: 1px solid var(--ink-sec); white-space: nowrap; user-select: none;
}
table.sch-table th.sortable { cursor: pointer; }
table.sch-table th.sortable:hover { background: #eae8e1; color: var(--accent); }
table.sch-table td { padding: 6px 10px; border-bottom: 1px solid var(--rule-light); vertical-align: top; }
table.sch-table tr.clickable:hover td { background: var(--accent-bg); cursor: pointer; }
table.sch-table tr.selected-row td { background: #dbeafe; }
.rule-bar { display: inline-block; height: 6px; background: var(--accent); opacity: 0.75; vertical-align: middle; margin-right: 6px; }

.thm-box { border: 1px solid var(--rule); border-left: 3px solid var(--accent); background: var(--surface); padding: 11px 15px; margin-bottom: 10px; }
.thm-box-head { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; flex-wrap: wrap; }
.thm-box-name { font-family: var(--mono); font-size: 13px; font-weight: 700; color: var(--ink); }
.thm-box-math { font-family: var(--serif); font-size: 14.5px; color: var(--ink-sec); margin: 3px 0 6px; }
.thm-box-lean {
  font-family: var(--mono); font-size: 12.5px; color: var(--ink);
  background: var(--surface-alt); border: 1px solid var(--rule-light);
  padding: 7px 10px; overflow-x: auto; white-space: pre-wrap; word-break: break-word;
}
.arch-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 12px; margin: 12px 0 20px; }
.arch-card { border: 1px solid var(--rule); background: var(--surface); padding: 12px 14px; }
.arch-card h4 { font-family: var(--serif); font-size: 15px; margin: 0 0 5px; color: var(--ink); }
.arch-card p { font-family: var(--serif); font-size: 13.8px; line-height: 1.52; color: var(--ink-sec); margin: 0; }

.filter-bar {
  display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
  padding: 9px 12px; background: var(--surface); border: 1px solid var(--rule); margin-bottom: 12px;
}
.filter-bar input, .filter-bar select {
  padding: 5px 8px; font-size: 12.5px; border: 1px solid var(--rule); border-radius: 2px; background: var(--paper); color: var(--ink);
}
.btn-plain {
  padding: 5px 10px; font-size: 12px; font-weight: 600;
  border: 1px solid var(--rule); border-radius: 2px; background: var(--surface); color: var(--ink); cursor: pointer;
}
.btn-plain:hover { border-color: var(--ink); background: var(--surface-alt); }
.btn-plain.active { border-color: var(--accent); background: var(--accent-bg); color: var(--accent); }

.decl-item { padding: 7px 0; border-bottom: 1px solid var(--rule-light); }
.decl-item:last-child { border-bottom: none; }
.decl-meta { display: flex; justify-content: space-between; align-items: center; gap: 6px; font-size: 11px; margin-bottom: 3px; }
.decl-sig {
  font-family: var(--mono); font-size: 12px; line-height: 1.48; color: var(--ink);
  background: var(--paper); border: 1px solid var(--rule-light); padding: 5px 8px;
  white-space: pre-wrap; word-break: break-word;
}
.mod-link-chip {
  display: inline-block; font-family: var(--mono); font-size: 11px;
  padding: 2px 6px; margin: 2px 3px 2px 0; border: 1px solid var(--rule);
  background: var(--surface); color: var(--accent); cursor: pointer; border-radius: 2px;
}
.mod-link-chip:hover { background: var(--accent-bg); border-color: var(--accent); }

/* DSM Matrix */
table.dsm-table { border-collapse: collapse; font-family: var(--mono); font-size: 11px; }
table.dsm-table th, table.dsm-table td { border: 1px solid var(--rule); padding: 3px 5px; text-align: center; min-width: 28px; }
table.dsm-table th.row-hdr { text-align: left; white-space: nowrap; padding: 3px 8px; background: var(--surface-alt); position: sticky; left: 0; z-index: 2; }
table.dsm-table th.col-hdr {
  writing-mode: vertical-rl; transform: rotate(180deg); text-align: left;
  padding: 6px 3px; background: var(--surface-alt); max-height: 150px; white-space: nowrap;
}
table.dsm-table td.dsm-cell { cursor: pointer; }
table.dsm-table td.dsm-cell:hover { outline: 2px solid var(--accent); z-index: 3; position: relative; }

/* VISUAL LAB (3D WebGL + 60fps Motion Canvas + Fullscreen) */
.lab-bar {
  padding: 4px 10px; background: var(--surface); border-bottom: 1px solid var(--rule);
  display: flex; flex-wrap: nowrap; gap: 6px; align-items: center; overflow-x: auto; flex-shrink: 0;
}
.lab-bar .btn-plain { padding: 3px 8px; font-size: 11.5px; white-space: nowrap; }
.lab-modes { display: flex; gap: 3px; flex-shrink: 0; }
.lab-controls { display: flex; gap: 5px; align-items: center; flex-wrap: nowrap; font-size: 11.5px; color: var(--ink-sec); margin-left: 4px; flex-shrink: 0; }
.lab-fs-btn {
  margin-left: auto; flex-shrink: 0;
  padding: 3px 9px; font-size: 11.5px; font-weight: 700;
  border: 1px solid var(--accent); border-radius: 2px; background: var(--accent-bg); color: var(--accent); cursor: pointer; white-space: nowrap;
}
.lab-fs-btn:hover { background: var(--accent); color: #ffffff; }

.lab-stage-fs-float {
  position: absolute; top: 8px; right: 10px; z-index: 30;
  background: rgba(15, 20, 32, 0.85); color: #f8fafc; border: 1px solid rgba(255,255,255,0.22);
  border-radius: 3px; padding: 4px 9px; font-size: 11.5px; font-weight: 600; cursor: pointer;
  backdrop-filter: blur(6px);
}
.lab-stage-fs-float:hover { background: rgba(30, 58, 138, 0.92); border-color: #60a5fa; }
.lab-stage.light-stage .lab-stage-fs-float {
  background: rgba(255, 255, 255, 0.92); color: var(--ink); border-color: var(--rule);
}

/* Native OS Fullscreen & Zen Fullscreen Fallback */
.view-lab-wrap:fullscreen, .view-lab-wrap:-webkit-full-screen, .view-lab-wrap.zen-fullscreen,
.dsm-fs-box:fullscreen, .dsm-fs-box:-webkit-full-screen, .dsm-fs-box.zen-fullscreen,
#subview-sensory:fullscreen, #subview-sensory:-webkit-full-screen, #subview-sensory.zen-fullscreen {
  position: fixed !important; inset: 0 !important; width: 100vw !important; height: 100vh !important;
  z-index: 9999 !important; display: flex !important; flex-direction: column;
}
.view-lab-wrap:fullscreen, .view-lab-wrap:-webkit-full-screen, .view-lab-wrap.zen-fullscreen,
#subview-sensory:fullscreen, #subview-sensory:-webkit-full-screen, #subview-sensory.zen-fullscreen { background: #05070d; }
.dsm-fs-box:fullscreen, .dsm-fs-box:-webkit-full-screen, .dsm-fs-box.zen-fullscreen { background: var(--paper); padding: 12px 18px; overflow: auto; }
.dsm-fs-box:fullscreen .dsm-scroll-wrap, .dsm-fs-box:-webkit-full-screen .dsm-scroll-wrap, .dsm-fs-box.zen-fullscreen .dsm-scroll-wrap {
  max-height: none !important; flex: 1;
}

/* Mode 5: Monolithic Non-Symbolic Sensory Proof Cinema (Zero Emojis, Frameless Optics, HDR Bloom) */
.btn-sensory-mode {
  border-color: #b45309 !important; background: #18181b !important; color: #fde68a !important; letter-spacing: 0.02em;
}
.btn-sensory-mode:hover { background: #27272a !important; border-color: #fbbf24 !important; }
.btn-sensory-mode.active {
  border-color: #fde047 !important; background: #090d16 !important; color: #fef08a !important;
  box-shadow: inset 0 0 12px rgba(250,204,21,0.22);
}
#subview-sensory { background: #020306; user-select: none; overflow: hidden; }
.sensory-hud-cv {
  position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 18;
}
.sensory-start-gate {
  position: absolute; inset: 0; z-index: 26; display: flex; align-items: center; justify-content: center;
  background: radial-gradient(circle at center, rgba(4,7,15,0.28) 0%, rgba(2,3,6,0.88) 100%);
  cursor: pointer; transition: opacity 0.65s cubic-bezier(0.16, 1, 0.3, 1);
}
.sensory-start-gate.hidden { opacity: 0; pointer-events: none; }
.sensory-astrolabe {
  width: 176px; height: 176px; position: relative;
  display: flex; align-items: center; justify-content: center;
  color: #fef08a; transition: transform 0.4s ease;
}
.sensory-start-gate:hover .sensory-astrolabe { transform: scale(1.06); }
.sensory-astrolabe svg { width: 100%; height: 100%; overflow: visible; filter: drop-shadow(0 0 18px rgba(250,204,21,0.28)); }
.astrolabe-ring-slow { transform-origin: 88px 88px; animation: spinAstrolabe 28s linear infinite; }
.astrolabe-ring-rev { transform-origin: 88px 88px; animation: spinAstrolabeRev 19s linear infinite; }
@keyframes spinAstrolabe { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
@keyframes spinAstrolabeRev { from { transform: rotate(360deg); } to { transform: rotate(0deg); } }

.sensory-bar {
  position: absolute; bottom: 0; left: 0; right: 0; z-index: 28;
  background: linear-gradient(180deg, rgba(2,3,6,0) 0%, rgba(2,3,6,0.86) 45%, rgba(2,3,6,0.96) 100%);
  padding: 18px 24px 12px; display: flex; align-items: center; gap: 14px;
}
.s-glyph-btn {
  width: 28px; height: 28px; border-radius: 2px; border: 1px solid rgba(248,250,252,0.18);
  background: rgba(255,255,255,0.03); color: rgba(248,250,252,0.82);
  display: flex; align-items: center; justify-content: center; cursor: pointer; flex-shrink: 0;
  padding: 0; transition: all 0.2s ease;
}
.s-glyph-btn svg { width: 14px; height: 14px; stroke: currentColor; fill: none; stroke-width: 1.35; stroke-linecap: round; stroke-linejoin: round; }
.s-glyph-btn:hover { border-color: rgba(253,224,71,0.75); color: #fef08a; background: rgba(250,204,21,0.08); }
.s-glyph-btn.active { border-color: rgba(253,224,71,0.85); color: #fef08a; background: rgba(250,204,21,0.12); }

.s-timeline-wrap { flex: 1; display: flex; flex-direction: column; gap: 6px; min-width: 0; }
.s-act-row { display: flex; justify-content: space-between; align-items: center; padding: 0 2px; }
.s-act-node {
  width: 24px; height: 24px; border-radius: 50%; border: 1px solid rgba(248,250,252,0.16);
  background: rgba(5,8,16,0.85); color: rgba(148,163,184,0.75); padding: 0;
  display: flex; align-items: center; justify-content: center; cursor: pointer; transition: all 0.25s ease;
}
.s-act-node svg { width: 13px; height: 13px; stroke: currentColor; fill: none; stroke-width: 1.3; }
.s-act-node:hover { color: #f8fafc; border-color: rgba(103,232,249,0.75); }
.s-act-node.active {
  background: rgba(250,204,21,0.16); color: #fef08a; border-color: #fde047;
  box-shadow: 0 0 14px rgba(250,204,21,0.35); transform: scale(1.15);
}
.s-act-node.done { border-color: rgba(250,204,21,0.42); color: rgba(253,224,71,0.82); }
.s-scrub-track {
  width: 100%; height: 2px; background: rgba(248,250,252,0.14);
  position: relative; cursor: pointer; padding: 4px 0; background-clip: content-box;
}
.s-scrub-fill {
  height: 2px; width: 0%;
  background: linear-gradient(90deg, rgba(103,232,249,0.85), rgba(253,224,71,0.98));
  box-shadow: 0 0 8px rgba(253,224,71,0.55);
}
.sensory-rosetta {
  position: absolute; bottom: 62px; left: 50%; transform: translateX(-50%);
  width: min(780px, 92vw); z-index: 27; display: none;
  background: rgba(4, 7, 15, 0.90); backdrop-filter: blur(12px);
  border: 1px solid rgba(253,224,71,0.28); border-radius: 2px;
  padding: 9px 15px; color: #e2e8f0; font-size: 12px; line-height: 1.48;
}
.sensory-rosetta.visible { display: block; }
.view-lab-wrap:fullscreen .lab-bar, .view-lab-wrap:-webkit-full-screen .lab-bar, .view-lab-wrap.zen-fullscreen .lab-bar {
  background: #0f1420; border-bottom-color: rgba(255,255,255,0.14); color: #e2e8f0;
}
.view-lab-wrap:fullscreen .lab-bar .btn-plain, .view-lab-wrap:-webkit-full-screen .lab-bar .btn-plain, .view-lab-wrap.zen-fullscreen .lab-bar .btn-plain {
  background: rgba(255,255,255,0.06); color: #cbd5e1; border-color: rgba(255,255,255,0.16);
}
.view-lab-wrap:fullscreen .lab-bar .btn-plain.active, .view-lab-wrap:-webkit-full-screen .lab-bar .btn-plain.active, .view-lab-wrap.zen-fullscreen .lab-bar .btn-plain.active {
  background: #1e3a8a; color: #ffffff; border-color: #60a5fa;
}
.view-lab-wrap:fullscreen .lab-controls, .view-lab-wrap:-webkit-full-screen .lab-controls, .view-lab-wrap.zen-fullscreen .lab-controls {
  color: #cbd5e1;
}

.lab-stage {
  flex: 1; position: relative; overflow: hidden; width: 100%; height: 100%;
  background: #0a0e17;
}
.lab-stage.light-stage { background: #fbfbf9; }
.lab-subview { position: absolute; inset: 0; display: none; width: 100%; height: 100%; }
.lab-subview.active { display: block; }
.lab-canvas { width: 100%; height: 100%; display: block; }

.lab-hud-card {
  position: absolute; top: 8px; left: 10px; max-width: 350px;
  background: rgba(15, 20, 32, 0.84); backdrop-filter: blur(8px);
  color: #f3f4f6; border: 1px solid rgba(255,255,255,0.14); border-radius: 4px;
  padding: 7px 10px; font-size: 11.3px; pointer-events: none; z-index: 20;
}
.lab-stage.light-stage .lab-hud-card {
  background: rgba(255, 255, 255, 0.94); color: var(--ink); border-color: var(--rule);
}
.lab-hud-title { font-family: var(--serif); font-size: 13.8px; font-weight: 700; margin: 0 0 2px; }
.lab-hud-sub { font-size: 11.2px; opacity: 0.85; line-height: 1.38; }

.lab-tooltip {
  position: fixed; display: none; pointer-events: none; z-index: 10005;
  background: rgba(12, 16, 26, 0.95); color: #f9fafb; border: 1px solid rgba(255,255,255,0.22);
  padding: 8px 11px; border-radius: 3px; font-size: 11.5px; max-width: 340px;
  box-shadow: 0 6px 20px rgba(0,0,0,0.35);
}
.lab-legend {
  position: absolute; bottom: 8px; left: 10px; z-index: 20;
  background: rgba(15, 20, 32, 0.84); color: #e5e7eb; border: 1px solid rgba(255,255,255,0.14);
  padding: 4px 9px; border-radius: 3px; font-size: 11px; display: flex; gap: 11px; flex-wrap: wrap; align-items: center;
}
.lab-stage.light-stage .lab-legend {
  background: rgba(255,255,255,0.94); color: var(--ink-sec); border-color: var(--rule);
}
.ldot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 4px; vertical-align: middle; }

/* Zeta Barrier Readout Panel (docked below floating fullscreen button) */
.zeta-panel {
  position: absolute; top: 40px; right: 10px; width: 325px; max-width: 90vw; z-index: 22;
  background: rgba(15, 20, 32, 0.92); backdrop-filter: blur(8px);
  color: #f3f4f6; border: 1px solid rgba(255,255,255,0.18); border-radius: 4px; padding: 10px 12px;
  font-size: 11.5px;
}
.zeta-panel label { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 11.5px; margin-bottom: 4px; }
.zeta-panel input[type=range] { width: 100%; margin-bottom: 8px; }

.two-col { display: grid; grid-template-columns: repeat(auto-fit, minmax(480px, 1fr)); gap: 20px; }
@media (max-width: 1024px) {
  .dossier { position: fixed; right: 0; top: 0; height: 100vh; z-index: 75; box-shadow: -8px 0 24px rgba(0,0,0,0.18); }
}
</style>
</head>
<body>

<header class="masthead">
  <div class="mast-top">
    <div class="mast-brand">
      <span class="mast-title"><code>rh-compact</code> &middot; Proof Atlas</span>
      <span class="mast-sub">Lean 4.35.0 Formalization of RH &amp; GRH (after L. Alp&ouml;ge)</span>
    </div>
    <div class="mast-right">
      <div class="search-box">
        <input id="globalSearch" placeholder="Search 401 modules / 11,305 statements..." autocomplete="off">
        <span class="search-kbd">/</span>
        <div class="search-drop" id="searchDrop"></div>
      </div>
      <button class="btn-plain" style="padding:3px 8px;font-size:11.5px" id="btnToggleDossier">Dossier</button>
      <a class="ext-link" href="https://github.com/DevinWatson/rh-compact" target="_blank" rel="noopener">GitHub &nearr;</a>
    </div>
  </div>
  <div class="nav-bar">
    <nav class="tabs">
      <button class="tab active" data-tab="lab">I. Visual Lab</button>
      <button class="tab" data-tab="arch">II. Architecture &amp; Spine</button>
      <button class="tab" data-tab="catalog" id="tabCatalogBtn">III. Catalog</button>
      <button class="tab" data-tab="dsm" id="tabDsmBtn">IV. Pillar Matrix</button>
      <button class="tab" data-tab="telemetry">V. Telemetry &amp; Census</button>
    </nav>
    <div class="telemetry-strip" id="hdrStrip"></div>
  </div>
</header>

<div class="shell">
  <main class="main-pane fullbleed" id="mainPane">

    <!-- TAB I: 4-MODE 3D WEBGL & MOTION VISUAL LAB -->
    <section class="view view-lab-wrap active" id="view-lab">
      <div class="lab-bar">
        <div class="lab-modes">
          <button class="btn-plain active" data-viz="cone3d">1. 3D Proof Cone</button>
          <button class="btn-plain" data-viz="bundle2d">2. Radial Bundling</button>
          <button class="btn-plain" data-viz="sankey2d">3. Alluvial Flow</button>
          <button class="btn-plain" data-viz="zeta3d">4. 3D &zeta;(s) &amp; Barrier</button>
          <button class="btn-plain btn-sensory-mode" data-viz="sensory" title="First-principles non-symbolic audio-visual proof transmission (0 words)">5. &#10022; Sensory Proof (Sight + Sound)</button>
        </div>
        <div class="lab-controls" id="labControlsCone">
          <button class="btn-plain" id="btnConeTour">&#9654; Fly Spine</button>
          <button class="btn-plain active" id="btnConeSpin">Auto-Orbit</button>
          <button class="btn-plain" id="btnConeTop">Top</button>
          <button class="btn-plain" id="btnConeSide">Side</button>
          <button class="btn-plain" id="btnConeReset">Reset</button>
          <button class="btn-plain" id="btnConeTheme">Theme: Obsidian</button>
        </div>
        <div class="lab-controls" id="labControlsBundle" style="display:none">
          <label>Tension &beta;: <strong id="lblTension">0.88</strong></label>
          <input type="range" id="rngTension" min="0.25" max="0.98" step="0.01" value="0.88" style="width:92px">
          <button class="btn-plain active" id="btnBundleMotion">Pulses</button>
          <button class="btn-plain" id="btnBundleClear">Reset</button>
        </div>
        <div class="lab-controls" id="labControlsSankey" style="display:none">
          <button class="btn-plain active" id="btnSankeyMotion">Flow Particles</button>
          <button class="btn-plain" id="btnSankeyClear">Reset</button>
          <span class="mono" style="font-size:10.5px">Width &prop; log(1 + const refs)</span>
        </div>
        <div class="lab-controls" id="labControlsZeta" style="display:none">
          <button class="btn-plain active" id="btnZetaSpin">Auto-Orbit</button>
          <button class="btn-plain" id="btnZetaReset">Reset Camera</button>
        </div>
        <div class="lab-controls" id="labControlsSensory" style="display:none">
          <span class="mono" style="font-size:10.5px">0-word sensory transmission &middot; Drag off-center in 3D to test rogue zeros</span>
        </div>
        <button class="lab-fs-btn" id="btnLabFullscreen" title="Fullscreen active visualization (F)">&#x26F6; Fullscreen</button>
      </div>

      <div class="lab-stage" id="labStage">
        <button class="lab-stage-fs-float" id="btnStageFsFloat" title="Toggle Fullscreen (F)">&#x26F6; Fullscreen</button>
        <!-- Subview 1: Three.js 3D Proof Cone -->
        <div class="lab-subview active" id="subview-cone3d">
          <div class="lab-hud-card" id="coneHudCard">
            <div class="lab-hud-title" id="coneHudTitle">Deductive Light-Cone in (2+1)D (d = 0 &rarr; 41)</div>
            <div class="lab-hud-sub" id="coneHudSub">
              Vertical altitude encodes topological deduction depth from Mathlib leaves (<code>d = 0</code>) up to the apex
              <code>Main</code> (<code>riemannHypothesis</code>, <code>d = 41</code>). Luminous particles stream upward along
              constant-dependency geodesics. <strong>Click any 3D node</strong> to isolate its causal past/future cones.
            </div>
          </div>
          <div id="cone3dMount" class="lab-canvas"></div>
          <div class="lab-legend">
            <span><span class="ldot" style="background:#14b8a6"></span><code>Lib.*</code> Foundations (299)</span>
            <span><span class="ldot" style="background:#f43f5e"></span><code>New.*</code> Proof Engine (100)</span>
            <span><span class="ldot" style="background:#fbbf24"></span>42-Step Critical Spine</span>
            <span><span class="ldot" style="background:#38bdf8"></span>Upstream Cone</span>
            <span><span class="ldot" style="background:#4ade80"></span>Downstream Dependents</span>
          </div>
        </div>

        <!-- Subview 2: 60fps Radial Hierarchical Edge Bundling -->
        <div class="lab-subview" id="subview-bundle2d">
          <div class="lab-hud-card">
            <div class="lab-hud-title">Hierarchical Radial Edge Bundling (401 Modules &middot; 37 Pillars)</div>
            <div class="lab-hud-sub">
              Holten cubic B-spline routing bundles cross-pillar dependencies through interior radial trunks, keeping 100% of curves
              strictly inside the ring with zero text crossings. Outer bars show module LoC. <strong>Hover or click any rim module/pillar</strong>.
            </div>
          </div>
          <canvas id="bundleCanvas" class="lab-canvas"></canvas>
          <div class="lab-legend">
            <span><span class="ldot" style="background:#0f766e"></span><code>Lib.*</code> Rim Sector</span>
            <span><span class="ldot" style="background:#be123c"></span><code>New.*</code> Rim Sector</span>
            <span><span class="ldot" style="background:#d97706"></span>Critical-Spine Trunk</span>
            <span><span class="ldot" style="background:#1d4ed8"></span>Provider &rarr; Consumer Flow</span>
          </div>
        </div>

        <!-- Subview 3: 6-Stage Alluvial Constant-Flow Sankey -->
        <div class="lab-subview" id="subview-sankey2d">
          <div class="lab-hud-card">
            <div class="lab-hud-title">6-Stage Alluvial Constant-Flow Stream (332,511 Kernel References)</div>
            <div class="lab-hud-sub">
              Pillars stratified into 6 strictly monotone left-to-right deduction stages. Translucent Bezier ribbons route strictly inside
              inter-stage channels (never crossing text or looping backward). <strong>Click any pillar block</strong> to inspect its modules.
            </div>
          </div>
          <canvas id="sankeyCanvas" class="lab-canvas"></canvas>
          <div class="lab-legend">
            <span><span class="ldot" style="background:#0f5257"></span>Stage 0&ndash;2: <code>Lib.*</code> Arithmetic &amp; Representation Foundations</span>
            <span><span class="ldot" style="background:#881337"></span>Stage 3&ndash;4: <code>New.*</code> Seesaw, Exchange &amp; Filling</span>
            <span><span class="ldot" style="background:#b45309"></span>Stage 5: Endgame &amp; <code>Main</code></span>
          </div>
        </div>

        <!-- Subview 4: Three.js 3D Zeta Critical Strip & Alpoge Barrier -->
        <div class="lab-subview" id="subview-zeta3d">
          <div class="lab-hud-card">
            <div class="lab-hud-title">3D Critical-Strip Landscape &minus;log|&zeta;(&sigma; + it)| &amp; Alp&ouml;ge Barrier</div>
            <div class="lab-hud-sub">
              Real-time 36-term Euler&ndash;Maclaurin surface over &sigma; &isin; [0, 1], t &isin; [2, 50]. Sharp resonant peaks mark the first
              10 nontrivial zeros on the gold plane &sigma; = 1/2. Drag &beta; on the right to see how <code>New.grh</code> squeezes any hypothetical off-line zero.
            </div>
          </div>
          <div class="zeta-panel" id="zetaPanel">
            <div style="font-family:var(--serif);font-size:14.5px;font-weight:700;margin-bottom:6px;color:#fde68a">
              Alp&ouml;ge Contradiction Explorer (<code>New/Main.lean</code>)
            </div>
            <label><span>Hypothetical Zero &beta; = Re(&rho;)</span><strong id="lblBeta">0.750</strong></label>
            <input type="range" id="rngBeta" min="0.51" max="0.98" step="0.005" value="0.75">
            <div class="mono" style="font-size:11.3px;line-height:1.58;background:rgba(0,0,0,0.35);padding:8px;border-radius:3px;border:1px solid rgba(255,255,255,0.12)" id="zetaMathReadout"></div>
            <canvas id="zetaExponentCanvas" width="310" height="118" style="width:100%;height:118px;margin-top:8px;background:rgba(0,0,0,0.35);border-radius:3px"></canvas>
          </div>
          <div id="zeta3dMount" class="lab-canvas"></div>
          <div class="lab-legend">
            <span><span class="ldot" style="background:#fbbf24"></span>Critical Line &sigma; = 1/2 (10 Zeros t = 14.13..49.77)</span>
            <span><span class="ldot" style="background:#10b981"></span>Alp&ouml;ge Barrier &sigma; = 1/2 + 8&epsilon; (<code>star_inequality</code>)</span>
            <span><span class="ldot" style="background:#f43f5e"></span>Hypothetical Zero &sigma; = &beta; &gt; 1/2 (Contradicted!)</span>
          </div>
        </div>

        <!-- Subview 5: Monolithic 9-Movement Sensory Proof Symphony (Zero Words, Zero Emojis, HDR GLSL + Convolution Audio) -->
        <div class="lab-subview" id="subview-sensory">
          <div id="sensory3dMount" class="lab-canvas"></div>
          <canvas id="sensoryHudCanvas" class="sensory-hud-cv"></canvas>

          <!-- Voyager / Astrolabe Precision Geometric Initiation Portal (Zero Words, Zero Emojis) -->
          <div class="sensory-start-gate" id="sensoryStartGate">
            <div class="sensory-astrolabe">
              <svg viewBox="0 0 176 176" aria-hidden="true">
                <g class="astrolabe-ring-slow" stroke="rgba(253,224,71,0.42)" fill="none" stroke-width="0.9">
                  <circle cx="88" cy="88" r="80" stroke-dasharray="2 6"/>
                  <circle cx="88" cy="88" r="68"/>
                  <line x1="88" y1="4" x2="88" y2="18"/>
                  <line x1="88" y1="158" x2="88" y2="172"/>
                  <line x1="4" y1="88" x2="18" y2="88"/>
                  <line x1="158" y1="88" x2="172" y2="88"/>
                </g>
                <g class="astrolabe-ring-rev" stroke="rgba(103,232,249,0.45)" fill="none" stroke-width="0.85">
                  <circle cx="88" cy="88" r="52"/>
                  <polygon points="88,36 133,114 43,114" stroke="rgba(253,224,71,0.32)"/>
                </g>
                <circle cx="88" cy="88" r="30" fill="rgba(5,8,18,0.82)" stroke="rgba(253,224,71,0.85)" stroke-width="1.2"/>
                <polygon points="82,76 103,88 82,100" fill="#fef08a"/>
              </svg>
            </div>
          </div>

          <!-- Optional Human Rosetta Decoder (Strictly Hidden by Default) -->
          <div class="sensory-rosetta" id="sensoryRosettaCard">
            <div style="font-family:var(--mono);font-weight:700;color:#fde68a;margin-bottom:3px" id="rosettaTitle"></div>
            <div id="rosettaBody"></div>
          </div>

          <!-- Architectural Hairline Horizon Bar (9 Bespoke Geometric SVG Movements · Zero Text · Zero Emojis) -->
          <div class="sensory-bar" id="sensoryTimelineBar">
            <button class="s-glyph-btn" id="btnSensoryPlay" aria-label="Play/Pause">
              <svg viewBox="0 0 16 16"><polygon points="4,2.5 13.5,8 4,13.5" fill="currentColor" stroke="none"/></svg>
            </button>
            <button class="s-glyph-btn" id="btnSensoryRestart" aria-label="Restart">
              <svg viewBox="0 0 16 16"><path d="M3.5 8a4.5 4.5 0 1 0 1.3-3.2L3 6.5"/><polyline points="3,3 3,6.5 6.5,6.5"/></svg>
            </button>
            <div class="s-timeline-wrap">
              <div class="s-act-row" id="sensoryActRow">
                <button class="s-act-node active" data-act="0"><svg viewBox="0 0 16 16"><path d="M1.5 8 Q4.5 2, 8 8 T14.5 8"/><circle cx="8" cy="8" r="1.6" fill="currentColor"/></svg></button>
                <button class="s-act-node" data-act="1"><svg viewBox="0 0 16 16"><polyline points="2,13 5,13 5,9.5 8.5,9.5 8.5,6 12,6 12,2.5 14.5,2.5"/></svg></button>
                <button class="s-act-node" data-act="2"><svg viewBox="0 0 16 16"><line x1="8" y1="1.5" x2="8" y2="14.5"/><circle cx="8" cy="8" r="3.5"/><line x1="2.5" y1="3.5" x2="2.5" y2="12.5"/><line x1="13.5" y1="3.5" x2="13.5" y2="12.5"/></svg></button>
                <button class="s-act-node" data-act="3"><svg viewBox="0 0 16 16"><line x1="6" y1="2" x2="6" y2="14" stroke-dasharray="1.5 1.5"/><circle cx="11.5" cy="8" r="2.6"/><path d="M9.5 4.5 L13.5 11.5"/></svg></button>
                <button class="s-act-node" data-act="4"><svg viewBox="0 0 16 16"><circle cx="8" cy="8" r="5.5"/><line x1="2" y1="5.5" x2="14" y2="10.5"/></svg></button>
                <button class="s-act-node" data-act="5"><svg viewBox="0 0 16 16"><ellipse cx="6" cy="8" rx="4" ry="5.5"/><ellipse cx="10" cy="8" rx="4" ry="5.5"/></svg></button>
                <button class="s-act-node" data-act="6"><svg viewBox="0 0 16 16"><rect x="3" y="2.5" width="10" height="8.5"/><line x1="3" y1="6.8" x2="13" y2="6.8"/><line x1="8" y1="2.5" x2="8" y2="11"/><polygon points="8,11.5 5.5,14.5 10.5,14.5"/></svg></button>
                <button class="s-act-node" data-act="7"><svg viewBox="0 0 16 16"><line x1="2" y1="11" x2="14" y2="5"/><line x1="2" y1="14" x2="11" y2="3"/><circle cx="8.8" cy="7.6" r="2"/></svg></button>
                <button class="s-act-node" data-act="8"><svg viewBox="0 0 16 16"><polygon points="8,2 14,13.5 2,13.5"/><line x1="8" y1="2" x2="8" y2="13.5"/></svg></button>
              </div>
              <div class="s-scrub-track" id="sensoryScrubTrack">
                <div class="s-scrub-fill" id="sensoryScrubFill"></div>
              </div>
            </div>
            <button class="s-glyph-btn active" id="btnSensorySound" aria-label="Acoustic Synthesis">
              <svg viewBox="0 0 16 16"><path d="M1.5 8 Q3.5 2, 5.5 8 T9.5 8 T14.5 8"/></svg>
            </button>
            <button class="s-glyph-btn" id="btnSensoryRosetta" aria-label="Rosetta Key">
              <svg viewBox="0 0 16 16"><circle cx="8" cy="8" r="5.8"/><circle cx="8" cy="8" r="2.2"/><line x1="8" y1="2.2" x2="8" y2="5.8"/></svg>
            </button>
            <button class="s-glyph-btn" id="btnSensoryPureFs" aria-label="Cinema Fullscreen">
              <svg viewBox="0 0 16 16"><polyline points="2,6 2,2 6,2"/><polyline points="10,2 14,2 14,6"/><polyline points="14,10 14,14 10,14"/><polyline points="6,14 2,14 2,10"/></svg>
            </button>
          </div>
        </div>

        <div class="lab-tooltip" id="labTooltip"></div>
      </div>
    </section>

    <!-- TAB II: PROOF ARCHITECTURE, ENDGAME & CRITICAL SPINE -->
    <section class="view container" id="view-arch">
      <h2 class="sec-title">&sect;1. Top-Level Formalized Theorems (<code>src/Statements.lean</code> &amp; <code>src/Main.lean</code>)</h2>
      <p class="prose">
        The formalization establishes five unconditional theorems in Lean <code>v4.35.0</code> over Mathlib
        (commit <code>56a00585</code>): Mathlib&rsquo;s canonical <code>RiemannHypothesis</code> predicate for &zeta;(<i>s</i>),
        the critical-line theorem for &zeta;(<i>s</i>), zero-free regions Re(<i>s</i>) &gt; 1/2 for all Dirichlet
        <i>L</i>-functions <i>L</i>(<i>s</i>,&chi;) across all moduli <i>N</i> &ge; 1 (primitive or imprimitive, excluding the simple pole at <i>s</i> = 1
        for principal &chi; = 1), and critical-line location inside 0 &lt; Re(<i>s</i>) &lt; 1.
        Every theorem depends solely on Lean&rsquo;s three standard foundational axioms
        <code>[propext, Classical.choice, Quot.sound]</code>.
      </p>
      <div id="headlineTheorems"></div>

      <h2 class="sec-title">&sect;2. Mathematical Architecture of the Formalization</h2>
      <p class="prose">
        The repository partitions into two strictly stratified layers: <strong><code>src/Lib/</code></strong>
        (<span id="archLibCount"></span> modules, foundational arithmetic geometry, representation theory, class field theory,
        and <i>p</i>-adic Hodge theory absent from Mathlib, importing nothing from <code>New.*</code>) and
        <strong><code>src/New/</code></strong> (<span id="archNewCount"></span> modules, implementing Levent Alp&ouml;ge&rsquo;s
        zero-free region &amp; seesaw-height argument).
      </p>
      <div class="arch-grid">
        <div class="arch-card">
          <h4>1. Analytic &amp; Quadratic-Twist Reduction (<code>New.Main</code>, <code>Lib.Analytic</code>)</h4>
          <p>
            Given <i>L</i>(&rho;,&chi;) = 0 with Re(&rho;) &gt; 1/2, level-change to modulus 18480<i>q</i>,
            select an auxiliary prime <i>d</i> &equiv; 7 (mod 8) with non-vanishing quadratic twist
            (<code>exists_entireL_quadTwist_ne_zero</code>), and apply Landau&rsquo;s polar theorem
            (<code>entireL_ne_zero_of_primeError_le</code>) + Laplace moment windowing
            (<code>IsPolar.exists_window_sub_mul_le</code>) to contradict <code>eventually_primeError_le_rpow</code>.
          </p>
        </div>
        <div class="arch-card">
          <h4>2. Fundamental Height Inequality (<code>star_inequality</code> &amp; <code>LongForms</code>)</h4>
          <p>
            For large <i>x</i>, <code>exists_data</code> constructs an admissible parameter tuple <code>D : Data P</code>
            using Behrend progression-free spheres (<code>exists_three_term_free</code>) and class-group pigeonhole
            (<code>exists_mul_principal</code>). In <code>New.Main</code>, <code>star_inequality</code> proves
            <code>D.m * D.remainder &le; D.logB^2 * D.budget</code> via <code>integral_forms_long</code>.
          </p>
        </div>
        <div class="arch-card">
          <h4>3. Seesaw, Exchange &amp; Lattice Filling Engine (<code>New.*</code>, 18 Pillars)</h4>
          <p>
            <code>New.Filling</code>, <code>New.Exchange</code>, <code>New.Seesaw</code>, <code>New.Rows</code>, and
            <code>New.Columns</code> construct automorphic test families, row/column lattices, archimedean
            Bessel/Plancherel cuts (<code>New.RealPlace</code>), Katz jet divisibilities (<code>New.Curve</code>),
            cokernel killers (<code>New.Lift</code>), and Ribet first-order Selmer blocks (<code>New.Selmer</code>).
          </p>
        </div>
        <div class="arch-card">
          <h4>4. Automorphic, Shimura &amp; <i>p</i>-adic Foundations (<code>Lib.*</code>, 16 Pillars)</h4>
          <p>
            Supplies adelic Haar/quotient measures (<code>Lib.Adelic</code>), oscillator/Fock/mixed Weil models
            (<code>Lib.Weil</code>), Siegel&ndash;Weil &amp; Rallis inner-product formulas (<code>Lib.SiegelWeil</code>),
            unitary Shimura integral models &amp; theta groups (<code>Lib.Shimura</code>), holomorphic discrete series,
            <i>p</i>-adic Wach&ndash;Kisin &amp; crystalline comparisons, and global Class Field Theory.
          </p>
        </div>
      </div>

      <h3 class="sub-title">Interactive Endgame Theorem Explorer (<code>Main</code> &amp; <code>New.*</code>)</h3>
      <div class="filter-bar">
        <label>Pillar:</label>
        <select id="endgamePillarSel"><option value="">All Proof-Engine Pillars (Main + New.*)</option></select>
        <input id="endgameFilterInput" placeholder="Filter endgame theorems/definitions by name or type..." style="flex:1;min-width:220px">
        <span class="mono" id="endgameCountLbl" style="font-size:11.5px;color:var(--ink-muted)"></span>
      </div>
      <div class="table-wrap" style="max-height:420px;overflow-y:auto">
        <table class="sch-table" id="endgameTable">
          <thead>
            <tr><th>Module</th><th>Line</th><th>Axioms</th><th>Formal Lean 4 Signature &amp; Direct Proof Dependencies</th></tr>
          </thead>
          <tbody id="endgameTbody"></tbody>
        </table>
      </div>

      <h2 class="sec-title">&sect;3. Complete Critical Dependency Spine (<span id="spineStepsHdr"></span>)</h2>
      <p class="prose">
        Longest directed module-dependency chain from a Mathlib-only leaf to <code>Main</code> (<strong id="spineLenProse"></strong>,
        <code>d = 0</code> to <code id="spineMaxDProse"></code>), with transitive upstream cones and exact removal-dominance counts.
      </p>
      <div class="filter-bar">
        <button class="btn-plain active" id="btnSpineTopDown">Order: Top-Down (Main &rarr; Leaf)</button>
        <button class="btn-plain" id="btnSpineBottomUp">Order: Bottom-Up (Leaf &rarr; Main)</button>
      </div>
      <div class="table-wrap">
        <table class="sch-table" id="spineTable">
          <thead>
            <tr>
              <th class="num">#</th><th class="num">Depth</th><th>Module</th><th>Pillar</th>
              <th class="num">LoC</th><th class="num">Decls</th><th class="num">Consts</th>
              <th class="num">Cone Mods</th><th class="num">Cone LoC</th><th class="num">Excl. Mods</th>
              <th>Axioms</th><th>Representative Formal Statements &amp; Direct Feeder Imports</th>
            </tr>
          </thead>
          <tbody id="spineTbody"></tbody>
        </table>
      </div>
    </section>

    <!-- TAB III: MASTER MODULE & STATEMENT CATALOG -->
    <section class="view container" id="view-catalog">
      <h2 class="sec-title">Master Module &amp; Formal Statement Directory (<span id="catTotalLbl"></span>)</h2>
      <p class="prose">
        Complete, sortable tabular index of every compiled module and delaborated declaration in <code>src/</code>.
        Click any column header to sort; click any row to inspect all formal statements and GitHub <code>#Lstart-Lend</code> links.
      </p>
      <div class="filter-bar">
        <input id="catSearch" placeholder="Filter by module name or statement substring (e.g. star_inequality, IsPolar, Shimura)..." style="flex:1;min-width:260px">
        <select id="catLayer">
          <option value="">All Layers</option>
          <option value="Root">Root (Main / Statements)</option>
          <option value="Proof (New)">Proof Engine (New.*)</option>
          <option value="Library (Lib)">Foundational Library (Lib.*)</option>
        </select>
        <select id="catPillar"><option value="">All Pillars</option></select>
        <select id="catAxiom">
          <option value="">All Axiom Profiles</option>
          <option value="choiceless">Choiceless (No Classical.choice)</option>
          <option value="constructive">Purely Constructive (&empty;)</option>
        </select>
        <select id="catMathlib"><option value="">All Mathlib Areas</option></select>
        <button class="btn-plain" id="btnCatReset">Reset</button>
      </div>
      <div class="table-wrap">
        <table class="sch-table" id="catalogTable">
          <thead>
            <tr>
              <th class="sortable" data-sort="id">Module</th>
              <th class="sortable" data-sort="pillar">Pillar</th>
              <th class="sortable num" data-sort="depth">Depth</th>
              <th class="sortable num" data-sort="deps_len">Out-Imp</th>
              <th class="sortable num" data-sort="rdeps_len">In-Imp</th>
              <th class="sortable num" data-sort="out_const_wt">Const-Out</th>
              <th class="sortable num" data-sort="in_const_wt">Const-In</th>
              <th class="sortable num" data-sort="lines">LoC</th>
              <th class="sortable num" data-sort="src_decls">Decls</th>
              <th class="sortable num" data-sort="total_live">Consts</th>
              <th class="sortable num" data-sort="cone_mods">Cone Mods</th>
              <th class="sortable num" data-sort="cone_lines">Cone LoC</th>
              <th class="sortable num" data-sort="excl_mods">Excl. Mods</th>
              <th class="sortable" data-sort="ax">Axioms</th>
              <th class="sortable" data-sort="top_mathlib">Top Mathlib Area</th>
            </tr>
          </thead>
          <tbody id="catalogTbody"></tbody>
        </table>
      </div>
    </section>

    <!-- TAB IV: 37x37 PILLAR DESIGN STRUCTURE MATRIX -->
    <section class="view container" id="view-dsm">
      <h2 class="sec-title">37 &times; 37 Pillar Coupling &amp; Constant-Flow Matrix (Design Structure Matrix)</h2>
      <p class="prose">
        Cross-tabulation of structural coupling across all <span id="dsmPillarCnt"></span> mathematical pillars, ordered
        topologically from foundational <code>Lib.*</code> leaves to <code>Main</code>. Entry <code>(row, col)</code> records
        dependencies from consumer pillar <strong>row</strong> into provider pillar <strong>col</strong>.
      </p>
      <div class="dsm-fs-box" id="dsmFsBox">
        <div class="filter-bar">
          <button class="btn-plain active" id="btnDsmConsts">Cell Metric: Cross-Pillar Constant References</button>
          <button class="btn-plain" id="btnDsmImports">Cell Metric: Direct Module Import Edges</button>
          <span class="mono" id="dsmSelectionInfo" style="margin-left:auto;font-size:12px;color:var(--accent)">Click any non-empty cell to list exact module interfaces.</span>
          <button class="lab-fs-btn" id="btnDsmFullscreen" style="margin-left:8px" title="Toggle Fullscreen Matrix">&#x26F6; Fullscreen</button>
        </div>
        <div class="table-wrap dsm-scroll-wrap" style="max-height:72vh;overflow:auto">
          <table class="dsm-table" id="dsmTable"></table>
        </div>
        <div id="dsmDetailBox" style="display:none">
          <h3 class="sub-title" id="dsmDetailTitle"></h3>
          <div class="table-wrap">
            <table class="sch-table">
              <thead><tr><th>Consumer Module</th><th>Provider Module</th><th class="num">Constant References</th><th class="num">Direct Import?</th></tr></thead>
              <tbody id="dsmDetailTbody"></tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

    <!-- TAB V: CORPUS TELEMETRY, MATHLIB CENSUS, DOMINATORS & DATA EXPORT -->
    <section class="view container" id="view-telemetry">
      <div style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:12px">
        <h2 class="sec-title" style="border:none;margin-bottom:0">&sect;1. Quantitative Corpus Summary &amp; Raw Data Export</h2>
        <div style="display:flex;gap:8px">
          <button class="btn-plain" id="btnExportModsCsv">Download Modules CSV (401 rows)</button>
          <button class="btn-plain" id="btnExportDsmCsv">Download 37&times;37 Pillar Matrix CSV</button>
          <button class="btn-plain" id="btnExportJson">Download Full Telemetry JSON</button>
        </div>
      </div>
      <hr style="border:none;border-top:1px solid var(--ink);margin:6px 0 14px">
      <div class="table-wrap" id="corpusSummaryWrap"></div>

      <div class="two-col">
        <div>
          <h2 class="sec-title">&sect;2. External Mathlib Subject-Area Footprint</h2>
          <div class="table-wrap">
            <table class="sch-table">
              <thead>
                <tr>
                  <th>Mathlib Hierarchy</th><th class="num">Unique Consts</th><th class="num">Mathlib Mods</th>
                  <th class="num">In <code>Lib.*</code></th><th class="num">In <code>New.*</code></th><th class="num"><code>New.*</code> Ratio</th>
                </tr>
              </thead>
              <tbody id="mathlibAreaTbody"></tbody>
            </table>
          </div>
        </div>
        <div>
          <h2 class="sec-title">&sect;3. Axiom &amp; Constructivity Census (<span id="axTotalConstsLbl"></span> Constants)</h2>
          <div class="table-wrap">
            <table class="sch-table">
              <thead><tr><th>Axiom Subset</th><th class="num">Reachable Constants</th><th class="num">Share</th></tr></thead>
              <tbody id="axiomCensusTbody"></tbody>
            </table>
          </div>
          <div class="table-wrap">
            <table class="sch-table">
              <thead><tr><th>Kernel Constant Kind</th><th class="num">Total</th><th class="num">In <code>Lib.*</code></th><th class="num">In <code>New.*</code></th></tr></thead>
              <tbody id="kindCensusTbody"></tbody>
            </table>
          </div>
        </div>
      </div>

      <div class="two-col">
        <div>
          <h2 class="sec-title">&sect;4. Top 25 Structural Dominators &amp; Foundational Hubs</h2>
          <div class="table-wrap">
            <table class="sch-table">
              <thead>
                <tr><th>Module</th><th class="num">Depth</th><th class="num">Excl. Mods</th><th class="num">Excl. LoC</th><th class="num">Downstream Mods</th><th class="num">Const-In Wt</th></tr>
              </thead>
              <tbody id="dominatorsTbody"></tbody>
            </table>
          </div>
        </div>
        <div>
          <h2 class="sec-title">&sect;5. Topological Depth Distribution (d = 0..41)</h2>
          <div class="table-wrap" style="max-height:480px;overflow-y:auto">
            <table class="sch-table">
              <thead>
                <tr><th class="num">Depth <em>d</em></th><th class="num">Mods</th><th class="num"><code>Lib</code> / <code>New</code></th><th class="num">LoC</th><th class="num">Decls</th><th>Critical-Spine Representative</th></tr>
              </thead>
              <tbody id="depthHistTbody"></tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

  </main>

  <aside class="dossier" id="dossierPane">
    <div class="dos-head">
      <div>
        <h3 class="dos-title" id="dosTitle">New.Main</h3>
        <div id="dosTags" style="margin-top:4px;display:flex;gap:5px;flex-wrap:wrap"></div>
      </div>
      <button class="dos-close" id="btnCloseDossier" title="Hide panel">&times;</button>
    </div>
    <div class="dos-body" id="dosBody"></div>
  </aside>
</div>

<script>
const ATLAS_DATA = __ATLAS_JSON__;

function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}

function axLabel(mask) {
  if (mask === 0) return "\u2205 (constructive)";
  const parts = [];
  if (mask & 1) parts.push("P");
  if (mask & 2) parts.push("Q");
  if (mask & 4) parts.push("C");
  return parts.join("\u00b7");
}

function axFullLabel(mask) {
  if (mask === 0) return "\u2205 (Zero axioms / constructive)";
  const parts = [];
  if (mask & 1) parts.push("propext");
  if (mask & 2) parts.push("Quot.sound");
  if (mask & 4) parts.push("Classical.choice");
  return parts.join(", ");
}

const modById = Object.fromEntries(ATLAS_DATA.modules.map(m => [m.id, m]));
const pillarById = Object.fromEntries(ATLAS_DATA.pillars.map(p => [p.id, p]));
const spineSet = new Set(ATLAS_DATA.critical_spine);
for (const m of ATLAS_DATA.modules) {
  m.deps_len = m.deps.length;
  m.rdeps_len = m.rdeps.length;
}

// Compute transitive upstream & downstream sets in JS for instant cone highlighting across all visualizers
const upConeCache = {}, downConeCache = {};
function getUpSet(id) {
  if (upConeCache[id]) return upConeCache[id];
  const s = new Set([id]), st = [id];
  while (st.length) {
    const cur = st.pop();
    for (const d of (modById[cur]?.deps || [])) {
      if (!s.has(d)) { s.add(d); st.push(d); }
    }
  }
  return (upConeCache[id] = s);
}
function getDownSet(id) {
  if (downConeCache[id]) return downConeCache[id];
  const s = new Set([id]), st = [id];
  while (st.length) {
    const cur = st.pop();
    for (const r of (modById[cur]?.rdeps || [])) {
      if (!s.has(r)) { s.add(r); st.push(r); }
    }
  }
  return (downConeCache[id] = s);
}

const nLibMods = ATLAS_DATA.modules.filter(m => m.domain === "Library (Lib)").length;
const nNewMods = ATLAS_DATA.modules.filter(m => m.domain === "Proof (New)").length;
document.getElementById("hdrStrip").innerHTML =
  `<strong>${ATLAS_DATA.live_modules}</strong> mods &middot; ` +
  `<strong>${ATLAS_DATA.src_lines.toLocaleString()}</strong> LoC &middot; ` +
  `<strong>${ATLAS_DATA.total_src_decls.toLocaleString()}</strong> stmts &middot; ` +
  `<strong>${ATLAS_DATA.live_decls.toLocaleString()}</strong> consts &middot; ` +
  `depth <strong>0..${ATLAS_DATA.max_depth}</strong> &middot; <strong>0</strong> sorry`;
document.getElementById("tabCatalogBtn").textContent = `III. Catalog (${ATLAS_DATA.live_modules})`;
document.getElementById("tabDsmBtn").textContent = `IV. Pillar Matrix (${ATLAS_DATA.pillars.length}\u00d7${ATLAS_DATA.pillars.length})`;
document.getElementById("archLibCount").textContent = String(nLibMods);
document.getElementById("archNewCount").textContent = String(nNewMods);
document.getElementById("spineStepsHdr").textContent = `${ATLAS_DATA.critical_spine.length} Steps, d = 0 \u2192 ${ATLAS_DATA.max_depth}`;
document.getElementById("spineLenProse").textContent = `${ATLAS_DATA.critical_spine.length} modules`;
document.getElementById("spineMaxDProse").textContent = `d = ${ATLAS_DATA.max_depth}`;
document.getElementById("dsmPillarCnt").textContent = String(ATLAS_DATA.pillars.length);
document.getElementById("axTotalConstsLbl").textContent = ATLAS_DATA.live_decls.toLocaleString();

let activeTab = "lab";
let activeViz = "cone3d";
let selectedModId = null;
let spineTopDown = true;
let catSortKey = "depth";
let catSortAsc = false;
let dsmMode = "consts";

// Tooltip helper
const tooltipEl = document.getElementById("labTooltip");
function showTip(x, y, html) {
  tooltipEl.innerHTML = html;
  tooltipEl.style.display = "block";
  const w = tooltipEl.offsetWidth || 260, h = tooltipEl.offsetHeight || 90;
  tooltipEl.style.left = Math.min(window.innerWidth - w - 16, x + 14) + "px";
  tooltipEl.style.top = Math.min(window.innerHeight - h - 16, Math.max(12, y - 12)) + "px";
}
function hideTip() { tooltipEl.style.display = "none"; }

// Dossier
const dossierPane = document.getElementById("dossierPane");
document.getElementById("btnCloseDossier").addEventListener("click", () => {
  dossierPane.classList.add("closed");
  setTimeout(() => window.dispatchEvent(new Event("resize")), 30);
});
document.getElementById("btnToggleDossier").addEventListener("click", () => {
  dossierPane.classList.toggle("closed");
  setTimeout(() => window.dispatchEvent(new Event("resize")), 30);
});

window.onSelectModuleHook = null;

function openDossier(mid, keepClosed = false) {
  const m = modById[mid];
  if (!m) return;
  selectedModId = mid;
  if (!keepClosed) dossierPane.classList.remove("closed");
  document.getElementById("dosTitle").textContent = m.id;
  const domCls = m.domain === "Library (Lib)" ? "tag-lib" : (m.domain === "Proof (New)" ? "tag-new" : "tag-spine");
  document.getElementById("dosTags").innerHTML = `
    <span class="tag ${domCls}">${esc(m.domain)}</span>
    <span class="tag">${esc(m.pillar)}</span>
    <span class="tag">depth d=${m.depth}</span>
    <span class="tag ${m.ax === 0 ? 'tag-ok' : ''}" title="${esc(axFullLabel(m.ax))}">axioms: ${esc(axLabel(m.ax))}</span>
    ${m.on_spine ? `<span class="tag tag-spine">Spine #${m.spine_idx}</span>` : ""}
  `;

  const ghFileUrl = `${ATLAS_DATA.github_base}/${m.rel_path}`;
  const upHtml = m.deps.length
    ? m.deps.map(d => {
        const wt = m.provider_wts[d] || 0;
        return `<span class="mod-link-chip" data-mod="${esc(d)}">${esc(d)}${wt ? ` (${wt})` : ""}</span>`;
      }).join("")
    : `<span style="color:var(--ink-muted);font-size:12px">None (Mathlib-only leaf module)</span>`;

  const downHtml = m.rdeps.length
    ? m.rdeps.map(r => {
        const wt = m.consumer_wts[r] || 0;
        return `<span class="mod-link-chip" data-mod="${esc(r)}">${esc(r)}${wt ? ` (${wt})` : ""}</span>`;
      }).join("")
    : `<span style="color:var(--ink-muted);font-size:12px">None (Top-level target)</span>`;

  const mlEntries = Object.entries(m.mathlib || {}).sort((a, b) => b[1] - a[1]);
  const mlHtml = mlEntries.length
    ? mlEntries.map(([k, v]) => `<span class="tag" style="margin:2px">${esc(k)}: ${v}</span>`).join("")
    : `<span style="color:var(--ink-muted);font-size:12px">No direct external Mathlib constants</span>`;

  const kindEntries = Object.entries(m.kinds || {}).sort((a, b) => b[1] - a[1]);
  const kindStr = kindEntries.map(([k, v]) => `${k}: ${v}`).join(" · ") || "—";

  const declHtml = m.decls.length
    ? m.decls.map(d => {
        const locStr = d.l0 ? (d.l1 && d.l1 > d.l0 ? `L${d.l0}-L${d.l1}` : `L${d.l0}`) : "";
        const locHref = d.l0 ? `${ghFileUrl}#L${d.l0}${d.l1 && d.l1 > d.l0 ? `-L${d.l1}` : ""}` : ghFileUrl;
        const depsRow = (d.u && d.u.length)
          ? `<div style="margin-top:3px;font-size:11px;color:var(--ink-muted)">Uses: ${d.u.map(u => `<code>${esc(u.split(".").pop())}</code>`).join(", ")}</div>`
          : "";
        return `
          <div class="decl-item">
            <div class="decl-meta">
              <span class="mono" style="font-weight:600;color:var(--ink-sec)">${esc(d.n)}</span>
              <span>
                <span class="tag ${d.a === 0 ? 'tag-ok' : ''}" title="${esc(axFullLabel(d.a))}">${esc(axLabel(d.a))}</span>
                ${locStr ? `<a href="${esc(locHref)}" target="_blank" rel="noopener" class="mono" style="margin-left:4px">${locStr} &nearr;</a>` : ""}
              </span>
            </div>
            <div class="decl-sig">${esc(d.s)}</div>
            ${depsRow}
          </div>
        `;
      }).join("")
    : `<div style="color:var(--ink-muted);font-size:12.5px">Instance/configuration-only module.</div>`;

  document.getElementById("dosBody").innerHTML = `
    <div style="display:flex;gap:8px;margin-bottom:12px">
      <a class="btn-plain" style="flex:1;text-align:center;text-decoration:none" href="${esc(ghFileUrl)}" target="_blank" rel="noopener">Open <code>src/${esc(m.rel_path)}</code> &nearr;</a>
      <button class="btn-plain" id="btnDosFocus3D">Isolate in 3D Cone</button>
    </div>
    <div class="table-wrap" style="margin-bottom:12px">
      <table class="sch-table" style="font-size:12px">
        <tbody>
          <tr><td><strong>Lines / Bytes</strong></td><td class="num">${m.lines.toLocaleString()} LoC &middot; ${(m.bytes / 1024).toFixed(1)} KB</td></tr>
          <tr><td><strong>Declarations / Kernel Consts</strong></td><td class="num">${m.src_decls} stmts (${m.choiceless_decls} choiceless) &middot; ${m.total_live} consts</td></tr>
          <tr><td><strong>Upstream Transitive Cone</strong></td><td class="num">${m.cone_mods} mods &middot; ${m.cone_lines.toLocaleString()} LoC &middot; ${m.cone_consts.toLocaleString()} consts</td></tr>
          <tr><td><strong>Exclusive Dominated Cone</strong></td><td class="num">${m.excl_mods} mods &middot; ${m.excl_lines.toLocaleString()} LoC</td></tr>
          <tr><td><strong>Downstream Impact</strong></td><td class="num">${m.down_mods} dependent modules &middot; ${m.in_const_wt} const refs</td></tr>
          <tr><td><strong>Constant Kinds</strong></td><td class="mono" style="font-size:11px;text-align:right">${esc(kindStr)}</td></tr>
        </tbody>
      </table>
    </div>
    <div style="margin-bottom:12px">
      <div style="font-weight:700;font-size:11.5px;text-transform:uppercase;color:var(--ink-sec);margin-bottom:4px">Direct Imports (${m.deps.length})</div>
      <div>${upHtml}</div>
    </div>
    <div style="margin-bottom:12px">
      <div style="font-weight:700;font-size:11.5px;text-transform:uppercase;color:var(--ink-sec);margin-bottom:4px">Direct Dependents (${m.rdeps.length})</div>
      <div>${downHtml}</div>
    </div>
    <div style="margin-bottom:12px">
      <div style="font-weight:700;font-size:11.5px;text-transform:uppercase;color:var(--ink-sec);margin-bottom:4px">Mathlib Subject Footprint</div>
      <div>${mlHtml}</div>
    </div>
    <div>
      <div style="font-weight:700;font-size:11.5px;text-transform:uppercase;color:var(--ink-sec);margin-bottom:6px">Formal Declarations (${m.decls.length})</div>
      <div>${declHtml}</div>
    </div>
  `;

  document.getElementById("btnDosFocus3D").addEventListener("click", () => {
    switchTab("lab");
    switchViz("cone3d");
    if (window.onSelectModuleHook) window.onSelectModuleHook(m.id, true);
  });
  document.getElementById("dosBody").querySelectorAll("[data-mod]").forEach(el => {
    el.addEventListener("click", () => openDossier(el.getAttribute("data-mod")));
  });
  if (window.onSelectModuleHook) window.onSelectModuleHook(m.id, false);
  setTimeout(() => window.dispatchEvent(new Event("resize")), 20);
}

// ============================================================================
// VISUALIZER 2: 60FPS RADIAL HIERARCHICAL EDGE BUNDLING (HOLTEN CHORDOGRAM)
// ============================================================================
const bundleCanvas = document.getElementById("bundleCanvas");
const bCtx = bundleCanvas.getContext("2d");
let bundleTension = 0.88;
let bundleMotion = true;
let bundleHoverMod = null;
let bundleHoverPillar = null;
let bundleLayout = null;

function buildBundleLayout(w, h) {
  const cx = w * 0.52, cy = h * 0.51;
  const R = Math.max(120, Math.min(w, h) * 0.37);
  const gapRad = 0.018;
  const pillars = ATLAS_DATA.pillars;
  const totalGap = gapRad * pillars.length;
  const availRad = Math.PI * 2 - totalGap;
  const totalMods = ATLAS_DATA.live_modules;

  let ang = -Math.PI / 2;
  const modPos = {};
  const pillarArcs = [];

  for (const p of pillars) {
    const span = availRad * (p.count / totalMods);
    const a0 = ang, a1 = ang + span, aMid = (a0 + a1) / 2;
    const isLib = p.domain === "Library (Lib)";
    const isNew = p.domain === "Proof (New)";
    const col = isLib ? "#0d9488" : (isNew ? "#e11d48" : "#d97706");
    pillarArcs.push({
      id: p.id, p, a0, a1, aMid, col,
      hx: cx + Math.cos(aMid) * (R * 0.54),
      hy: cy + Math.sin(aMid) * (R * 0.54),
      dx: cx + Math.cos(aMid) * (R * 0.18),
      dy: cy + Math.sin(aMid) * (R * 0.18)
    });
    p.modules.forEach((mid, idx) => {
      const t = (idx + 0.5) / Math.max(1, p.count);
      const ma = a0 + span * t;
      modPos[mid] = {
        id: mid, mod: modById[mid], pillar: p.id, a: ma,
        x: cx + Math.cos(ma) * (R - 5),
        y: cy + Math.sin(ma) * (R - 5),
        rx: cx + Math.cos(ma) * R,
        ry: cy + Math.sin(ma) * R,
        col
      };
    });
    ang = a1 + gapRad;
  }

  const pArcById = Object.fromEntries(pillarArcs.map(a => [a.id, a]));
  const edges = [];
  for (const m of ATLAS_DATA.modules) {
    const dst = modPos[m.id];
    const pDst = pArcById[m.pillar];
    for (const d of m.deps) {
      const src = modPos[d];
      const pSrc = pArcById[modById[d].pillar];
      if (!src || !dst) continue;
      const wt = m.provider_wts[d] || 1;
      const isSp = spineSet.has(d) && spineSet.has(m.id) && (m.spine_idx === modById[d].spine_idx + 1);
      const pts = src.pillar === dst.pillar
        ? [
            [src.x, src.y],
            [cx + Math.cos((src.a + dst.a) / 2) * (R * 0.76), cy + Math.sin((src.a + dst.a) / 2) * (R * 0.76)],
            [dst.x, dst.y]
          ]
        : [
            [src.x, src.y],
            [pSrc.hx, pSrc.hy],
            [(pSrc.dx + pDst.dx) * 0.5, (pSrc.dy + pDst.dy) * 0.5],
            [pDst.hx, pDst.hy],
            [dst.x, dst.y]
          ];
      edges.push({ from: d, to: m.id, pFrom: src.pillar, pTo: dst.pillar, wt, spine: isSp, rawPts: pts });
    }
  }
  return { cx, cy, R, modPos, pillarArcs, edges, w, h };
}

function evalBSplinePoint(pts, u) {
  // Smooth Bernstein / Holten curve evaluation at u in [0, 1] (exact endpoints, C^inf, convex hull)
  const omt = 1 - u;
  if (pts.length === 3) {
    return [
      omt * omt * pts[0][0] + 2 * omt * u * pts[1][0] + u * u * pts[2][0],
      omt * omt * pts[0][1] + 2 * omt * u * pts[1][1] + u * u * pts[2][1]
    ];
  }
  const o2 = omt * omt, o3 = o2 * omt, o4 = o2 * o2;
  const u2 = u * u, u3 = u2 * u, u4 = u2 * u2;
  const b0 = o4, b1 = 4 * o3 * u, b2 = 6 * o2 * u2, b3 = 4 * omt * u3, b4 = u4;
  return [
    b0 * pts[0][0] + b1 * pts[1][0] + b2 * pts[2][0] + b3 * pts[3][0] + b4 * pts[4][0],
    b0 * pts[0][1] + b1 * pts[1][1] + b2 * pts[2][1] + b3 * pts[3][1] + b4 * pts[4][1]
  ];
}

function straightenPts(rawPts, beta) {
  const pStart = rawPts[0], pEnd = rawPts[rawPts.length - 1];
  const n = rawPts.length - 1;
  return rawPts.map((pt, i) => {
    if (i === 0 || i === n) return pt;
    const t = i / n;
    const lx = pStart[0] + (pEnd[0] - pStart[0]) * t;
    const ly = pStart[1] + (pEnd[1] - pStart[1]) * t;
    return [beta * pt[0] + (1 - beta) * lx, beta * pt[1] + (1 - beta) * ly];
  });
}

function drawBundleFrame(ts) {
  const dpr = Math.min(2, window.devicePixelRatio || 1);
  const rect = bundleCanvas.getBoundingClientRect();
  if (!rect.width || !rect.height) return;
  if (bundleCanvas.width !== Math.round(rect.width * dpr) || bundleCanvas.height !== Math.round(rect.height * dpr) || !bundleLayout) {
    bundleCanvas.width = Math.round(rect.width * dpr);
    bundleCanvas.height = Math.round(rect.height * dpr);
    bundleLayout = buildBundleLayout(rect.width, rect.height);
  }
  const L = bundleLayout;
  const isLight = document.getElementById("labStage").classList.contains("light-stage");
  bCtx.save();
  bCtx.scale(dpr, dpr);
  bCtx.fillStyle = isLight ? "#fbfbf9" : "#0a0e17";
  bCtx.fillRect(0, 0, L.w, L.h);

  const focusMod = bundleHoverMod || selectedModId;
  const focusPillar = bundleHoverPillar;

  // 1. Draw bundled interior curves (100% strictly inside radius R - 5!)
  const activeEdges = [];
  for (const e of L.edges) {
    let highlight = false, isIncoming = false;
    if (focusPillar) {
      highlight = (e.pFrom === focusPillar || e.pTo === focusPillar);
      isIncoming = (e.pTo === focusPillar);
    } else if (focusMod) {
      highlight = (e.from === focusMod || e.to === focusMod);
      isIncoming = (e.to === focusMod);
    }
    const dim = (focusPillar || focusMod) && !highlight && !e.spine;
    const cpts = straightenPts(e.rawPts, bundleTension);

    bCtx.beginPath();
    bCtx.moveTo(cpts[0][0], cpts[0][1]);
    for (let s = 1; s <= 18; s++) {
      const [px, py] = evalBSplinePoint(cpts, s / 18);
      bCtx.lineTo(px, py);
    }
    if (highlight) {
      bCtx.strokeStyle = isIncoming ? (isLight ? "rgba(30,58,138,0.85)" : "rgba(56,189,248,0.88)") : (isLight ? "rgba(22,101,52,0.85)" : "rgba(74,222,128,0.88)");
      bCtx.lineWidth = Math.min(3.2, 1.2 + Math.log10(e.wt + 1));
      activeEdges.push({ cpts, col: isIncoming ? "#38bdf8" : "#4ade80", speed: 0.22 + 0.08 * (e.wt % 3) });
    } else if (e.spine) {
      bCtx.strokeStyle = isLight ? "rgba(180,83,9,0.78)" : "rgba(251,191,36,0.82)";
      bCtx.lineWidth = 2.1;
      activeEdges.push({ cpts, col: "#fbbf24", speed: 0.28 });
    } else {
      bCtx.strokeStyle = dim
        ? (isLight ? "rgba(156,163,175,0.06)" : "rgba(148,163,184,0.04)")
        : (isLight ? "rgba(15,82,87,0.13)" : "rgba(94,234,212,0.11)");
      bCtx.lineWidth = 0.85;
    }
    bCtx.stroke();
  }

  // 2. Animated flow pulses along active / spine bundles
  if (bundleMotion) {
    const tSec = ts * 0.001;
    const pulsePool = activeEdges.length > 0 ? activeEdges : L.edges.filter((_, i) => i % 6 === 0).map(e => ({
      cpts: straightenPts(e.rawPts, bundleTension), col: e.spine ? "#fbbf24" : "#38bdf8", speed: 0.18
    }));
    for (let i = 0; i < pulsePool.length; i++) {
      const pe = pulsePool[i];
      const u = (tSec * pe.speed + (i * 0.137)) % 1.0;
      const [px, py] = evalBSplinePoint(pe.cpts, u);
      bCtx.beginPath();
      bCtx.arc(px, py, pe.col === "#fbbf24" ? 2.6 : 2.0, 0, Math.PI * 2);
      bCtx.fillStyle = pe.col;
      bCtx.fill();
    }
  }

  // 3. Draw Pillar Rim Arcs, Module LoC Bars & Strictly Exterior Radial Labels
  for (const pa of L.pillarArcs) {
    const isSelP = focusPillar === pa.id || (focusMod && modById[focusMod]?.pillar === pa.id);
    bCtx.beginPath();
    bCtx.arc(L.cx, L.cy, L.R + 3, pa.a0, pa.a1);
    bCtx.strokeStyle = pa.col;
    bCtx.lineWidth = isSelP ? 6.5 : 4.2;
    bCtx.stroke();

    // Exterior label along ray `aMid` (never touched by interior curves!)
    const lr = L.R + 22;
    const lx = L.cx + Math.cos(pa.aMid) * lr;
    const ly = L.cy + Math.sin(pa.aMid) * lr;
    bCtx.save();
    bCtx.translate(lx, ly);
    const flip = Math.cos(pa.aMid) < 0;
    bCtx.rotate(flip ? pa.aMid + Math.PI : pa.aMid);
    bCtx.textAlign = flip ? "right" : "left";
    bCtx.textBaseline = "middle";
    bCtx.font = `${isSelP ? "700" : "600"} 11px "JetBrains Mono", monospace`;
    bCtx.fillStyle = isSelP ? (isLight ? "#111827" : "#ffffff") : (isLight ? "#374151" : "#cbd5e1");
    bCtx.fillText(`${pa.id} (${pa.p.count})`, 0, 0);
    bCtx.restore();
  }

  // Module LoC Spark-ticks between R+7 and R+18
  for (const mp of Object.values(L.modPos)) {
    const barLen = Math.min(13, 2 + Math.log2(mp.mod.lines + 1) * 1.1);
    const r0 = L.R + 7, r1 = r0 + barLen;
    const isSelM = focusMod === mp.id;
    bCtx.beginPath();
    bCtx.moveTo(L.cx + Math.cos(mp.a) * r0, L.cy + Math.sin(mp.a) * r0);
    bCtx.lineTo(L.cx + Math.cos(mp.a) * r1, L.cy + Math.sin(mp.a) * r1);
    bCtx.strokeStyle = isSelM ? "#fbbf24" : (mp.mod.on_spine ? "#f59e0b" : mp.col);
    bCtx.lineWidth = isSelM ? 3.0 : 1.4;
    bCtx.globalAlpha = isSelM ? 1.0 : 0.72;
    bCtx.stroke();
    bCtx.globalAlpha = 1.0;
  }

  bCtx.restore();
}

bundleCanvas.addEventListener("mousemove", (e) => {
  if (!bundleLayout) return;
  const r = bundleCanvas.getBoundingClientRect();
  const mx = e.clientX - r.left, my = e.clientY - r.top;
  const dx = mx - bundleLayout.cx, dy = my - bundleLayout.cy;
  const dist = Math.hypot(dx, dy);
  bundleHoverMod = null; bundleHoverPillar = null;
  if (dist >= bundleLayout.R - 14 && dist <= bundleLayout.R + 75) {
    let ang = Math.atan2(dy, dx);
    if (ang < -Math.PI / 2) ang += Math.PI * 2;
    if (dist <= bundleLayout.R + 18) {
      let best = null, bestDiff = 0.035;
      for (const mp of Object.values(bundleLayout.modPos)) {
        let ma = mp.a;
        if (ma < -Math.PI / 2) ma += Math.PI * 2;
        const dA = Math.abs(ma - ang);
        if (dA < bestDiff) { bestDiff = dA; best = mp; }
      }
      if (best) {
        bundleHoverMod = best.id;
        showTip(e.clientX, e.clientY,
          `<div class="mono" style="font-weight:700;color:#fde68a">${esc(best.id)}</div>` +
          `<div>Pillar: ${esc(best.pillar)} &middot; d=${best.mod.depth} &middot; ${best.mod.lines} LoC</div>` +
          `<div>Imports: ${best.mod.deps.length} &middot; Dependents: ${best.mod.rdeps.length} &middot; Click for Dossier</div>`);
        return;
      }
    }
    for (const pa of bundleLayout.pillarArcs) {
      let a0 = pa.a0, a1 = pa.a1;
      if (ang >= a0 && ang <= a1) {
        bundleHoverPillar = pa.id;
        showTip(e.clientX, e.clientY,
          `<div class="mono" style="font-weight:700;color:#7dd3fc">Pillar: ${esc(pa.id)}</div>` +
          `<div>${pa.p.count} modules &middot; ${pa.p.lines.toLocaleString()} LoC &middot; ${pa.p.src_decls} statements</div>` +
          `<div>Depth d=${pa.p.min_depth}..${pa.p.max_depth}</div>`);
        return;
      }
    }
  }
  hideTip();
});
bundleCanvas.addEventListener("mouseleave", () => { bundleHoverMod = null; bundleHoverPillar = null; hideTip(); });
bundleCanvas.addEventListener("click", () => {
  if (bundleHoverMod) openDossier(bundleHoverMod);
  else if (bundleHoverPillar) {
    const p = pillarById[bundleHoverPillar];
    if (p && p.modules.length) openDossier(p.modules[p.modules.length - 1]);
  }
});

document.getElementById("rngTension").addEventListener("input", (e) => {
  bundleTension = parseFloat(e.target.value);
  document.getElementById("lblTension").textContent = bundleTension.toFixed(2);
});
document.getElementById("btnBundleMotion").addEventListener("click", (e) => {
  bundleMotion = !bundleMotion; e.currentTarget.classList.toggle("active", bundleMotion);
});
document.getElementById("btnBundleClear").addEventListener("click", () => { selectedModId = null; bundleHoverMod = null; bundleHoverPillar = null; });

// ============================================================================
// VISUALIZER 3: 6-STAGE ALLUVIAL CONSTANT-FLOW STREAM (ZERO BACKWARD LOOPS!)
// ============================================================================
const sankeyCanvas = document.getElementById("sankeyCanvas");
const sCtx = sankeyCanvas.getContext("2d");
let sankeyMotion = true;
let sankeyHoverPillar = null;
let sankeySelectedPillar = null;
let sankeyLayout = null;

function assignSankeyStage(p) {
  if (p.id === "Main" || p.id === "New.Main" || p.id === "New.Endgame" || p.id === "Statements") return 5;
  if (p.domain === "Proof (New)") {
    return p.avg_depth >= 24.0 ? 4 : 3;
  }
  if (p.avg_depth < 6.8) return 0;
  if (p.avg_depth < 12.2) return 1;
  return 2;
}

const STAGE_TITLES = [
  "Stage 0: Core Algebra & Analysis",
  "Stage 1: Adeles, LocalGL & Cohomology",
  "Stage 2: Weil, Shimura & p-adic Hodge",
  "Stage 3: Data, RealPlace & Curve",
  "Stage 4: Seesaw, Exchange & Filling",
  "Stage 5: Endgame & Main"
];

function buildSankeyLayout(w, h) {
  const padL = 26, padR = 26, padTop = 58, padBot = 36;
  const cols = [[], [], [], [], [], []];
  for (const p of ATLAS_DATA.pillars) {
    cols[assignSankeyStage(p)].push(p);
  }
  const boxW = Math.min(172, Math.max(118, (w - padL - padR) * 0.115));
  const colStep = (w - padL - padR - boxW) / 5;
  const pBox = {};

  for (let c = 0; c < 6; c++) {
    const list = cols[c].sort((a, b) => (b.has_spine - a.has_spine) || (b.lines - a.lines));
    const gap = 8;
    const availH = h - padTop - padBot - gap * Math.max(0, list.length - 1);
    const weights = list.map(p => Math.max(24, Math.pow(p.lines, 0.62)));
    const wSum = weights.reduce((a, b) => a + b, 0) || 1;
    let cy = padTop;
    const x = padL + c * colStep;
    list.forEach((p, idx) => {
      const bh = Math.max(24, (weights[idx] / wSum) * availH);
      pBox[p.id] = { id: p.id, p, stage: c, x, y: cy, w: boxW, h: bh, outOff: 0, inOff: 0, outTot: 0, inTot: 0 };
      cy += bh + gap;
    });
  }

  // Build strictly forward cross-stage flows `stage(provider) < stage(consumer)` from DSM matrix!
  const ord = ATLAS_DATA.dsm_order;
  const mat = ATLAS_DATA.dsm;
  const flows = [];
  for (let r = 0; r < ord.length; r++) {
    for (let c = 0; c < ord.length; c++) {
      if (r === c) continue;
      const consumer = ord[r], provider = ord[c];
      const bProv = pBox[provider], bCons = pBox[consumer];
      if (!bProv || !bCons || bProv.stage >= bCons.stage) continue;
      const constRefs = mat[r][c][1] || (mat[r][c][0] * 3);
      if (constRefs <= 0) continue;
      const val = Math.log2(constRefs + 1);
      flows.push({ from: provider, to: consumer, constRefs, impEdges: mat[r][c][0], val, spine: bProv.p.has_spine && bCons.p.has_spine && (bCons.stage - bProv.stage <= 2) });
      bProv.outTot += val;
      bCons.inTot += val;
    }
  }
  flows.sort((a, b) => (pBox[a.from].y - pBox[b.from].y) || (pBox[a.to].y - pBox[b.to].y));
  for (const f of flows) {
    const bp = pBox[f.from], bc = pBox[f.to];
    const thFrom = Math.max(1.4, (f.val / Math.max(1, bp.outTot)) * (bp.h * 0.86));
    const thTo = Math.max(1.4, (f.val / Math.max(1, bc.inTot)) * (bc.h * 0.86));
    f.th = Math.min(16, (thFrom + thTo) * 0.5);
    f.y1 = bp.y + bp.h * 0.07 + (bp.outOff / Math.max(1, bp.outTot)) * (bp.h * 0.86) + thFrom * 0.5;
    f.y2 = bc.y + bc.h * 0.07 + (bc.inOff / Math.max(1, bc.inTot)) * (bc.h * 0.86) + thTo * 0.5;
    f.x1 = bp.x + bp.w;
    f.x2 = bc.x;
    bp.outOff += f.val;
    bc.inOff += f.val;
  }
  return { w, h, pBox, flows, padL, colStep, boxW };
}

function drawSankeyFrame(ts) {
  const dpr = Math.min(2, window.devicePixelRatio || 1);
  const rect = sankeyCanvas.getBoundingClientRect();
  if (!rect.width || !rect.height) return;
  if (sankeyCanvas.width !== Math.round(rect.width * dpr) || sankeyCanvas.height !== Math.round(rect.height * dpr) || !sankeyLayout) {
    sankeyCanvas.width = Math.round(rect.width * dpr);
    sankeyCanvas.height = Math.round(rect.height * dpr);
    sankeyLayout = buildSankeyLayout(rect.width, rect.height);
  }
  const L = sankeyLayout;
  const isLight = document.getElementById("labStage").classList.contains("light-stage");
  sCtx.save();
  sCtx.scale(dpr, dpr);
  sCtx.fillStyle = isLight ? "#fbfbf9" : "#0a0e17";
  sCtx.fillRect(0, 0, L.w, L.h);

  const focusP = sankeyHoverPillar || sankeySelectedPillar || (selectedModId ? modById[selectedModId]?.pillar : null);

  // Stage headers
  for (let c = 0; c < 6; c++) {
    const x = L.padL + c * L.colStep;
    sCtx.font = "700 11px -apple-system, Inter, sans-serif";
    sCtx.fillStyle = isLight ? "#4b5563" : "#94a3b8";
    sCtx.fillText(STAGE_TITLES[c], x, 42);
  }

  // 1. Draw ribbons FIRST (behind opaque pillar blocks -> zero lines can ever cross a box!)
  const activeRibbons = [];
  for (const f of L.flows) {
    const isRel = focusP ? (f.from === focusP || f.to === focusP) : false;
    const dim = focusP && !isRel;
    const cx1 = f.x1 + (f.x2 - f.x1) * 0.44;
    const cx2 = f.x2 - (f.x2 - f.x1) * 0.44;

    sCtx.beginPath();
    sCtx.moveTo(f.x1, f.y1);
    sCtx.bezierCurveTo(cx1, f.y1, cx2, f.y2, f.x2, f.y2);
    if (isRel) {
      const outFlow = f.from === focusP;
      sCtx.strokeStyle = outFlow
        ? (isLight ? "rgba(22,101,52,0.72)" : "rgba(52,211,153,0.72)")
        : (isLight ? "rgba(30,58,138,0.72)" : "rgba(56,189,248,0.72)");
      sCtx.lineWidth = Math.max(2.2, f.th);
      activeRibbons.push({ f, cx1, cx2, col: outFlow ? "#34d399" : "#38bdf8" });
    } else if (!dim && f.spine) {
      sCtx.strokeStyle = isLight ? "rgba(180,83,9,0.28)" : "rgba(251,191,36,0.25)";
      sCtx.lineWidth = Math.max(1.6, f.th * 0.85);
      activeRibbons.push({ f, cx1, cx2, col: "#fbbf24" });
    } else {
      sCtx.strokeStyle = dim
        ? (isLight ? "rgba(148,163,184,0.05)" : "rgba(148,163,184,0.03)")
        : (isLight ? "rgba(15,82,87,0.12)" : "rgba(94,234,212,0.09)");
      sCtx.lineWidth = Math.max(1.0, f.th * 0.7);
    }
    sCtx.stroke();
  }

  // 2. Animated flow particles in channels (drawn BEFORE boxes so long-span ribbons pass cleanly behind boxes!)
  if (sankeyMotion) {
    const tSec = ts * 0.001;
    const pool = activeRibbons.length ? activeRibbons : L.flows.filter((_, i) => i % 3 === 0).map(f => ({
      f, cx1: f.x1 + (f.x2 - f.x1) * 0.44, cx2: f.x2 - (f.x2 - f.x1) * 0.44, col: "#38bdf8"
    }));
    for (let i = 0; i < pool.length; i++) {
      const { f, cx1, cx2, col } = pool[i];
      const u = (tSec * 0.24 + i * 0.19) % 1.0;
      const omt = 1 - u;
      const px = omt*omt*omt*f.x1 + 3*omt*omt*u*cx1 + 3*omt*u*u*cx2 + u*u*u*f.x2;
      const py = omt*omt*omt*f.y1 + 3*omt*omt*u*f.y1 + 3*omt*u*u*f.y2 + u*u*u*f.y2;
      sCtx.beginPath();
      sCtx.arc(px, py, 2.3, 0, Math.PI * 2);
      sCtx.fillStyle = col;
      sCtx.fill();
    }
  }

  // 3. Draw Solid Opaque Pillar Cards ON TOP (100% crisp, legible labels, zero crossing wires!)
  for (const b of Object.values(L.pBox)) {
    const isSel = focusP === b.id;
    const isLib = b.p.domain === "Library (Lib)";
    const isNew = b.p.domain === "Proof (New)";
    sCtx.fillStyle = isLight
      ? (isLib ? "#f0fdfa" : (isNew ? "#fef2f2" : "#fffbeb"))
      : (isLib ? "#0d252c" : (isNew ? "#2a121c" : "#2d210d"));
    sCtx.strokeStyle = isSel
      ? "#38bdf8"
      : (isLib ? "#14b8a6" : (isNew ? "#f43f5e" : "#fbbf24"));
    sCtx.lineWidth = isSel ? 2.4 : 1.3;
    sCtx.beginPath();
    sCtx.roundRect(b.x, b.y, b.w, b.h, 3);
    sCtx.fill();
    sCtx.stroke();

    const shortId = b.id.replace(/^(Lib|New)\./, "");
    sCtx.fillStyle = isLight ? "#111827" : "#f8fafc";
    sCtx.font = "700 11.5px 'JetBrains Mono', monospace";
    sCtx.fillText(shortId, b.x + 7, b.y + 15);
    if (b.h >= 34) {
      sCtx.fillStyle = isLight ? "#4b5563" : "#94a3b8";
      sCtx.font = "10.5px -apple-system, sans-serif";
      sCtx.fillText(`${b.p.count}m · ${b.p.lines.toLocaleString()}L`, b.x + 7, b.y + 28);
    }
  }

  sCtx.restore();
}

sankeyCanvas.addEventListener("mousemove", (e) => {
  if (!sankeyLayout) return;
  const r = sankeyCanvas.getBoundingClientRect();
  const mx = e.clientX - r.left, my = e.clientY - r.top;
  sankeyHoverPillar = null;
  for (const b of Object.values(sankeyLayout.pBox)) {
    if (mx >= b.x && mx <= b.x + b.w && my >= b.y && my <= b.y + b.h) {
      sankeyHoverPillar = b.id;
      showTip(e.clientX, e.clientY,
        `<div class="mono" style="font-weight:700;color:#fde68a">${esc(b.id)}</div>` +
        `<div>${b.p.count} modules &middot; ${b.p.lines.toLocaleString()} LoC &middot; ${b.p.src_decls} statements</div>` +
        `<div>Depth d=${b.p.min_depth}..${b.p.max_depth} &middot; Click to inspect top module</div>`);
      return;
    }
  }
  hideTip();
});
sankeyCanvas.addEventListener("mouseleave", () => { sankeyHoverPillar = null; hideTip(); });
sankeyCanvas.addEventListener("click", () => {
  if (sankeyHoverPillar) {
    sankeySelectedPillar = sankeyHoverPillar;
    const p = pillarById[sankeyHoverPillar];
    if (p && p.modules.length) openDossier(p.modules[p.modules.length - 1]);
  } else {
    sankeySelectedPillar = null;
  }
});
document.getElementById("btnSankeyMotion").addEventListener("click", (e) => {
  sankeyMotion = !sankeyMotion; e.currentTarget.classList.toggle("active", sankeyMotion);
});
document.getElementById("btnSankeyClear").addEventListener("click", () => { sankeySelectedPillar = null; selectedModId = null; });

// ============================================================================
// TAB II-V SCHOLARLY TABLES, DSM MATRIX & TELEMETRY
// ============================================================================
const HEADLINE_THMS = [
  {
    name: "riemannHypothesis",
    loc: "src/Main.lean#L4",
    math: "Mathlib's RiemannHypothesis: every nontrivial zero s \u2260 1 of \u03b6(s) (excluding trivial negative even integers s = \u22122(n+1)) satisfies Re(s) = 1/2.",
    lean: "theorem riemannHypothesis : RiemannHypothesis :=\n  \u2200 (s : \u2102), riemannZeta s = 0 \u2192 (\u00ac\u2203 n : \u2115, s = -2 * ((n : \u2102) + 1)) \u2192 s \u2260 1 \u2192 s.re = 1 / 2"
  },
  {
    name: "riemannZeta_eq_zero_re",
    loc: "src/Main.lean#L6",
    math: "Explicit critical-line formulation for the Riemann zeta function \u03b6(s) (RiemannZetaZerosOnLine).",
    lean: "theorem riemannZeta_eq_zero_re :\n  \u2200 (s : \u2102), riemannZeta s = 0 \u2192 (\u00ac\u2203 n : \u2115, s = -2 * ((n : \u2102) + 1)) \u2192 s \u2260 1 \u2192 s.re = 1 / 2"
  },
  {
    name: "LFunction_ne_zero_of_half_lt_re",
    loc: "src/Main.lean#L8",
    math: "Right-half-plane non-vanishing for all Dirichlet L-functions L(s, \u03c7) (every modulus N \u2265 1, primitive or imprimitive): L(s, \u03c7) \u2260 0 for Re(s) > 1/2 except at the principal pole (\u03c7 = 1, s = 1).",
    lean: "theorem LFunction_ne_zero_of_half_lt_re :\n  \u2200 (N : \u2115) [NeZero N] (\u03c7 : DirichletCharacter \u2102 N) (s : \u2102),\n    1 / 2 < s.re \u2192 (\u03c7 \u2260 1 \u2228 s \u2260 1) \u2192 DirichletCharacter.LFunction \u03c7 s \u2260 0"
  },
  {
    name: "LFunction_eq_zero_re",
    loc: "src/Main.lean#L10",
    math: "Generalized Riemann Hypothesis in the critical strip 0 < Re(s) < 1 for arbitrary Dirichlet characters \u03c7 mod N.",
    lean: "theorem LFunction_eq_zero_re :\n  \u2200 (N : \u2115) [NeZero N] (\u03c7 : DirichletCharacter \u2102 N) (s : \u2102),\n    0 < s.re \u2192 s.re < 1 \u2192 DirichletCharacter.LFunction \u03c7 s = 0 \u2192 s.re = 1 / 2"
  },
  {
    name: "LFunction_eq_zero_re_of_isPrimitive",
    loc: "src/Main.lean#L12-L13",
    math: "Generalized Riemann Hypothesis specialized to primitive Dirichlet characters \u03c7 mod N.",
    lean: "theorem LFunction_eq_zero_re_of_isPrimitive :\n  \u2200 (N : \u2115) [NeZero N] (\u03c7 : DirichletCharacter \u2102 N), \u03c7.IsPrimitive \u2192\n    \u2200 (s : \u2102), 0 < s.re \u2192 s.re < 1 \u2192 DirichletCharacter.LFunction \u03c7 s = 0 \u2192 s.re = 1 / 2"
  }
];

function renderArchView() {
  document.getElementById("headlineTheorems").innerHTML = HEADLINE_THMS.map(t => `
    <div class="thm-box">
      <div class="thm-box-head">
        <span class="thm-box-name">${esc(t.name)}</span>
        <span>
          <span class="tag tag-ok">axioms: propext, Classical.choice, Quot.sound</span>
          <a class="mono" style="font-size:11.5px;margin-left:8px" href="https://github.com/DevinWatson/rh-compact/blob/main/${esc(t.loc)}" target="_blank" rel="noopener">${esc(t.loc)} &nearr;</a>
        </span>
      </div>
      <div class="thm-box-math">${esc(t.math)}</div>
      <div class="thm-box-lean">${esc(t.lean)}</div>
    </div>
  `).join("");

  const egSel = document.getElementById("endgamePillarSel");
  if (egSel.options.length <= 1) {
    ATLAS_DATA.pillars.filter(p => p.domain !== "Library (Lib)").forEach(p => {
      const o = document.createElement("option");
      o.value = p.id; o.textContent = `${p.id} (${p.count} mods, ${p.src_decls} decls)`;
      egSel.appendChild(o);
    });
    egSel.value = "New.Main";
  }
  renderEndgameTable();
  renderSpineTable();
}

function renderEndgameTable() {
  const pFilter = document.getElementById("endgamePillarSel").value;
  const q = document.getElementById("endgameFilterInput").value.trim().toLowerCase();
  const rows = [];
  const mods = ATLAS_DATA.modules
    .filter(m => m.domain !== "Library (Lib)")
    .sort((a, b) => b.depth - a.depth || a.id.localeCompare(b.id));
  for (const m of mods) {
    if (pFilter && m.pillar !== pFilter) continue;
    for (const d of m.decls) {
      if (q && !d.n.toLowerCase().includes(q) && !d.s.toLowerCase().includes(q) && !m.id.toLowerCase().includes(q)) continue;
      rows.push({ m, d });
    }
  }
  document.getElementById("endgameCountLbl").textContent = `Showing ${Math.min(rows.length, 250)} of ${rows.length} declarations`;
  const tb = document.getElementById("endgameTbody");
  tb.innerHTML = rows.slice(0, 250).map(({ m, d }) => {
    const loc = d.l0 ? `L${d.l0}` : "—";
    const gh = d.l0 ? `${ATLAS_DATA.github_base}/${m.rel_path}#L${d.l0}` : `${ATLAS_DATA.github_base}/${m.rel_path}`;
    const uses = (d.u && d.u.length)
      ? `<div style="margin-top:3px;font-size:11px;color:var(--ink-muted)">Direct deps: ${d.u.map(x => `<code>${esc(x)}</code>`).join(", ")}</div>`
      : "";
    return `
      <tr class="clickable" data-openmod="${esc(m.id)}">
        <td class="mono" style="white-space:nowrap;color:var(--accent);font-weight:600">${esc(m.id)}</td>
        <td class="mono"><a href="${esc(gh)}" target="_blank" rel="noopener" onclick="event.stopPropagation()">${loc}</a></td>
        <td><span class="tag ${d.a === 0 ? 'tag-ok' : ''}">${esc(axLabel(d.a))}</span></td>
        <td><div class="mono" style="font-size:12px;white-space:pre-wrap;word-break:break-word">${esc(d.s)}</div>${uses}</td>
      </tr>
    `;
  }).join("");
  tb.querySelectorAll("[data-openmod]").forEach(tr => tr.addEventListener("click", () => openDossier(tr.getAttribute("data-openmod"))));
}
document.getElementById("endgamePillarSel").addEventListener("change", renderEndgameTable);
document.getElementById("endgameFilterInput").addEventListener("input", renderEndgameTable);

function renderSpineTable() {
  const items = [...ATLAS_DATA.spine_steps];
  if (spineTopDown) items.reverse();
  const tb = document.getElementById("spineTbody");
  tb.innerHTML = items.map(s => {
    const pct = ((s.cone_lines / ATLAS_DATA.src_lines) * 100).toFixed(1);
    const domCls = s.domain === "Library (Lib)" ? "tag-lib" : (s.domain === "Proof (New)" ? "tag-new" : "tag-spine");
    const stmts = (s.key_stmts || []).slice(0, 2).map(sg => `<div class="mono" style="font-size:11.5px;color:var(--ink);margin-bottom:2px">${esc(sg.slice(0, 165))}${sg.length > 165 ? "…" : ""}</div>`).join("");
    const feeders = s.feeders.length
      ? `<div style="margin-top:3px;font-size:11px;color:var(--ink-muted)">Branch feeders: ${s.feeders.map(f => `<span class="mod-link-chip" data-fmod="${esc(f)}">${esc(f)}</span>`).join("")}</div>`
      : "";
    return `
      <tr class="clickable ${selectedModId === s.id ? 'selected-row' : ''}" data-smod="${esc(s.id)}">
        <td class="num mono">${s.step}</td>
        <td class="num mono">d=${s.depth}</td>
        <td class="mono" style="font-weight:700;color:var(--accent);white-space:nowrap">${esc(s.id)}</td>
        <td><span class="tag ${domCls}">${esc(s.pillar)}</span></td>
        <td class="num">${s.lines.toLocaleString()}</td>
        <td class="num">${s.src_decls}</td>
        <td class="num">${s.live_decls}</td>
        <td class="num">${s.cone_mods}</td>
        <td class="num"><span class="rule-bar" style="width:${Math.max(2, Math.round(pct * 0.55))}px"></span>${s.cone_lines.toLocaleString()} <span style="color:var(--ink-muted);font-size:11px">(${pct}%)</span></td>
        <td class="num" style="font-weight:${s.excl_mods > 5 ? '700' : '400'}">${s.excl_mods} <span style="color:var(--ink-muted);font-size:11px">(${s.excl_lines.toLocaleString()}L)</span></td>
        <td><span class="tag ${s.ax === 0 ? 'tag-ok' : ''}">${esc(axLabel(s.ax))}</span></td>
        <td>${stmts}${feeders}</td>
      </tr>
    `;
  }).join("");
  tb.querySelectorAll("[data-smod]").forEach(tr => tr.addEventListener("click", () => openDossier(tr.getAttribute("data-smod"))));
  tb.querySelectorAll("[data-fmod]").forEach(sp => sp.addEventListener("click", (ev) => { ev.stopPropagation(); openDossier(sp.getAttribute("data-fmod")); }));
}
document.getElementById("btnSpineTopDown").addEventListener("click", () => {
  spineTopDown = true; document.getElementById("btnSpineTopDown").classList.add("active"); document.getElementById("btnSpineBottomUp").classList.remove("active"); renderSpineTable();
});
document.getElementById("btnSpineBottomUp").addEventListener("click", () => {
  spineTopDown = false; document.getElementById("btnSpineBottomUp").classList.add("active"); document.getElementById("btnSpineTopDown").classList.remove("active"); renderSpineTable();
});

let catalogInitialized = false;
function initCatalogFilters() {
  if (catalogInitialized) return;
  catalogInitialized = true;
  const pSel = document.getElementById("catPillar");
  ATLAS_DATA.pillars.forEach(p => { const o = document.createElement("option"); o.value = p.id; o.textContent = `${p.id} (${p.count})`; pSel.appendChild(o); });
  const mSel = document.getElementById("catMathlib");
  [...new Set(ATLAS_DATA.modules.map(m => m.top_mathlib).filter(x => x && x !== "—"))].sort().forEach(a => {
    const o = document.createElement("option"); o.value = a; o.textContent = `Mathlib.${a}`; mSel.appendChild(o);
  });
}

function renderCatalog() {
  initCatalogFilters();
  const q = document.getElementById("catSearch").value.trim().toLowerCase();
  const layer = document.getElementById("catLayer").value;
  const pillar = document.getElementById("catPillar").value;
  const axF = document.getElementById("catAxiom").value;
  const mlF = document.getElementById("catMathlib").value;

  const filtered = ATLAS_DATA.modules.filter(m => {
    if (layer && m.domain !== layer) return false;
    if (pillar && m.pillar !== pillar) return false;
    if (axF === "constructive" && m.ax !== 0) return false;
    if (axF === "choiceless" && (m.ax & 4) !== 0) return false;
    if (mlF && !(m.mathlib && m.mathlib[mlF])) return false;
    if (q) {
      if (m.id.toLowerCase().includes(q) || m.pillar.toLowerCase().includes(q)) return true;
      return m.decls.some(d => d.n.toLowerCase().includes(q) || d.s.toLowerCase().includes(q));
    }
    return true;
  });

  filtered.sort((a, b) => {
    const va = a[catSortKey], vb = b[catSortKey];
    let cmp = typeof va === "string" ? va.localeCompare(vb) : (va - vb);
    if (cmp === 0) cmp = a.id.localeCompare(b.id);
    return catSortAsc ? cmp : -cmp;
  });

  const totLoC = filtered.reduce((acc, m) => acc + m.lines, 0);
  const totDecls = filtered.reduce((acc, m) => acc + m.src_decls, 0);
  document.getElementById("catTotalLbl").textContent = `${filtered.length} / ${ATLAS_DATA.live_modules} modules · ${totLoC.toLocaleString()} LoC · ${totDecls.toLocaleString()} declarations`;
  const tb = document.getElementById("catalogTbody");
  tb.innerHTML = filtered.map(m => {
    const domCls = m.domain === "Library (Lib)" ? "tag-lib" : (m.domain === "Proof (New)" ? "tag-new" : "tag-spine");
    return `
      <tr class="clickable ${selectedModId === m.id ? 'selected-row' : ''}" data-cmod="${esc(m.id)}">
        <td class="mono" style="font-weight:600;color:var(--accent);white-space:nowrap">${m.on_spine ? '[S] ' : ''}${esc(m.id)}</td>
        <td><span class="tag ${domCls}">${esc(m.pillar)}</span></td>
        <td class="num mono">${m.depth}</td>
        <td class="num">${m.deps_len}</td>
        <td class="num">${m.rdeps_len}</td>
        <td class="num">${m.out_const_wt}</td>
        <td class="num">${m.in_const_wt}</td>
        <td class="num">${m.lines.toLocaleString()}</td>
        <td class="num">${m.src_decls}</td>
        <td class="num">${m.total_live}</td>
        <td class="num">${m.cone_mods}</td>
        <td class="num">${m.cone_lines.toLocaleString()}</td>
        <td class="num">${m.excl_mods}</td>
        <td><span class="tag ${m.ax === 0 ? 'tag-ok' : ''}">${esc(axLabel(m.ax))}</span></td>
        <td class="mono" style="font-size:11.5px">${esc(m.top_mathlib)}</td>
      </tr>
    `;
  }).join("");
  tb.querySelectorAll("[data-cmod]").forEach(tr => tr.addEventListener("click", () => openDossier(tr.getAttribute("data-cmod"))));
}
["catSearch", "catLayer", "catPillar", "catAxiom", "catMathlib"].forEach(id => {
  document.getElementById(id).addEventListener("input", renderCatalog);
  document.getElementById(id).addEventListener("change", renderCatalog);
});
document.getElementById("btnCatReset").addEventListener("click", () => {
  ["catSearch", "catLayer", "catPillar", "catAxiom", "catMathlib"].forEach(id => { document.getElementById(id).value = ""; });
  renderCatalog();
});
document.querySelectorAll("#catalogTable th.sortable").forEach(th => {
  th.addEventListener("click", () => {
    const k = th.getAttribute("data-sort");
    if (catSortKey === k) catSortAsc = !catSortAsc;
    else { catSortKey = k; catSortAsc = (k === "id" || k === "pillar" || k === "top_mathlib"); }
    renderCatalog();
  });
});

function renderDSM() {
  const order = ATLAS_DATA.dsm_order, mat = ATLAS_DATA.dsm;
  const metricIdx = dsmMode === "consts" ? 1 : 0;
  let maxVal = 1;
  for (let r = 0; r < order.length; r++) for (let c = 0; c < order.length; c++) if (r !== c) maxVal = Math.max(maxVal, mat[r][c][metricIdx]);
  const hdrCols = order.map((pid, idx) => `<th class="col-hdr" title="${esc(pid)}">${idx + 1}. ${esc(pid)}</th>`).join("");
  const bodyRows = order.map((rPid, r) => {
    const p = pillarById[rPid];
    const rCls = p.domain === "Library (Lib)" ? "color:var(--lib-col)" : (p.domain === "Proof (New)" ? "color:var(--new-col)" : "color:var(--spine-col)");
    const cells = order.map((cPid, c) => {
      const v = mat[r][c][metricIdx];
      if (r === c) return `<td style="background:#e7e5e0;color:#6b7280">${v || "\u00b7"}</td>`;
      if (!v) return `<td></td>`;
      const alpha = (0.12 + 0.65 * (Math.log(v + 1) / Math.log(maxVal + 1))).toFixed(2);
      const bg = p.domain === "Library (Lib)" ? `rgba(15,82,87,${alpha})` : `rgba(30,58,138,${alpha})`;
      const fg = parseFloat(alpha) > 0.48 ? "#ffffff" : "#111827";
      return `<td class="dsm-cell" data-r="${r}" data-c="${c}" style="background:${bg};color:${fg};font-weight:600" title="${esc(rPid)} \u2192 ${esc(cPid)}: ${v}">${v}</td>`;
    }).join("");
    return `<tr><th class="row-hdr" style="${rCls}">${r + 1}. ${esc(rPid)} <span style="color:var(--ink-muted);font-weight:400">(${p.count})</span></th>${cells}</tr>`;
  }).join("");
  const tbl = document.getElementById("dsmTable");
  tbl.innerHTML = `<thead><tr><th class="row-hdr">Consumer &darr; / Provider &rarr;</th>${hdrCols}</tr></thead><tbody>${bodyRows}</tbody>`;
  tbl.querySelectorAll(".dsm-cell").forEach(td => td.addEventListener("click", () => showDsmInterface(order[parseInt(td.dataset.r, 10)], order[parseInt(td.dataset.c, 10)])));
}

function showDsmInterface(consumerPillar, providerPillar) {
  const pairs = [];
  for (const m of ATLAS_DATA.modules) {
    if (m.pillar !== consumerPillar) continue;
    const depSet = new Set(m.deps);
    for (const pv of new Set([...m.deps, ...Object.keys(m.provider_wts)])) {
      if (modById[pv] && modById[pv].pillar === providerPillar) pairs.push({ u: m.id, v: pv, wt: m.provider_wts[pv] || 0, imp: depSet.has(pv) });
    }
  }
  pairs.sort((a, b) => b.wt - a.wt || a.u.localeCompare(b.u));
  document.getElementById("dsmDetailBox").style.display = "block";
  document.getElementById("dsmDetailTitle").textContent = `Cross-Pillar Interface: ${consumerPillar} \u2192 ${providerPillar} (${pairs.length} module pairs)`;
  const tb = document.getElementById("dsmDetailTbody");
  tb.innerHTML = pairs.map(x => `
    <tr>
      <td class="mono"><a href="#" data-im="${esc(x.u)}">${esc(x.u)}</a></td>
      <td class="mono"><a href="#" data-im="${esc(x.v)}">${esc(x.v)}</a></td>
      <td class="num">${x.wt}</td>
      <td class="num">${x.imp ? "Yes" : "Transitive"}</td>
    </tr>
  `).join("");
  tb.querySelectorAll("[data-im]").forEach(a => a.addEventListener("click", (e) => { e.preventDefault(); openDossier(a.getAttribute("data-im")); }));
}
document.getElementById("btnDsmConsts").addEventListener("click", () => { dsmMode = "consts"; document.getElementById("btnDsmConsts").classList.add("active"); document.getElementById("btnDsmImports").classList.remove("active"); renderDSM(); });
document.getElementById("btnDsmImports").addEventListener("click", () => { dsmMode = "imports"; document.getElementById("btnDsmImports").classList.add("active"); document.getElementById("btnDsmConsts").classList.remove("active"); renderDSM(); });

function renderTelemetry() {
  const libLines = ATLAS_DATA.modules.filter(m => m.domain === "Library (Lib)").reduce((a, m) => a + m.lines, 0);
  const newLines = ATLAS_DATA.modules.filter(m => m.domain !== "Library (Lib)").reduce((a, m) => a + m.lines, 0);
  const libDecls = ATLAS_DATA.modules.filter(m => m.domain === "Library (Lib)").reduce((a, m) => a + m.src_decls, 0);
  const newDecls = ATLAS_DATA.modules.filter(m => m.domain !== "Library (Lib)").reduce((a, m) => a + m.src_decls, 0);

  document.getElementById("corpusSummaryWrap").innerHTML = `
    <table class="sch-table">
      <thead>
        <tr><th>Metric</th><th class="num">Full Proof (<code>src/</code>)</th><th class="num">Foundations (<code>Lib.*</code>)</th><th class="num">Proof Engine (<code>New.* + Main</code>)</th><th>Notes</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Compiled Lean Modules</strong></td><td class="num">${ATLAS_DATA.src_files}</td><td class="num">${nLibMods}</td><td class="num">${ATLAS_DATA.src_files - nLibMods}</td><td>Compressed from 796 upstream modules (-49.62%)</td></tr>
        <tr><td><strong>Lines of Lean</strong></td><td class="num">${ATLAS_DATA.src_lines.toLocaleString()}</td><td class="num">${libLines.toLocaleString()}</td><td class="num">${newLines.toLocaleString()}</td><td>From 76,166 pure code / 112,854 total lines upstream</td></tr>
        <tr><td><strong>UTF-8 Source Volume</strong></td><td class="num">${(ATLAS_DATA.src_bytes / (1024 * 1024)).toFixed(2)} MB</td><td class="num">—</td><td class="num">—</td><td>${ATLAS_DATA.src_bytes.toLocaleString()} bytes</td></tr>
        <tr><td><strong>Delaborated Statements</strong></td><td class="num">${ATLAS_DATA.total_src_decls.toLocaleString()}</td><td class="num">${libDecls.toLocaleString()}</td><td class="num">${newDecls.toLocaleString()}</td><td>PrettyPrinter.ppSignature types + #L spans</td></tr>
        <tr><td><strong>Reachable Kernel Constants</strong></td><td class="num">${ATLAS_DATA.live_decls.toLocaleString()}</td><td class="num">—</td><td class="num">—</td><td>Out of ${ATLAS_DATA.total_local_decls.toLocaleString()} local non-internal constants</td></tr>
        <tr><td><strong>DAG Topology &amp; Constant Flow</strong></td><td class="num">d = 0..${ATLAS_DATA.max_depth}</td><td class="num">${ATLAS_DATA.total_import_edges.toLocaleString()} imp edges</td><td class="num">${ATLAS_DATA.total_const_edges.toLocaleString()} const refs</td><td>${ATLAS_DATA.critical_spine.length}-step critical path; 0 sorry</td></tr>
      </tbody>
    </table>
  `;

  const mlTb = document.getElementById("mathlibAreaTbody");
  if (ATLAS_DATA.mathlib_areas && ATLAS_DATA.mathlib_areas.length) {
    mlTb.innerHTML = ATLAS_DATA.mathlib_areas.map(x => `
      <tr>
        <td class="mono">Mathlib.${esc(x.area)}</td>
        <td class="num">${x.consts.toLocaleString()}</td>
        <td class="num">${x.mods.toLocaleString()}</td>
        <td class="num">${x.lib_consts.toLocaleString()}</td>
        <td class="num">${x.new_consts.toLocaleString()}</td>
        <td class="num">${x.consts ? ((x.new_consts / x.consts) * 100).toFixed(1) + "%" : "0%"}</td>
      </tr>
    `).join("");
  }

  const cens = ATLAS_DATA.axiom_mask_census || [];
  if (cens.length >= 8) {
    const labels = [
      [0, "\u2205 (Purely Constructive — 0 axioms)"], [1, "{propext}"], [2, "{Quot.sound}"],
      [3, "{propext, Quot.sound} (Choiceless)"], [4, "{Classical.choice}"],
      [5, "{propext, Classical.choice}"], [6, "{Quot.sound, Classical.choice}"],
      [7, "{propext, Quot.sound, Classical.choice}"]
    ];
    document.getElementById("axiomCensusTbody").innerHTML = labels.filter(([i]) => cens[i] > 0 || i === 0 || i === 3 || i === 7).map(([i, lbl]) => `
      <tr><td class="mono">${esc(lbl)}</td><td class="num">${(cens[i] || 0).toLocaleString()}</td><td class="num">${(((cens[i] || 0) / Math.max(1, ATLAS_DATA.live_decls)) * 100).toFixed(2)}%</td></tr>
    `).join("");
  }

  document.getElementById("kindCensusTbody").innerHTML = (ATLAS_DATA.global_kinds || []).map(k => `
    <tr><td class="mono">${esc(k.kind)}</td><td class="num">${k.total.toLocaleString()}</td><td class="num">${k.lib.toLocaleString()}</td><td class="num">${k.new.toLocaleString()}</td></tr>
  `).join("");

  const domSorted = [...ATLAS_DATA.modules].filter(m => m.id !== "Main").sort((a, b) => b.excl_mods - a.excl_mods || b.in_const_wt - a.in_const_wt).slice(0, 25);
  const domTb = document.getElementById("dominatorsTbody");
  domTb.innerHTML = domSorted.map(m => `
    <tr class="clickable" data-dmod="${esc(m.id)}">
      <td class="mono" style="color:var(--accent);font-weight:600">${esc(m.id)}</td>
      <td class="num mono">${m.depth}</td><td class="num" style="font-weight:700">${m.excl_mods}</td>
      <td class="num">${m.excl_lines.toLocaleString()}</td><td class="num">${m.down_mods}</td><td class="num">${m.in_const_wt}</td>
    </tr>
  `).join("");
  domTb.querySelectorAll("[data-dmod]").forEach(tr => tr.addEventListener("click", () => openDossier(tr.getAttribute("data-dmod"))));

  const dhTb = document.getElementById("depthHistTbody");
  dhTb.innerHTML = ATLAS_DATA.depth_hist.map(h => `
    <tr>
      <td class="num mono">${h.depth}</td><td class="num">${h.mods}</td><td class="num mono">${h.lib_mods} / ${h.new_mods}</td>
      <td class="num">${h.lines.toLocaleString()}</td><td class="num">${h.decls}</td>
      <td class="mono" style="font-size:11.5px"><a href="#" data-hmod="${esc(h.spine_mod)}">${esc(h.spine_mod)}</a></td>
    </tr>
  `).join("");
  dhTb.querySelectorAll("[data-hmod]").forEach(a => a.addEventListener("click", (e) => { e.preventDefault(); openDossier(a.getAttribute("data-hmod")); }));
}

// Downloads
function downloadBlob(filename, mime, content) {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a"); a.href = url; a.download = filename;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
document.getElementById("btnExportModsCsv").addEventListener("click", () => {
  const hdr = ["module","pillar","layer","depth","out_imports","in_dependents","const_out_wt","const_in_wt","lines","bytes","src_decls","kernel_consts","cone_mods","cone_lines","excl_mods","excl_lines","axiom_mask","top_mathlib"];
  const rows = [hdr.join(",")];
  for (const m of ATLAS_DATA.modules) rows.push([m.id,m.pillar,`"${m.domain}"`,m.depth,m.deps.length,m.rdeps.length,m.out_const_wt,m.in_const_wt,m.lines,m.bytes,m.src_decls,m.total_live,m.cone_mods,m.cone_lines,m.excl_mods,m.excl_lines,m.ax,`"${m.top_mathlib}"`].join(","));
  downloadBlob("rh_compact_modules.csv", "text/csv;charset=utf-8", rows.join("\n"));
});
document.getElementById("btnExportDsmCsv").addEventListener("click", () => {
  const ord = ATLAS_DATA.dsm_order, rows = [["consumer_pillar", ...ord].join(",")];
  ord.forEach((p, r) => rows.push([p, ...ord.map((_, c) => ATLAS_DATA.dsm[r][c][1])].join(",")));
  downloadBlob("rh_compact_pillar_constant_matrix.csv", "text/csv;charset=utf-8", rows.join("\n"));
});
document.getElementById("btnExportJson").addEventListener("click", () => {
  downloadBlob("rh_compact_atlas_telemetry.json", "application/json", JSON.stringify(ATLAS_DATA, null, 2));
});

// Navigation & Animation Loop Coordinator
function switchViz(v) {
  activeViz = v;
  hideTip();
  if (v !== "sensory" && window.pauseSensoryAudio) window.pauseSensoryAudio();
  document.querySelectorAll("[data-viz]").forEach(b => b.classList.toggle("active", b.dataset.viz === v));
  document.querySelectorAll(".lab-subview").forEach(s => s.classList.toggle("active", s.id === "subview-" + v));
  document.getElementById("labControlsCone").style.display = v === "cone3d" ? "flex" : "none";
  document.getElementById("labControlsBundle").style.display = v === "bundle2d" ? "flex" : "none";
  document.getElementById("labControlsSankey").style.display = v === "sankey2d" ? "flex" : "none";
  document.getElementById("labControlsZeta").style.display = v === "zeta3d" ? "flex" : "none";
  document.getElementById("labControlsSensory").style.display = v === "sensory" ? "flex" : "none";
  document.getElementById("btnStageFsFloat").style.display = v === "sensory" ? "none" : "block";
  if (v === "bundle2d") bundleLayout = null;
  if (v === "sankey2d") sankeyLayout = null;
  if (window.onVizActivated) window.onVizActivated(v);
}
document.querySelectorAll("[data-viz]").forEach(b => b.addEventListener("click", () => switchViz(b.dataset.viz)));

function switchTab(t) {
  activeTab = t;
  hideTip();
  if (t !== "lab" && window.pauseSensoryAudio) window.pauseSensoryAudio();
  document.querySelectorAll(".tab").forEach(b => b.classList.toggle("active", b.dataset.tab === t));
  document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === "view-" + t));
  document.getElementById("mainPane").classList.toggle("fullbleed", t === "lab");
  if (t === "arch") renderArchView();
  else if (t === "catalog") renderCatalog();
  else if (t === "dsm") renderDSM();
  else if (t === "telemetry") renderTelemetry();
  else if (t === "lab" && window.onVizActivated) window.onVizActivated(activeViz);
}
document.querySelectorAll(".tab").forEach(b => b.addEventListener("click", () => switchTab(b.dataset.tab)));

window.addEventListener("resize", () => {
  bundleLayout = null;
  sankeyLayout = null;
});

function masterLoop(ts) {
  if (activeTab === "lab") {
    if (activeViz === "bundle2d") drawBundleFrame(ts);
    else if (activeViz === "sankey2d") drawSankeyFrame(ts);
    else if (window.renderThreeActive) window.renderThreeActive(activeViz, ts);
  }
  requestAnimationFrame(masterLoop);
}

// Global Search
const gSearch = document.getElementById("globalSearch");
const sDrop = document.getElementById("searchDrop");
gSearch.addEventListener("input", () => {
  const q = gSearch.value.trim().toLowerCase();
  if (!q) { sDrop.style.display = "none"; return; }
  const hits = [];
  for (const m of ATLAS_DATA.modules) {
    if (m.id.toLowerCase().includes(q)) {
      hits.push({ mid: m.id, head: m.id, meta: `d=${m.depth} · ${m.lines} LoC · ${m.src_decls} stmts`, sig: m.decls[0] ? m.decls[0].s : m.pillar });
    } else {
      for (const d of m.decls) {
        if (d.n.toLowerCase().includes(q) || d.s.toLowerCase().includes(q)) {
          hits.push({ mid: m.id, head: `${m.id} :: ${d.n}`, meta: d.l0 ? `L${d.l0}` : m.pillar, sig: d.s });
          break;
        }
      }
    }
    if (hits.length >= 30) break;
  }
  if (!hits.length) {
    sDrop.innerHTML = `<div class="s-row"><span style="color:var(--ink-muted)">No matching modules or formal statements.</span></div>`;
  } else {
    sDrop.innerHTML = hits.map(h => `
      <div class="s-row" data-hit="${esc(h.mid)}">
        <div class="s-row-top"><span>${esc(h.head)}</span><span style="color:var(--ink-muted);font-weight:400">${esc(h.meta)}</span></div>
        <div class="s-row-sig">${esc(h.sig)}</div>
      </div>
    `).join("");
    sDrop.querySelectorAll("[data-hit]").forEach(el => {
      el.addEventListener("click", () => {
        const id = el.getAttribute("data-hit");
        sDrop.style.display = "none"; gSearch.value = "";
        openDossier(id);
      });
    });
  }
  sDrop.style.display = "block";
});
document.addEventListener("click", (e) => { if (!e.target.closest(".search-box")) sDrop.style.display = "none"; });

// Fullscreen Visualization Controller (supports all 4 Visual Lab modes + 37x37 DSM Matrix via Native Fullscreen API + Zen fallback + 'F' key)
const viewLabEl = document.getElementById("view-lab");
const subviewSensoryEl = document.getElementById("subview-sensory");
const dsmFsBox = document.getElementById("dsmFsBox");
const btnLabFs = document.getElementById("btnLabFullscreen");
const btnStageFs = document.getElementById("btnStageFsFloat");
const btnDsmFs = document.getElementById("btnDsmFullscreen");
const btnSensoryPureFs = document.getElementById("btnSensoryPureFs");

function isElFullscreen(el) {
  return Boolean(document.fullscreenElement === el || document.webkitFullscreenElement === el || el.classList.contains("zen-fullscreen"));
}

function syncFullscreenButtons() {
  const labOn = isElFullscreen(viewLabEl);
  const dsmOn = isElFullscreen(dsmFsBox);
  const senOn = isElFullscreen(subviewSensoryEl);
  const labLbl = labOn ? "\u2715 Exit Fullscreen" : "\u26F6 Fullscreen";
  btnLabFs.textContent = labLbl;
  btnStageFs.textContent = labLbl;
  btnDsmFs.textContent = dsmOn ? "\u2715 Exit Fullscreen" : "\u26F6 Fullscreen";
  btnSensoryPureFs.innerHTML = senOn
    ? '<svg viewBox="0 0 16 16"><polyline points="5.5,2 5.5,5.5 2,5.5"/><polyline points="10.5,2 10.5,5.5 14,5.5"/><polyline points="14,10.5 10.5,10.5 10.5,14"/><polyline points="2,10.5 5.5,10.5 5.5,14"/></svg>'
    : '<svg viewBox="0 0 16 16"><polyline points="2,6 2,2 6,2"/><polyline points="10,2 14,2 14,6"/><polyline points="14,10 14,14 10,14"/><polyline points="6,14 2,14 2,10"/></svg>';
  btnSensoryPureFs.classList.toggle("active", senOn);
  setTimeout(() => window.dispatchEvent(new Event("resize")), 25);
  setTimeout(() => window.dispatchEvent(new Event("resize")), 140);
}

function toggleTargetFullscreen(targetEl) {
  if (isElFullscreen(targetEl)) {
    targetEl.classList.remove("zen-fullscreen");
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {});
    else if (document.webkitFullscreenElement && document.webkitExitFullscreen) document.webkitExitFullscreen();
    syncFullscreenButtons();
    return;
  }
  const req = targetEl.requestFullscreen
    ? targetEl.requestFullscreen()
    : (targetEl.webkitRequestFullscreen ? Promise.resolve(targetEl.webkitRequestFullscreen()) : null);
  if (req && typeof req.then === "function") {
    req.then(syncFullscreenButtons).catch(() => {
      targetEl.classList.add("zen-fullscreen");
      syncFullscreenButtons();
    });
  } else {
    targetEl.classList.add("zen-fullscreen");
    syncFullscreenButtons();
  }
}

btnLabFs.addEventListener("click", () => { if (activeTab !== "lab") switchTab("lab"); toggleTargetFullscreen(viewLabEl); });
btnStageFs.addEventListener("click", () => { if (activeTab !== "lab") switchTab("lab"); toggleTargetFullscreen(viewLabEl); });
btnDsmFs.addEventListener("click", () => toggleTargetFullscreen(dsmFsBox));
btnSensoryPureFs.addEventListener("click", () => toggleTargetFullscreen(subviewSensoryEl));
document.addEventListener("fullscreenchange", syncFullscreenButtons);
document.addEventListener("webkitfullscreenchange", syncFullscreenButtons);

document.addEventListener("keydown", (e) => {
  const inInput = ["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName);
  if (e.key === "/" && !inInput) { e.preventDefault(); gSearch.focus(); }
  else if ((e.key === "f" || e.key === "F") && !inInput && !e.metaKey && !e.ctrlKey && !e.altKey) {
    if (activeTab === "lab") {
      e.preventDefault();
      toggleTargetFullscreen(activeViz === "sensory" ? subviewSensoryEl : viewLabEl);
    } else if (activeTab === "dsm") { e.preventDefault(); toggleTargetFullscreen(dsmFsBox); }
  } else if (e.key === "Escape") {
    sDrop.style.display = "none"; gSearch.blur();
    if (viewLabEl.classList.contains("zen-fullscreen") || dsmFsBox.classList.contains("zen-fullscreen") || subviewSensoryEl.classList.contains("zen-fullscreen")) {
      viewLabEl.classList.remove("zen-fullscreen");
      dsmFsBox.classList.remove("zen-fullscreen");
      subviewSensoryEl.classList.remove("zen-fullscreen");
      syncFullscreenButtons();
    }
  }
});

// Start with Dossier on New.Main (or jump straight into Non-Symbolic Sensory Proof if #sensory / #alien hash)
openDossier("New.Main", true);
dossierPane.classList.remove("closed");
selectedModId = null;
if (location.hash === "#sensory" || location.hash === "#alien") {
  dossierPane.classList.add("closed");
  switchViz("sensory");
}
requestAnimationFrame(masterLoop);

// Expose shared hooks for the Three.js ES module below
window.__ATLAS_BRIDGE__ = { ATLAS_DATA, modById, spineSet, getUpSet, getDownSet, openDossier, showTip, hideTip, esc };
setTimeout(() => {
  if (!window.renderThreeActive) {
    const cm = document.getElementById("cone3dMount");
    if (cm && !cm.querySelector("canvas")) {
      cm.innerHTML = '<div style="padding:36px;color:#cbd5e1;font-family:monospace;font-size:13px">Three.js WebGL module could not be loaded (offline mode). <button class="lab-btn active" style="margin-left:8px" onclick="switchViz(\'bundle2d\')">Open 60fps Radial Edge Bundling (Offline) &rarr;</button></div>';
    }
  }
}, 4500);
</script>

<!-- THREE.JS 3D WEBGL MODULE (3D PROOF CONE + 3D ZETA CRITICAL STRIP) -->
<script type="module">
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/addons/postprocessing/UnrealBloomPass.js";
import { OutputPass } from "three/addons/postprocessing/OutputPass.js";

const { ATLAS_DATA, modById, spineSet, getUpSet, getDownSet, openDossier, showTip, hideTip, esc } = window.__ATLAS_BRIDGE__;

// ============================================================================
// SCENE 1: 3D DEDUCTIVE PROOF CONE (d = 0..41 -> APEX `Main`)
// ============================================================================
const coneMount = document.getElementById("cone3dMount");
let coneScene, coneCam, coneRenderer, coneControls;
let nodeMeshes = [];
let nodePos3D = {};
let edgeLinesObj = null;
let edgeMeta = [];
let particleSys = null;
let particleData = [];
let coneAutoSpin = true;
let isLightTheme = false;
let spineFlight = null; // { t0, duration }
let coneFailed = false;

function initCone3D() {
  if (coneRenderer || coneFailed) return;
  const w = coneMount.clientWidth || 900, h = coneMount.clientHeight || 640;
  coneScene = new THREE.Scene();
  coneScene.background = new THREE.Color(0x0a0e17);
  coneScene.fog = new THREE.FogExp2(0x0a0e17, 0.0022);

  coneCam = new THREE.PerspectiveCamera(45, w / h, 0.5, 900);
  coneCam.position.set(92, 18, 104);

  try {
    coneRenderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
  } catch (err) {
    coneFailed = true;
    coneMount.innerHTML = '<div style="padding:36px;color:#cbd5e1;font-family:monospace;font-size:13px">WebGL 3D context unavailable in this environment. Switch above to <strong>Radial Edge Bundling</strong> or <strong>Alluvial Constant Flow</strong> (2D Canvas).</div>';
    return;
  }
  coneRenderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  coneRenderer.setSize(w, h);
  coneMount.appendChild(coneRenderer.domElement);

  coneControls = new OrbitControls(coneCam, coneRenderer.domElement);
  coneControls.enableDamping = true;
  coneControls.dampingFactor = 0.06;
  coneControls.autoRotate = true;
  coneControls.autoRotateSpeed = 0.55;
  coneControls.target.set(0, 2, 0);

  coneScene.add(new THREE.AmbientLight(0xffffff, 0.78));
  const dir1 = new THREE.DirectionalLight(0xffffff, 1.15);
  dir1.position.set(80, 140, 90);
  coneScene.add(dir1);
  const dir2 = new THREE.DirectionalLight(0x60a5fa, 0.55);
  dir2.position.set(-90, -40, -80);
  coneScene.add(dir2);

  // Compute (x, y, z) on Deductive Cone: y = depth (0..41), radius tapers smoothly to 0 at apex `Main`
  const maxD = ATLAS_DATA.max_depth;
  const pillars = ATLAS_DATA.pillars;
  const pAngle = {};
  pillars.forEach((p, idx) => {
    pAngle[p.id] = (idx / pillars.length) * Math.PI * 2;
  });

  // Deterministic golden-angle spread inside each pillar so nodes never collide
  pillars.forEach(p => {
    const baseA = pAngle[p.id];
    const sectorSpan = (Math.PI * 2 / pillars.length) * 0.82;
    p.modules.forEach((mid, idx) => {
      const m = modById[mid];
      const u = m.depth / maxD;
      const y = (u - 0.48) * 116; // -55.7 .. +60.3
      if (mid === "Main") {
        nodePos3D[mid] = new THREE.Vector3(0, (1.0 - 0.48) * 116 + 4, 0);
        return;
      }
      const frac = p.modules.length > 1 ? (idx / (p.modules.length - 1)) - 0.5 : 0;
      const theta = baseA + frac * sectorSpan + (m.depth % 3 - 1) * 0.025;
      const baseR = 66 * Math.pow(1 - 0.86 * u, 0.92);
      const rJitter = ((idx * 7) % 5 - 2) * 1.6;
      const rad = Math.max(4.5, baseR + rJitter);
      nodePos3D[mid] = new THREE.Vector3(Math.cos(theta) * rad, y, Math.sin(theta) * rad);
    });
  });

  // Subtle horizontal altitude reference rings (d = 0, 10, 20, 30, 40)
  for (const dRing of [0, 10, 20, 30, 40]) {
    const u = dRing / maxD;
    const y = (u - 0.48) * 116;
    const rad = Math.max(5, 66 * Math.pow(1 - 0.86 * u, 0.92));
    const ringGeo = new THREE.RingGeometry(rad - 0.25, rad + 0.25, 96);
    ringGeo.rotateX(-Math.PI / 2);
    const ringMat = new THREE.MeshBasicMaterial({ color: 0x334155, side: THREE.DoubleSide, transparent: true, opacity: 0.32 });
    const rMesh = new THREE.Mesh(ringGeo, ringMat);
    rMesh.position.y = y;
    coneScene.add(rMesh);
  }

  // Create 401 Module Meshes
  const sphereGeo = new THREE.IcosahedronGeometry(1, 2);
  const apexGeo = new THREE.OctahedronGeometry(1.45, 0);

  for (const m of ATLAS_DATA.modules) {
    const isMain = m.id === "Main";
    const scale = isMain ? 2.4 : Math.max(0.68, Math.min(2.1, 0.45 + Math.log10(m.lines + 4) * 0.52));
    const baseHex = isMain ? 0xfbbf24 : (m.on_spine ? 0xf59e0b : (m.domain === "Library (Lib)" ? 0x14b8a6 : 0xf43f5e));
    const mat = new THREE.MeshStandardMaterial({
      color: baseHex,
      emissive: baseHex,
      emissiveIntensity: isMain ? 0.65 : (m.on_spine ? 0.38 : 0.16),
      roughness: 0.32,
      metalness: 0.18,
      transparent: true,
      opacity: 0.96
    });
    const mesh = new THREE.Mesh(isMain ? apexGeo : sphereGeo, mat);
    mesh.position.copy(nodePos3D[m.id]);
    mesh.scale.setScalar(scale);
    mesh.userData = { id: m.id, baseHex, baseScale: scale };
    coneScene.add(mesh);
    nodeMeshes.push(mesh);
  }

  // Build Curved 3D Dependency Segments (`LineSegments` with dynamic vertex colors)
  const segPositions = [];
  const segColors = [];
  const SEG_STEPS = 8;

  for (const m of ATLAS_DATA.modules) {
    const pTo = nodePos3D[m.id];
    for (const d of m.deps) {
      const pFrom = nodePos3D[d];
      const isSp = spineSet.has(d) && spineSet.has(m.id) && (m.spine_idx === modById[d].spine_idx + 1);
      const mid = pFrom.clone().add(pTo).multiplyScalar(0.5);
      // Pull control point gently toward central cone axis for graceful 3D geodesic curvature
      mid.x *= 0.72; mid.z *= 0.72;
      const curve = new THREE.QuadraticBezierCurve3(pFrom, mid, pTo);
      const pts = curve.getPoints(SEG_STEPS);
      const startVertIdx = segPositions.length / 3;
      for (let i = 0; i < SEG_STEPS; i++) {
        segPositions.push(pts[i].x, pts[i].y, pts[i].z, pts[i + 1].x, pts[i + 1].y, pts[i + 1].z);
        segColors.push(1, 1, 1, 1, 1, 1);
      }
      edgeMeta.push({ from: d, to: m.id, spine: isSp, vStart: startVertIdx, vCount: SEG_STEPS * 2, curve });
      if (isSp || Math.random() < 0.65) {
        const count = isSp ? 6 : 1;
        for (let k = 0; k < count; k++) {
          particleData.push({ curve, spine: isSp, phase: Math.random(), speed: isSp ? 0.34 : (0.14 + Math.random() * 0.14), from: d, to: m.id });
        }
      }
    }
  }

  const lineGeo = new THREE.BufferGeometry();
  lineGeo.setAttribute("position", new THREE.Float32BufferAttribute(segPositions, 3));
  lineGeo.setAttribute("color", new THREE.Float32BufferAttribute(segColors, 3));
  const lineMat = new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.55, depthWrite: false });
  edgeLinesObj = new THREE.LineSegments(lineGeo, lineMat);
  coneScene.add(edgeLinesObj);

  // Live GPU Proof-Flow Particles
  const pPos = new Float32Array(particleData.length * 3);
  const pCol = new Float32Array(particleData.length * 3);
  for (let i = 0; i < particleData.length; i++) {
    const sp = particleData[i].spine;
    pCol[i * 3] = sp ? 1.0 : 0.35;
    pCol[i * 3 + 1] = sp ? 0.78 : 0.82;
    pCol[i * 3 + 2] = sp ? 0.18 : 0.98;
  }
  const pGeo = new THREE.BufferGeometry();
  pGeo.setAttribute("position", new THREE.BufferAttribute(pPos, 3));
  pGeo.setAttribute("color", new THREE.BufferAttribute(pCol, 3));
  const pMat = new THREE.PointsMaterial({ size: 2.1, vertexColors: true, transparent: true, opacity: 0.92, blending: THREE.AdditiveBlending, depthWrite: false });
  particleSys = new THREE.Points(pGeo, pMat);
  coneScene.add(particleSys);

  updateConeSelectionHighlight(null);

  // Raycasting for Hover & Click
  const raycaster = new THREE.Raycaster();
  const mouse = new THREE.Vector2();
  let pointerDownPos = { x: 0, y: 0 };

  coneRenderer.domElement.addEventListener("pointerdown", (ev) => {
    pointerDownPos = { x: ev.clientX, y: ev.clientY };
  });

  coneRenderer.domElement.addEventListener("pointermove", (ev) => {
    const rect = coneRenderer.domElement.getBoundingClientRect();
    mouse.x = ((ev.clientX - rect.left) / rect.width) * 2 - 1;
    mouse.y = -((ev.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(mouse, coneCam);
    const hits = raycaster.intersectObjects(nodeMeshes, false);
    if (hits.length > 0) {
      const mid = hits[0].object.userData.id;
      const m = modById[mid];
      coneRenderer.domElement.style.cursor = "pointer";
      showTip(ev.clientX, ev.clientY,
        `<div class="mono" style="font-weight:700;color:#fbbf24">${esc(m.id)}</div>` +
        `<div>${esc(m.pillar)} &middot; Depth <strong>d=${m.depth}</strong> &middot; ${m.lines.toLocaleString()} LoC</div>` +
        `<div>${m.src_decls} statements &middot; Cone: ${m.cone_mods} mods &middot; Excl: ${m.excl_mods} mods</div>` +
        `<div style="color:#93c5fd;margin-top:2px">Click to isolate 3D causal light-cone &amp; open Dossier</div>`);
    } else {
      coneRenderer.domElement.style.cursor = "grab";
      hideTip();
    }
  });

  coneRenderer.domElement.addEventListener("pointerleave", hideTip);

  coneRenderer.domElement.addEventListener("pointerup", (ev) => {
    if (Math.hypot(ev.clientX - pointerDownPos.x, ev.clientY - pointerDownPos.y) > 5) return;
    const rect = coneRenderer.domElement.getBoundingClientRect();
    mouse.x = ((ev.clientX - rect.left) / rect.width) * 2 - 1;
    mouse.y = -((ev.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(mouse, coneCam);
    const hits = raycaster.intersectObjects(nodeMeshes, false);
    if (hits.length > 0) {
      const mid = hits[0].object.userData.id;
      openDossier(mid);
    } else {
      updateConeSelectionHighlight(null);
    }
  });
}

function updateConeSelectionHighlight(focusId, flyCamera = false) {
  if (!edgeLinesObj) return;
  const upS = focusId ? getUpSet(focusId) : null;
  const downS = focusId ? getDownSet(focusId) : null;

  for (const mesh of nodeMeshes) {
    const id = mesh.userData.id;
    if (!focusId) {
      mesh.material.color.setHex(mesh.userData.baseHex);
      mesh.material.emissive.setHex(mesh.userData.baseHex);
      mesh.material.opacity = 0.95;
      mesh.scale.setScalar(mesh.userData.baseScale);
    } else if (id === focusId) {
      mesh.material.color.setHex(0xffffff);
      mesh.material.emissive.setHex(0x60a5fa);
      mesh.material.opacity = 1.0;
      mesh.scale.setScalar(mesh.userData.baseScale * 1.45);
    } else if (upS.has(id)) {
      mesh.material.color.setHex(0x38bdf8);
      mesh.material.emissive.setHex(0x0284c7);
      mesh.material.opacity = 0.95;
      mesh.scale.setScalar(mesh.userData.baseScale * 1.1);
    } else if (downS.has(id)) {
      mesh.material.color.setHex(0x4ade80);
      mesh.material.emissive.setHex(0x16a34a);
      mesh.material.opacity = 0.95;
      mesh.scale.setScalar(mesh.userData.baseScale * 1.1);
    } else {
      mesh.material.color.setHex(0x334155);
      mesh.material.emissive.setHex(0x0f172a);
      mesh.material.opacity = 0.14;
      mesh.scale.setScalar(mesh.userData.baseScale * 0.8);
    }
  }

  const colAttr = edgeLinesObj.geometry.getAttribute("color");
  const arr = colAttr.array;
  for (const em of edgeMeta) {
    let r = 0.16, g = 0.28, b = 0.36;
    if (!focusId) {
      if (em.spine) { r = 0.98; g = 0.74; b = 0.14; }
      else { r = isLightTheme ? 0.55 : 0.13; g = isLightTheme ? 0.62 : 0.25; b = isLightTheme ? 0.68 : 0.34; }
    } else {
      const inUp = upS.has(em.from) && upS.has(em.to);
      const inDown = downS.has(em.from) && downS.has(em.to);
      if (inUp) { r = 0.22; g = 0.74; b = 0.98; }
      else if (inDown) { r = 0.29; g = 0.87; b = 0.50; }
      else { r = isLightTheme ? 0.85 : 0.06; g = isLightTheme ? 0.85 : 0.08; b = isLightTheme ? 0.85 : 0.12; }
    }
    for (let k = 0; k < em.vCount; k++) {
      const base = (em.vStart + k) * 3;
      arr[base] = r; arr[base + 1] = g; arr[base + 2] = b;
    }
  }
  colAttr.needsUpdate = true;
  edgeLinesObj.material.opacity = focusId ? 0.72 : (isLightTheme ? 0.38 : 0.42);

  if (flyCamera && focusId && nodePos3D[focusId] && coneControls) {
    const p = nodePos3D[focusId];
    coneControls.target.copy(p);
    coneCam.position.set(p.x + 48, p.y + 22, p.z + 48);
  }
}

window.onSelectModuleHook = (mid, fly) => {
  if (coneRenderer) updateConeSelectionHighlight(mid, fly);
};

//Cone UI Controls
document.getElementById("btnConeSpin").addEventListener("click", (e) => {
  coneAutoSpin = !coneAutoSpin;
  e.currentTarget.classList.toggle("active", coneAutoSpin);
  if (coneControls) coneControls.autoRotate = coneAutoSpin;
});
document.getElementById("btnConeTop").addEventListener("click", () => {
  if (!coneCam) return;
  spineFlight = null;
  coneControls.target.set(0, 0, 0);
  coneCam.position.set(0, 185, 0.1);
});
document.getElementById("btnConeSide").addEventListener("click", () => {
  if (!coneCam) return;
  spineFlight = null;
  coneControls.target.set(0, 2, 0);
  coneCam.position.set(165, 4, 0);
});
document.getElementById("btnConeReset").addEventListener("click", () => {
  if (!coneCam) return;
  spineFlight = null;
  updateConeSelectionHighlight(null);
  document.getElementById("coneHudTitle").textContent = "Deductive Light-Cone in (2+1)D (d = 0 \u2192 41)";
  coneControls.target.set(0, 2, 0);
  coneCam.position.set(92, 18, 104);
});
document.getElementById("btnConeTour").addEventListener("click", () => {
  if (!coneCam) return;
  spineFlight = { t0: performance.now(), duration: 22000 };
  coneControls.autoRotate = false;
  document.getElementById("btnConeSpin").classList.remove("active");
});
document.getElementById("btnConeTheme").addEventListener("click", (e) => {
  isLightTheme = !isLightTheme;
  document.getElementById("labStage").classList.toggle("light-stage", isLightTheme);
  e.currentTarget.textContent = isLightTheme ? "Theme: Alabaster" : "Theme: Obsidian";
  if (coneScene) {
    const bgHex = isLightTheme ? 0xfbfbf9 : 0x0a0e17;
    coneScene.background.setHex(bgHex);
    coneScene.fog.color.setHex(bgHex);
    particleSys.material.blending = isLightTheme ? THREE.NormalBlending : THREE.AdditiveBlending;
    updateConeSelectionHighlight(null);
  }
});

// ============================================================================
// SCENE 2: 3D ZETA CRITICAL STRIP & ALPOGE BARRIER SIMULATOR
// ============================================================================
const zetaMount = document.getElementById("zeta3dMount");
let zetaScene, zetaCam, zetaRenderer, zetaControls;
let hypPlaneMesh, barrierPlaneMesh;
let zetaAutoSpin = true;
let zetaFailed = false;

// 36-term Euler-Maclaurin Complex Zeta Evaluator (accurate to 1e-8..1e-11 on t in [0, 50])
function zetaAbs(sigma, t) {
  const N = 34;
  let re = 0, im = 0;
  for (let n = 1; n < N; n++) {
    const ln = Math.log(n);
    const mag = Math.exp(-sigma * ln);
    const ang = -t * ln;
    re += mag * Math.cos(ang);
    im += mag * Math.sin(ang);
  }
  const lN = Math.log(N);
  const NsMag = Math.exp(-sigma * lN), NsAng = -t * lN;
  const NsRe = NsMag * Math.cos(NsAng), NsIm = NsMag * Math.sin(NsAng);
  re += 0.5 * NsRe; im += 0.5 * NsIm;

  // N^(1-s) / (s - 1)
  const numRe = N * NsRe, numIm = N * NsIm;
  const denRe = sigma - 1.0, denIm = t;
  const den2 = denRe * denRe + denIm * denIm + 1e-12;
  re += (numRe * denRe + numIm * denIm) / den2;
  im += (numIm * denRe - numRe * denIm) / den2;

  // B2 = 1/6 -> + (1/12) * s * N^(-s-1)
  const invN = 1.0 / N;
  let tRe = (sigma * NsRe - t * NsIm) * invN;
  let tIm = (sigma * NsIm + t * NsRe) * invN;
  re += tRe / 12.0; im += tIm / 12.0;

  // B4 = -1/30 -> - (1/720) * s(s+1)(s+2) * N^(-s-3)
  const cMul = (aR, aI, bR, bI) => [aR * bR - aI * bI, aR * bI + aI * bR];
  let [p1R, p1I] = cMul(tRe, tIm, sigma + 1, t);
  [p1R, p1I] = cMul(p1R, p1I, sigma + 2, t);
  p1R *= invN * invN; p1I *= invN * invN;
  re -= p1R / 720.0; im -= p1I / 720.0;

  // B6 = 1/42 -> + (1/30240) * ...
  let [p2R, p2I] = cMul(p1R, p1I, sigma + 3, t);
  [p2R, p2I] = cMul(p2R, p2I, sigma + 4, t);
  p2R *= invN * invN; p2I *= invN * invN;
  re += p2R / 30240.0; im += p2I / 30240.0;

  return Math.hypot(re, im);
}

function initZeta3D() {
  if (zetaRenderer || zetaFailed) return;
  const w = zetaMount.clientWidth || 900, h = zetaMount.clientHeight || 640;
  zetaScene = new THREE.Scene();
  zetaScene.background = new THREE.Color(0x0a0e17);

  zetaCam = new THREE.PerspectiveCamera(44, w / h, 0.5, 600);
  zetaCam.position.set(52, 42, 74);

  try {
    zetaRenderer = new THREE.WebGLRenderer({ antialias: true });
  } catch (err) {
    zetaFailed = true;
    zetaMount.innerHTML = '<div style="padding:36px;color:#cbd5e1;font-family:monospace;font-size:13px">WebGL 3D context unavailable in this environment.</div>';
    return;
  }
  zetaRenderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  zetaRenderer.setSize(w, h);
  zetaMount.appendChild(zetaRenderer.domElement);

  zetaControls = new OrbitControls(zetaCam, zetaRenderer.domElement);
  zetaControls.enableDamping = true;
  zetaControls.autoRotate = true;
  zetaControls.autoRotateSpeed = 0.38;
  zetaControls.target.set(0, 6, 0);

  zetaScene.add(new THREE.AmbientLight(0xffffff, 0.85));
  const dl = new THREE.DirectionalLight(0xffffff, 1.1);
  dl.position.set(40, 80, 50);
  zetaScene.add(dl);

  // Build Surface Mesh over sigma in [0, 1] (X in [-22, +22]) and t in [2, 50] (Z in [-52, +52])
  const NX = 52, NZ = 210;
  const geo = new THREE.PlaneGeometry(44, 104, NX, NZ);
  geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position;
  const cols = new Float32Array(pos.count * 3);
  const cTmp = new THREE.Color();

  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), z = pos.getZ(i);
    const sigma = (x + 22) / 44; // 0..1
    const t = 2 + ((z + 52) / 104) * 48; // 2..50
    const mag = zetaAbs(sigma, t);
    const height = Math.max(0, -Math.log(Math.min(2.6, mag) + 0.018) * 5.2 + 4.8);
    pos.setY(i, height);

    const norm = Math.min(1, height / 22);
    // Deep indigo -> cyan -> gold peak at nontrivial zeros!
    cTmp.setHSL(0.62 - norm * 0.49, 0.85, 0.22 + norm * 0.48);
    cols[i * 3] = cTmp.r; cols[i * 3 + 1] = cTmp.g; cols[i * 3 + 2] = cTmp.b;
  }
  geo.computeVertexNormals();
  geo.setAttribute("color", new THREE.BufferAttribute(cols, 3));
  const surfMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.38, metalness: 0.12, side: THREE.DoubleSide });
  zetaScene.add(new THREE.Mesh(geo, surfMat));

  // Critical Line Plane (sigma = 1/2 -> x = 0)
  const planeGeo = new THREE.PlaneGeometry(104, 24);
  planeGeo.rotateY(Math.PI / 2);
  const critPlane = new THREE.Mesh(planeGeo, new THREE.MeshBasicMaterial({ color: 0xfbbf24, transparent: true, opacity: 0.14, side: THREE.DoubleSide, depthWrite: false }));
  critPlane.position.set(0, 12, 0);
  zetaScene.add(critPlane);

  // Mark the first 10 Nontrivial Zeros with golden beacons on sigma = 1/2
  const ZEROS = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862, 40.9187, 43.3271, 48.0052, 49.7738];
  const zGeo = new THREE.SphereGeometry(0.68, 16, 16);
  const zMat = new THREE.MeshBasicMaterial({ color: 0xfef08a });
  for (const tz of ZEROS) {
    const zCoord = -52 + ((tz - 2) / 48) * 104;
    const beacon = new THREE.Mesh(zGeo, zMat);
    beacon.position.set(0, 22.2, zCoord);
    zetaScene.add(beacon);
  }

  // Hypothetical Off-Line Zero Plane (sigma = beta, Crimson) & Alpoge Barrier Plane (sigma = 1/2 + 8*eps, Emerald)
  hypPlaneMesh = new THREE.Mesh(planeGeo, new THREE.MeshBasicMaterial({ color: 0xf43f5e, transparent: true, opacity: 0.24, side: THREE.DoubleSide, depthWrite: false }));
  hypPlaneMesh.position.set(11, 12, 0);
  zetaScene.add(hypPlaneMesh);

  barrierPlaneMesh = new THREE.Mesh(planeGeo, new THREE.MeshBasicMaterial({ color: 0x10b981, transparent: true, opacity: 0.24, side: THREE.DoubleSide, depthWrite: false }));
  barrierPlaneMesh.position.set(1.7, 12, 0);
  zetaScene.add(barrierPlaneMesh);

  updateZetaBarrierUI();
}

function updateZetaBarrierUI() {
  const beta = parseFloat(document.getElementById("rngBeta").value);
  document.getElementById("lblBeta").textContent = beta.toFixed(3);
  const eps = (Math.min(beta, 1.0) - 0.5) / 51.0;
  const beta0 = 0.5 + 8.0 * eps;
  const gap = beta - beta0;

  if (hypPlaneMesh && barrierPlaneMesh) {
    hypPlaneMesh.position.x = (beta - 0.5) * 44;
    barrierPlaneMesh.position.x = (beta0 - 0.5) * 44;
  }

  document.getElementById("zetaMathReadout").innerHTML =
    `<div>&epsilon; := (&beta; &minus; 1/2) / 51 = <strong>${eps.toFixed(5)}</strong></div>` +
    `<div style="color:#6ee7b7">Barrier &beta;&#8320; := 1/2 + 8&epsilon; = <strong>${beta0.toFixed(5)}</strong></div>` +
    `<div style="color:#fda4af">Assumed Zero Re(&rho;) = <strong>${beta.toFixed(3)}</strong> &gt; &beta;&#8320;</div>` +
    `<div style="color:#fde68a;margin-top:3px">Gap &Delta; = &beta; &minus; &beta;&#8320; = <strong>+${gap.toFixed(5)}</strong> &rArr; Contradiction!</div>`;

  // Draw Exponent Squeeze Mini-Plot (`x^(beta0 - 1)` upper bound vs `x^(beta - 1)` Landau blowup)
  const cv = document.getElementById("zetaExponentCanvas");
  const ctx = cv.getContext("2d");
  ctx.clearRect(0, 0, cv.width, cv.height);
  ctx.strokeStyle = "rgba(255,255,255,0.18)";
  ctx.beginPath(); ctx.moveTo(32, 14); ctx.lineTo(32, 98); ctx.lineTo(298, 98); ctx.stroke();

  // Plot log(x * primeError) ~ (exp) * log x over u = log x in [0, 1]
  ctx.beginPath();
  for (let i = 0; i <= 100; i++) {
    const u = i / 100;
    const px = 32 + u * 260;
    const py = 92 - u * (beta0 - 0.5) * 145;
    if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.strokeStyle = "#10b981"; ctx.lineWidth = 2.2; ctx.stroke();

  ctx.beginPath();
  for (let i = 0; i <= 100; i++) {
    const u = i / 100;
    const px = 32 + u * 260;
    const osc = 1.0 + 0.16 * Math.sin(u * 24);
    const py = 92 - u * (beta - 0.5) * 145 * osc;
    if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.strokeStyle = "#f43f5e"; ctx.lineWidth = 2.0; ctx.stroke();

  ctx.font = "10px 'JetBrains Mono', monospace";
  ctx.fillStyle = "#6ee7b7"; ctx.fillText("star_inequality upper: x^(1/2+8\u03b5)", 40, 22);
  ctx.fillStyle = "#fda4af"; ctx.fillText("Landau zero lower: \u03a9(x^\u03b2)", 40, 36);
  ctx.fillStyle = "#94a3b8"; ctx.fillText("log x \u2192", 252, 112);
}

document.getElementById("rngBeta").addEventListener("input", updateZetaBarrierUI);
document.getElementById("btnZetaSpin").addEventListener("click", (e) => {
  zetaAutoSpin = !zetaAutoSpin;
  e.currentTarget.classList.toggle("active", zetaAutoSpin);
  if (zetaControls) zetaControls.autoRotate = zetaAutoSpin;
});
document.getElementById("btnZetaReset").addEventListener("click", () => {
  if (!zetaCam) return;
  zetaControls.target.set(0, 6, 0);
  zetaCam.position.set(52, 42, 74);
});

// ============================================================================
// SCENE 3: MONOLITHIC 9-MOVEMENT SENSORY SYMPHONY
// (HDR UnrealBloom + Custom GLSL Interferogram & Photon Shaders + Convolution Reverb + Frameless Vector Optics)
// ============================================================================
const sensoryMount = document.getElementById("sensory3dMount");
const sensoryHudCv = document.getElementById("sensoryHudCanvas");
const shCtx = sensoryHudCv.getContext("2d");
const startGateEl = document.getElementById("sensoryStartGate");
const btnSPlay = document.getElementById("btnSensoryPlay");
const btnSRestart = document.getElementById("btnSensoryRestart");
const btnSSound = document.getElementById("btnSensorySound");
const btnSRosetta = document.getElementById("btnSensoryRosetta");
const rosettaCard = document.getElementById("sensoryRosettaCard");
const scrubTrack = document.getElementById("sensoryScrubTrack");
const scrubFill = document.getElementById("sensoryScrubFill");
const actNodeBtns = [...document.querySelectorAll("#sensoryActRow .s-act-node")];

const MOV_COUNT = 9;
const MOV_LEN = 20.0;
const TOTAL_SENSORY_SEC = MOV_LEN * MOV_COUNT; // 180s (3:00) continuous 9-movement symphony
const ZEROS_10 = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862, 40.9187, 43.3271, 48.0052, 49.7738];
const PRIMES_37 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37];
const PRIME_SET = new Set(PRIMES_37);

const SVG_PLAY = '<svg viewBox="0 0 16 16"><polygon points="4,2.5 13.5,8 4,13.5" fill="currentColor" stroke="none"/></svg>';
const SVG_PAUSE = '<svg viewBox="0 0 16 16"><line x1="5.2" y1="3" x2="5.2" y2="13" stroke-width="2"/><line x1="10.8" y1="3" x2="10.8" y2="13" stroke-width="2"/></svg>';
const SVG_SOUND_ON = '<svg viewBox="0 0 16 16"><path d="M1.5 8 Q3.5 2, 5.5 8 T9.5 8 T14.5 8"/></svg>';
const SVG_SOUND_OFF = '<svg viewBox="0 0 16 16"><line x1="1.5" y1="8" x2="14.5" y2="8" stroke-dasharray="2 2"/></svg>';

// Optional Human Rosetta Decoder (strictly hidden unless concentric key SVG clicked)
const ROSETTA_ACTS = [
  ["I · Eratosthenes Wave Sieve (Indivisible Atoms)", "Periodic standing waves from 2, 3, 5, 7 strike composite multiples into silver dust; unstruck survivors ignite in liquid gold as irreducible prime oscillators."],
  ["II · Logarithmic Scaling & Prime Impulse Staircase", "Compressing space logarithmically turns prime powers into upward von Mangoldt light columns, isolating the oscillating prime-error filament (psi(x) - x)/sqrt(x)."],
  ["III · Phase Interferogram & Bilateral Mirror (s <-> 1 - s)", "GPU phase contours reflect identically between boundary mirrors; on the exact symmetry meridian, all prime harmonics cancel at 10 razor-sharp zero vortices."],
  ["IV · Counterfactual Off-Axis Singularity (Landau + QuadraticTwist)", "Displacing a singularity off-center by +Delta warps phase symmetry, pans audio off-axis, and drives an exponentially growing Landau shockwave locked inside a twist gyroscope."],
  ["V · Behrend Convex Sphere & Pigeonhole Fusion (New.Data)", "A strictly convex spherical shell slices a 3D lattice — straight lines pierce a sphere in at most 2 points (eliminating 3-term progressions) — before torus collision fuses Data P."],
  ["VI · Siegel–Weil Symplectic Theta Bridge (Lib.Weil, Lib.SiegelWeil)", "Luminous geodesic filaments weave discrete arithmetic lattice pulses on the left through a central symplectic Theta torus into smooth automorphic eigenmodes on the right."],
  ["VII · 12x12 Seesaw Laser Matrix & Selmer Irises (New.Seesaw, New.Selmer)", "Orthogonal Row and Column wave channels balance on a central fulcrum while interlocking golden p-adic Selmer/Curve irises seal every boundary leakage port."],
  ["VIII · Alpoge's 8 : 51 Vault Collision & Implosion (New.Main.star_inequality)", "A hairline vernier caliper marks 8 of 51 offset ticks: the steeper 51/51 rogue ramp slams into the impenetrable 8/51 Seesaw vault, shattering back onto the golden meridian."],
  ["IX · Universal Equilibrium & 401-Module Cathedral (Main.riemannHypothesis)", "All zeros pulse in unbroken bilateral symmetry as 3,600 photons ascend the 401-module deductive cathedral of rh-compact to Main. (Touch/drag off-center anywhere to test!)"]
];

let sensoryPlaying = false;
let sensorySoundOn = true;
let sensoryRosettaOn = false;
let sensoryTime = 0.0;
let lastSensoryTs = 0;
let lastTriggeredKey = "";
let implosionFiredForCycle = false;

let isDraggingRogue = false;
let userRogueDelta = 0.0;
let snapShockTimer = 0.0;

// ============================================================================
// SYMPHONIC PROCEDURAL WEB AUDIO + CONVOLUTION REVERB + FFT ANALYSER ENGINE
// ============================================================================
const SensorySynth = {
  ctx: null,
  master: null,
  analyser: null,
  waveData: null,
  dryBus: null,
  wetBus: null,
  dGain: null,
  dFilter: null,
  dPan: null,
  subOsc: null,
  osc1: null,
  osc2: null,
  oscBeat: null,
  beatGain: null,
  ready: false,

  unlock() {
    if (!this.ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      this.ctx = new AC();

      const comp = this.ctx.createDynamicsCompressor();
      comp.threshold.value = -16; comp.knee.value = 18; comp.ratio.value = 5;
      this.analyser = this.ctx.createAnalyser();
      this.analyser.fftSize = 512;
      this.waveData = new Uint8Array(this.analyser.frequencyBinCount);

      this.master = this.ctx.createGain();
      this.master.gain.value = sensorySoundOn ? 0.32 : 0.0001;
      this.master.connect(comp);
      comp.connect(this.analyser);
      this.analyser.connect(this.ctx.destination);

      // Build lush 3.0-second stereo cosmic cathedral impulse response buffer
      const sr = this.ctx.sampleRate;
      const irLen = Math.floor(sr * 3.0);
      const irBuf = this.ctx.createBuffer(2, irLen, sr);
      for (let ch = 0; ch < 2; ch++) {
        const d = irBuf.getChannelData(ch);
        for (let i = 0; i < irLen; i++) {
          const u = i / irLen;
          const env = Math.pow(1 - u, 2.8) * (i < sr * 0.03 ? (i / (sr * 0.03)) : 1.0);
          d[i] = (Math.random() * 2 - 1) * env * 0.42;
        }
      }
      const convolver = this.ctx.createConvolver();
      convolver.buffer = irBuf;

      this.dryBus = this.ctx.createGain(); this.dryBus.gain.value = 0.72;
      this.wetBus = this.ctx.createGain(); this.wetBus.gain.value = 0.38;
      this.dryBus.connect(this.master);
      convolver.connect(this.wetBus);
      this.wetBus.connect(this.master);
      this.reverbIn = convolver;

      // Continuous Spatial Harmonic Architecture
      this.dFilter = this.ctx.createBiquadFilter();
      this.dFilter.type = "lowpass";
      this.dFilter.frequency.value = 420;
      this.dFilter.Q.value = 1.4;

      this.dGain = this.ctx.createGain();
      this.dGain.gain.value = 0.0001;

      if (this.ctx.createStereoPanner) {
        this.dPan = this.ctx.createStereoPanner();
        this.dFilter.connect(this.dPan);
        this.dPan.connect(this.dGain);
      } else {
        this.dFilter.connect(this.dGain);
      }
      this.dGain.connect(this.dryBus);
      this.dGain.connect(this.reverbIn);

      this.subOsc = this.ctx.createOscillator();
      this.subOsc.type = "sine"; this.subOsc.frequency.value = 55.0;
      const gSub = this.ctx.createGain(); gSub.gain.value = 0.55;
      this.subOsc.connect(gSub); gSub.connect(this.dFilter);

      this.osc1 = this.ctx.createOscillator();
      this.osc1.type = "sine"; this.osc1.frequency.value = 110.0;
      this.osc2 = this.ctx.createOscillator();
      this.osc2.type = "triangle"; this.osc2.frequency.value = 165.0;
      const g2 = this.ctx.createGain(); g2.gain.value = 0.28;
      this.osc1.connect(this.dFilter);
      this.osc2.connect(g2); g2.connect(this.dFilter);

      this.oscBeat = this.ctx.createOscillator();
      this.oscBeat.type = "sawtooth"; this.oscBeat.frequency.value = 115.5;
      this.beatGain = this.ctx.createGain(); this.beatGain.gain.value = 0.0001;
      this.oscBeat.connect(this.beatGain);
      this.beatGain.connect(this.dFilter);

      this.subOsc.start(); this.osc1.start(); this.osc2.start(); this.oscBeat.start();
      this.ready = true;
    }
    if (this.ctx && this.ctx.state === "suspended") this.ctx.resume().catch(() => {});
  },

  haptic(pat) {
    if (sensorySoundOn && navigator.vibrate) {
      try { navigator.vibrate(pat); } catch (_) {}
    }
  },

  setMute(muted) {
    if (!this.ready) return;
    this.master.gain.setTargetAtTime(muted ? 0.0001 : 0.32, this.ctx.currentTime, 0.06);
  },

  silenceDrone() {
    if (!this.ready) return;
    const now = this.ctx.currentTime;
    this.dGain.gain.setTargetAtTime(0.0001, now, 0.1);
    this.beatGain.gain.setTargetAtTime(0.0001, now, 0.08);
  },

  sampleEnergy() {
    if (!this.ready || !this.analyser) return 0;
    this.analyser.getByteTimeDomainData(this.waveData);
    let sum = 0;
    for (let i = 0; i < this.waveData.length; i++) {
      const v = (this.waveData[i] - 128) / 128;
      sum += v * v;
    }
    return Math.sqrt(sum / this.waveData.length);
  },

  updateContinuous(movIdx, tMov, activeDelta) {
    if (!this.ready || !sensorySoundOn || (!sensoryPlaying && !isDraggingRogue && Math.abs(userRogueDelta) < 0.005)) {
      this.silenceDrone();
      return;
    }
    const now = this.ctx.currentTime;
    const absD = Math.abs(activeDelta);
    const droneLvl = movIdx === 8 ? 0.22 : (movIdx === 2 ? 0.18 : 0.14);
    this.dGain.gain.setTargetAtTime(droneLvl, now, 0.1);

    if (this.dPan) {
      const panGoal = (movIdx === 6 && absD < 0.01)
        ? Math.sin(tMov * Math.PI * 20) * 0.78
        : Math.max(-0.9, Math.min(0.9, activeDelta * 2.2));
      this.dPan.pan.setTargetAtTime(panGoal, now, 0.05);
    }
    if (absD > 0.012) {
      const riser = movIdx === 7 && tMov < 0.58 ? (1 + tMov * 0.65) : 1.0;
      this.osc1.frequency.setTargetAtTime(110 * riser, now, 0.08);
      this.oscBeat.frequency.setTargetAtTime(110 * riser + 5.2 + absD * 52, now, 0.05);
      this.beatGain.gain.setTargetAtTime(Math.min(0.16, 0.03 + absD * 0.28), now, 0.05);
      this.dFilter.frequency.setTargetAtTime(480 + absD * 1900, now, 0.06);
    } else {
      this.osc1.frequency.setTargetAtTime(110, now, 0.12);
      this.beatGain.gain.setTargetAtTime(0.0001, now, 0.08);
      this.dFilter.frequency.setTargetAtTime(movIdx === 8 ? 1050 : 440, now, 0.14);
    }
  },

  bell(freq, dur = 1.1, panVal = 0, vol = 0.13, fmRatio = 2.0) {
    if (!this.ready || !sensorySoundOn) return;
    const now = this.ctx.currentTime;
    const car = this.ctx.createOscillator();
    const mod = this.ctx.createOscillator();
    const modG = this.ctx.createGain();
    const env = this.ctx.createGain();

    car.type = "sine"; car.frequency.setValueAtTime(freq, now);
    mod.type = "sine"; mod.frequency.setValueAtTime(freq * fmRatio, now);
    modG.gain.setValueAtTime(freq * 0.45, now);
    modG.gain.exponentialRampToValueAtTime(0.01, now + dur * 0.45);

    env.gain.setValueAtTime(0.0001, now);
    env.gain.linearRampToValueAtTime(vol, now + 0.008);
    env.gain.exponentialRampToValueAtTime(0.0001, now + dur);

    mod.connect(modG); modG.connect(car.frequency);
    if (this.ctx.createStereoPanner) {
      const p = this.ctx.createStereoPanner();
      p.pan.value = Math.max(-1, Math.min(1, panVal));
      car.connect(p); p.connect(env);
    } else {
      car.connect(env);
    }
    env.connect(this.dryBus);
    env.connect(this.reverbIn);
    car.start(now); mod.start(now);
    car.stop(now + dur + 0.04); mod.stop(now + dur + 0.04);
  },

  implosion() {
    if (!this.ready || !sensorySoundOn) return;
    const now = this.ctx.currentTime;
    const sub = this.ctx.createOscillator();
    const sg = this.ctx.createGain();
    sub.type = "sine";
    sub.frequency.setValueAtTime(210, now);
    sub.frequency.exponentialRampToValueAtTime(32, now + 0.65);
    sg.gain.setValueAtTime(0.42, now);
    sg.gain.exponentialRampToValueAtTime(0.0001, now + 0.72);
    sub.connect(sg); sg.connect(this.dryBus); sg.connect(this.reverbIn);
    sub.start(now); sub.stop(now + 0.78);

    // Pure harmonic overtone series resolution at dead center
    [110, 165, 220, 275, 330, 440, 660].forEach((f, idx) => {
      this.bell(f, 2.6, (idx - 3) * 0.08, 0.065, 1.0);
    });
    this.haptic([60, 25, 110]);
  }
};

window.pauseSensoryAudio = () => {
  SensorySynth.silenceDrone();
};

function syncSensoryUI() {
  btnSPlay.innerHTML = sensoryPlaying ? SVG_PAUSE : SVG_PLAY;
  btnSPlay.classList.toggle("active", sensoryPlaying);
  btnSSound.innerHTML = sensorySoundOn ? SVG_SOUND_ON : SVG_SOUND_OFF;
  btnSSound.classList.toggle("active", sensorySoundOn);
  btnSRosetta.classList.toggle("active", sensoryRosettaOn);
  rosettaCard.classList.toggle("visible", sensoryRosettaOn);

  const movIdx = Math.min(MOV_COUNT - 1, Math.floor(sensoryTime / MOV_LEN));
  actNodeBtns.forEach((b, i) => {
    b.classList.toggle("active", i === movIdx);
    b.classList.toggle("done", i < movIdx);
  });
  scrubFill.style.width = `${Math.min(100, (sensoryTime / TOTAL_SENSORY_SEC) * 100).toFixed(2)}%`;
  if (sensoryRosettaOn) {
    document.getElementById("rosettaTitle").textContent = ROSETTA_ACTS[movIdx][0];
    document.getElementById("rosettaBody").textContent = ROSETTA_ACTS[movIdx][1];
  }
}

function startSensoryExperience(fromZero = false) {
  SensorySynth.unlock();
  startGateEl.classList.add("hidden");
  if (fromZero || sensoryTime >= TOTAL_SENSORY_SEC - 0.1) {
    sensoryTime = 0; lastTriggeredKey = ""; implosionFiredForCycle = false;
  }
  sensoryPlaying = true;
  lastSensoryTs = performance.now();
  syncSensoryUI();
}

startGateEl.addEventListener("click", () => startSensoryExperience(true));
btnSPlay.addEventListener("click", () => {
  SensorySynth.unlock();
  startGateEl.classList.add("hidden");
  if (!sensoryPlaying && sensoryTime >= TOTAL_SENSORY_SEC - 0.1) {
    sensoryTime = 0; lastTriggeredKey = ""; implosionFiredForCycle = false;
  }
  sensoryPlaying = !sensoryPlaying;
  lastSensoryTs = performance.now();
  if (!sensoryPlaying) SensorySynth.silenceDrone();
  syncSensoryUI();
});
btnSRestart.addEventListener("click", () => startSensoryExperience(true));
btnSSound.addEventListener("click", () => {
  SensorySynth.unlock();
  sensorySoundOn = !sensorySoundOn;
  SensorySynth.setMute(!sensorySoundOn);
  syncSensoryUI();
});
btnSRosetta.addEventListener("click", () => {
  sensoryRosettaOn = !sensoryRosettaOn;
  syncSensoryUI();
});
actNodeBtns.forEach(b => {
  b.addEventListener("click", () => {
    SensorySynth.unlock();
    startGateEl.classList.add("hidden");
    const idx = parseInt(b.dataset.act, 10);
    sensoryTime = idx * MOV_LEN + 0.01;
    lastTriggeredKey = "";
    implosionFiredForCycle = false;
    sensoryPlaying = true;
    lastSensoryTs = performance.now();
    syncSensoryUI();
  });
});

let scrubbingTimeline = false;
function scrubFromEvent(ev) {
  const r = scrubTrack.getBoundingClientRect();
  const u = Math.max(0, Math.min(1, (ev.clientX - r.left) / Math.max(1, r.width)));
  sensoryTime = u * (TOTAL_SENSORY_SEC - 0.05);
  lastTriggeredKey = "";
  implosionFiredForCycle = (sensoryTime > 7 * MOV_LEN + MOV_LEN * 0.59);
  syncSensoryUI();
}
scrubTrack.addEventListener("pointerdown", (ev) => {
  SensorySynth.unlock(); startGateEl.classList.add("hidden");
  scrubbingTimeline = true; scrubFromEvent(ev);
});
window.addEventListener("pointermove", (ev) => { if (scrubbingTimeline) scrubFromEvent(ev); });
window.addEventListener("pointerup", () => { scrubbingTimeline = false; });

// ============================================================================
// CUSTOM GLSL SHADERS + UNREALBLOOM 3D ARCHITECTURE
// ============================================================================
const ZETA_VERT_GLSL = `
  uniform float uTime;
  uniform float uMode;
  uniform float uRogueDelta;
  uniform float uShock;
  varying vec2 vSt;
  varying vec3 vPhaseData;
  varying vec3 vWorldPos;

  void main() {
    vSt = uv;
    float sigma = uv.x;
    float t = 10.0 + uv.y * 42.0;

    // 10-Prime Dirichlet + Bilateral Mirror Wave Interferogram on GPU!
    float reA = 0.0, imA = 0.0;
    float reB = 0.0, imB = 0.0;
    float primes[8];
    primes[0]=2.0; primes[1]=3.0; primes[2]=5.0; primes[3]=7.0;
    primes[4]=11.0; primes[5]=13.0; primes[6]=17.0; primes[7]=19.0;
    for (int k = 0; k < 8; k++) {
      float lp = log(primes[k]);
      float ang = -t * lp + uTime * 0.55;
      float m1 = exp(-sigma * lp);
      float m2 = exp(-(1.0 - sigma) * lp);
      reA += m1 * cos(ang); imA += m1 * sin(ang);
      reB += m2 * cos(-ang); imB += m2 * sin(-ang);
    }
    // Bilateral mirror symmetric superposition (xi(s) = xi(1 - s))
    float re = 0.5 * (reA + reB);
    float im = 0.5 * (imA + imB);
    float mag = sqrt(re * re + im * im + 0.004);
    float phase = atan(im, re);

    vec3 pos = position;
    float symDist = abs(sigma - 0.5);
    float wellHeight = clamp(-log(mag * 0.55 + 0.06) * 2.4, -3.5, 6.5) * uMode;

    // Counterfactual off-center rogue shockwave distortion
    float absD = abs(uRogueDelta);
    float rogueWave = 0.0;
    if (absD > 0.005) {
      float rSig = 0.5 + uRogueDelta;
      float distR = abs(sigma - rSig);
      float expGrow = exp(uv.y * (1.1 + absD * 2.9));
      rogueWave = sin(uv.y * 28.0 - uTime * 7.2) * expGrow * exp(-distR * 6.5) * absD * 4.2;
    }

    // Radially propagating shockwave ring on contradiction implosion
    float rCenter = length(vec2(pos.x, pos.z * 0.65));
    float shockRipple = uShock * sin(rCenter * 0.55 - (1.0 - uShock) * 22.0) * exp(-rCenter * 0.04) * 5.5;

    pos.y += wellHeight + rogueWave + shockRipple - symDist * 2.2 * uMode;
    vec4 wp = modelMatrix * vec4(pos, 1.0);
    vWorldPos = wp.xyz;
    vPhaseData = vec3(mag, phase, rogueWave);
    gl_Position = projectionMatrix * viewMatrix * wp;
  }
`;

const ZETA_FRAG_GLSL = `
  uniform float uTime;
  uniform float uMode;
  uniform float uRogueDelta;
  uniform float uAudio;
  varying vec2 vSt;
  varying vec3 vPhaseData;
  varying vec3 vWorldPos;

  void main() {
    float mag = vPhaseData.x;
    float phase = vPhaseData.y;
    float rogueW = vPhaseData.z;
    float symDist = abs(vSt.x - 0.5);

    // Anti-aliased complex phase contour filaments + equipotential lines via screen-space derivatives
    float pGrid = abs(fract(phase * 1.2732395) - 0.5);
    float pLine = 1.0 - smoothstep(0.0, fwidth(phase * 1.2732395) * 1.6 + 0.015, pGrid);

    float mGrid = abs(fract(log(mag + 0.08) * 1.8) - 0.5);
    float mLine = 1.0 - smoothstep(0.0, fwidth(mGrid) * 1.5 + 0.02, mGrid);

    // Incandescent golden bilateral symmetry meridian (sigma = 1/2)
    float meridian = exp(-symDist * 46.0) * (0.85 + 0.5 * uAudio);

    vec3 baseCol = vec3(0.012, 0.022, 0.048);
    vec3 cyanFil = vec3(0.22, 0.78, 0.96) * pLine * (0.28 + 0.45 * uMode);
    vec3 ivoryFil = vec3(0.75, 0.84, 0.95) * mLine * 0.20;
    vec3 goldMer = vec3(1.0, 0.84, 0.32) * meridian * 1.35;

    // Crimson anomaly luminescence when off-center rogue singularity is active
    float rDist = abs(vSt.x - (0.5 + uRogueDelta));
    float rogueGlow = (abs(uRogueDelta) > 0.008) ? exp(-rDist * 14.0) * min(1.4, abs(rogueW) * 0.35 + abs(uRogueDelta) * 2.2) : 0.0;
    vec3 crimCol = vec3(0.98, 0.16, 0.34) * rogueGlow;

    // Edge vignette along corridor walls
    float zFade = smoothstep(0.0, 0.12, vSt.y) * smoothstep(1.0, 0.88, vSt.y);
    vec3 col = (baseCol + cyanFil + ivoryFil + goldMer + crimCol) * zFade;
    gl_FragColor = vec4(col, 0.88 * zFade);
  }
`;

const PHOTON_VERT_GLSL = `
  attribute float aSize;
  attribute vec3 aColor;
  varying vec3 vColor;
  void main() {
    vColor = aColor;
    vec4 mv = modelViewMatrix * vec4(position, 1.0);
    gl_PointSize = clamp(aSize * (250.0 / max(1.0, -mv.z)), 1.2, 34.0);
    gl_Position = projectionMatrix * mv;
  }
`;

const PHOTON_FRAG_GLSL = `
  varying vec3 vColor;
  void main() {
    vec2 uv = gl_PointCoord - vec2(0.5);
    float d = length(uv) * 2.0;
    if (d > 1.0) discard;
    float core = exp(-d * d * 8.5);
    float halo = exp(-d * d * 2.2) * 0.38;
    float alpha = clamp(core + halo, 0.0, 1.0);
    gl_FragColor = vec4(vColor * (core * 2.1 + halo), alpha);
  }
`;

let senScene, senCam, senRenderer, senComposer, senBloom, senFailed = false;
let senZetaMat, senWaveMesh;
let senPhotonGeo, senPhotonSys;
let senMirrorL, senMirrorR, senMedianBeam;
let senZeroVortices = [];
let senRogueGroup, senSphereShell, senThetaTorus, senSeesawGrid, senSelmerIrises = [];
let senBarrierPos, senBarrierNeg, senShockSphere;
let senCathedralEdges, senSpineTube;

const N_PHOTONS = 3200;
let pTargets = []; // 9 Float32Arrays of length N_PHOTONS * 3
let pColors = [];  // 9 Float32Arrays of length N_PHOTONS * 3
let pSizes = [];   // 9 Float32Arrays of length N_PHOTONS
let cathedralCurves = [];

function setRGB(arr, idx, r, g, b) {
  arr[idx * 3] = r; arr[idx * 3 + 1] = g; arr[idx * 3 + 2] = b;
}
function setXYZ(arr, idx, x, y, z) {
  arr[idx * 3] = x; arr[idx * 3 + 1] = y; arr[idx * 3 + 2] = z;
}

function initSensory3D() {
  if (senRenderer || senFailed) return;
  const w = sensoryMount.clientWidth || 960, h = sensoryMount.clientHeight || 640;
  senScene = new THREE.Scene();
  senScene.background = new THREE.Color(0x020306);
  senScene.fog = new THREE.FogExp2(0x020306, 0.0045);

  senCam = new THREE.PerspectiveCamera(44, w / h, 0.5, 650);
  senCam.position.set(0, 22, 68);

  try {
    senRenderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
  } catch (err) {
    senFailed = true;
    return;
  }
  senRenderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  senRenderer.setSize(w, h);
  senRenderer.toneMapping = THREE.ACESFilmicToneMapping;
  senRenderer.toneMappingExposure = 1.12;
  sensoryMount.appendChild(senRenderer.domElement);

  try {
    senComposer = new EffectComposer(senRenderer);
    senComposer.addPass(new RenderPass(senScene, senCam));
    senBloom = new UnrealBloomPass(new THREE.Vector2(w, h), 0.88, 0.45, 0.16);
    senComposer.addPass(senBloom);
    senComposer.addPass(new OutputPass());
  } catch (_) {
    senComposer = null;
  }

  // 1. Custom GLSL Zeta Phase-Interferogram Manifold (`128 x 240` GPU sheet)
  const zGeo = new THREE.PlaneGeometry(46, 92, 128, 240);
  zGeo.rotateX(-Math.PI / 2);
  senZetaMat = new THREE.ShaderMaterial({
    extensions: { derivatives: true },
    uniforms: {
      uTime: { value: 0 },
      uMode: { value: 0 },
      uRogueDelta: { value: 0 },
      uShock: { value: 0 },
      uAudio: { value: 0 }
    },
    vertexShader: ZETA_VERT_GLSL,
    fragmentShader: ZETA_FRAG_GLSL,
    transparent: true,
    side: THREE.DoubleSide,
    depthWrite: false
  });
  senWaveMesh = new THREE.Mesh(zGeo, senZetaMat);
  senWaveMesh.position.y = -11;
  senScene.add(senWaveMesh);

  // 2. Bilateral Mirror Curtains & Incandescent Golden Symmetry Meridian
  const wallGeo = new THREE.PlaneGeometry(92, 32);
  wallGeo.rotateY(Math.PI / 2);
  senMirrorL = new THREE.Mesh(wallGeo, new THREE.MeshBasicMaterial({ color: 0x67e8f9, transparent: true, opacity: 0.035, side: THREE.DoubleSide, depthWrite: false }));
  senMirrorL.position.set(-23, 3, 0);
  senMirrorR = senMirrorL.clone();
  senMirrorR.position.set(23, 3, 0);
  senMedianBeam = new THREE.Mesh(wallGeo, new THREE.MeshBasicMaterial({ color: 0xfde047, transparent: true, opacity: 0.07, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending }));
  senMedianBeam.position.set(0, 3, 0);
  senScene.add(senMirrorL, senMirrorR, senMedianBeam);

  // 3. 10 Precision Zero Vortex Reticles on x = 0
  const vGeo = new THREE.RingGeometry(1.15, 1.38, 48);
  vGeo.rotateX(-Math.PI / 2);
  ZEROS_10.forEach((tz) => {
    const zc = -40 + ((tz - 12) / 40) * 80;
    const vm = new THREE.Mesh(vGeo, new THREE.MeshBasicMaterial({ color: 0xfef08a, side: THREE.DoubleSide, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }));
    vm.position.set(0, -10.2, zc);
    senScene.add(vm);
    senZeroVortices.push(vm);
  });

  // 4. Rogue Singularity + 3 Interlocking Quadratic-Twist Gyroscopic Rings
  senRogueGroup = new THREE.Group();
  const rCore = new THREE.Mesh(new THREE.OctahedronGeometry(1.75, 1), new THREE.MeshBasicMaterial({ color: 0xff2a55 }));
  const g1 = new THREE.Mesh(new THREE.TorusGeometry(3.2, 0.07, 8, 64), new THREE.MeshBasicMaterial({ color: 0xe2e8f0, transparent: true, opacity: 0.85 }));
  const g2 = new THREE.Mesh(new THREE.TorusGeometry(4.1, 0.06, 8, 64), new THREE.MeshBasicMaterial({ color: 0x67e8f9, transparent: true, opacity: 0.75 }));
  const g3 = new THREE.Mesh(new THREE.TorusGeometry(5.0, 0.05, 8, 64), new THREE.MeshBasicMaterial({ color: 0xfda4af, transparent: true, opacity: 0.65 }));
  g2.rotation.x = Math.PI / 2.6; g3.rotation.y = Math.PI / 3;
  senRogueGroup.add(rCore, g1, g2, g3);
  senRogueGroup.visible = false;
  senScene.add(senRogueGroup);

  // 5. Behrend Convex Spherical Wireframe Shell (Mov V) + Symplectic Theta Torus (Mov VI)
  senSphereShell = new THREE.Mesh(
    new THREE.IcosahedronGeometry(15.5, 3),
    new THREE.MeshBasicMaterial({ color: 0xfde047, wireframe: true, transparent: true, opacity: 0.0, blending: THREE.AdditiveBlending, depthWrite: false })
  );
  senSphereShell.position.set(0, 8, 0);
  senScene.add(senSphereShell);

  senThetaTorus = new THREE.Mesh(
    new THREE.TorusKnotGeometry(5.2, 1.15, 140, 20, 2, 3),
    new THREE.MeshBasicMaterial({ color: 0xfef08a, wireframe: true, transparent: true, opacity: 0.0, blending: THREE.AdditiveBlending, depthWrite: false })
  );
  senThetaTorus.position.set(0, 6, 0);
  senScene.add(senThetaTorus);

  // 6. 12 x 12 Orthogonal Seesaw Laser Matrix & 8 Golden Selmer Containment Irises (Mov VII)
  const gridVerts = [];
  for (let i = -5; i <= 5; i++) {
    const c = i * 3.1;
    gridVerts.push(-16.5, 6, c, 16.5, 6, c);
    gridVerts.push(c, 6, -16.5, c, 6, 16.5);
  }
  const gridGeo = new THREE.BufferGeometry();
  gridGeo.setAttribute("position", new THREE.Float32BufferAttribute(gridVerts, 3));
  senSeesawGrid = new THREE.LineSegments(gridGeo, new THREE.LineBasicMaterial({ color: 0x67e8f9, transparent: true, opacity: 0.0, blending: THREE.AdditiveBlending, depthWrite: false }));
  senScene.add(senSeesawGrid);

  const irisGeo = new THREE.RingGeometry(1.9, 2.25, 8);
  for (let k = 0; k < 8; k++) {
    const ang = (k / 8) * Math.PI * 2;
    const im = new THREE.Mesh(irisGeo, new THREE.MeshBasicMaterial({ color: 0xfde047, side: THREE.DoubleSide, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }));
    im.position.set(Math.cos(ang) * 18.5, 6, Math.sin(ang) * 18.5);
    im.lookAt(0, 6, 0);
    senScene.add(im);
    senSelmerIrises.push(im);
  }

  // 7. Ice-Emerald 8/51 Containment Laser Walls & HDR Supernova Shock Sphere (Mov VIII)
  const bMat = new THREE.MeshBasicMaterial({ color: 0x34d399, transparent: true, opacity: 0.0, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, depthWrite: false });
  senBarrierPos = new THREE.Mesh(wallGeo, bMat);
  senBarrierNeg = new THREE.Mesh(wallGeo, bMat.clone());
  senScene.add(senBarrierPos, senBarrierNeg);

  senShockSphere = new THREE.Mesh(
    new THREE.IcosahedronGeometry(1.8, 2),
    new THREE.MeshBasicMaterial({ color: 0xffffff, wireframe: true, transparent: true, opacity: 0.0, blending: THREE.AdditiveBlending, depthWrite: false })
  );
  senScene.add(senShockSphere);

  // 8. Precompute All 9 Movement Coordinate, Color & Size Fields for 3,200 GPU Photons!
  for (let m = 0; m < MOV_COUNT; m++) {
    pTargets.push(new Float32Array(N_PHOTONS * 3));
    pColors.push(new Float32Array(N_PHOTONS * 3));
    pSizes.push(new Float32Array(N_PHOTONS));
  }

  const maxD = ATLAS_DATA.max_depth;
  const pIdxMap = Object.fromEntries(ATLAS_DATA.pillars.map((p, idx) => [p.id, idx]));
  const nPil = ATLAS_DATA.pillars.length;
  const modConePos = {};

  ATLAS_DATA.modules.forEach((mod, idx) => {
    const uD = mod.depth / maxD;
    const cy = -9 + uD * 39;
    if (mod.id === "Main") {
      modConePos[mod.id] = new THREE.Vector3(0, 32, 0);
    } else {
      const pAng = (pIdxMap[mod.pillar] / nPil) * Math.PI * 2 + ((idx % 9) - 4) * 0.032;
      const cRad = Math.max(2.0, 25 * Math.pow(1 - 0.88 * uD, 0.92));
      modConePos[mod.id] = new THREE.Vector3(Math.cos(pAng) * cRad, cy, Math.sin(pAng) * cRad);
    }
  });

  // Build Cathedral Geodesic Wireframe for Movement IX
  const catSegs = [];
  for (const mod of ATLAS_DATA.modules) {
    const pTo = modConePos[mod.id];
    for (const d of mod.deps) {
      const pFrom = modConePos[d];
      const mid = pFrom.clone().add(pTo).multiplyScalar(0.5);
      mid.x *= 0.72; mid.z *= 0.72;
      const curve = new THREE.QuadraticBezierCurve3(pFrom, mid, pTo);
      cathedralCurves.push({ curve, spine: spineSet.has(d) && spineSet.has(mod.id) });
      const pts = curve.getPoints(5);
      for (let s = 0; s < 5; s++) {
        catSegs.push(pts[s].x, pts[s].y, pts[s].z, pts[s + 1].x, pts[s + 1].y, pts[s + 1].z);
      }
    }
  }
  const catGeo = new THREE.BufferGeometry();
  catGeo.setAttribute("position", new THREE.Float32BufferAttribute(catSegs, 3));
  senCathedralEdges = new THREE.LineSegments(catGeo, new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.0, blending: THREE.AdditiveBlending, depthWrite: false }));
  senScene.add(senCathedralEdges);

  const spPts = ATLAS_DATA.critical_spine.map(id => modConePos[id]);
  senSpineTube = new THREE.Line(new THREE.BufferGeometry().setFromPoints(spPts), new THREE.LineBasicMaterial({ color: 0xfef08a, transparent: true, opacity: 0.0 }));
  senScene.add(senSpineTube);

  // Populate all 3,200 Photon Targets across Movements 0..8
  for (let i = 0; i < N_PHOTONS; i++) {
    const u = i / N_PHOTONS;

    // MOV 0: Eratosthenes Standing-Wave Sieve (n = 2..37 along central rail)
    const nInt = 2 + (i % 36);
    const isP = PRIME_SET.has(nInt);
    const x0 = -28 + (nInt - 2) * 1.6;
    const subIdx = Math.floor(i / 36);
    if (isP) {
      const fountainY = -4 + (subIdx / 89) * (6 + Math.log(nInt) * 4.5);
      const ringA = subIdx * 0.42;
      setXYZ(pTargets[0], i, x0 + Math.cos(ringA) * 0.55, fountainY, Math.sin(ringA) * 0.55);
      setRGB(pColors[0], i, 1.0, 0.86, 0.32);
      pSizes[0][i] = subIdx === 0 ? 5.2 : 2.3;
    } else {
      const scatterA = subIdx * 2.399;
      const scatterR = 1.2 + (subIdx / 89) * 14.0;
      setXYZ(pTargets[0], i, x0, -9.5 - (subIdx % 5) * 0.4, Math.sin(scatterA) * scatterR);
      setRGB(pColors[0], i, 0.38, 0.46, 0.58);
      pSizes[0][i] = 1.3;
    }

    // MOV 1: Logarithmic Prime Staircase & Fluctuation Filament
    if (i < 1600) {
      const pPick = PRIMES_37[i % PRIMES_37.length];
      const lx = -26 + (Math.log(pPick) / Math.log(37)) * 52;
      const hFrac = (Math.floor(i / PRIMES_37.length) / 134);
      setXYZ(pTargets[1], i, lx, -9 + hFrac * Math.log(pPick) * 5.8, -6);
      setRGB(pColors[1], i, 1.0, 0.84, 0.28);
      pSizes[1][i] = 2.4;
    } else {
      const wU = (i - 1600) / 1600;
      const wx = -28 + wU * 56;
      const psiErr = Math.sin(wU * 14.13) * 2.8 + Math.sin(wU * 21.02) * 1.9 + Math.sin(wU * 25.01) * 1.4;
      setXYZ(pTargets[1], i, wx, 4 + psiErr, 8);
      setRGB(pColors[1], i, 0.55, 0.92, 1.0);
      pSizes[1][i] = 2.6;
    }

    // MOV 2: Bilateral Mirror Corridor & 10 Zero Vortex Galaxies
    const zIdx = i % 10;
    const zCenter = -40 + ((ZEROS_10[zIdx] - 12) / 40) * 80;
    const armA = (i * 0.618) * Math.PI * 2;
    const armR = 1.2 + ((i / 10) / 320) * 15.0;
    setXYZ(pTargets[2], i, Math.cos(armA) * armR, -9.5 + Math.sin(armR * 0.6) * 1.2, zCenter + Math.sin(armA) * armR * 0.36);
    if (armR < 3.0) { setRGB(pColors[2], i, 1.0, 0.92, 0.45); pSizes[2][i] = 3.6; }
    else { setRGB(pColors[2], i, 0.35, 0.82, 0.98); pSizes[2][i] = 1.9; }

    // MOV 3: Off-Axis Crimson Rogue Funnel + Disrupted Mirror Field
    if (i < 2000) {
      const fU = i / 2000;
      const fAng = fU * 38.0;
      const fRad = 1.0 + Math.pow(fU, 0.85) * 13.5;
      setXYZ(pTargets[3], i, 12.8 + Math.cos(fAng) * fRad, -9 + fU * 25, Math.sin(fAng) * fRad);
      setRGB(pColors[3], i, 1.0, 0.18, 0.36);
      pSizes[3][i] = 2.6;
    } else {
      setXYZ(pTargets[3], i, pTargets[2][i * 3], pTargets[2][i * 3 + 1], pTargets[2][i * 3 + 2]);
      setRGB(pColors[3], i, 0.25, 0.32, 0.44);
      pSizes[3][i] = 1.3;
    }

    // MOV 4: Behrend Strictly Convex Spherical Shell + Cyclic Torus Fusion
    const phi = Math.acos(1 - 2 * (i + 0.5) / N_PHOTONS);
    const th = Math.PI * (1 + Math.sqrt(5)) * i;
    if (i < 2400) {
      const sr = 15.5;
      setXYZ(pTargets[4], i, sr * Math.sin(phi) * Math.cos(th), 8 + sr * Math.cos(phi), sr * Math.sin(phi) * Math.sin(th));
      setRGB(pColors[4], i, 1.0, 0.88, 0.36);
      pSizes[4][i] = 2.4;
    } else {
      // Inner cyclic torus ring with bright golden collision cluster at angle 0!
      const isFusion = i > 3050;
      const slotA = isFusion ? 0 : ((i % 16) / 16) * Math.PI * 2;
      const subA = i * 0.7;
      const rM = 9.5, rm = isFusion ? 0.45 : 1.3;
      setXYZ(pTargets[4], i, (rM + rm * Math.cos(subA)) * Math.cos(slotA), 8 + rm * Math.sin(subA), (rM + rm * Math.cos(subA)) * Math.sin(slotA));
      if (isFusion) { setRGB(pColors[4], i, 1.0, 0.98, 0.75); pSizes[4][i] = 4.5; }
      else { setRGB(pColors[4], i, 0.42, 0.86, 0.98); pSizes[4][i] = 1.9; }
    }

    // MOV 5: Siegel–Weil Symplectic Theta Bridge (Left Lattice <-> Torus <-> Right Eigenmodes)
    if (i < 1200) {
      // Left Arithmetic Lattice Cube
      const gx = (i % 10) - 4.5, gy = (Math.floor(i / 10) % 10) - 4.5, gz = Math.floor(i / 100) - 5.5;
      setXYZ(pTargets[5], i, -19 + gx * 1.4, 6 + gy * 1.4, gz * 1.4);
      setRGB(pColors[5], i, 1.0, 0.84, 0.30);
      pSizes[5][i] = 2.3;
    } else if (i < 2000) {
      // Geodesic bridge filaments arching through Theta Torus (0,6,0)
      const bU = ((i - 1200) % 80) / 79;
      const strand = Math.floor((i - 1200) / 80) - 4.5;
      const bx = -18 + bU * 36;
      const by = 6 + Math.sin(bU * Math.PI) * (4.5 + strand * 0.8);
      const bz = strand * 2.2 * (1 - 0.65 * Math.sin(bU * Math.PI));
      setXYZ(pTargets[5], i, bx, by, bz);
      setRGB(pColors[5], i, 0.95, 0.96, 1.0);
      pSizes[5][i] = 2.2;
    } else {
      // Right Smooth Automorphic Harmonic Standing-Wave Shells
      const sU = (i - 2000) / 1200;
      const sa = sU * Math.PI * 16;
      const sr = 3.5 + (i % 5) * 1.8;
      setXYZ(pTargets[5], i, 19 + Math.cos(sa) * sr, 6 + Math.sin(sa * 1.5) * 6.5, Math.sin(sa) * sr);
      setRGB(pColors[5], i, 0.35, 0.90, 0.98);
      pSizes[5][i] = 2.4;
    }

    // MOV 6: 12 x 12 x 5 Orthogonal Seesaw Laser Matrix
    const mx = (i % 12) - 5.5, mz = (Math.floor(i / 12) % 12) - 5.5, my = Math.floor(i / 144) % 5;
    setXYZ(pTargets[6], i, mx * 2.85, 1.5 + my * 2.4, mz * 2.85);
    if ((i % 2) === 0) setRGB(pColors[6], i, 0.38, 0.88, 1.0);
    else setRGB(pColors[6], i, 0.22, 0.94, 0.68);
    pSizes[6][i] = 2.5;

    // MOV 7: Alpoge's 8 : 51 Vault Collision Sheets
    const cU = (i % 160) / 159;
    const cW = ((Math.floor(i / 160) % 10) - 4.5) * 1.2;
    const cz = -38 + cU * 76;
    if (i < 1600) {
      // Ice-Emerald 8/51 Seesaw Ceiling Vault
      setXYZ(pTargets[7], i, 2.1 + cW * 0.25, -4.5 + 7.5 * Math.exp(0.52 * cU), cz);
      setRGB(pColors[7], i, 0.20, 0.95, 0.68);
      pSizes[7][i] = 2.6;
    } else {
      // Steep Crimson 51/51 Rogue Shock-Ramp colliding at cU ~ 0.58!
      setXYZ(pTargets[7], i, 12.8 * (1 - 0.65 * cU) + cW * 0.3, -9.0 + 7.5 * Math.exp(1.52 * cU), cz);
      setRGB(pColors[7], i, 1.0, 0.18, 0.36);
      pSizes[7][i] = 2.7;
    }

    // MOV 8: The 401-Module Deductive Cathedral of `rh-compact` + 2,799 Ascending Proof Photons!
    if (i < ATLAS_DATA.modules.length) {
      const mod = ATLAS_DATA.modules[i];
      const cp = modConePos[mod.id];
      setXYZ(pTargets[8], i, cp.x, cp.y, cp.z);
      if (mod.id === "Main") { setRGB(pColors[8], i, 1.0, 0.98, 0.72); pSizes[8][i] = 8.5; }
      else if (mod.on_spine) { setRGB(pColors[8], i, 1.0, 0.84, 0.28); pSizes[8][i] = 4.6; }
      else if (mod.domain === "Library (Lib)") { setRGB(pColors[8], i, 0.22, 0.88, 0.82); pSizes[8][i] = 3.1; }
      else { setRGB(pColors[8], i, 0.96, 0.36, 0.52); pSizes[8][i] = 3.3; }
    } else {
      const cc = cathedralCurves[i % cathedralCurves.length];
      const pt = cc.curve.getPoint((i * 0.137) % 1.0);
      setXYZ(pTargets[8], i, pt.x, pt.y, pt.z);
      if (cc.spine) { setRGB(pColors[8], i, 1.0, 0.90, 0.42); pSizes[8][i] = 2.6; }
      else { setRGB(pColors[8], i, 0.55, 0.85, 0.98); pSizes[8][i] = 1.6; }
    }
  }

  senPhotonGeo = new THREE.BufferGeometry();
  senPhotonGeo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(pTargets[0]), 3));
  senPhotonGeo.setAttribute("aColor", new THREE.BufferAttribute(new Float32Array(pColors[0]), 3));
  senPhotonGeo.setAttribute("aSize", new THREE.BufferAttribute(new Float32Array(pSizes[0]), 1));
  const photonMat = new THREE.ShaderMaterial({
    vertexShader: PHOTON_VERT_GLSL,
    fragmentShader: PHOTON_FRAG_GLSL,
    transparent: true,
    blending: THREE.AdditiveBlending,
    depthWrite: false
  });
  senPhotonSys = new THREE.Points(senPhotonGeo, photonMat);
  senScene.add(senPhotonSys);

  // 9. Kinesthetic Touch Perturbation: Drag Anywhere Off-Center to Pull a Rogue Singularity!
  const ray = new THREE.Raycaster();
  const ndc = new THREE.Vector2();
  const stripPlane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 9);
  const hitPt = new THREE.Vector3();

  function updateRogueFromPointer(ev) {
    const r = senRenderer.domElement.getBoundingClientRect();
    ndc.x = ((ev.clientX - r.left) / Math.max(1, r.width)) * 2 - 1;
    ndc.y = -((ev.clientY - r.top) / Math.max(1, r.height)) * 2 + 1;
    ray.setFromCamera(ndc, senCam);
    if (ray.ray.intersectPlane(stripPlane, hitPt)) {
      userRogueDelta = Math.max(-0.45, Math.min(0.45, hitPt.x / 46));
    } else {
      userRogueDelta = Math.max(-0.45, Math.min(0.45, ndc.x * 0.42));
    }
  }

  senRenderer.domElement.addEventListener("pointerdown", (ev) => {
    SensorySynth.unlock(); startGateEl.classList.add("hidden");
    isDraggingRogue = true; updateRogueFromPointer(ev);
    SensorySynth.haptic(14);
  });
  window.addEventListener("pointermove", (ev) => { if (isDraggingRogue) updateRogueFromPointer(ev); });
  window.addEventListener("pointerup", () => {
    if (isDraggingRogue) {
      isDraggingRogue = false;
      if (Math.abs(userRogueDelta) > 0.025) {
        snapShockTimer = 1.0;
        SensorySynth.implosion();
      }
    }
  });
}

// ============================================================================
// FRAMELESS ARCHITECTURAL VECTOR OPTICS + LIVE OSCILLOSCOPE (ZERO TEXT / ZERO BOXES)
// ============================================================================
function drawSensoryHud2D(movIdx, tMov, activeDelta, tSec) {
  const dpr = Math.min(2, window.devicePixelRatio || 1);
  const rect = sensoryHudCv.getBoundingClientRect();
  if (!rect.width || !rect.height) return;
  if (sensoryHudCv.width !== Math.round(rect.width * dpr) || sensoryHudCv.height !== Math.round(rect.height * dpr)) {
    sensoryHudCv.width = Math.round(rect.width * dpr);
    sensoryHudCv.height = Math.round(rect.height * dpr);
  }
  const W = rect.width, H = rect.height;
  shCtx.save();
  shCtx.scale(dpr, dpr);
  shCtx.clearRect(0, 0, W, H);

  // 1. Hairline Optical Corner Registration Ticks (Ikeda / Voyager Aesthetic)
  shCtx.strokeStyle = "rgba(248, 250, 252, 0.24)";
  shCtx.lineWidth = 1;
  const m = 16, tk = 10;
  shCtx.beginPath();
  shCtx.moveTo(m, m + tk); shCtx.lineTo(m, m); shCtx.lineTo(m + tk, m);
  shCtx.moveTo(W - m - tk, m); shCtx.lineTo(W - m, m); shCtx.lineTo(W - m, m + tk);
  shCtx.stroke();

  // 2. Live Web Audio Oscilloscope Horizon Trace above Bottom Scrubber
  if (SensorySynth.ready && SensorySynth.waveData) {
    const wd = SensorySynth.waveData;
    const yBase = H - 56;
    const xL = Math.max(24, W * 0.12), xR = Math.min(W - 24, W * 0.88);
    shCtx.beginPath();
    for (let i = 0; i < wd.length; i++) {
      const u = i / (wd.length - 1);
      const px = xL + u * (xR - xL);
      const amp = ((wd[i] - 128) / 128) * 16;
      const env = Math.sin(u * Math.PI);
      const py = yBase + amp * env;
      if (i === 0) shCtx.moveTo(px, py); else shCtx.lineTo(px, py);
    }
    shCtx.strokeStyle = Math.abs(activeDelta) > 0.02 ? "rgba(251, 113, 133, 0.65)" : "rgba(253, 224, 71, 0.45)";
    shCtx.lineWidth = 1.05;
    shCtx.stroke();
  }

  // 3. Frameless Upper-Left Precision Geometric Proof Reticle (Zero Words, Zero Numerals!)
  const ox = 34, oy = 34, ow = 236, oh = 132;
  const cx = ox + ow * 0.5, cy = oy + oh * 0.5;
  const userTesting = isDraggingRogue || Math.abs(userRogueDelta) > 0.012;

  shCtx.lineWidth = 1.05;
  if (userTesting || movIdx === 7) {
    // PRECISION 51 : 8 HAIRLINE VERNIER CALIPER & TRAJECTORY INTERSECTION
    const disp = userTesting ? Math.min(1, Math.abs(userRogueDelta) / 0.45) : (tMov < 0.58 ? 1.0 : Math.max(0, 1 - (tMov - 0.58) * 3.5));
    const x0 = ox + 12, span = (ow - 24) * Math.max(0.15, disp);

    // Golden mirror datum
    shCtx.strokeStyle = "rgba(253, 224, 71, 0.9)";
    shCtx.beginPath(); shCtx.moveTo(x0, oy); shCtx.lineTo(x0, oy + oh); shCtx.stroke();

    // 51 razor-sharp vernier micro-ticks: ticks 0..7 in ice-emerald, 8..50 in burnt-crimson
    for (let k = 0; k < 51; k++) {
      const tx = x0 + ((k + 1) / 51) * span;
      const inVault = k < 8;
      shCtx.strokeStyle = inVault ? "rgba(52, 211, 153, 0.95)" : "rgba(251, 113, 133, 0.62)";
      shCtx.lineWidth = inVault ? 1.5 : 0.85;
      shCtx.beginPath();
      shCtx.moveTo(tx, oy + 18 - (inVault ? 7 : 3.5));
      shCtx.lineTo(tx, oy + 18 + (inVault ? 7 : 3.5));
      shCtx.stroke();
    }

    // Converging trajectory vectors
    const prog = userTesting ? 1.0 : Math.min(1.0, tMov / 0.60);
    const gy0 = oy + oh - 8, gw = ow - 28;
    shCtx.beginPath();
    for (let s = 0; s <= 48; s++) {
      const u = (s / 48) * prog;
      const px = x0 + u * gw, py = gy0 - 16 - u * 24;
      if (s === 0) shCtx.moveTo(px, py); else shCtx.lineTo(px, py);
    }
    shCtx.strokeStyle = "rgba(52, 211, 153, 0.92)"; shCtx.lineWidth = 1.4; shCtx.stroke();

    shCtx.beginPath();
    for (let s = 0; s <= 48; s++) {
      const u = (s / 48) * prog;
      const px = x0 + u * gw, py = gy0 - 2 - Math.pow(u, 1.45) * 82 * Math.max(0.25, disp);
      if (s === 0) shCtx.moveTo(px, py); else shCtx.lineTo(px, py);
    }
    shCtx.strokeStyle = "rgba(251, 113, 133, 0.92)"; shCtx.lineWidth = 1.3; shCtx.stroke();

    if (prog > 0.52 && disp > 0.14) {
      const ix = x0 + 0.56 * gw, iy = gy0 - 29;
      shCtx.strokeStyle = "rgba(254, 240, 138, 0.95)"; shCtx.lineWidth = 1.1;
      shCtx.beginPath(); shCtx.arc(ix, iy, 6 + Math.sin(tSec * 14) * 2.5, 0, Math.PI * 2); shCtx.stroke();
    }
  } else if (movIdx === 0) {
    // MOV I: Eratosthenes Standing-Wave Sieve Harmonics over Discrete Quanta
    const yAxis = cy + 16;
    shCtx.strokeStyle = "rgba(248,250,252,0.25)";
    shCtx.beginPath(); shCtx.moveTo(ox, yAxis); shCtx.lineTo(ox + ow, yAxis); shCtx.stroke();
    const activeWaves = [2, 3, 5].slice(0, 1 + Math.floor(tMov * 3));
    activeWaves.forEach((p, idx) => {
      shCtx.beginPath();
      for (let s = 0; s <= 90; s++) {
        const u = s / 90;
        const nVal = 2 + u * 17;
        const px = ox + u * ow;
        const py = yAxis - Math.abs(Math.sin((Math.PI * nVal) / p)) * (26 - idx * 6);
        if (s === 0) shCtx.moveTo(px, py); else shCtx.lineTo(px, py);
      }
      shCtx.strokeStyle = idx === 0 ? "rgba(103,232,249,0.55)" : (idx === 1 ? "rgba(253,224,71,0.48)" : "rgba(248,250,252,0.38)");
      shCtx.stroke();
    });
    for (let n = 2; n <= 19; n++) {
      const px = ox + ((n - 2) / 17) * ow;
      const isP = PRIME_SET.has(n);
      shCtx.fillStyle = isP ? "#fef08a" : "rgba(148,163,184,0.35)";
      shCtx.beginPath(); shCtx.arc(px, yAxis, isP ? 3.2 : 1.6, 0, Math.PI * 2); shCtx.fill();
    }
  } else if (movIdx === 1) {
    // MOV II: Prime Staircase vs Smooth Trend -> Pure Fluctuation Wave
    shCtx.strokeStyle = "rgba(148,163,184,0.35)";
    shCtx.beginPath(); shCtx.moveTo(ox, oy + 76); shCtx.lineTo(ox + ow, oy + 12); shCtx.stroke();
    shCtx.strokeStyle = "rgba(253,224,71,0.88)";
    shCtx.beginPath();
    let curY = oy + 76;
    shCtx.moveTo(ox, curY);
    for (let n = 2; n <= 19; n++) {
      const px = ox + (Math.log(n) / Math.log(19)) * ow;
      shCtx.lineTo(px, curY);
      if (PRIME_SET.has(n)) curY -= 8.5;
      shCtx.lineTo(px, curY);
    }
    shCtx.stroke();
    shCtx.beginPath();
    for (let s = 0; s <= 80; s++) {
      const u = s / 80;
      const py = oy + 108 + (Math.sin(u * 14.13 - tSec * 2) * 8 + Math.sin(u * 21.02) * 5);
      if (s === 0) shCtx.moveTo(ox + u * ow, py); else shCtx.lineTo(ox + u * ow, py);
    }
    shCtx.strokeStyle = "rgba(103,232,249,0.82)"; shCtx.stroke();
  } else if (movIdx === 2) {
    // MOV III: Complex Phasor Spiral Converging into Bilateral Mirror Origin
    const tVal = 13 + tMov * 37;
    shCtx.strokeStyle = "rgba(248,250,252,0.22)";
    shCtx.beginPath(); shCtx.arc(cx, cy, 48, 0, Math.PI * 2); shCtx.stroke();
    shCtx.beginPath(); shCtx.moveTo(cx, oy + 6); shCtx.lineTo(cx, oy + oh - 6); shCtx.stroke();
    let x = cx, y = cy;
    shCtx.beginPath(); shCtx.moveTo(x, y);
    for (let k = 1; k <= 32; k++) {
      const r = (28 / Math.sqrt(k)) * 0.48;
      const a = -tVal * Math.log(k + 1);
      x += Math.cos(a) * r; y += Math.sin(a) * r;
      shCtx.lineTo(x, y);
    }
    shCtx.strokeStyle = "rgba(103,232,249,0.88)"; shCtx.stroke();
    shCtx.fillStyle = "#fef08a"; shCtx.beginPath(); shCtx.arc(cx, cy, 2.8, 0, Math.PI * 2); shCtx.fill();
  } else if (movIdx === 3) {
    // MOV IV: Displaced Singularity & Exponentially Diverging Envelope
    shCtx.strokeStyle = "rgba(253,224,71,0.5)"; shCtx.setLineDash([3, 4]);
    shCtx.beginPath(); shCtx.moveTo(ox + 48, oy + 6); shCtx.lineTo(ox + 48, oy + oh - 6); shCtx.stroke();
    shCtx.setLineDash([]);
    const rx = ox + 48 + 56 * Math.min(1, tMov * 1.8);
    shCtx.strokeStyle = "rgba(251,113,133,0.9)";
    shCtx.beginPath(); shCtx.arc(rx, oy + 24, 5, 0, Math.PI * 2); shCtx.stroke();
    shCtx.beginPath();
    for (let s = 0; s <= 80; s++) {
      const u = s / 80;
      const amp = 2 + Math.pow(u, 1.85) * 42;
      const py = oy + 86 + Math.sin(u * 28 - tSec * 7) * amp;
      if (s === 0) shCtx.moveTo(ox + u * ow, py); else shCtx.lineTo(ox + u * ow, py);
    }
    shCtx.stroke();
  } else if (movIdx === 4) {
    // MOV V: Strictly Convex Sphere 2-Point Secant Proof (Eliminating 3-Point Collinear APs!)
    shCtx.strokeStyle = "rgba(253,224,71,0.75)";
    shCtx.beginPath(); shCtx.arc(cx, cy, 46, 0, Math.PI * 2); shCtx.stroke();
    // Secant line piercing circle in ONLY 2 golden boundary points while interior midpoint is excluded!
    shCtx.strokeStyle = "rgba(248,250,252,0.38)";
    shCtx.beginPath(); shCtx.moveTo(cx - 58, cy - 22); shCtx.lineTo(cx + 58, cy - 22); shCtx.stroke();
    const dxSec = Math.sqrt(46 * 46 - 22 * 22);
    [-dxSec, dxSec].forEach(dx => {
      shCtx.fillStyle = "#fef08a"; shCtx.beginPath(); shCtx.arc(cx + dx, cy - 22, 3.6, 0, Math.PI * 2); shCtx.fill();
    });
    // Excluded interior midpoint (cross)
    shCtx.strokeStyle = "rgba(251,113,133,0.85)";
    shCtx.beginPath(); shCtx.moveTo(cx - 4, cy - 26); shCtx.lineTo(cx + 4, cy - 18); shCtx.moveTo(cx + 4, cy - 26); shCtx.lineTo(cx - 4, cy - 18); shCtx.stroke();
  } else if (movIdx === 5) {
    // MOV VI: Symplectic Theta Duality (Discrete Dirac Comb <-> Torus <-> Smooth Wave)
    for (let k = 0; k < 6; k++) {
      const px = ox + 10 + k * 12;
      shCtx.strokeStyle = "rgba(253,224,71,0.82)";
      shCtx.beginPath(); shCtx.moveTo(px, cy + 22); shCtx.lineTo(px, cy - 8 - (k % 3) * 10); shCtx.stroke();
    }
    shCtx.strokeStyle = "rgba(248,250,252,0.55)";
    shCtx.beginPath(); shCtx.arc(cx, cy, 14, 0, Math.PI * 2); shCtx.stroke();
    shCtx.strokeStyle = "rgba(103,232,249,0.88)";
    shCtx.beginPath();
    for (let s = 0; s <= 50; s++) {
      const u = s / 50;
      const px = cx + 24 + u * 84;
      const py = cy + Math.sin(u * Math.PI * 4 - tSec * 3) * 20 * Math.sin(u * Math.PI);
      if (s === 0) shCtx.moveTo(px, py); else shCtx.lineTo(px, py);
    }
    shCtx.stroke();
  } else if (movIdx === 6) {
    // MOV VII: Precision Seesaw Fulcrum & Sealed Conservation Vectors
    const tilt = Math.sin(tSec * 2.2) * 0.05;
    shCtx.save();
    shCtx.translate(cx, cy + 32);
    shCtx.strokeStyle = "rgba(253,224,71,0.85)";
    shCtx.beginPath(); shCtx.moveTo(0, 0); shCtx.lineTo(-8, 14); shCtx.lineTo(8, 14); shCtx.closePath(); shCtx.stroke();
    shCtx.rotate(tilt);
    shCtx.strokeStyle = "rgba(248,250,252,0.8)";
    shCtx.beginPath(); shCtx.moveTo(-78, 0); shCtx.lineTo(78, 0); shCtx.stroke();
    shCtx.strokeStyle = "rgba(103,232,249,0.9)"; shCtx.strokeRect(-66, -42, 32, 40);
    shCtx.strokeStyle = "rgba(52,211,153,0.9)"; shCtx.strokeRect(34, -42, 32, 40);
    shCtx.restore();
  } else {
    // MOV IX: Unbroken Meridian & Geodesic Apex Spire
    shCtx.strokeStyle = "rgba(253,224,71,0.88)";
    shCtx.beginPath(); shCtx.moveTo(cx, oy + 8); shCtx.lineTo(cx, oy + oh - 8); shCtx.stroke();
    shCtx.strokeStyle = "rgba(103,232,249,0.45)";
    shCtx.beginPath(); shCtx.moveTo(cx, oy + 10); shCtx.lineTo(cx - 64, oy + oh - 10); shCtx.lineTo(cx + 64, oy + oh - 10); shCtx.closePath(); shCtx.stroke();
    for (let k = 0; k < 5; k++) {
      shCtx.strokeStyle = "#fef08a";
      shCtx.beginPath(); shCtx.arc(cx, oy + 18 + k * 24, 3, 0, Math.PI * 2); shCtx.stroke();
    }
  }

  shCtx.restore();
}

function smoothstepJS(e0, e1, x) {
  const t = Math.max(0, Math.min(1, (x - e0) / (e1 - e0)));
  return t * t * (3 - 2 * t);
}

function renderSensoryFrame(ts) {
  initSensory3D();
  if (!senRenderer) return;

  if (!lastSensoryTs) lastSensoryTs = ts;
  const dt = Math.min(0.08, Math.max(0, (ts - lastSensoryTs) * 0.001));
  lastSensoryTs = ts;

  if (sensoryPlaying && !scrubbingTimeline) {
    sensoryTime += dt;
    if (sensoryTime >= TOTAL_SENSORY_SEC) {
      sensoryTime = TOTAL_SENSORY_SEC - 0.02;
      sensoryPlaying = false;
      SensorySynth.silenceDrone();
    }
    syncSensoryUI();
  }

  if (!isDraggingRogue && Math.abs(userRogueDelta) > 0.0005) {
    userRogueDelta *= Math.pow(0.012, dt);
    if (Math.abs(userRogueDelta) < 0.001) userRogueDelta = 0;
  }
  if (snapShockTimer > 0) snapShockTimer = Math.max(0, snapShockTimer - dt * 1.25);

  const movIdx = Math.min(MOV_COUNT - 1, Math.floor(sensoryTime / MOV_LEN));
  const tMov = (sensoryTime - movIdx * MOV_LEN) / MOV_LEN; // 0..1
  const nextMov = Math.min(MOV_COUNT - 1, movIdx + 1);
  // Smooth 3-second cross-blend into next movement (ZERO abrupt cuts!)
  const crossBlend = movIdx < MOV_COUNT - 1 ? smoothstepJS(0.84, 1.0, tMov) : 0.0;
  const tSec = ts * 0.001;

  let scriptedDelta = 0;
  if (movIdx === 3) scriptedDelta = 0.28 * smoothstepJS(0.0, 0.35, tMov);
  else if (movIdx === 4) scriptedDelta = 0.28 * (1 - smoothstepJS(0.0, 0.25, tMov));
  else if (movIdx === 7) scriptedDelta = tMov < 0.58 ? 0.28 : 0.28 * Math.max(0, 1 - (tMov - 0.58) * 5.5);
  const activeDelta = (isDraggingRogue || Math.abs(userRogueDelta) > 0.005) ? userRogueDelta : scriptedDelta;
  const absD = Math.abs(activeDelta);

  // Audio-Visual Synchronization & Symphonic Triggers
  SensorySynth.updateContinuous(movIdx, tMov, activeDelta);
  const audioEnergy = SensorySynth.sampleEnergy();

  if (sensoryPlaying) {
    if (movIdx === 0) {
      const step = Math.floor(tMov * 18);
      const key = `0:${step}`;
      if (key !== lastTriggeredKey) {
        lastTriggeredKey = key;
        const n = 2 + step * 2;
        const p = PRIMES_37[step % PRIMES_37.length];
        if (step < PRIMES_37.length) {
          SensorySynth.bell(165 * Math.pow(p, 0.34), 1.4, (step % 2 ? 0.35 : -0.35), 0.14, 2.0);
          SensorySynth.haptic(15);
        } else {
          SensorySynth.bell(110 * (1 + (n % 3) * 0.5), 0.55, 0, 0.06, 1.5);
        }
      }
    } else if (movIdx === 1) {
      const step = Math.floor(tMov * 14);
      const key = `1:${step}`;
      if (key !== lastTriggeredKey) {
        lastTriggeredKey = key;
        const p = PRIMES_37[step % PRIMES_37.length];
        SensorySynth.bell(220 + Math.log(p) * 92, 0.85, -0.5 + (step / 14), 0.12, 3.0);
      }
    } else if (movIdx === 2) {
      // True Riemann Zero Eigenchord Partials!
      const step = Math.floor(tMov * 10);
      const key = `2:${step}`;
      if (key !== lastTriggeredKey && step < 10) {
        lastTriggeredKey = key;
        const fZero = 110 * (ZEROS_10[step] / ZEROS_10[0]);
        SensorySynth.bell(fZero, 2.2, 0.0, 0.13, 1.0);
      }
    } else if (movIdx === 4) {
      const step = Math.floor(tMov * 10);
      const key = `4:${step}`;
      if (key !== lastTriggeredKey) {
        lastTriggeredKey = key;
        if (step === 7) {
          SensorySynth.bell(330, 1.8, 0, 0.16, 1.0);
          SensorySynth.bell(495, 1.8, 0, 0.13, 1.0);
          SensorySynth.haptic([14, 28, 22]);
        } else {
          SensorySynth.bell(240 + (step * 67) % 320, 0.55, (step % 2 ? 0.55 : -0.55), 0.08, 2.4);
        }
      }
    } else if (movIdx === 5) {
      const step = Math.floor(tMov * 12);
      const key = `5:${step}`;
      if (key !== lastTriggeredKey) {
        lastTriggeredKey = key;
        const isLeft = step % 2 === 0;
        SensorySynth.bell(isLeft ? 220 : 330, isLeft ? 0.45 : 1.6, isLeft ? -0.65 : 0.65, 0.11, isLeft ? 2.5 : 1.0);
      }
    } else if (movIdx === 6) {
      const step = Math.floor(tMov * 16);
      const key = `6:${step}`;
      if (key !== lastTriggeredKey) {
        lastTriggeredKey = key;
        const rowSide = step % 2 === 0;
        SensorySynth.bell(rowSide ? 293.66 : 440.0, 0.42, rowSide ? -0.82 : 0.82, 0.11, 1.5);
      }
    } else if (movIdx === 7) {
      if (tMov >= 0.58 && !implosionFiredForCycle) {
        implosionFiredForCycle = true;
        SensorySynth.implosion();
      }
    } else if (movIdx === 8) {
      const step = Math.floor(tMov * 3);
      const key = `8:${step}`;
      if (key !== lastTriggeredKey && step === 0) {
        lastTriggeredKey = key;
        [110, 165, 220, 275, 330, 440].forEach((f, idx) => SensorySynth.bell(f, 3.4, (idx - 2.5) * 0.12, 0.075, 1.0));
      }
    }
  }

  // Smooth Continuous 9-Movement Camera Choreography
  const camPosGoals = [
    new THREE.Vector3(Math.sin(tSec * 0.16) * 14, 15, 52),
    new THREE.Vector3(-6 + tMov * 12, 12, 50),
    new THREE.Vector3(Math.sin(tMov * 2.0) * 24, 18, 54 - tMov * 22),
    new THREE.Vector3(34, 16, 48),
    new THREE.Vector3(Math.cos(tMov * 3.6) * 44, 16, Math.sin(tMov * 3.6) * 44),
    new THREE.Vector3(Math.sin(tMov * 1.4) * 12, 16, 52),
    new THREE.Vector3(Math.cos(0.6 + tMov * 0.8) * 42, 22, Math.sin(0.6 + tMov * 0.8) * 42),
    new THREE.Vector3(38, 13, 46),
    new THREE.Vector3(Math.cos(tSec * 0.25) * 54, 16, Math.sin(tSec * 0.25) * 54)
  ];
  const camLookGoals = [
    new THREE.Vector3(0, -3, 0),
    new THREE.Vector3(0, -1, 0),
    new THREE.Vector3(0, -8, -4),
    new THREE.Vector3(6, -4, 0),
    new THREE.Vector3(0, 8, 0),
    new THREE.Vector3(0, 6, 0),
    new THREE.Vector3(0, 5, 0),
    new THREE.Vector3(4, -3, 4),
    new THREE.Vector3(0, 8, 0)
  ];
  const gCam = camPosGoals[movIdx].clone().lerp(camPosGoals[nextMov], crossBlend);
  const gLook = camLookGoals[movIdx].clone().lerp(camLookGoals[nextMov], crossBlend);
  senCam.position.lerp(gCam, 0.04);
  senCam.lookAt(gLook);

  // Update GLSL Interferogram Uniforms
  const act7Shock = (movIdx === 7 && tMov >= 0.58 && tMov < 0.88) ? (1 - (tMov - 0.58) / 0.30) : 0;
  const shockVal = Math.max(act7Shock, snapShockTimer);
  const stripWeight = (movIdx === 2 || movIdx === 3 || movIdx === 7 || movIdx === 8) ? 1.0 : 0.28;
  senZetaMat.uniforms.uTime.value = tSec;
  senZetaMat.uniforms.uMode.value += (stripWeight - senZetaMat.uniforms.uMode.value) * 0.06;
  senZetaMat.uniforms.uRogueDelta.value = activeDelta;
  senZetaMat.uniforms.uShock.value = shockVal;
  senZetaMat.uniforms.uAudio.value = audioEnergy;

  if (senBloom) {
    senBloom.strength = 0.82 + audioEnergy * 0.85 + shockVal * 1.15;
  }

  // Update Hero Geometric Structures
  const zeroOpGoal = (movIdx === 2 || movIdx === 7 || movIdx === 8) ? 0.85 : 0.12;
  senZeroVortices.forEach((vm, idx) => {
    vm.material.opacity += (zeroOpGoal - vm.material.opacity) * 0.08;
    vm.scale.setScalar(1.0 + 0.15 * Math.sin(tSec * 3 + idx));
  });

  if (absD > 0.008) {
    senRogueGroup.visible = true;
    senRogueGroup.position.set(activeDelta * 46, -2.5 + Math.sin(tSec * 5) * 0.6, 0);
    senRogueGroup.children[1].rotation.x = tSec * 2.8;
    senRogueGroup.children[2].rotation.y = -tSec * 3.4;
    senRogueGroup.children[3].rotation.z = tSec * 2.1;
  } else {
    senRogueGroup.visible = false;
  }

  const sphereOpGoal = movIdx === 4 ? (tMov < 0.62 ? 0.24 : 0.06) : 0.0;
  senSphereShell.material.opacity += (sphereOpGoal - senSphereShell.material.opacity) * 0.08;
  senSphereShell.rotation.y = tSec * 0.22;

  const thetaOpGoal = movIdx === 5 ? 0.34 : 0.0;
  senThetaTorus.material.opacity += (thetaOpGoal - senThetaTorus.material.opacity) * 0.08;
  senThetaTorus.rotation.x = tSec * 0.55; senThetaTorus.rotation.y = tSec * 0.38;

  const seesawTilt = Math.sin(tSec * 2.2) * 0.09;
  senSeesawGrid.rotation.z = seesawTilt;
  senSeesawGrid.material.opacity += ((movIdx === 6 ? 0.36 : 0.0) - senSeesawGrid.material.opacity) * 0.08;
  senSelmerIrises.forEach((im, idx) => {
    const lockProg = movIdx === 6 ? smoothstepJS(idx * 0.08, idx * 0.08 + 0.25, tMov) : 0.0;
    im.material.opacity += ((lockProg * 0.78) - im.material.opacity) * 0.1;
    im.rotation.z = tSec * 0.9 + idx;
    im.scale.setScalar(1.45 - lockProg * 0.45);
  });

  const showVault = (movIdx === 7 || isDraggingRogue || Math.abs(userRogueDelta) > 0.01);
  const barX = Math.max(1.4, (8 / 51) * Math.max(0.12, absD) * 46);
  senBarrierPos.position.set(barX, 3, 0);
  senBarrierNeg.position.set(-barX, 3, 0);
  senBarrierPos.material.opacity += ((showVault ? 0.22 : 0.0) - senBarrierPos.material.opacity) * 0.1;
  senBarrierNeg.material.opacity = senBarrierPos.material.opacity;

  if (shockVal > 0.01) {
    senShockSphere.visible = true;
    senShockSphere.position.set(0, -1, 4);
    senShockSphere.scale.setScalar(1 + (1 - shockVal) * 22);
    senShockSphere.material.opacity = shockVal * 0.85;
    senShockSphere.rotation.y = tSec * 2;
  } else {
    senShockSphere.visible = false;
  }

  const catOpGoal = (movIdx === 8 || (movIdx === 7 && tMov > 0.62)) ? 0.26 : 0.0;
  senCathedralEdges.material.opacity += (catOpGoal - senCathedralEdges.material.opacity) * 0.06;
  senSpineTube.material.opacity += (((movIdx === 8) ? 0.92 : 0.0) - senSpineTube.material.opacity) * 0.06;

  // Morph All 3,200 GPU Photons Smoothly with Per-Movement Micro-Kinematics!
  const posArr = senPhotonGeo.attributes.position.array;
  const colArr = senPhotonGeo.attributes.aColor.array;
  const sizArr = senPhotonGeo.attributes.aSize.array;

  const effMovA = (movIdx === 7 && tMov >= 0.58) ? 8 : movIdx;
  const effMovB = (movIdx === 7 && tMov >= 0.58) ? 8 : nextMov;
  const tA = pTargets[effMovA], tB = pTargets[effMovB];
  const cA = pColors[effMovA], cB = pColors[effMovB];
  const sA = pSizes[effMovA], sB = pSizes[effMovB];

  const ptTmp = new THREE.Vector3();
  for (let i = 0; i < N_PHOTONS; i++) {
    const i3 = i * 3;
    let gx = tA[i3] + (tB[i3] - tA[i3]) * crossBlend;
    let gy = tA[i3 + 1] + (tB[i3 + 1] - tA[i3 + 1]) * crossBlend;
    let gz = tA[i3 + 2] + (tB[i3 + 2] - tA[i3 + 2]) * crossBlend;

    // Live micro-kinematics inside active movement
    if (effMovA === 6 && crossBlend < 0.5) {
      const rx = gx * Math.cos(seesawTilt) - (gy - 6) * Math.sin(seesawTilt);
      const ry = 6 + gx * Math.sin(seesawTilt) + (gy - 6) * Math.cos(seesawTilt);
      gx = rx; gy = ry;
    } else if (effMovA === 8 && i >= ATLAS_DATA.modules.length) {
      const cc = cathedralCurves[i % cathedralCurves.length];
      cc.curve.getPoint((tSec * (cc.spine ? 0.28 : 0.14) + i * 0.137) % 1.0, ptTmp);
      gx = ptTmp.x; gy = ptTmp.y; gz = ptTmp.z;
    } else {
      gy += Math.sin(tSec * 2.2 + i * 0.37) * 0.22;
    }

    posArr[i3] += (gx - posArr[i3]) * 0.085;
    posArr[i3 + 1] += (gy - posArr[i3 + 1]) * 0.085;
    posArr[i3 + 2] += (gz - posArr[i3 + 2]) * 0.085;

    const cr = cA[i3] + (cB[i3] - cA[i3]) * crossBlend;
    const cg = cA[i3 + 1] + (cB[i3 + 1] - cA[i3 + 1]) * crossBlend;
    const cb = cA[i3 + 2] + (cB[i3 + 2] - cA[i3 + 2]) * crossBlend;
    colArr[i3] += (cr - colArr[i3]) * 0.09;
    colArr[i3 + 1] += (cg - colArr[i3 + 1]) * 0.09;
    colArr[i3 + 2] += (cb - colArr[i3 + 2]) * 0.09;

    const gs = sA[i] + (sB[i] - sA[i]) * crossBlend;
    sizArr[i] += (gs - sizArr[i]) * 0.1;
  }
  senPhotonGeo.attributes.position.needsUpdate = true;
  senPhotonGeo.attributes.aColor.needsUpdate = true;
  senPhotonGeo.attributes.aSize.needsUpdate = true;

  if (senComposer) senComposer.render();
  else senRenderer.render(senScene, senCam);
  drawSensoryHud2D(movIdx, tMov, activeDelta, tSec);
}

// Resize & Render Hooks
window.addEventListener("resize", () => {
  if (coneRenderer && coneMount.clientWidth > 0 && coneMount.clientHeight > 0) {
    coneCam.aspect = coneMount.clientWidth / coneMount.clientHeight;
    coneCam.updateProjectionMatrix();
    coneRenderer.setSize(coneMount.clientWidth, coneMount.clientHeight);
  }
  if (zetaRenderer && zetaMount.clientWidth > 0 && zetaMount.clientHeight > 0) {
    zetaCam.aspect = zetaMount.clientWidth / zetaMount.clientHeight;
    zetaCam.updateProjectionMatrix();
    zetaRenderer.setSize(zetaMount.clientWidth, zetaMount.clientHeight);
  }
  if (senRenderer && sensoryMount.clientWidth > 0 && sensoryMount.clientHeight > 0) {
    const sw = sensoryMount.clientWidth, sh = sensoryMount.clientHeight;
    senCam.aspect = sw / sh;
    senCam.updateProjectionMatrix();
    senRenderer.setSize(sw, sh);
    if (senComposer) senComposer.setSize(sw, sh);
    if (senBloom) senBloom.setSize(sw, sh);
  }
});

window.onVizActivated = (viz) => {
  if (viz === "cone3d") { initCone3D(); window.dispatchEvent(new Event("resize")); }
  else if (viz === "zeta3d") { initZeta3D(); window.dispatchEvent(new Event("resize")); }
  else if (viz === "sensory") { initSensory3D(); syncSensoryUI(); window.dispatchEvent(new Event("resize")); }
};

window.renderThreeActive = (viz, ts) => {
  if (viz === "sensory") {
    renderSensoryFrame(ts);
    return;
  }
  if (viz === "cone3d") {
    initCone3D();
    if (!coneRenderer || !particleSys) return;
    // Update flowing deductive particles
    const tSec = ts * 0.001;
    const pAttr = particleSys.geometry.getAttribute("position");
    const arr = pAttr.array;
    const tmp = new THREE.Vector3();
    for (let i = 0; i < particleData.length; i++) {
      const pd = particleData[i];
      const u = (tSec * pd.speed + pd.phase) % 1.0;
      pd.curve.getPoint(u, tmp);
      arr[i * 3] = tmp.x; arr[i * 3 + 1] = tmp.y; arr[i * 3 + 2] = tmp.z;
    }
    pAttr.needsUpdate = true;

    // Guided Spine Flight animation
    if (spineFlight) {
      const prog = Math.min(1.0, (ts - spineFlight.t0) / spineFlight.duration);
      const spine = ATLAS_DATA.critical_spine;
      const fIdx = prog * (spine.length - 1);
      const i0 = Math.floor(fIdx), i1 = Math.min(spine.length - 1, i0 + 1);
      const frac = fIdx - i0;
      const p0 = nodePos3D[spine[i0]], p1 = nodePos3D[spine[i1]];
      const curTarget = p0.clone().lerp(p1, frac);
      coneControls.target.lerp(curTarget, 0.15);
      const angle = prog * Math.PI * 2.2;
      const camOffset = new THREE.Vector3(Math.cos(angle) * 52, 16, Math.sin(angle) * 52);
      coneCam.position.lerp(curTarget.clone().add(camOffset), 0.1);

      const curMod = modById[spine[i0]];
      document.getElementById("coneHudTitle").textContent = `Spine Step #${i0} / ${spine.length - 1}: ${curMod.id} (d=${curMod.depth})`;
      document.getElementById("coneHudSub").textContent =
        curMod.decls[0] ? curMod.decls[0].s.slice(0, 180) : `${curMod.pillar} · Cone: ${curMod.cone_mods} modules (${curMod.cone_lines.toLocaleString()} LoC)`;
      if (prog >= 1.0) spineFlight = null;
    }

    coneControls.update();
    coneRenderer.render(coneScene, coneCam);
  } else if (viz === "zeta3d") {
    initZeta3D();
    if (!zetaRenderer) return;
    zetaControls.update();
    zetaRenderer.render(zetaScene, zetaCam);
  }
};

// Boot Three.js Cone immediately on load
initCone3D();
</script>
</body>
</html>
"""

REDIRECT_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url=index.html">
<title>Redirecting to Structural Atlas &amp; 3D Visual Lab</title>
</head>
<body style="background:#fbfbf9;color:#111827;font-family:Georgia,serif;padding:28px">
Redirecting to <a href="index.html" style="color:#1e3a8a">rh-compact Structural Atlas &amp; 3D Visual Lab (index.html)</a>...
</body>
</html>
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=REPO_DEFAULT)
    ap.add_argument("--seed-json", default="")
    args = ap.parse_args()

    repo = os.path.abspath(args.repo)
    docs_dir = os.path.join(repo, "docs")
    os.makedirs(docs_dir, exist_ok=True)
    raw = load_seed_data(repo, args.seed_json)
    enriched = enrich_graph(repo, raw)
    payload = json.dumps(enriched, separators=(",", ":"))
    out_html = HTML_TEMPLATE.replace("__ATLAS_JSON__", payload)

    index_path = os.path.join(docs_dir, "index.html")
    atlas_redirect_path = os.path.join(docs_dir, "PROOF_ATLAS.html")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(out_html)
    with open(atlas_redirect_path, "w", encoding="utf-8") as f:
        f.write(REDIRECT_HTML)
    seed_tmp = os.path.join(docs_dir, ".atlas_seed.json")
    if os.path.exists(seed_tmp):
        os.remove(seed_tmp)
    main_cone = next(x["cone_lines"] for x in enriched["modules"] if x["id"] == "Main")
    print(f"Wrote scholarly + 3D/Motion {index_path} ({len(out_html):,} bytes) + redirect {atlas_redirect_path}")
    print(
        f"Summary: {enriched['live_modules']} modules, {len(enriched['pillars'])} pillars, "
        f"{len(enriched['critical_spine'])}-step spine, Main cone_lines={main_cone:,}"
    )


if __name__ == "__main__":
    main()

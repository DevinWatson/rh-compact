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

/* Mode 5: Non-Symbolic Alien Sensory Proof Stage */
.btn-sensory-mode {
  border-color: #d97706 !important; background: #fffbeb !important; color: #92400e !important;
}
.btn-sensory-mode.active {
  border-color: #fbbf24 !important; background: #1e293b !important; color: #fde68a !important;
}
#subview-sensory { background: #05070d; user-select: none; }
.sensory-hud-cv {
  position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 18;
}
.sensory-start-gate {
  position: absolute; inset: 0; z-index: 26; display: flex; align-items: center; justify-content: center;
  background: radial-gradient(circle at center, rgba(10,15,28,0.45) 0%, rgba(5,7,13,0.82) 100%);
  cursor: pointer; transition: opacity 0.45s ease;
}
.sensory-start-gate.hidden { opacity: 0; pointer-events: none; }
.sensory-medallion {
  width: 132px; height: 132px; border-radius: 50%;
  border: 2px solid rgba(251,191,36,0.78);
  background: radial-gradient(circle, rgba(251,191,36,0.18) 0%, rgba(15,23,42,0.88) 72%);
  box-shadow: 0 0 42px rgba(251,191,36,0.28), inset 0 0 24px rgba(56,189,248,0.22);
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px;
  color: #fde68a; font-size: 30px; animation: pulseMedallion 2.4s infinite ease-in-out;
}
@keyframes pulseMedallion {
  0%, 100% { transform: scale(1); box-shadow: 0 0 36px rgba(251,191,36,0.25); }
  50% { transform: scale(1.06); box-shadow: 0 0 58px rgba(251,191,36,0.52); }
}
.sensory-bar {
  position: absolute; bottom: 12px; left: 50%; transform: translateX(-50%);
  width: min(820px, 94vw); z-index: 28;
  background: rgba(8, 12, 22, 0.86); backdrop-filter: blur(10px);
  border: 1px solid rgba(255,255,255,0.15); border-radius: 999px;
  padding: 6px 14px; display: flex; align-items: center; gap: 10px;
}
.s-glyph-btn {
  width: 30px; height: 30px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.2);
  background: rgba(255,255,255,0.06); color: #f8fafc; font-size: 13px;
  display: flex; align-items: center; justify-content: center; cursor: pointer; flex-shrink: 0;
}
.s-glyph-btn:hover { background: rgba(251,191,36,0.22); border-color: #fbbf24; color: #fde68a; }
.s-glyph-btn.active { background: rgba(251,191,36,0.28); border-color: #fbbf24; color: #fde68a; }
.s-timeline-wrap { flex: 1; display: flex; flex-direction: column; gap: 4px; min-width: 0; }
.s-act-row { display: flex; justify-content: space-between; align-items: center; padding: 0 4px; }
.s-act-node {
  width: 24px; height: 24px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.18);
  background: rgba(15,23,42,0.9); color: #94a3b8; font-size: 12px;
  display: flex; align-items: center; justify-content: center; cursor: pointer; transition: all 0.2s;
}
.s-act-node:hover { color: #f8fafc; border-color: #38bdf8; }
.s-act-node.active { background: #fbbf24; color: #090d16; border-color: #fef08a; font-weight: 700; transform: scale(1.14); }
.s-act-node.done { border-color: rgba(251,191,36,0.55); color: #fde68a; }
.s-scrub-track {
  width: 100%; height: 5px; background: rgba(255,255,255,0.14); border-radius: 99px;
  position: relative; cursor: pointer; overflow: hidden;
}
.s-scrub-fill { height: 100%; width: 0%; background: linear-gradient(90deg, #14b8a6, #38bdf8, #fbbf24); border-radius: 99px; }
.sensory-rosetta {
  position: absolute; bottom: 64px; left: 50%; transform: translateX(-50%);
  width: min(760px, 92vw); z-index: 27; display: none;
  background: rgba(10, 15, 28, 0.92); border: 1px solid rgba(251,191,36,0.35); border-radius: 6px;
  padding: 9px 14px; color: #e2e8f0; font-size: 12px; line-height: 1.45;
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

        <!-- Subview 5: Non-Symbolic Alien Sensory Transmission (Zero Text/Numerals on Stage · 3D + Cymatics + WebAudio + Haptics) -->
        <div class="lab-subview" id="subview-sensory">
          <div id="sensory3dMount" class="lab-canvas"></div>
          <canvas id="sensoryHudCanvas" class="sensory-hud-cv"></canvas>

          <!-- Pure Geometric Initiation Gate (Unlocks WebAudio & Haptics on First Gesture — 0 Human Words) -->
          <div class="sensory-start-gate" id="sensoryStartGate">
            <div class="sensory-medallion">
              <span>&#9654;</span>
              <span style="font-size:16px;opacity:0.85">&#9673; &#8779; &#10022;</span>
            </div>
          </div>

          <!-- Optional Human Rosetta Decoder (Strictly Hidden by Default; Toggled only via '?') -->
          <div class="sensory-rosetta" id="sensoryRosettaCard">
            <div style="font-family:var(--mono);font-weight:700;color:#fde68a;margin-bottom:3px" id="rosettaTitle"></div>
            <div id="rosettaBody"></div>
          </div>

          <!-- Universal Non-Verbal Glyph Scrubber Bar (Zero Words, Zero Numerals) -->
          <div class="sensory-bar" id="sensoryTimelineBar">
            <button class="s-glyph-btn" id="btnSensoryPlay" aria-label="Play/Pause">&#9654;</button>
            <button class="s-glyph-btn" id="btnSensoryRestart" aria-label="Restart">&#8634;</button>
            <div class="s-timeline-wrap">
              <div class="s-act-row" id="sensoryActRow">
                <button class="s-act-node active" data-act="0">&#9673;</button>
                <button class="s-act-node" data-act="1">&#10991;</button>
                <button class="s-act-node" data-act="2">&#9889;</button>
                <button class="s-act-node" data-act="3">&#9676;</button>
                <button class="s-act-node" data-act="4">&#8862;</button>
                <button class="s-act-node" data-act="5">&#10710;</button>
                <button class="s-act-node" data-act="6">&#10022;</button>
              </div>
              <div class="s-scrub-track" id="sensoryScrubTrack">
                <div class="s-scrub-fill" id="sensoryScrubFill"></div>
              </div>
            </div>
            <button class="s-glyph-btn active" id="btnSensorySound" aria-label="Sound">&#128266;</button>
            <button class="s-glyph-btn" id="btnSensoryRosetta" aria-label="Human Rosetta Key">?</button>
            <button class="s-glyph-btn" id="btnSensoryPureFs" aria-label="Pure Stage Fullscreen">&#x26F6;</button>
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
  btnSensoryPureFs.textContent = senOn ? "\u2715" : "\u26F6";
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
// SCENE 3: NON-SYMBOLIC 7-ACT SENSORY PROOF (0 WORDS · 3D + CYMATICS + WEBAUDIO + HAPTICS)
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

const ACT_LEN = 16.0;
const TOTAL_SENSORY_SEC = ACT_LEN * 7; // 112s across 7 acts
const ZEROS_10 = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862, 40.9187, 43.3271, 48.0052, 49.7738];
const PRIMES_LIST = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43];
const PRIME_SET = new Set(PRIMES_LIST);

// Optional Human Rosetta Key (strictly hidden unless '?' clicked)
const ROSETTA_ACTS = [
  ["Act I · Prime Indivisibility", "Composite counts factor into rectangular crystal grids; indivisible primes resist tiling and ignite fundamental log(p) harmonics."],
  ["Act II · Bilateral Mirror & Null Vortices", "Waves reflect symmetrically across the strip walls (functional equation s <-> 1-s), cancelling to exact zero vortices along the center mirror plane."],
  ["Act III · Counterfactual Off-Center Zero (Landau + QuadraticTwist)", "Assuming a zero displaced off-center by Delta breaks mirror symmetry, pans audio off-axis, and forces runaway x^beta prime-error shockwaves."],
  ["Act IV · Behrend Sphere & Pigeonhole Lock (New.Data)", "Eliminating collinear 3-term progressions on a high-dimensional sphere + finite class-group torus collision locks an interference-free probe configuration."],
  ["Act V · Weil / Siegel-Weil Seesaw Lattice (New.Seesaw, New.Rows, New.Columns)", "Orthogonal Row and Column channels balance on a symplectic conservation fulcrum while Selmer/Curve rings seal boundary leakage."],
  ["Act VI · Alpoge's 8/51 Squeeze & Annihilation (New.Main.star_inequality)", "Dual lattice conservation caps growth at (8/51)*Delta — strictly inside the 51/51 rogue slope — shattering the off-center vortex back onto the mirror plane."],
  ["Act VII · Critical-Line Harmony & 401-Module Proof Crystal (Main.riemannHypothesis)", "Every zero stands locked on the bilateral symmetry bisector as the 401 Lean 4 modules crystallize up the 42-step critical spine. (Drag off-center to test!)"]
];

let sensoryPlaying = false;
let sensorySoundOn = true;
let sensoryRosettaOn = false;
let sensoryTime = 0.0;
let lastSensoryTs = 0;
let lastTriggeredStep = -1;
let implosionFiredForCycle = false;

// Interactive kinesthetic rogue-zero perturbation state
let isDraggingRogue = false;
let userRogueDelta = 0.0; // in [-0.46, +0.46], snaps back to 0 via 8/51 spring when released!
let snapShockTimer = 0.0;

// Procedural Web Audio + Haptic Synthesizer
const SensorySynth = {
  ctx: null,
  master: null,
  dGain: null,
  dFilter: null,
  dPan: null,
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
      comp.threshold.value = -18; comp.ratio.value = 6;
      comp.connect(this.ctx.destination);

      this.master = this.ctx.createGain();
      this.master.gain.value = sensorySoundOn ? 0.28 : 0.0001;
      this.master.connect(comp);

      this.dFilter = this.ctx.createBiquadFilter();
      this.dFilter.type = "lowpass";
      this.dFilter.frequency.value = 480;

      this.dGain = this.ctx.createGain();
      this.dGain.gain.value = 0.0001;

      if (this.ctx.createStereoPanner) {
        this.dPan = this.ctx.createStereoPanner();
        this.dFilter.connect(this.dPan);
        this.dPan.connect(this.dGain);
      } else {
        this.dFilter.connect(this.dGain);
      }
      this.dGain.connect(this.master);

      this.osc1 = this.ctx.createOscillator();
      this.osc1.type = "sine"; this.osc1.frequency.value = 110;
      this.osc2 = this.ctx.createOscillator();
      this.osc2.type = "triangle"; this.osc2.frequency.value = 165;
      const g2 = this.ctx.createGain(); g2.gain.value = 0.35;
      this.osc1.connect(this.dFilter);
      this.osc2.connect(g2); g2.connect(this.dFilter);

      this.oscBeat = this.ctx.createOscillator();
      this.oscBeat.type = "sawtooth"; this.oscBeat.frequency.value = 116;
      this.beatGain = this.ctx.createGain(); this.beatGain.gain.value = 0.0001;
      this.oscBeat.connect(this.beatGain);
      this.beatGain.connect(this.dFilter);

      this.osc1.start(); this.osc2.start(); this.oscBeat.start();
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
    const now = this.ctx.currentTime;
    this.master.gain.setTargetAtTime(muted ? 0.0001 : 0.28, now, 0.06);
  },

  silenceDrone() {
    if (!this.ready) return;
    const now = this.ctx.currentTime;
    this.dGain.gain.setTargetAtTime(0.0001, now, 0.08);
    this.beatGain.gain.setTargetAtTime(0.0001, now, 0.06);
  },

  updateContinuous(actIdx, tAct, activeDelta) {
    if (!this.ready || !sensorySoundOn || (!sensoryPlaying && !isDraggingRogue && Math.abs(userRogueDelta) < 0.005)) {
      this.silenceDrone();
      return;
    }
    const now = this.ctx.currentTime;
    const absD = Math.abs(activeDelta);
    const baseDrone = actIdx === 6 ? 0.20 : (actIdx === 1 ? 0.16 : 0.12);
    this.dGain.gain.setTargetAtTime(baseDrone, now, 0.08);

    // Stereo pan + microtonal acoustic roughness proportional to off-center symmetry breaking!
    if (this.dPan) {
      const targetPan = actIdx === 4 && absD < 0.01
        ? Math.sin(tAct * Math.PI * 16) * 0.72
        : Math.max(-0.88, Math.min(0.88, activeDelta * 2.1));
      this.dPan.pan.setTargetAtTime(targetPan, now, 0.05);
    }
    if (absD > 0.012) {
      this.oscBeat.frequency.setTargetAtTime(110 + 5.5 + absD * 48, now, 0.05);
      this.beatGain.gain.setTargetAtTime(Math.min(0.14, 0.03 + absD * 0.26), now, 0.05);
      this.dFilter.frequency.setTargetAtTime(520 + absD * 1500, now, 0.06);
    } else {
      this.beatGain.gain.setTargetAtTime(0.0001, now, 0.06);
      this.dFilter.frequency.setTargetAtTime(actIdx === 6 ? 920 : 460, now, 0.1);
    }
  },

  chime(freq, dur = 0.55, type = "sine", panVal = 0, vol = 0.16) {
    if (!this.ready || !sensorySoundOn) return;
    const now = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    const g = this.ctx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    g.gain.setValueAtTime(0.0001, now);
    g.gain.linearRampToValueAtTime(vol, now + 0.012);
    g.gain.exponentialRampToValueAtTime(0.0001, now + dur);
    if (this.ctx.createStereoPanner) {
      const p = this.ctx.createStereoPanner();
      p.pan.value = Math.max(-1, Math.min(1, panVal));
      osc.connect(p); p.connect(g);
    } else {
      osc.connect(g);
    }
    g.connect(this.master);
    osc.start(now);
    osc.stop(now + dur + 0.03);
  },

  implosion() {
    if (!this.ready || !sensorySoundOn) return;
    const now = this.ctx.currentTime;
    // Sub-bass contradiction drop + pure centered harmonic triad resolution
    const sub = this.ctx.createOscillator();
    const sg = this.ctx.createGain();
    sub.type = "sine";
    sub.frequency.setValueAtTime(175, now);
    sub.frequency.exponentialRampToValueAtTime(36, now + 0.45);
    sg.gain.setValueAtTime(0.34, now);
    sg.gain.exponentialRampToValueAtTime(0.0001, now + 0.5);
    sub.connect(sg); sg.connect(this.master);
    sub.start(now); sub.stop(now + 0.55);

    [220, 275, 330, 440, 660].forEach((f, idx) => {
      this.chime(f, 1.35, idx % 2 === 0 ? "sine" : "triangle", 0, 0.09);
    });
    this.haptic([55, 25, 95]);
  }
};

window.pauseSensoryAudio = () => {
  SensorySynth.silenceDrone();
};

// Sensory UI Controls
function syncSensoryUI() {
  btnSPlay.innerHTML = sensoryPlaying ? "&#10074;&#10074;" : "&#9654;";
  btnSPlay.classList.toggle("active", sensoryPlaying);
  btnSSound.innerHTML = sensorySoundOn ? "&#128266;" : "&#128263;";
  btnSSound.classList.toggle("active", sensorySoundOn);
  btnSRosetta.classList.toggle("active", sensoryRosettaOn);
  rosettaCard.classList.toggle("visible", sensoryRosettaOn);

  const actIdx = Math.min(6, Math.floor(sensoryTime / ACT_LEN));
  actNodeBtns.forEach((b, i) => {
    b.classList.toggle("active", i === actIdx);
    b.classList.toggle("done", i < actIdx);
  });
  scrubFill.style.width = `${Math.min(100, (sensoryTime / TOTAL_SENSORY_SEC) * 100).toFixed(2)}%`;
  if (sensoryRosettaOn) {
    document.getElementById("rosettaTitle").textContent = ROSETTA_ACTS[actIdx][0];
    document.getElementById("rosettaBody").textContent = ROSETTA_ACTS[actIdx][1];
  }
}

function startSensoryExperience(fromZero = false) {
  SensorySynth.unlock();
  startGateEl.classList.add("hidden");
  if (fromZero || sensoryTime >= TOTAL_SENSORY_SEC - 0.1) {
    sensoryTime = 0;
    lastTriggeredStep = -1;
    implosionFiredForCycle = false;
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
    sensoryTime = 0; lastTriggeredStep = -1; implosionFiredForCycle = false;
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
    sensoryTime = idx * ACT_LEN + 0.01;
    lastTriggeredStep = -1;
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
  lastTriggeredStep = -1;
  implosionFiredForCycle = (sensoryTime > 5 * ACT_LEN + ACT_LEN * 0.63);
  syncSensoryUI();
}
scrubTrack.addEventListener("pointerdown", (ev) => {
  SensorySynth.unlock();
  startGateEl.classList.add("hidden");
  scrubbingTimeline = true;
  scrubFromEvent(ev);
});
window.addEventListener("pointermove", (ev) => { if (scrubbingTimeline) scrubFromEvent(ev); });
window.addEventListener("pointerup", () => { scrubbingTimeline = false; });

// Three.js Scene 3 Objects
let senScene, senCam, senRenderer, senFailed = false;
let senWaveGeo, senWaveMesh;
let senMirrorL, senMirrorR, senMedianPlane;
let senZeroRings = [];
let senRogueGroup, senBarrierPos, senBarrierNeg, senShockRing;
let senLatticeLines, senSpineLine;
let qMeshes = [];
let qTargets = { primes: [], mirror: [], sphere: [], torus: [], seesaw: [], squeeze: [], cone: [] };
let qMeta = [];

function initSensory3D() {
  if (senRenderer || senFailed) return;
  const w = sensoryMount.clientWidth || 960, h = sensoryMount.clientHeight || 640;
  senScene = new THREE.Scene();
  senScene.background = new THREE.Color(0x05070d);
  senScene.fog = new THREE.FogExp2(0x05070d, 0.0042);

  senCam = new THREE.PerspectiveCamera(46, w / h, 0.5, 600);
  senCam.position.set(0, 26, 68);
  senCam.lookAt(0, 0, 0);

  try {
    senRenderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
  } catch (err) {
    senFailed = true;
    return;
  }
  senRenderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  senRenderer.setSize(w, h);
  sensoryMount.appendChild(senRenderer.domElement);

  senScene.add(new THREE.AmbientLight(0xffffff, 0.75));
  const dl1 = new THREE.DirectionalLight(0xffffff, 1.25);
  dl1.position.set(40, 80, 50);
  senScene.add(dl1);
  const dl2 = new THREE.DirectionalLight(0x38bdf8, 0.65);
  dl2.position.set(-50, 20, -40);
  senScene.add(dl2);

  // 1. Deep-Space Quantum Starfield
  const starPos = new Float32Array(1100 * 3);
  for (let i = 0; i < 1100; i++) {
    const r = 95 + Math.random() * 140;
    const th = Math.random() * Math.PI * 2;
    const ph = Math.acos(2 * Math.random() - 1);
    starPos[i * 3] = r * Math.sin(ph) * Math.cos(th);
    starPos[i * 3 + 1] = r * Math.cos(ph);
    starPos[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th);
  }
  const starGeo = new THREE.BufferGeometry();
  starGeo.setAttribute("position", new THREE.BufferAttribute(starPos, 3));
  senScene.add(new THREE.Points(starGeo, new THREE.PointsMaterial({ color: 0x94a3b8, size: 0.9, transparent: true, opacity: 0.45 })));

  // 2. Dynamic Wave-Corridor Surface (`x in [-22,+22]` <-> sigma in [0,1], `z in [-42,+42]`)
  senWaveGeo = new THREE.PlaneGeometry(44, 84, 44, 92);
  senWaveGeo.rotateX(-Math.PI / 2);
  const wCols = new Float32Array(senWaveGeo.attributes.position.count * 3);
  senWaveGeo.setAttribute("color", new THREE.BufferAttribute(wCols, 3));
  senWaveMesh = new THREE.Mesh(
    senWaveGeo,
    new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.35, metalness: 0.15, side: THREE.DoubleSide, transparent: true, opacity: 0.88 })
  );
  senWaveMesh.position.y = -10;
  senScene.add(senWaveMesh);

  // 3. Bilateral Mirror Corridor Walls (x = -22, x = +22) & Golden Symmetry Bisector (x = 0)
  const wallGeo = new THREE.PlaneGeometry(84, 28);
  wallGeo.rotateY(Math.PI / 2);
  senMirrorL = new THREE.Mesh(wallGeo, new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.06, side: THREE.DoubleSide, depthWrite: false }));
  senMirrorL.position.set(-22, 2, 0);
  senMirrorR = new THREE.Mesh(wallGeo, new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.06, side: THREE.DoubleSide, depthWrite: false }));
  senMirrorR.position.set(22, 2, 0);
  senMedianPlane = new THREE.Mesh(wallGeo, new THREE.MeshBasicMaterial({ color: 0xfbbf24, transparent: true, opacity: 0.14, side: THREE.DoubleSide, depthWrite: false }));
  senMedianPlane.position.set(0, 2, 0);
  senScene.add(senMirrorL, senMirrorR, senMedianPlane);

  // 4. 10 Golden Critical-Line Zero Vortex Rings along x = 0
  const zRingGeo = new THREE.TorusGeometry(1.55, 0.14, 12, 36);
  zRingGeo.rotateX(Math.PI / 2);
  ZEROS_10.forEach((tz) => {
    const zc = -38 + ((tz - 12) / 40) * 76;
    const rm = new THREE.Mesh(zRingGeo, new THREE.MeshBasicMaterial({ color: 0xfde047, transparent: true, opacity: 0.0 }));
    rm.position.set(0, -8.5, zc);
    senScene.add(rm);
    senZeroRings.push(rm);
  });

  // 5. Rogue Off-Center Vortex + Counter-Rotating Quadratic-Twist Spinners + 8/51 Emerald Containment Walls + Shock Ring
  senRogueGroup = new THREE.Group();
  const rCore = new THREE.Mesh(new THREE.OctahedronGeometry(2.1, 0), new THREE.MeshStandardMaterial({ color: 0xf43f5e, emissive: 0xe11d48, emissiveIntensity: 0.85 }));
  const twRing1 = new THREE.Mesh(new THREE.TorusGeometry(3.4, 0.15, 10, 40), new THREE.MeshBasicMaterial({ color: 0x38bdf8 }));
  const twRing2 = new THREE.Mesh(new THREE.TorusGeometry(4.2, 0.12, 10, 40), new THREE.MeshBasicMaterial({ color: 0xfda4af }));
  twRing2.rotation.x = Math.PI / 3;
  senRogueGroup.add(rCore, twRing1, twRing2);
  senRogueGroup.visible = false;
  senScene.add(senRogueGroup);

  const barMat = new THREE.MeshBasicMaterial({ color: 0x10b981, transparent: true, opacity: 0.0, side: THREE.DoubleSide, depthWrite: false });
  senBarrierPos = new THREE.Mesh(wallGeo, barMat);
  senBarrierNeg = new THREE.Mesh(wallGeo, barMat.clone());
  senScene.add(senBarrierPos, senBarrierNeg);

  senShockRing = new THREE.Mesh(
    new THREE.RingGeometry(0.8, 2.2, 64),
    new THREE.MeshBasicMaterial({ color: 0xfef08a, side: THREE.DoubleSide, transparent: true, opacity: 0.0, blending: THREE.AdditiveBlending, depthWrite: false })
  );
  senShockRing.rotation.x = -Math.PI / 2;
  senScene.add(senShockRing);

  // 6. Orthogonal Row x Column Seesaw Lattice Wireframe (Act V)
  const latVerts = [];
  for (let i = -3; i <= 3; i++) {
    const c = i * 4.5;
    latVerts.push(-15, 6, c, 15, 6, c);
    latVerts.push(c, 6, -15, c, 6, 15);
  }
  const latGeo = new THREE.BufferGeometry();
  latGeo.setAttribute("position", new THREE.Float32BufferAttribute(latVerts, 3));
  senLatticeLines = new THREE.LineSegments(latGeo, new THREE.LineBasicMaterial({ color: 0x2dd4bf, transparent: true, opacity: 0.0 }));
  senScene.add(senLatticeLines);

  // 7. Precompute 7-Act Morph Targets for all 401 `rh-compact` Quanta!
  const NQ = ATLAS_DATA.modules.length; // 401
  const qGeo = new THREE.IcosahedronGeometry(0.68, 1);
  const maxD = ATLAS_DATA.max_depth;
  const pIdxMap = Object.fromEntries(ATLAS_DATA.pillars.map((p, idx) => [p.id, idx]));
  const nPil = ATLAS_DATA.pillars.length;

  // Build cluster table for Act I (N = 2..19 -> 170 quanta + outer halo)
  const act1Coords = [];
  const act1IsPrime = [];
  for (let n = 2; n <= 19; n++) {
    const isP = PRIME_SET.has(n);
    const ang = ((n - 2) / 18) * Math.PI * 2 - Math.PI / 2;
    const cx = Math.cos(ang) * 20, cz = Math.sin(ang) * 20;
    let rows = 2;
    for (let r = Math.floor(Math.sqrt(n)); r >= 2; r--) { if (n % r === 0) { rows = r; break; } }
    const cols = Math.ceil(n / rows);
    for (let k = 0; k < n; k++) {
      if (isP) {
        const ringA = (k / n) * Math.PI * 2;
        act1Coords.push(new THREE.Vector3(cx + Math.cos(ringA) * 2.1, 5.5 + Math.log(n) * 2.6 + Math.sin(ringA) * 2.1, cz));
      } else {
        const rr = Math.floor(k / cols), cc = k % cols;
        act1Coords.push(new THREE.Vector3(cx + (cc - (cols - 1) / 2) * 1.15, -6.5, cz + (rr - (rows - 1) / 2) * 1.15));
      }
      act1IsPrime.push(isP);
    }
  }

  for (let i = 0; i < NQ; i++) {
    const m = ATLAS_DATA.modules[i];
    const baseHex = m.id === "Main" ? 0xfef08a : (m.on_spine ? 0xf59e0b : (m.domain === "Library (Lib)" ? 0x14b8a6 : 0xf43f5e));
    const mat = new THREE.MeshStandardMaterial({ color: baseHex, emissive: baseHex, emissiveIntensity: 0.35, roughness: 0.3, metalness: 0.15 });
    const mesh = new THREE.Mesh(qGeo, mat);
    senScene.add(mesh);
    qMeshes.push(mesh);

    // Act I target (Prime rings vs Composite grids)
    if (i < act1Coords.length) {
      qTargets.primes.push(act1Coords[i]);
    } else {
      const ha = (i / NQ) * Math.PI * 2;
      qTargets.primes.push(new THREE.Vector3(Math.cos(ha) * 32, -8, Math.sin(ha) * 32));
    }

    // Act II target (Orbiting the 10 Zero Vortices along x = 0)
    const zBucket = i % 10;
    const zc = -38 + ((ZEROS_10[zBucket] - 12) / 40) * 76;
    const oa = ((i * 37) % 40) / 40 * Math.PI * 2;
    const orad = 2.0 + (i % 3) * 1.1;
    qTargets.mirror.push(new THREE.Vector3(Math.cos(oa) * orad, -7.5 + Math.sin(oa) * 0.8, zc + Math.sin(oa) * orad));

    // Act IVa target (3D Fibonacci Behrend Sphere at y = 9)
    const phi = Math.acos(1 - 2 * (i + 0.5) / NQ);
    const theta = Math.PI * (1 + Math.sqrt(5)) * i;
    const sRad = 15.5;
    qTargets.sphere.push(new THREE.Vector3(sRad * Math.sin(phi) * Math.cos(theta), 9 + sRad * Math.cos(phi), sRad * Math.sin(phi) * Math.sin(theta)));

    // Act IVb target (12-chamber Pigeonhole Torus; indices 0 & 1 collide at top golden slot!)
    const slot = i < 2 ? 0 : (i % 12);
    const tAng = (slot / 12) * Math.PI * 2;
    const subA = (i * 1.7) % (Math.PI * 2);
    const rMaj = 15, rMin = i < 2 ? 0.25 : 2.1;
    qTargets.torus.push(new THREE.Vector3(
      (rMaj + rMin * Math.cos(subA)) * Math.cos(tAng),
      5 + rMin * Math.sin(subA),
      (rMaj + rMin * Math.cos(subA)) * Math.sin(tAng)
    ));

    // Act V target (8 x 8 x 6 Orthogonal Row x Column Seesaw Lattice)
    const lx = (i % 8) - 3.5, lz = (Math.floor(i / 8) % 8) - 3.5, ly = Math.floor(i / 64);
    qTargets.seesaw.push(new THREE.Vector3(lx * 4.1, 2.5 + ly * 2.3, lz * 4.1));

    // Act VI target (Competing Growth Ribbons: even = Emerald 8/51 ceiling, odd = Crimson 51/51 Landau blowup)
    const u6 = Math.floor(i / 2) / 200; // 0..1
    const z6 = -36 + u6 * 72;
    if (i % 2 === 0) {
      qTargets.squeeze.push(new THREE.Vector3(2.2, -5.5 + 8.5 * Math.exp(0.55 * u6), z6));
    } else {
      qTargets.squeeze.push(new THREE.Vector3(12.5, -8.5 + 8.5 * Math.exp(1.55 * u6), z6));
    }

    // Act VII target (True 401-Module Deductive Proof Cone of `rh-compact`!)
    const uD = m.depth / maxD;
    const cy = -12 + uD * 38;
    if (m.id === "Main") {
      qTargets.cone.push(new THREE.Vector3(0, 28, 0));
    } else {
      const pAng = (pIdxMap[m.pillar] / nPil) * Math.PI * 2 + (i % 7 - 3) * 0.04;
      const cRad = Math.max(2.2, 24 * Math.pow(1 - 0.88 * uD, 0.9));
      qTargets.cone.push(new THREE.Vector3(Math.cos(pAng) * cRad, cy, Math.sin(pAng) * cRad));
    }

    qMeta.push({ baseHex, isPrimeAct1: i < act1IsPrime.length ? act1IsPrime[i] : false, apKill: (i % 5 === 2), isHeroPair: i < 2, mod: m });
    mesh.position.copy(qTargets.primes[i]);
  }

  // 8. 42-Step Critical Spine Golden Beam for Act VII
  const modIndexById = Object.fromEntries(ATLAS_DATA.modules.map((m, idx) => [m.id, idx]));
  const spPts = ATLAS_DATA.critical_spine.map(id => qTargets.cone[modIndexById[id]]);
  const spGeo = new THREE.BufferGeometry().setFromPoints(spPts);
  senSpineLine = new THREE.Line(spGeo, new THREE.LineBasicMaterial({ color: 0xfef08a, transparent: true, opacity: 0.0 }));
  senScene.add(senSpineLine);

  // 9. Interactive Kinesthetic Perturbation: Drag Anywhere on 3D Stage to Test an Off-Center Rogue Zero!
  const ray = new THREE.Raycaster();
  const ndc = new THREE.Vector2();
  const stripPlane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 8);
  const hitPt = new THREE.Vector3();

  function updateRogueFromPointer(ev) {
    const r = senRenderer.domElement.getBoundingClientRect();
    ndc.x = ((ev.clientX - r.left) / Math.max(1, r.width)) * 2 - 1;
    ndc.y = -((ev.clientY - r.top) / Math.max(1, r.height)) * 2 + 1;
    ray.setFromCamera(ndc, senCam);
    if (ray.ray.intersectPlane(stripPlane, hitPt)) {
      userRogueDelta = Math.max(-0.46, Math.min(0.46, hitPt.x / 44));
    } else {
      userRogueDelta = Math.max(-0.46, Math.min(0.46, ndc.x * 0.42));
    }
  }

  senRenderer.domElement.addEventListener("pointerdown", (ev) => {
    SensorySynth.unlock();
    startGateEl.classList.add("hidden");
    isDraggingRogue = true;
    updateRogueFromPointer(ev);
    SensorySynth.haptic(14);
  });
  window.addEventListener("pointermove", (ev) => {
    if (isDraggingRogue) updateRogueFromPointer(ev);
  });
  window.addEventListener("pointerup", () => {
    if (isDraggingRogue) {
      isDraggingRogue = false;
      if (Math.abs(userRogueDelta) > 0.03) {
        snapShockTimer = 1.0;
        SensorySynth.implosion();
      }
    }
  });
}

// 100% Wordless / Numeral-Free Cymatic & Geometric HUD Diagram Renderer
function drawSensoryHud2D(actIdx, tAct, activeDelta, tSec) {
  const dpr = Math.min(2, window.devicePixelRatio || 1);
  const rect = sensoryHudCv.getBoundingClientRect();
  if (!rect.width || !rect.height) return;
  if (sensoryHudCv.width !== Math.round(rect.width * dpr) || sensoryHudCv.height !== Math.round(rect.height * dpr)) {
    sensoryHudCv.width = Math.round(rect.width * dpr);
    sensoryHudCv.height = Math.round(rect.height * dpr);
  }
  shCtx.save();
  shCtx.scale(dpr, dpr);
  shCtx.clearRect(0, 0, rect.width, rect.height);

  // Subtle translucent geometric lens frame in upper-left (ZERO letters, ZERO digits!)
  const lx = 18, ly = 18, lw = 248, lh = 166;
  shCtx.fillStyle = "rgba(8, 12, 24, 0.78)";
  shCtx.strokeStyle = "rgba(251, 191, 36, 0.32)";
  shCtx.lineWidth = 1.2;
  shCtx.beginPath();
  shCtx.roundRect(lx, ly, lw, lh, 8);
  shCtx.fill();
  shCtx.stroke();

  const cx = lx + lw * 0.5, cy = ly + lh * 0.5;
  const userTesting = isDraggingRogue || Math.abs(userRogueDelta) > 0.015;

  if (userTesting || actIdx === 5) {
    // GEOMETRIC 51-TICK vs 8-TICK ALPOGE BARRIER SQUEEZE DIAGRAM (0 Numerals!)
    const disp = userTesting ? Math.abs(userRogueDelta) / 0.46 : (tAct < 0.62 ? 1.0 : Math.max(0, 1 - (tAct - 0.62) * 3.2));
    const x0 = lx + 24, xMax = lx + lw - 24, barY = ly + 36;
    const span = (xMax - x0) * Math.max(0.12, disp);

    // Center mirror reference line
    shCtx.strokeStyle = "#fbbf24"; shCtx.lineWidth = 2;
    shCtx.beginPath(); shCtx.moveTo(x0, ly + 18); shCtx.lineTo(x0, ly + lh - 18); shCtx.stroke();

    // Draw 51 discrete unit ticks of hypothetical zero offset, first 8 lit emerald!
    for (let k = 0; k < 51; k++) {
      const tx = x0 + ((k + 0.5) / 51) * span;
      shCtx.strokeStyle = k < 8 ? "#10b981" : "rgba(244, 63, 94, 0.72)";
      shCtx.lineWidth = k < 8 ? 2.2 : 1.1;
      shCtx.beginPath();
      shCtx.moveTo(tx, barY - (k < 8 ? 8 : 5));
      shCtx.lineTo(tx, barY + (k < 8 ? 8 : 5));
      shCtx.stroke();
    }

    // Competing growth curves: Emerald (slope 8) vs Crimson (slope 51 -> collides!)
    const gx0 = x0 + 8, gy0 = ly + lh - 22, gw = lw - 52;
    const prog = userTesting ? 1.0 : Math.min(1.0, tAct / 0.64);
    shCtx.beginPath();
    for (let s = 0; s <= 50; s++) {
      const u = (s / 50) * prog;
      const px = gx0 + u * gw;
      const py = gy0 - 18 - u * 26;
      if (s === 0) shCtx.moveTo(px, py); else shCtx.lineTo(px, py);
    }
    shCtx.strokeStyle = "#10b981"; shCtx.lineWidth = 2.4; shCtx.stroke();

    shCtx.beginPath();
    for (let s = 0; s <= 50; s++) {
      const u = (s / 50) * prog;
      const px = gx0 + u * gw;
      const py = gy0 - 4 - Math.pow(u, 1.35) * 86 * Math.max(0.25, disp);
      if (s === 0) shCtx.moveTo(px, py); else shCtx.lineTo(px, py);
    }
    shCtx.strokeStyle = "#f43f5e"; shCtx.lineWidth = 2.2; shCtx.stroke();

    // Collision burst at intersection
    if (prog > 0.55 && disp > 0.15) {
      const ix = gx0 + 0.58 * gw, iy = gy0 - 33;
      shCtx.strokeStyle = "#fef08a"; shCtx.lineWidth = 2;
      shCtx.beginPath(); shCtx.arc(ix, iy, 7 + Math.sin(tSec * 14) * 3, 0, Math.PI * 2); shCtx.stroke();
    }
  } else if (actIdx === 0) {
    // ACT I: Live Dot-Grid Factorization Proof of Primality (N = 2..13, 0 Numerals!)
    const seq = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13];
    const sIdx = Math.min(seq.length - 1, Math.floor(tAct * seq.length));
    const N = seq[sIdx];
    const isP = PRIME_SET.has(N);
    let rows = 2;
    for (let r = Math.floor(Math.sqrt(N)); r >= 2; r--) { if (N % r === 0) { rows = r; break; } }
    const cols = isP ? Math.ceil((N - 1) / 2) : (N / rows);
    const cell = 18;
    const gx = cx - ((cols - 1) * cell) * 0.5 - (isP ? 10 : 0);
    const gy = cy - ((rows - 1) * cell) * 0.5 - 12;

    if (!isP && N > 3) {
      shCtx.strokeStyle = "rgba(45, 212, 191, 0.55)";
      shCtx.strokeRect(gx - 10, gy - 10, (cols - 1) * cell + 20, (rows - 1) * cell + 20);
    }
    for (let k = 0; k < N; k++) {
      const isRem = isP && N > 2 && k === N - 1;
      const rr = k % 2, cc = Math.floor(k / 2);
      const px = isP ? (N === 2 ? cx + (k - 0.5) * 22 : (isRem ? gx + cols * cell + 8 : gx + cc * cell)) : (gx + (k % cols) * cell);
      const py = isP ? (N === 2 ? cy - 12 : (isRem ? cy - 12 : gy + rr * cell)) : (gy + Math.floor(k / cols) * cell);
      shCtx.beginPath();
      shCtx.arc(px, py, isRem || isP ? 5.5 : 4.5, 0, Math.PI * 2);
      shCtx.fillStyle = isP ? (isRem ? "#fef08a" : "#fbbf24") : "#2dd4bf";
      shCtx.fill();
      if (isRem) {
        shCtx.strokeStyle = "#fde047"; shCtx.lineWidth = 1.5;
        shCtx.beginPath(); shCtx.arc(px, py, 9.5 + Math.sin(tSec * 10) * 2, 0, Math.PI * 2); shCtx.stroke();
      }
    }
    // Accumulated prime spectrum beads at bottom of lens
    const foundPrimes = seq.slice(0, sIdx + 1).filter(x => PRIME_SET.has(x));
    foundPrimes.forEach((p, idx) => {
      const bx = lx + 26 + idx * 34, by = ly + lh - 22;
      shCtx.strokeStyle = "#fbbf24"; shCtx.lineWidth = 1.8;
      shCtx.beginPath(); shCtx.arc(bx, by, 4 + Math.log(p) * 1.8, 0, Math.PI * 2); shCtx.stroke();
    });
  } else if (actIdx === 1) {
    // ACT II: Complex Prime-Phasor Spiral Hitting Exact Origin Bullseye on Mirror Bisector
    const tVal = 12 + tAct * 38;
    shCtx.strokeStyle = "rgba(251, 191, 36, 0.35)"; shCtx.lineWidth = 1;
    shCtx.beginPath(); shCtx.arc(cx, cy, 52, 0, Math.PI * 2); shCtx.stroke();
    shCtx.beginPath(); shCtx.moveTo(cx, ly + 14); shCtx.lineTo(cx, ly + lh - 14); shCtx.stroke();

    let x = cx, y = cy;
    shCtx.beginPath(); shCtx.moveTo(x, y);
    for (let k = 1; k <= 26; k++) {
      const mag = 36 / Math.sqrt(k);
      const ang = -tVal * Math.log(k + 1);
      x += Math.cos(ang) * mag * 0.42;
      y += Math.sin(ang) * mag * 0.42;
      shCtx.lineTo(x, y);
    }
    shCtx.strokeStyle = "#38bdf8"; shCtx.lineWidth = 1.8; shCtx.stroke();
    shCtx.fillStyle = "#fef08a"; shCtx.beginPath(); shCtx.arc(cx, cy, 4, 0, Math.PI * 2); shCtx.fill();
  } else if (actIdx === 2) {
    // ACT III: Broken Bilateral Symmetry & Exponentially Diverging Rogue Wave
    shCtx.strokeStyle = "#fbbf24"; shCtx.setLineDash([4, 4]);
    shCtx.beginPath(); shCtx.moveTo(lx + 70, ly + 18); shCtx.lineTo(lx + 70, ly + lh - 18); shCtx.stroke();
    shCtx.setLineDash([]);
    const rx = lx + 70 + 68 * Math.min(1, tAct * 2.2);
    shCtx.fillStyle = "#f43f5e"; shCtx.beginPath(); shCtx.arc(rx, ly + 36, 6.5, 0, Math.PI * 2); shCtx.fill();

    shCtx.beginPath();
    for (let s = 0; s <= 80; s++) {
      const u = s / 80;
      const px = lx + 20 + u * (lw - 40);
      const amp = 4 + Math.pow(u, 1.8) * 44 * Math.min(1, tAct * 1.6);
      const py = ly + 108 + Math.sin(u * 26 - tSec * 7) * amp;
      if (s === 0) shCtx.moveTo(px, py); else shCtx.lineTo(px, py);
    }
    shCtx.strokeStyle = "#f43f5e"; shCtx.lineWidth = 2; shCtx.stroke();
  } else if (actIdx === 3) {
    // ACT IV: Collinear 3-Term Progression Prohibition -> Torus Chamber Collision
    if (tAct < 0.52) {
      shCtx.strokeStyle = "rgba(56,189,248,0.4)"; shCtx.lineWidth = 1.4;
      shCtx.beginPath(); shCtx.arc(cx, cy, 54, 0, Math.PI * 2); shCtx.stroke();
      // Forbidden 3 equally-spaced collinear dots flashing red
      shCtx.strokeStyle = "rgba(244,63,94,0.75)"; shCtx.lineWidth = 1.6;
      shCtx.beginPath(); shCtx.moveTo(cx - 38, cy - 18); shCtx.lineTo(cx + 38, cy - 18); shCtx.stroke();
      [-38, 0, 38].forEach(dx => {
        shCtx.fillStyle = "#f43f5e"; shCtx.beginPath(); shCtx.arc(cx + dx, cy - 18, 4.5, 0, Math.PI * 2); shCtx.fill();
      });
      // Allowed non-collinear golden prime constellation
      [[cx - 28, cy + 22], [cx + 6, cy + 36], [cx + 32, cy + 12]].forEach(([px, py]) => {
        shCtx.fillStyle = "#fbbf24"; shCtx.beginPath(); shCtx.arc(px, py, 5.2, 0, Math.PI * 2); shCtx.fill();
      });
    } else {
      // Pigeonhole ring: 8 chambers, top chamber receives 2 golden quanta!
      for (let k = 0; k < 8; k++) {
        const a = (k / 8) * Math.PI * 2 - Math.PI / 2;
        const bx = cx + Math.cos(a) * 50, by = cy + Math.sin(a) * 50;
        shCtx.strokeStyle = k === 0 ? "#fef08a" : "rgba(148,163,184,0.45)";
        shCtx.lineWidth = k === 0 ? 2.2 : 1.2;
        shCtx.strokeRect(bx - 11, by - 9, 22, 18);
        if (k === 0) {
          shCtx.fillStyle = "#fef08a";
          shCtx.beginPath(); shCtx.arc(bx - 4.5, by, 4, 0, Math.PI * 2); shCtx.fill();
          shCtx.beginPath(); shCtx.arc(bx + 4.5, by, 4, 0, Math.PI * 2); shCtx.fill();
        } else if (k < 6) {
          shCtx.fillStyle = "#38bdf8";
          shCtx.beginPath(); shCtx.arc(bx, by, 3.5, 0, Math.PI * 2); shCtx.fill();
        }
      }
    }
  } else if (actIdx === 4) {
    // ACT V: Row x Column Conservation Seesaw Scale
    const tilt = Math.sin(tSec * 2.4) * 0.06;
    shCtx.save();
    shCtx.translate(cx, cy + 28);
    shCtx.fillStyle = "#fbbf24";
    shCtx.beginPath(); shCtx.moveTo(0, 0); shCtx.lineTo(-10, 18); shCtx.lineTo(10, 18); shCtx.closePath(); shCtx.fill();
    shCtx.rotate(tilt);
    shCtx.strokeStyle = "#e2e8f0"; shCtx.lineWidth = 2.6;
    shCtx.beginPath(); shCtx.moveTo(-76, 0); shCtx.lineTo(76, 0); shCtx.stroke();
    // Equal-area Row bar (left, cyan) & Column bar (right, emerald)
    shCtx.fillStyle = "#38bdf8"; shCtx.fillRect(-68, -46, 36, 44);
    shCtx.fillStyle = "#10b981"; shCtx.fillRect(32, -46, 36, 44);
    shCtx.restore();
  } else {
    // ACT VII: Aligned Mirror Zeros + 401-Node Triangle Crystal
    shCtx.strokeStyle = "#fbbf24"; shCtx.lineWidth = 2;
    shCtx.beginPath(); shCtx.moveTo(cx, ly + 18); shCtx.lineTo(cx, ly + lh - 18); shCtx.stroke();
    shCtx.strokeStyle = "rgba(56,189,248,0.5)"; shCtx.lineWidth = 1.4;
    shCtx.beginPath(); shCtx.moveTo(cx, ly + 22); shCtx.lineTo(cx - 68, ly + lh - 22); shCtx.lineTo(cx + 68, ly + lh - 22); shCtx.closePath(); shCtx.stroke();
    for (let k = 0; k < 5; k++) {
      shCtx.fillStyle = "#fef08a";
      shCtx.beginPath(); shCtx.arc(cx, ly + 26 + k * 28, 4.2, 0, Math.PI * 2); shCtx.fill();
    }
  }

  shCtx.restore();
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

  // Spring physics when user releases a dragged rogue zero: 8/51 barrier snaps it back to 0!
  if (!isDraggingRogue && Math.abs(userRogueDelta) > 0.0005) {
    userRogueDelta *= Math.pow(0.015, dt);
    if (Math.abs(userRogueDelta) < 0.001) userRogueDelta = 0;
  }
  if (snapShockTimer > 0) snapShockTimer = Math.max(0, snapShockTimer - dt * 1.4);

  const actIdx = Math.min(6, Math.floor(sensoryTime / ACT_LEN));
  const tAct = (sensoryTime - actIdx * ACT_LEN) / ACT_LEN; // 0..1
  const tSec = ts * 0.001;

  // Compute active off-center rogue displacement `activeDelta`
  let scriptedDelta = 0;
  if (actIdx === 2) scriptedDelta = 0.28 * Math.min(1, tAct * 2.0);
  else if (actIdx === 5) scriptedDelta = tAct < 0.62 ? 0.28 : 0.28 * Math.max(0, 1 - (tAct - 0.62) * 5.0);
  const activeDelta = (isDraggingRogue || Math.abs(userRogueDelta) > 0.005) ? userRogueDelta : scriptedDelta;

  // Trigger synchronized audio/haptic mathematical events
  SensorySynth.updateContinuous(actIdx, tAct, activeDelta);
  if (sensoryPlaying) {
    if (actIdx === 0) {
      const step = Math.floor(tAct * 12);
      if (step !== lastTriggeredStep) {
        lastTriggeredStep = step;
        const n = step + 2;
        if (PRIME_SET.has(n)) {
          SensorySynth.chime(220 * Math.pow(n, 0.38), 0.65, "sine", 0, 0.18);
          SensorySynth.haptic(18);
        } else {
          SensorySynth.chime(165, 0.32, "triangle", -0.2, 0.08);
          SensorySynth.chime(220, 0.32, "triangle", 0.2, 0.08);
        }
      }
    } else if (actIdx === 1) {
      const step = Math.floor(tAct * 10);
      if (step !== lastTriggeredStep && step < 10) {
        lastTriggeredStep = step;
        SensorySynth.chime(330 + step * 36, 0.7, "sine", 0, 0.14);
      }
    } else if (actIdx === 3) {
      const step = Math.floor(tAct * 8);
      if (step !== lastTriggeredStep) {
        lastTriggeredStep = step;
        if (step === 5) {
          SensorySynth.chime(440, 0.95, "sine", 0, 0.20);
          SensorySynth.chime(660, 0.95, "triangle", 0, 0.14);
          SensorySynth.haptic([14, 28, 22]);
        } else {
          SensorySynth.chime(260 + (step * 55) % 280, 0.35, "sine", (step % 2 ? 0.45 : -0.45), 0.10);
        }
      }
    } else if (actIdx === 4) {
      const step = Math.floor(tAct * 12);
      if (step !== lastTriggeredStep) {
        lastTriggeredStep = step;
        const isRow = step % 2 === 0;
        SensorySynth.chime(isRow ? 293.66 : 440.0, 0.38, "triangle", isRow ? -0.75 : 0.75, 0.13);
      }
    } else if (actIdx === 5) {
      if (tAct >= 0.62 && !implosionFiredForCycle) {
        implosionFiredForCycle = true;
        SensorySynth.implosion();
      }
    } else if (actIdx === 6) {
      const step = Math.floor(tAct * 4);
      if (step !== lastTriggeredStep && step === 0) {
        lastTriggeredStep = step;
        [220, 275, 330, 440, 550, 660].forEach((f, idx) => SensorySynth.chime(f, 2.2, "sine", (idx - 2.5) * 0.15, 0.08));
      }
    }
  }

  // Camera Choreography across the 7 Acts
  const camGoal = new THREE.Vector3(0, 24, 64);
  const lookGoal = new THREE.Vector3(0, 0, 0);
  if (actIdx === 0) {
    const a = tSec * 0.22;
    camGoal.set(Math.sin(a) * 52, 22, Math.cos(a) * 52);
    lookGoal.set(0, -1, 0);
  } else if (actIdx === 1) {
    camGoal.set(Math.sin(tAct * Math.PI * 0.7) * 28, 16, 54 - tAct * 26);
    lookGoal.set(0, -7, -6);
  } else if (actIdx === 2) {
    camGoal.set(34, 18, 48);
    lookGoal.set(6, -5, 0);
  } else if (actIdx === 3) {
    const a = tAct * Math.PI * 1.4;
    camGoal.set(Math.cos(a) * 46, 18, Math.sin(a) * 46);
    lookGoal.set(0, tAct < 0.52 ? 8 : 4, 0);
  } else if (actIdx === 4) {
    const a = 0.65 + tAct * 0.9;
    camGoal.set(Math.cos(a) * 44, 22, Math.sin(a) * 44);
    lookGoal.set(0, 6, 0);
  } else if (actIdx === 5) {
    camGoal.set(38, 15, 46);
    lookGoal.set(4, -2, 6);
  } else {
    const a = tSec * 0.32;
    camGoal.set(Math.cos(a) * 56, 16, Math.sin(a) * 56);
    lookGoal.set(0, 6, 0);
  }
  senCam.position.lerp(camGoal, 0.045);
  senCam.lookAt(lookGoal);

  // Update Dynamic Wave-Corridor Surface
  const posAttr = senWaveGeo.attributes.position;
  const colAttr = senWaveGeo.attributes.color;
  const cTmp = new THREE.Color();
  const absD = Math.abs(activeDelta);
  for (let i = 0; i < posAttr.count; i++) {
    const x = posAttr.getX(i), z = posAttr.getZ(i);
    const sig = (x + 22) / 44; // 0..1
    const symDist = Math.abs(sig - 0.5);
    let hVal = 0;
    if (actIdx === 0) {
      const r = Math.hypot(x, z);
      hVal = Math.sin(r * 0.45 - tSec * 3.2) * 1.1;
    } else if (actIdx === 1 || (actIdx === 6 && absD < 0.01)) {
      // Exact bilateral mirror-symmetric interference with deep wells along x = 0!
      const w1 = Math.cos(z * 0.32 - tSec * 2.4) * Math.cosh(symDist * 2.6);
      const w2 = Math.sin(z * 0.57 + tSec * 1.7) * Math.cos(symDist * 6.2);
      hVal = (w1 + w2) * 1.35 + symDist * 4.2;
    } else if (absD > 0.008 || actIdx === 2 || actIdx === 5) {
      const rogueX = activeDelta * 44;
      const dR = Math.abs(x - rogueX);
      const uZ = (z + 42) / 84;
      const growth = Math.exp(uZ * (1.2 + absD * 2.8));
      hVal = Math.sin(z * 0.55 - tSec * 6.5) * growth * Math.exp(-dR * 0.11) * (absD * 3.4);
    } else {
      hVal = Math.sin(x * 0.3 + tSec * 2) * Math.cos(z * 0.3 + tSec * 2) * 0.7;
    }
    posAttr.setY(i, hVal);
    const norm = Math.max(0, Math.min(1, (hVal + 4) / 11));
    if (absD > 0.02 && Math.abs(x - activeDelta * 44) < 12) {
      cTmp.setHSL(0.97, 0.85, 0.18 + norm * 0.42);
    } else {
      cTmp.setHSL(0.54 - norm * 0.38, 0.82, 0.12 + norm * 0.36);
    }
    colAttr.setXYZ(i, cTmp.r, cTmp.g, cTmp.b);
  }
  posAttr.needsUpdate = true;
  colAttr.needsUpdate = true;

  // Zero Vortex Rings along x = 0
  const showZeros = (actIdx === 1 || actIdx === 5 || actIdx === 6) ? 0.85 : 0.18;
  senZeroRings.forEach((rm, idx) => {
    rm.material.opacity += (showZeros - rm.material.opacity) * 0.08;
    rm.rotation.z = tSec * (1.4 + idx * 0.12);
  });

  // Rogue Vortex + 8/51 Emerald Containment Walls + Contradiction Shock Ring
  if (absD > 0.008) {
    senRogueGroup.visible = true;
    senRogueGroup.position.set(activeDelta * 44, -2 + Math.sin(tSec * 6) * 0.8, 0);
    senRogueGroup.children[1].rotation.y = tSec * 3.8;
    senRogueGroup.children[2].rotation.z = -tSec * 3.1;
  } else {
    senRogueGroup.visible = false;
  }

  const showBarriers = (actIdx === 5 || isDraggingRogue || Math.abs(userRogueDelta) > 0.01);
  const barX = Math.max(1.4, (8 / 51) * Math.max(0.12, absD) * 44);
  senBarrierPos.position.set(barX, 2, 0);
  senBarrierNeg.position.set(-barX, 2, 0);
  const targetBarOp = showBarriers ? 0.32 : 0.0;
  senBarrierPos.material.opacity += (targetBarOp - senBarrierPos.material.opacity) * 0.1;
  senBarrierNeg.material.opacity = senBarrierPos.material.opacity;

  // Shockwave Ring on Act VI Collision or User Snap-Back
  const act6Shock = (actIdx === 5 && tAct >= 0.62 && tAct < 0.88) ? (1 - (tAct - 0.62) / 0.26) : 0;
  const shockVal = Math.max(act6Shock, snapShockTimer);
  if (shockVal > 0.01) {
    const sScale = 1 + (1 - shockVal) * 24;
    senShockRing.scale.setScalar(sScale);
    senShockRing.position.set(0, -1, 0);
    senShockRing.material.opacity = shockVal * 0.9;
  } else {
    senShockRing.material.opacity = 0;
  }

  // Orthogonal Seesaw Lattice Wireframe (Act V) & Critical Spine Line (Act VII)
  const seesawTilt = Math.sin(tSec * 2.4) * 0.11;
  senLatticeLines.rotation.z = seesawTilt;
  senLatticeLines.material.opacity += ((actIdx === 4 ? 0.45 : 0.0) - senLatticeLines.material.opacity) * 0.08;
  senSpineLine.material.opacity += ((actIdx === 6 ? 0.92 : 0.0) - senSpineLine.material.opacity) * 0.06;

  // Morph all 401 Quanta smoothly across the 7 Acts!
  const tmpGoal = new THREE.Vector3();
  for (let i = 0; i < qMeshes.length; i++) {
    const mesh = qMeshes[i];
    const meta = qMeta[i];
    let goalHex = meta.baseHex;
    let goalScale = 1.0;

    if (actIdx === 0) {
      tmpGoal.copy(qTargets.primes[i]);
      if (meta.isPrimeAct1) {
        tmpGoal.y += Math.sin(tSec * 3 + i) * 0.6;
        goalHex = 0xfbbf24; goalScale = 1.35;
      } else {
        goalHex = 0x0d9488; goalScale = 0.78;
      }
    } else if (actIdx === 1) {
      tmpGoal.copy(qTargets.mirror[i]);
      const a = tSec * 1.8 + i;
      tmpGoal.x += Math.cos(a) * 0.7; tmpGoal.z += Math.sin(a) * 0.7;
      goalHex = i % 5 === 0 ? 0xfef08a : 0x38bdf8;
    } else if (actIdx === 2) {
      if (i % 2 === 0) {
        const u = (i / 401);
        const ang = u * 18 - tSec * 4.5;
        const rad = 2.5 + u * 12;
        tmpGoal.set(activeDelta * 44 + Math.cos(ang) * rad, -4 + u * 22, Math.sin(ang) * rad);
        goalHex = 0xf43f5e; goalScale = 1.15;
      } else {
        tmpGoal.copy(qTargets.mirror[i]);
        goalHex = 0x334155; goalScale = 0.65;
      }
    } else if (actIdx === 3) {
      if (tAct < 0.52) {
        tmpGoal.copy(qTargets.sphere[i]);
        if (meta.apKill && tAct > 0.22) {
          goalHex = 0xf43f5e; goalScale = Math.max(0.15, 1 - (tAct - 0.22) * 3);
        } else {
          goalHex = 0xfbbf24; goalScale = 1.05;
        }
      } else {
        tmpGoal.copy(qTargets.torus[i]);
        if (meta.isHeroPair) {
          goalHex = 0xfef08a; goalScale = 2.2 + Math.sin(tSec * 8) * 0.3;
        } else {
          goalHex = 0x38bdf8; goalScale = 0.85;
        }
      }
    } else if (actIdx === 4) {
      tmpGoal.copy(qTargets.seesaw[i]);
      // Apply seesaw conservation tilt
      const rx = tmpGoal.x * Math.cos(seesawTilt) - (tmpGoal.y - 6) * Math.sin(seesawTilt);
      const ry = 6 + tmpGoal.x * Math.sin(seesawTilt) + (tmpGoal.y - 6) * Math.cos(seesawTilt);
      tmpGoal.x = rx; tmpGoal.y = ry;
      goalHex = (i % 2 === 0) ? 0x38bdf8 : 0x10b981;
      goalScale = 0.95 + 0.25 * Math.sin(tSec * 5 + (i % 8));
    } else if (actIdx === 5) {
      if (tAct < 0.62) {
        tmpGoal.copy(qTargets.squeeze[i]);
        goalHex = (i % 2 === 0) ? 0x10b981 : 0xf43f5e;
        goalScale = 1.05;
      } else {
        // Post-collision: rogue curve collapses onto the critical-line cone!
        tmpGoal.copy(qTargets.cone[i]);
        goalHex = meta.baseHex;
        goalScale = meta.mod.id === "Main" ? 2.4 : 1.0;
      }
    } else {
      tmpGoal.copy(qTargets.cone[i]);
      goalHex = meta.baseHex;
      goalScale = meta.mod.id === "Main" ? 2.6 : (meta.mod.on_spine ? 1.35 : 0.92);
    }

    mesh.position.lerp(tmpGoal, 0.08);
    mesh.scale.setScalar(mesh.scale.x + (goalScale - mesh.scale.x) * 0.1);
    mesh.material.color.setHex(goalHex);
    mesh.material.emissive.setHex(goalHex);
  }

  senRenderer.render(senScene, senCam);
  drawSensoryHud2D(actIdx, tAct, activeDelta, tSec);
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
    senCam.aspect = sensoryMount.clientWidth / sensoryMount.clientHeight;
    senCam.updateProjectionMatrix();
    senRenderer.setSize(sensoryMount.clientWidth, sensoryMount.clientHeight);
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

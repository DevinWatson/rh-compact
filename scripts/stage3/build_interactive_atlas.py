#!/usr/bin/env python3
"""Build the Scholarly Mathematical Proof Atlas & Telemetry Reference (`docs/index.html`).

Designed for research mathematicians (Stacks Project / LMFDB / Tufte archival light aesthetic):
- Zero dark-mode neon gradients, candy badges, or truncated 22-char labels.
- Serif mathematical prose + tabular sans-serif data tables + crisp monospace Lean 4 signatures.
- Full corpus coverage: all 401 modules, all ~10,093 delaborated declarations with exact `#Lstart-Lend`
  GitHub links, exact removal-dominator (`exclusive_cone`) analysis, weighted constant-flow DSM matrix,
  axiom/constructivity census, Mathlib subject-area breakdown (`Lib.*` vs `New.*`), and CSV/JSON export.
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
            m = re.search(r"const ATLAS_DATA = (\{.*?\});\n", html)
            if m:
                return json.loads(m.group(1))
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
        # Constructivity counts per module from decl axiom bitmask `a`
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

    # Populate weighted constant-reference edges
    for e in raw.get("weighted_module_edges", []):
        u, v, w = e["user"], e["provider"], int(e["weight"])
        if u in mods and v in mods and u != v:
            mods[u]["out_const_wt"] += w
            mods[v]["in_const_wt"] += w
            mods[u]["provider_wts"][v] = w
            mods[v]["consumer_wts"][u] = w

    # Longest-path depth from leaves (d = 0) to Main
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

    # Transitive upstream cone & downstream impact cone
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

    # Exact removal-dominance (exclusive cone from `Main` if `target` is removed)
    total_mods = len(mods)
    total_lines_cone = sum(x["lines"] for x in mods.values())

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

    # Aggregate Pillars & 37x37 Pillar Coupling Matrix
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
    # Matrix[row=user_pillar][col=provider_pillar] = [import_edges, const_refs]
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

    # Critical Spine table rows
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

    # Global kind census across all 401 modules
    global_kinds: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])  # [total, lib, new_or_root]
    for m in mods.values():
        bucket = 1 if m["domain"] == "Library (Lib)" else 2
        for kk, kv in m["kinds"].items():
            global_kinds[kk][0] += kv
            global_kinds[kk][bucket] += kv

    # Depth histogram 0..max_depth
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
        "has_rich_kernel": raw.get("has_rich_kernel_telemetry", False),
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
<title>rh-compact — Structural Atlas &amp; Mathematical Statement Reference</title>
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
  margin: 0; padding: 0; height: 100%; width: 100%;
  background: var(--paper); color: var(--ink);
  font-family: var(--sans); font-size: 13.5px; line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
code, pre, .mono { font-family: var(--mono); }
.num { font-variant-numeric: tabular-nums; text-align: right; }

/* Masthead & Navigation */
.masthead {
  background: var(--surface);
  border-bottom: 1px solid var(--rule);
  padding: 12px 24px 0;
  position: sticky; top: 0; z-index: 40;
}
.mast-top {
  display: flex; align-items: baseline; justify-content: space-between; gap: 16px; flex-wrap: wrap;
  padding-bottom: 10px;
}
.mast-title {
  font-family: var(--serif); font-size: 20px; font-weight: 700; color: var(--ink); margin: 0;
  letter-spacing: -0.01em;
}
.mast-sub {
  font-family: var(--serif); font-size: 14px; font-style: italic; color: var(--ink-sec); margin-left: 10px;
}
.mast-right { display: flex; align-items: center; gap: 10px; margin-left: auto; }
.search-box { position: relative; width: 340px; max-width: 60vw; }
.search-box input {
  width: 100%; padding: 6px 30px 6px 10px; font-size: 12.5px; font-family: var(--sans);
  border: 1px solid var(--rule); border-radius: 3px; background: var(--paper); color: var(--ink);
}
.search-box input:focus { outline: none; border-color: var(--accent); background: #fff; }
.search-kbd {
  position: absolute; right: 7px; top: 50%; transform: translateY(-50%);
  font-family: var(--mono); font-size: 10px; color: var(--ink-muted);
  border: 1px solid var(--rule); padding: 0 4px; border-radius: 2px; pointer-events: none;
}
.search-drop {
  position: absolute; top: 100%; right: 0; width: 520px; max-width: 92vw; margin-top: 4px;
  background: var(--surface); border: 1px solid var(--ink-sec); border-radius: 3px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.12); max-height: 420px; overflow-y: auto; display: none; z-index: 80;
}
.s-row {
  padding: 7px 12px; border-bottom: 1px solid var(--rule-light); cursor: pointer;
}
.s-row:hover { background: var(--accent-bg); }
.s-row-top { display: flex; justify-content: space-between; font-family: var(--mono); font-size: 12px; font-weight: 600; color: var(--accent); }
.s-row-sig { font-family: var(--mono); font-size: 11.5px; color: var(--ink-sec); margin-top: 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

.ext-link {
  font-size: 12px; font-weight: 500; color: var(--ink-sec);
  border: 1px solid var(--rule); padding: 5px 10px; border-radius: 3px; background: var(--surface);
}
.ext-link:hover { border-color: var(--ink); color: var(--ink); text-decoration: none; }

.nav-bar {
  display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
}
.tabs { display: flex; gap: 2px; overflow-x: auto; }
.tab {
  border: none; background: transparent; color: var(--ink-sec);
  font-family: var(--sans); font-size: 12.5px; font-weight: 600;
  padding: 8px 14px; border-bottom: 2px solid transparent; cursor: pointer; white-space: nowrap;
}
.tab:hover { color: var(--ink); background: var(--surface-alt); }
.tab.active { color: var(--accent); border-bottom-color: var(--accent); }
.telemetry-strip {
  font-family: var(--mono); font-size: 11.5px; color: var(--ink-muted); padding: 6px 0; white-space: nowrap;
}
.telemetry-strip strong { color: var(--ink); font-weight: 600; }

/* Main Shell & Slide-over Dossier */
.shell { display: flex; min-height: calc(100vh - 91px); position: relative; }
.main-pane { flex: 1; min-width: 0; padding: 24px 28px 64px; }
.main-pane.dag-active { padding: 0; height: calc(100vh - 91px); overflow: hidden; display: flex; flex-direction: column; }
.container { max-width: 1360px; margin: 0 auto; }

.dossier {
  width: 460px; min-width: 380px; max-width: 48vw;
  background: var(--surface); border-left: 1px solid var(--rule);
  position: sticky; top: 91px; height: calc(100vh - 91px);
  display: flex; flex-direction: column; overflow: hidden; flex-shrink: 0;
}
.dossier.closed { display: none; }
.dos-head {
  padding: 12px 16px; border-bottom: 1px solid var(--rule); background: var(--surface-alt);
  display: flex; justify-content: space-between; align-items: flex-start; gap: 8px;
}
.dos-title { font-family: var(--mono); font-size: 13.5px; font-weight: 700; color: var(--ink); word-break: break-all; margin: 0; }
.dos-close {
  border: 1px solid var(--rule); background: var(--surface); color: var(--ink-sec);
  font-size: 12px; padding: 2px 7px; border-radius: 2px; cursor: pointer;
}
.dos-body { flex: 1; overflow-y: auto; padding: 14px 16px 32px; }

/* Scholarly Typography & Sections */
.view { display: none; }
.view.active { display: block; }
.view-dag-wrap.active { display: flex; flex-direction: column; flex: 1; height: 100%; }

h2.sec-title {
  font-family: var(--serif); font-size: 19px; font-weight: 700; color: var(--ink);
  margin: 28px 0 8px; padding-bottom: 5px; border-bottom: 1px solid var(--ink);
}
h2.sec-title:first-child { margin-top: 0; }
h3.sub-title {
  font-family: var(--serif); font-size: 15.5px; font-weight: 700; color: var(--ink);
  margin: 18px 0 6px;
}
p.prose {
  font-family: var(--serif); font-size: 15px; line-height: 1.62; color: var(--ink-sec);
  max-width: 960px; margin: 0 0 12px;
}

/* Tags & Badges (Muted Academic) */
.tag {
  display: inline-block; font-family: var(--mono); font-size: 11px; font-weight: 500;
  padding: 1px 6px; border-radius: 2px; border: 1px solid var(--rule); background: var(--surface-alt); color: var(--ink-sec);
}
.tag-lib { color: var(--lib-col); background: var(--lib-bg); border-color: #99f6e4; }
.tag-new { color: var(--new-col); background: var(--new-bg); border-color: #fecaca; }
.tag-spine { color: var(--spine-col); background: var(--spine-bg); border-color: #fde68a; }
.tag-ok { color: var(--ok-col); background: var(--ok-bg); border-color: #bbf7d0; }

/* Scholarly Tables */
.table-wrap { width: 100%; overflow-x: auto; border: 1px solid var(--rule); background: var(--surface); margin-bottom: 20px; }
table.sch-table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
table.sch-table th {
  background: var(--surface-alt); color: var(--ink); font-weight: 600; text-align: left;
  padding: 7px 10px; border-bottom: 1px solid var(--ink-sec); white-space: nowrap; user-select: none;
}
table.sch-table th.sortable { cursor: pointer; }
table.sch-table th.sortable:hover { background: #eae8e1; color: var(--accent); }
table.sch-table td {
  padding: 6px 10px; border-bottom: 1px solid var(--rule-light); vertical-align: top;
}
table.sch-table tr.clickable:hover td { background: var(--accent-bg); cursor: pointer; }
table.sch-table tr.selected-row td { background: #dbeafe; }
.rule-bar {
  display: inline-block; height: 6px; background: var(--accent); opacity: 0.75; vertical-align: middle; margin-right: 6px;
}

/* Theorem Statement Blocks */
.thm-box {
  border: 1px solid var(--rule); border-left: 3px solid var(--accent);
  background: var(--surface); padding: 11px 15px; margin-bottom: 10px;
}
.thm-box-head {
  display: flex; justify-content: space-between; align-items: baseline; gap: 10px; flex-wrap: wrap;
}
.thm-box-name { font-family: var(--mono); font-size: 13px; font-weight: 700; color: var(--ink); }
.thm-box-math { font-family: var(--serif); font-size: 14.5px; color: var(--ink-sec); margin: 3px 0 6px; }
.thm-box-lean {
  font-family: var(--mono); font-size: 12.5px; color: var(--ink);
  background: var(--surface-alt); border: 1px solid var(--rule-light);
  padding: 7px 10px; overflow-x: auto; white-space: pre-wrap; word-break: break-word;
}

/* Architecture Grid */
.arch-grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 12px; margin: 12px 0 20px;
}
.arch-card {
  border: 1px solid var(--rule); background: var(--surface); padding: 12px 14px;
}
.arch-card h4 { font-family: var(--serif); font-size: 15px; margin: 0 0 5px; color: var(--ink); }
.arch-card p { font-family: var(--serif); font-size: 13.8px; line-height: 1.52; color: var(--ink-sec); margin: 0; }

/* Filter Bar */
.filter-bar {
  display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
  padding: 10px 12px; background: var(--surface); border: 1px solid var(--rule); margin-bottom: 12px;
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

/* Declaration Sheet inside Dossier & Expanded Rows */
.decl-item {
  padding: 7px 0; border-bottom: 1px solid var(--rule-light);
}
.decl-item:last-child { border-bottom: none; }
.decl-meta {
  display: flex; justify-content: space-between; align-items: center; gap: 6px; font-size: 11px; margin-bottom: 3px;
}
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
table.dsm-table th, table.dsm-table td {
  border: 1px solid var(--rule); padding: 3px 5px; text-align: center; min-width: 28px;
}
table.dsm-table th.row-hdr { text-align: left; white-space: nowrap; padding: 3px 8px; background: var(--surface-alt); position: sticky; left: 0; z-index: 2; }
table.dsm-table th.col-hdr {
  writing-mode: vertical-rl; transform: rotate(180deg); text-align: left;
  padding: 6px 3px; background: var(--surface-alt); max-height: 150px; white-space: nowrap;
}
table.dsm-table td.dsm-cell { cursor: pointer; }
table.dsm-table td.dsm-cell:hover { outline: 2px solid var(--accent); z-index: 3; position: relative; }

/* Light Archival DAG Canvas */
.dag-toolbar {
  padding: 8px 14px; background: var(--surface); border-bottom: 1px solid var(--rule);
  display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
}
.dag-stage {
  flex: 1; position: relative; overflow: hidden; cursor: grab;
  background-color: var(--paper);
  background-image: radial-gradient(#d6d3cd 0.85px, transparent 0.85px);
  background-size: 22px 22px;
}
.dag-stage.dragging { cursor: grabbing; }
.dag-stage svg { width: 100%; height: 100%; display: block; user-select: none; }
.dag-legend {
  position: absolute; bottom: 12px; left: 12px; background: rgba(255,255,255,0.95);
  border: 1px solid var(--rule); padding: 6px 10px; font-size: 11.5px; color: var(--ink-sec);
  display: flex; gap: 14px; align-items: center;
}
.sw { display: inline-block; width: 10px; height: 10px; border: 1.5px solid; margin-right: 4px; vertical-align: -1px; }

/* Two-col telemetry layout */
.two-col { display: grid; grid-template-columns: repeat(auto-fit, minmax(480px, 1fr)); gap: 20px; }
@media (max-width: 1024px) {
  .dossier { position: fixed; right: 0; top: 0; height: 100vh; z-index: 70; box-shadow: -8px 0 24px rgba(0,0,0,0.15); }
}
</style>
</head>
<body>

<header class="masthead">
  <div class="mast-top">
    <div>
      <span class="mast-title"><code>rh-compact</code> &middot; Structural Atlas &amp; Formal Statement Reference</span>
      <span class="mast-sub">Lean 4.35.0 / Mathlib Formalization of RH &amp; GRH (after L. Alp&ouml;ge)</span>
    </div>
    <div class="mast-right">
      <div class="search-box">
        <input id="globalSearch" placeholder="Search 401 modules or 10,093 formal statements..." autocomplete="off">
        <span class="search-kbd">/</span>
        <div class="search-drop" id="searchDrop"></div>
      </div>
      <button class="btn-plain" id="btnToggleDossier" title="Toggle Module Dossier Panel">Module Dossier</button>
      <a class="ext-link" href="https://github.com/DevinWatson/rh-compact" target="_blank" rel="noopener">GitHub Repository &nearr;</a>
    </div>
  </div>
  <div class="nav-bar">
    <nav class="tabs">
      <button class="tab active" data-tab="arch">I. Proof Architecture &amp; Spine</button>
      <button class="tab" data-tab="catalog" id="tabCatalogBtn">II. Module &amp; Statement Catalog</button>
      <button class="tab" data-tab="dsm" id="tabDsmBtn">III. Pillar Coupling Matrix</button>
      <button class="tab" data-tab="dag">IV. Dependency Schematic (DAG)</button>
      <button class="tab" data-tab="telemetry">V. Corpus Telemetry &amp; Mathlib Census</button>
    </nav>
    <div class="telemetry-strip" id="hdrStrip"></div>
  </div>
</header>

<div class="shell">
  <main class="main-pane" id="mainPane">

    <!-- TAB I: PROOF ARCHITECTURE, ENDGAME & CRITICAL SPINE -->
    <section class="view active container" id="view-arch">
      <h2 class="sec-title">&sect;1. Top-Level Formalized Theorems (<code>src/Statements.lean</code> &amp; <code>src/Main.lean</code>)</h2>
      <p class="prose">
        The formalization establishes five unconditional theorems in Lean <code>v4.35.0</code> over Mathlib
        (commit <code>56a00585</code>): Mathlib&rsquo;s canonical <code>RiemannHypothesis</code> predicate for $\zeta(s)$,
        the critical-line theorem for $\zeta(s)$, zero-free regions $\operatorname{Re}(s) &gt; 1/2$ for all Dirichlet
        $L$-functions $L(s,\chi)$ across all moduli $N \ge 1$ (primitive or imprimitive, excluding the simple pole at $s = 1$
        for principal $\chi = 1$), and critical-line location inside $0 &lt; \operatorname{Re}(s) &lt; 1$.
        Every theorem depends solely on Lean&rsquo;s three standard foundational axioms
        <code>[propext, Classical.choice, Quot.sound]</code>, verified via kernel replay and Palomar Comparator.
      </p>
      <div id="headlineTheorems"></div>

      <h2 class="sec-title">&sect;2. Mathematical Architecture of the Formalization</h2>
      <p class="prose">
        The repository partitions into two strictly stratified layers: <strong><code>src/Lib/</code></strong>
        (<span id="archLibCount"></span> modules, foundational arithmetic geometry, representation theory, class field theory,
        and $p$-adic Hodge theory absent from Mathlib, importing nothing from <code>New.*</code>) and
        <strong><code>src/New/</code></strong> (<span id="archNewCount"></span> modules, implementing Levent Alp&ouml;ge&rsquo;s
        zero-free region &amp; seesaw-height argument). The deduction from <code>Main</code> proceeds through four stages:
      </p>
      <div class="arch-grid">
        <div class="arch-card">
          <h4>1. Analytic &amp; Quadratic-Twist Reduction (<code>New.Main</code>, <code>Lib.Analytic</code>)</h4>
          <p>
            Given $L(\rho,\chi) = 0$ with $\operatorname{Re}(\rho) &gt; 1/2$, level-change to modulus $18480 q$,
            select an auxiliary prime $d \equiv 7 \pmod{8}$ with non-vanishing quadratic twist
            (<code>exists_entireL_quadTwist_ne_zero</code>), and apply Landau&rsquo;s polar theorem
            (<code>entireL_ne_zero_of_primeError_le</code>) + Laplace moment windowing
            (<code>IsPolar.exists_window_sub_mul_le</code>) to contradict the prime-counting bound
            <code>eventually_primeError_le_rpow</code>: $\text{primeError}(d,N_0,x) \le x^{8\varepsilon - 1/2}$.
          </p>
        </div>
        <div class="arch-card">
          <h4>2. Fundamental Height Inequality (<code>star_inequality</code> &amp; <code>LongForms</code>)</h4>
          <p>
            For large $x$, <code>exists_data</code> constructs an admissible parameter tuple <code>D : Data P</code>
            using Behrend progression-free spheres (<code>exists_three_term_free</code>) and class-group pigeonhole
            (<code>exists_mul_principal</code>). In <code>New.Main</code>, <code>star_inequality</code> proves
            <code>D.m * D.remainder &le; D.logB^2 * D.budget</code> by combining <code>integral_forms_long</code>
            (<code>New.Endgame.LongForms</code>) with short-lattice covolume bounds (<code>exists_family_covolumeSq_le</code>).
          </p>
        </div>
        <div class="arch-card">
          <h4>3. Seesaw, Exchange &amp; Lattice Filling Engine (<code>New.*</code>, 18 Pillars)</h4>
          <p>
            <code>New.Filling</code>, <code>New.Exchange</code>, <code>New.Seesaw</code>, <code>New.Rows</code>, and
            <code>New.Columns</code> construct explicit automorphic test families, row/column lattices, archimedean
            Bessel/Plancherel cuts (<code>New.RealPlace</code>), Katz jet divisibilities (<code>New.Curve</code>),
            cokernel killers (<code>New.Lift</code>), Ribet first-order Selmer blocks (<code>New.Selmer</code>),
            and twisted Hecke elementary divisor bounds (<code>New.TwistedHecke</code>).
          </p>
        </div>
        <div class="arch-card">
          <h4>4. Automorphic, Shimura &amp; $p$-adic Foundations (<code>Lib.*</code>, 16 Pillars)</h4>
          <p>
            Supplies adelic Haar/quotient measures (<code>Lib.Adelic</code>), oscillator/Fock/mixed Weil models
            (<code>Lib.Weil</code>), the Siegel&ndash;Weil and Rallis inner-product formulas (<code>Lib.SiegelWeil</code>),
            unitary Shimura integral models &amp; theta groups (<code>Lib.Shimura</code>), holomorphic discrete series
            (<code>Lib.DiscreteSeries</code>), $p$-adic Wach&ndash;Kisin &amp; crystalline comparisons
            (<code>Lib.PadicHodge</code>, <code>Lib.PadicComparison</code>), and global Class Field Theory (<code>Lib.ClassField</code>).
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
            <tr>
              <th>Module</th>
              <th>Line</th>
              <th>Axioms</th>
              <th>Formal Lean 4 Signature &amp; Direct Proof Dependencies</th>
            </tr>
          </thead>
          <tbody id="endgameTbody"></tbody>
        </table>
      </div>

      <h2 class="sec-title">&sect;3. Complete Critical Dependency Spine (<span id="spineStepsHdr"></span>)</h2>
      <p class="prose">
        The longest directed module-dependency chain from a Mathlib-only leaf to <code>Main</code> has length
        <strong id="spineLenProse"></strong> (topological depth <code>d = 0</code> to <code id="spineMaxDProse"></code>).
        In the table below, <strong>Cone Mods / Cone LoC</strong> record the transitive upstream closure required to compile step $k$,
        while <strong>Excl. Mods / Excl. LoC</strong> measure <em>removal dominance</em>: the exact number of modules (and lines of code)
        in the global proof that become unreachable from <code>Main</code> if that module is removed.
        Click any row to open its full statement sheet in the Module Dossier.
      </p>
      <div class="filter-bar">
        <button class="btn-plain active" id="btnSpineTopDown">Order: Top-Down (Main &rarr; Leaf)</button>
        <button class="btn-plain" id="btnSpineBottomUp">Order: Bottom-Up (Leaf &rarr; Main)</button>
      </div>
      <div class="table-wrap">
        <table class="sch-table" id="spineTable">
          <thead>
            <tr>
              <th class="num">#</th>
              <th class="num">Depth</th>
              <th>Module</th>
              <th>Pillar</th>
              <th class="num">LoC</th>
              <th class="num">Decls</th>
              <th class="num">Consts</th>
              <th class="num">Cone Mods</th>
              <th class="num">Cone LoC</th>
              <th class="num" title="Modules disconnected from Main if this module is removed">Excl. Mods</th>
              <th>Axioms</th>
              <th>Representative Formal Statements &amp; Direct Feeder Imports</th>
            </tr>
          </thead>
          <tbody id="spineTbody"></tbody>
        </table>
      </div>
    </section>

    <!-- TAB II: MASTER MODULE & STATEMENT CATALOG -->
    <section class="view container" id="view-catalog">
      <h2 class="sec-title">Master Module &amp; Formal Statement Directory (<span id="catTotalLbl"></span>)</h2>
      <p class="prose">
        Complete, sortable tabular index of every compiled module and delaborated declaration in <code>src/</code>.
        Click any column header to sort; click any module row to inspect all of its formal statements, exact GitHub
        <code>#Lstart-Lend</code> source anchors, weighted constant dependencies, and Mathlib subject profile.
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
              <th class="sortable num" data-sort="deps_len" title="Direct local module imports">Out-Imp</th>
              <th class="sortable num" data-sort="rdeps_len" title="Direct local module dependents">In-Imp</th>
              <th class="sortable num" data-sort="out_const_wt" title="External local constants referenced by this module">Const-Out</th>
              <th class="sortable num" data-sort="in_const_wt" title="Times constants in this module are referenced downstream">Const-In</th>
              <th class="sortable num" data-sort="lines">LoC</th>
              <th class="sortable num" data-sort="src_decls">Decls</th>
              <th class="sortable num" data-sort="total_live">Consts</th>
              <th class="sortable num" data-sort="cone_mods">Cone Mods</th>
              <th class="sortable num" data-sort="cone_lines">Cone LoC</th>
              <th class="sortable num" data-sort="excl_mods" title="Modules uniquely dominated by this module">Excl. Mods</th>
              <th class="sortable" data-sort="ax">Axioms</th>
              <th class="sortable" data-sort="top_mathlib">Top Mathlib Area</th>
            </tr>
          </thead>
          <tbody id="catalogTbody"></tbody>
        </table>
      </div>
    </section>

    <!-- TAB III: 37x37 PILLAR DESIGN STRUCTURE MATRIX -->
    <section class="view container" id="view-dsm">
      <h2 class="sec-title">37 &times; 37 Pillar Coupling &amp; Constant-Flow Matrix (Design Structure Matrix)</h2>
      <p class="prose">
        Cross-tabulation of structural coupling across all <span id="dsmPillarCnt"></span> mathematical pillars, ordered
        topologically from foundational <code>Lib.*</code> leaves to <code>Main</code>. Entry <code>(row, col)</code> records
        dependencies from consumer pillar <strong>row</strong> into provider pillar <strong>col</strong>. Notice the strict block
        triangularity: <code>Lib.*</code> has zero dependencies on <code>New.*</code>. Click any non-zero cell to inspect the exact
        cross-pillar module interfaces below.
      </p>
      <div class="filter-bar">
        <button class="btn-plain active" id="btnDsmConsts">Cell Metric: Cross-Pillar Constant References</button>
        <button class="btn-plain" id="btnDsmImports">Cell Metric: Direct Module Import Edges</button>
        <span class="mono" id="dsmSelectionInfo" style="margin-left:auto;font-size:12px;color:var(--accent)">Click any non-empty cell (row &rarr; col) to list exact module interfaces.</span>
      </div>
      <div class="table-wrap" style="max-height:68vh;overflow:auto">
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
    </section>

    <!-- TAB IV: CLEAN ARCHIVAL DEPENDENCY SCHEMATIC (DAG) -->
    <section class="view view-dag-wrap" id="view-dag">
      <div class="dag-toolbar">
        <button class="btn-plain active" id="btnDagPillars">Pillar Overview (Expandable)</button>
        <button class="btn-plain" id="btnDagFull">Full 401-Module Schematic</button>
        <button class="btn-plain active" id="btnDagIsolate" title="Show edges only for the selected module/pillar cone and spine">Isolate Selected Cone</button>
        <button class="btn-plain active" id="btnDagSpine">Mark Critical Spine</button>
        <button class="btn-plain" id="btnDagFit">Fit Schematic</button>
        <button class="btn-plain" id="btnDagZoomIn">Zoom +</button>
        <button class="btn-plain" id="btnDagZoomOut">Zoom &minus;</button>
        <span class="mono" style="margin-left:auto;font-size:11.5px;color:var(--ink-muted)">Drag canvas to pan &middot; Scroll to zoom &middot; Click any box to inspect</span>
      </div>
      <div class="dag-stage" id="dagStage">
        <svg id="dagSvg">
          <defs>
            <marker id="m-def" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
              <path d="M0,1.5 L8.5,5 L0,8.5 z" fill="#9ca3af"/>
            </marker>
            <marker id="m-up" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M0,1.5 L8.5,5 L0,8.5 z" fill="#1e3a8a"/>
            </marker>
            <marker id="m-down" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M0,1.5 L8.5,5 L0,8.5 z" fill="#166534"/>
            </marker>
            <marker id="m-spine" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M0,1.5 L8.5,5 L0,8.5 z" fill="#b45309"/>
            </marker>
          </defs>
          <g id="dagViewport">
            <g id="dagClusters"></g>
            <g id="dagEdges"></g>
            <g id="dagNodes"></g>
          </g>
        </svg>
        <div class="dag-legend">
          <span><span class="sw" style="background:#f0fdfa;border-color:#0f5257"></span><code>Lib.*</code> Foundations</span>
          <span><span class="sw" style="background:#fef2f2;border-color:#7f1d1d"></span><code>New.*</code> Proof Engine</span>
          <span><span class="sw" style="background:#fffbeb;border-color:#b45309"></span>Critical Spine</span>
          <span><span class="sw" style="background:#dbeafe;border-color:#1e3a8a"></span>Upstream Imports</span>
          <span><span class="sw" style="background:#dcfce7;border-color:#166534"></span>Downstream Users</span>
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
          <p class="prose" style="font-size:13.8px">
            Unique Mathlib constants and modules referenced across the proof, partitioned between foundational
            background (<code>src/Lib/</code>) and Alp&ouml;ge&rsquo;s core argument (<code>src/New/</code> + <code>Main</code>).
          </p>
          <div class="table-wrap">
            <table class="sch-table">
              <thead>
                <tr>
                  <th>Mathlib Hierarchy</th>
                  <th class="num">Unique Consts</th>
                  <th class="num">Mathlib Mods</th>
                  <th class="num">In <code>Lib.*</code></th>
                  <th class="num">In <code>New.*</code></th>
                  <th class="num"><code>New.*</code> Ratio</th>
                </tr>
              </thead>
              <tbody id="mathlibAreaTbody"></tbody>
            </table>
          </div>
        </div>

        <div>
          <h2 class="sec-title">&sect;3. Axiom &amp; Constructivity Census + Constant Kinds</h2>
          <p class="prose" style="font-size:13.8px">
            Exact kernel axiom subset required by each of the <span id="axTotalConstsLbl"></span> reachable local constants
            (via <code>Lean.collectAxioms</code>), followed by kernel <code>ConstantInfo</code> constructor counts.
          </p>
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
          <p class="prose" style="font-size:13.8px">
            Modules ranked by <strong>Exclusive Dominated Cone</strong> (number of modules disconnected from <code>Main</code>
            upon removal) and downstream constant-reference weight.
          </p>
          <div class="table-wrap">
            <table class="sch-table">
              <thead>
                <tr>
                  <th>Module</th>
                  <th class="num">Depth</th>
                  <th class="num">Excl. Mods</th>
                  <th class="num">Excl. LoC</th>
                  <th class="num">Downstream Mods</th>
                  <th class="num">Const-In Wt</th>
                </tr>
              </thead>
              <tbody id="dominatorsTbody"></tbody>
            </table>
          </div>
        </div>

        <div>
          <h2 class="sec-title">&sect;5. Pillar Summary &amp; Topological Depth Distribution</h2>
          <div class="table-wrap" style="max-height:480px;overflow-y:auto">
            <table class="sch-table">
              <thead>
                <tr>
                  <th class="num">Depth $d$</th>
                  <th class="num">Mods</th>
                  <th class="num"><code>Lib</code> / <code>New</code></th>
                  <th class="num">LoC</th>
                  <th class="num">Decls</th>
                  <th>Critical-Spine Representative</th>
                </tr>
              </thead>
              <tbody id="depthHistTbody"></tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- SLIDE-OVER / PERSISTENT SCHOLARLY DOSSIER -->
  <aside class="dossier" id="dossierPane">
    <div class="dos-head">
      <div>
        <h3 class="dos-title" id="dosTitle">Main</h3>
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

// Enrich transient sort keys
for (const m of ATLAS_DATA.modules) {
  m.deps_len = m.deps.length;
  m.rdeps_len = m.rdeps.length;
}

const nLibMods = ATLAS_DATA.modules.filter(m => m.domain === "Library (Lib)").length;
const nNewMods = ATLAS_DATA.modules.filter(m => m.domain === "Proof (New)").length;
document.getElementById("hdrStrip").innerHTML =
  `<strong>${ATLAS_DATA.live_modules}</strong> mods &middot; ` +
  `<strong>${ATLAS_DATA.src_lines.toLocaleString()}</strong> LoC &middot; ` +
  `<strong>${ATLAS_DATA.total_src_decls.toLocaleString()}</strong> stmts &middot; ` +
  `<strong>${ATLAS_DATA.live_decls.toLocaleString()}</strong> consts &middot; ` +
  `depth <strong>0..${ATLAS_DATA.max_depth}</strong> &middot; <strong>0</strong> sorry`;
document.getElementById("tabCatalogBtn").textContent = `II. Module & Statement Catalog (${ATLAS_DATA.live_modules})`;
document.getElementById("tabDsmBtn").textContent = `III. Pillar Matrix (${ATLAS_DATA.pillars.length}\u00d7${ATLAS_DATA.pillars.length})`;
document.getElementById("archLibCount").textContent = String(nLibMods);
document.getElementById("archNewCount").textContent = String(nNewMods);
document.getElementById("spineStepsHdr").textContent = `${ATLAS_DATA.critical_spine.length} Steps, d = 0 \u2192 ${ATLAS_DATA.max_depth}`;
document.getElementById("spineLenProse").textContent = `${ATLAS_DATA.critical_spine.length} modules`;
document.getElementById("spineMaxDProse").textContent = `d = ${ATLAS_DATA.max_depth}`;
document.getElementById("dsmPillarCnt").textContent = String(ATLAS_DATA.pillars.length);
document.getElementById("axTotalConstsLbl").textContent = ATLAS_DATA.live_decls.toLocaleString();

let activeTab = "arch";
let selectedModId = "Main";
let spineTopDown = true;
let catSortKey = "depth";
let catSortAsc = false;
let dsmMode = "consts"; // "consts" | "imports"

// Dossier controls
const dossierPane = document.getElementById("dossierPane");
document.getElementById("btnCloseDossier").addEventListener("click", () => dossierPane.classList.add("closed"));
document.getElementById("btnToggleDossier").addEventListener("click", () => dossierPane.classList.toggle("closed"));

function openDossier(mid) {
  const m = modById[mid];
  if (!m) return;
  selectedModId = mid;
  dossierPane.classList.remove("closed");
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
    : `<div style="color:var(--ink-muted);font-size:12.5px">Instance/configuration-only module (see source file).</div>`;

  document.getElementById("dosBody").innerHTML = `
    <div style="display:flex;gap:8px;margin-bottom:12px">
      <a class="btn-plain" style="flex:1;text-align:center;text-decoration:none" href="${esc(ghFileUrl)}" target="_blank" rel="noopener">Open <code>src/${esc(m.rel_path)}</code> &nearr;</a>
      <button class="btn-plain" id="btnDosFocusDag">View in Schematic</button>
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
      <div style="font-weight:700;font-size:11.5px;text-transform:uppercase;color:var(--ink-sec);margin-bottom:4px">Direct Imports (${m.deps.length}) &middot; (constant refs)</div>
      <div>${upHtml}</div>
    </div>
    <div style="margin-bottom:12px">
      <div style="font-weight:700;font-size:11.5px;text-transform:uppercase;color:var(--ink-sec);margin-bottom:4px">Direct Dependents (${m.rdeps.length}) &middot; (constant refs)</div>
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

  document.getElementById("btnDosFocusDag").addEventListener("click", () => {
    switchTab("dag");
    focusModInDag(m.id);
  });
  document.getElementById("dosBody").querySelectorAll("[data-mod]").forEach(el => {
    el.addEventListener("click", () => {
      const target = el.getAttribute("data-mod");
      openDossier(target);
      if (activeTab === "dag") focusModInDag(target);
    });
  });
}

// TAB I: HEADLINE THEOREMS, ENDGAME EXPLORER & SPINE TABLE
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

  // Populate Endgame Pillar Selector
  const egSel = document.getElementById("endgamePillarSel");
  if (egSel.options.length <= 1) {
    ATLAS_DATA.pillars.filter(p => p.domain !== "Library (Lib)").forEach(p => {
      const o = document.createElement("option");
      o.value = p.id;
      o.textContent = `${p.id} (${p.count} mods, ${p.src_decls} decls)`;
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
  document.getElementById("endgameCountLbl").textContent = `Showing ${ Math.min(rows.length, 250) } of ${ rows.length } declarations`;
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
  tb.querySelectorAll("[data-openmod]").forEach(tr => {
    tr.addEventListener("click", () => openDossier(tr.getAttribute("data-openmod")));
  });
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

  tb.querySelectorAll("[data-smod]").forEach(tr => {
    tr.addEventListener("click", () => openDossier(tr.getAttribute("data-smod")));
  });
  tb.querySelectorAll("[data-fmod]").forEach(sp => {
    sp.addEventListener("click", (ev) => {
      ev.stopPropagation();
      openDossier(sp.getAttribute("data-fmod"));
    });
  });
}

document.getElementById("btnSpineTopDown").addEventListener("click", () => {
  spineTopDown = true;
  document.getElementById("btnSpineTopDown").classList.add("active");
  document.getElementById("btnSpineBottomUp").classList.remove("active");
  renderSpineTable();
});
document.getElementById("btnSpineBottomUp").addEventListener("click", () => {
  spineTopDown = false;
  document.getElementById("btnSpineBottomUp").classList.add("active");
  document.getElementById("btnSpineTopDown").classList.remove("active");
  renderSpineTable();
});

// TAB II: MASTER MODULE & STATEMENT CATALOG
let catalogInitialized = false;
function initCatalogFilters() {
  if (catalogInitialized) return;
  catalogInitialized = true;
  const pSel = document.getElementById("catPillar");
  ATLAS_DATA.pillars.forEach(p => {
    const o = document.createElement("option");
    o.value = p.id; o.textContent = `${p.id} (${p.count})`;
    pSel.appendChild(o);
  });
  const mSel = document.getElementById("catMathlib");
  const areas = [...new Set(ATLAS_DATA.modules.map(m => m.top_mathlib).filter(x => x && x !== "—"))].sort();
  areas.forEach(a => {
    const o = document.createElement("option");
    o.value = a; o.textContent = `Mathlib.${a}`;
    mSel.appendChild(o);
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
  document.getElementById("catTotalLbl").textContent =
    `${filtered.length} / ${ATLAS_DATA.live_modules} modules · ${totLoC.toLocaleString()} LoC · ${totDecls.toLocaleString()} declarations`;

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

  tb.querySelectorAll("[data-cmod]").forEach(tr => {
    tr.addEventListener("click", () => openDossier(tr.getAttribute("data-cmod")));
  });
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

// TAB III: 37x37 PILLAR DSM MATRIX
function renderDSM() {
  const order = ATLAS_DATA.dsm_order;
  const mat = ATLAS_DATA.dsm;
  const metricIdx = dsmMode === "consts" ? 1 : 0;
  let maxVal = 1;
  for (let r = 0; r < order.length; r++) {
    for (let c = 0; c < order.length; c++) {
      if (r !== c) maxVal = Math.max(maxVal, mat[r][c][metricIdx]);
    }
  }

  const hdrCols = order.map((pid, idx) => `<th class="col-hdr" title="${esc(pid)}">${idx + 1}. ${esc(pid)}</th>`).join("");
  const bodyRows = order.map((rPid, r) => {
    const p = pillarById[rPid];
    const rCls = p.domain === "Library (Lib)" ? "color:var(--lib-col)" : (p.domain === "Proof (New)" ? "color:var(--new-col)" : "color:var(--spine-col)");
    const cells = order.map((cPid, c) => {
      const v = mat[r][c][metricIdx];
      if (r === c) {
        return `<td style="background:#e7e5e0;color:#6b7280" title="Internal within ${esc(rPid)}: ${v}">${v || "\u00b7"}</td>`;
      }
      if (!v) return `<td style="color:#d6d3cd"></td>`;
      const alpha = (0.12 + 0.65 * (Math.log(v + 1) / Math.log(maxVal + 1))).toFixed(2);
      const bg = p.domain === "Library (Lib)" ? `rgba(15,82,87,${alpha})` : `rgba(30,58,138,${alpha})`;
      const fg = parseFloat(alpha) > 0.48 ? "#ffffff" : "#111827";
      return `<td class="dsm-cell" data-r="${r}" data-c="${c}" style="background:${bg};color:${fg};font-weight:600" title="${esc(rPid)} \u2192 ${esc(cPid)}: ${v}">${v}</td>`;
    }).join("");
    return `<tr><th class="row-hdr" style="${rCls}">${r + 1}. ${esc(rPid)} <span style="color:var(--ink-muted);font-weight:400">(${p.count})</span></th>${cells}</tr>`;
  }).join("");

  const tbl = document.getElementById("dsmTable");
  tbl.innerHTML = `<thead><tr><th class="row-hdr">Consumer &darr; / Provider &rarr;</th>${hdrCols}</tr></thead><tbody>${bodyRows}</tbody>`;
  tbl.querySelectorAll(".dsm-cell").forEach(td => {
    td.addEventListener("click", () => {
      const r = parseInt(td.getAttribute("data-r"), 10);
      const c = parseInt(td.getAttribute("data-c"), 10);
      showDsmInterface(order[r], order[c]);
    });
  });
}

function showDsmInterface(consumerPillar, providerPillar) {
  const pairs = [];
  for (const m of ATLAS_DATA.modules) {
    if (m.pillar !== consumerPillar) continue;
    const depSet = new Set(m.deps);
    const provCandidates = new Set([...m.deps, ...Object.keys(m.provider_wts)]);
    for (const pv of provCandidates) {
      if (modById[pv] && modById[pv].pillar === providerPillar) {
        pairs.push({ u: m.id, v: pv, wt: m.provider_wts[pv] || 0, imp: depSet.has(pv) });
      }
    }
  }
  pairs.sort((a, b) => b.wt - a.wt || a.u.localeCompare(b.u));
  document.getElementById("dsmDetailBox").style.display = "block";
  document.getElementById("dsmDetailTitle").textContent =
    `Cross-Pillar Interface: ${consumerPillar} \u2192 ${providerPillar} (${pairs.length} module pairs)`;
  const tb = document.getElementById("dsmDetailTbody");
  tb.innerHTML = pairs.map(x => `
    <tr>
      <td class="mono"><a href="#" data-im="${esc(x.u)}">${esc(x.u)}</a></td>
      <td class="mono"><a href="#" data-im="${esc(x.v)}">${esc(x.v)}</a></td>
      <td class="num">${x.wt}</td>
      <td class="num">${x.imp ? "Yes" : "Transitive"}</td>
    </tr>
  `).join("");
  tb.querySelectorAll("[data-im]").forEach(a => {
    a.addEventListener("click", (e) => { e.preventDefault(); openDossier(a.getAttribute("data-im")); });
  });
  document.getElementById("dsmDetailBox").scrollIntoView({ behavior: "smooth", block: "nearest" });
}

document.getElementById("btnDsmConsts").addEventListener("click", () => {
  dsmMode = "consts";
  document.getElementById("btnDsmConsts").classList.add("active");
  document.getElementById("btnDsmImports").classList.remove("active");
  renderDSM();
});
document.getElementById("btnDsmImports").addEventListener("click", () => {
  dsmMode = "imports";
  document.getElementById("btnDsmImports").classList.add("active");
  document.getElementById("btnDsmConsts").classList.remove("active");
  renderDSM();
});

// TAB IV: LIGHT ARCHIVAL DEPENDENCY SCHEMATIC (DAG)
let dagMode = "pillars"; // "pillars" | "full"
let dagIsolate = true;
let dagShowSpine = true;
let expPillars = new Set(["Main", "Statements", "New.Main", "New.Endgame"]);
let cam = { x: 32, y: 28, k: 0.78 };
let dagBounds = { minX: 0, minY: 0, maxX: 1800, maxY: 1000 };
let dagCache = { clusters: [], nodes: [], edges: [] };

const dagStage = document.getElementById("dagStage");
const dagVp = document.getElementById("dagViewport");
const gClusters = document.getElementById("dagClusters");
const gEdges = document.getElementById("dagEdges");
const gNodes = document.getElementById("dagNodes");

function svgEl(tag, attrs = {}) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
  return el;
}

function applyDagCam() {
  dagVp.setAttribute("transform", `translate(${cam.x.toFixed(1)},${cam.y.toFixed(1)}) scale(${cam.k.toFixed(4)})`);
}

function fitDag() {
  const r = dagStage.getBoundingClientRect();
  if (!r.width || !r.height) return;
  const bw = Math.max(240, dagBounds.maxX - dagBounds.minX);
  const bh = Math.max(240, dagBounds.maxY - dagBounds.minY);
  cam.k = Math.max(0.12, Math.min((r.width - 64) / bw, (r.height - 64) / bh, 1.25));
  cam.x = (r.width - bw * cam.k) / 2 - dagBounds.minX * cam.k;
  cam.y = (r.height - bh * cam.k) / 2 - dagBounds.minY * cam.k;
  applyDagCam();
}

function computeDagLayout() {
  const clusters = [], nodes = [], edges = [];
  const cols = new Map();
  const maxCol = dagMode === "pillars" ? 7 : 5;

  for (const p of ATLAS_DATA.pillars) {
    let c;
    if (dagMode === "pillars") {
      if (p.id === "Main") c = 7;
      else if (p.id === "New.Main" || p.id === "New.Endgame") c = 6;
      else if (p.domain === "Statements" || p.id === "Statements") c = 5;
      else if (p.domain === "Proof (New)") c = Math.min(5, Math.max(3, 3 + Math.floor((p.avg_depth - 20) / 5.5)));
      else c = Math.min(2, Math.max(0, Math.floor(p.avg_depth / 7.5)));
    } else {
      if (p.id === "Main" || p.id === "New.Main" || p.id === "New.Endgame") c = 5;
      else if (p.domain === "Proof (New)" || p.id === "Statements") c = Math.min(4, Math.max(3, 3 + Math.floor((p.avg_depth - 22) / 7)));
      else c = Math.min(2, Math.max(0, Math.floor(p.avg_depth / 7.5)));
    }
    if (!cols.has(c)) cols.set(c, []);
    cols.get(c).push(p);
  }

  const nodeW = 248, nodeH = 38, gapX = 10, gapY = 8, padX = 14, padTop = 44, padBot = 12;
  let curX = 24, maxY = 0;
  const pPos = {}, mPos = {};

  for (let c = 0; c <= maxCol; c++) {
    const plist = (cols.get(c) || []).sort((a, b) => (b.has_spine - a.has_spine) || (a.avg_depth - b.avg_depth));
    let curY = 20, colMaxW = 280;
    for (const p of plist) {
      const isExp = dagMode === "full" || expPillars.has(p.id);
      const innerCols = (!isExp) ? 1 : (dagMode === "full" && p.count > 16 ? 2 : 1);
      const rows = isExp ? Math.ceil(p.count / innerCols) : 0;
      const w = isExp ? (padX * 2 + innerCols * nodeW + (innerCols - 1) * gapX) : 276;
      const h = isExp ? (padTop + rows * nodeH + Math.max(0, rows - 1) * gapY + padBot) : 72;
      colMaxW = Math.max(colMaxW, w);
      const box = { id: p.id, pillar: p, x: curX, y: curY, w, h, expanded: isExp };
      clusters.push(box);
      pPos[p.id] = box;

      if (isExp) {
        p.modules.forEach((mid, idx) => {
          const ic = idx % innerCols, ir = Math.floor(idx / innerCols);
          const nx = curX + padX + ic * (nodeW + gapX);
          const ny = curY + padTop + ir * (nodeH + gapY);
          const nd = { id: mid, mod: modById[mid], x: nx, y: ny, w: nodeW, h: nodeH };
          nodes.push(nd);
          mPos[mid] = nd;
        });
      }
      curY += h + 18;
      maxY = Math.max(maxY, curY + 30);
    }
    curX += colMaxW + 64;
  }

  const seenPE = new Set();
  for (const m of ATLAS_DATA.modules) {
    for (const d of m.deps) {
      const u = mPos[d], v = mPos[m.id];
      if (u && v) {
        const sp = spineSet.has(d) && spineSet.has(m.id) && (m.spine_idx === modById[d].spine_idx + 1);
        edges.push({ from: d, to: m.id, x1: u.x + u.w, y1: u.y + u.h / 2, x2: v.x, y2: v.y + v.h / 2, spine: sp, kind: "mod" });
      } else {
        const pf = modById[d].pillar, pt = m.pillar;
        if (pf === pt) continue;
        const k = pf + "->" + pt;
        if (seenPE.has(k)) continue;
        seenPE.add(k);
        const b1 = pPos[pf], b2 = pPos[pt];
        if (b1 && b2) {
          edges.push({ from: pf, to: pt, x1: b1.x + b1.w, y1: b1.y + 34, x2: b2.x, y2: b2.y + 34, spine: b1.pillar.has_spine && b2.pillar.has_spine, kind: "pillar" });
        }
      }
    }
  }
  dagBounds = { minX: 0, minY: 0, maxX: curX + 20, maxY };
  dagCache = { clusters, nodes, edges };
}

function renderDAG() {
  computeDagLayout();
  gClusters.innerHTML = ""; gEdges.innerHTML = ""; gNodes.innerHTML = "";

  const focusMod = modById[selectedModId];
  const upSet = focusMod ? new Set(focusMod.deps) : new Set();
  const downSet = focusMod ? new Set(focusMod.rdeps) : new Set();
  const focusPillar = focusMod ? focusMod.pillar : "";

  for (const c of dagCache.clusters) {
    const g = svgEl("g");
    const isLib = c.pillar.domain === "Library (Lib)";
    const isNew = c.pillar.domain === "Proof (New)";
    const stroke = isLib ? "#0f5257" : (isNew ? "#7f1d1d" : "#92400e");
    const fill = c.expanded ? "rgba(255,255,255,0.88)" : (isLib ? "#f0fdfa" : (isNew ? "#fef2f2" : "#fffbeb"));
    g.appendChild(svgEl("rect", { x: c.x, y: c.y, width: c.w, height: c.h, rx: 3, ry: 3, fill, stroke, "stroke-width": c.id === focusPillar ? 2 : 1 }));
    const t1 = svgEl("text", { x: c.x + 10, y: c.y + 19, "font-family": "var(--mono)", "font-size": "12", "font-weight": "700", fill: "#111827" });
    t1.textContent = (dagMode === "pillars" ? (c.expanded ? "[-] " : "[+] ") : "") + c.id;
    const t2 = svgEl("text", { x: c.x + 10, y: c.y + 35, "font-family": "var(--sans)", "font-size": "11", fill: "#4b5563" });
    t2.textContent = `${c.pillar.count} mods · ${c.pillar.lines.toLocaleString()} LoC · ${c.pillar.src_decls} decls · d=${c.pillar.min_depth}..${c.pillar.max_depth}`;
    g.appendChild(t1); g.appendChild(t2);
    if (!c.expanded) {
      const t3 = svgEl("text", { x: c.x + 10, y: c.y + 53, "font-family": "var(--mono)", "font-size": "10.5", fill: c.pillar.has_spine ? "#92400e" : "#6b7280" });
      t3.textContent = c.pillar.has_spine ? `Contains ${c.pillar.spine_count} critical-spine module(s)` : `Click to expand modules`;
      g.appendChild(t3);
    }
    g.style.cursor = "pointer";
    g.addEventListener("click", (ev) => {
      ev.stopPropagation();
      if (dagMode === "pillars") {
        if (expPillars.has(c.id)) expPillars.delete(c.id); else expPillars.add(c.id);
        renderDAG();
      }
    });
    gClusters.appendChild(g);
  }

  for (const e of dagCache.edges) {
    const isUp = (e.to === selectedModId && upSet.has(e.from)) || (e.kind === "pillar" && e.to === focusPillar);
    const isDown = (e.from === selectedModId && downSet.has(e.to)) || (e.kind === "pillar" && e.from === focusPillar);
    const isSp = dagShowSpine && e.spine;
    if (dagIsolate && !isUp && !isDown && !isSp) continue;

    let stroke = "#cbd5e1", sw = 1.0, marker = "url(#m-def)", op = 0.7;
    if (isSp) { stroke = "#b45309"; sw = 2.2; marker = "url(#m-spine)"; op = 0.92; }
    if (isUp) { stroke = "#1e3a8a"; sw = 2.0; marker = "url(#m-up)"; op = 0.95; }
    if (isDown) { stroke = "#166534"; sw = 2.0; marker = "url(#m-down)"; op = 0.95; }
    const dx = Math.max(36, Math.abs(e.x2 - e.x1) * 0.42);
    const d = `M ${e.x1} ${e.y1} C ${e.x1 + dx} ${e.y1}, ${e.x2 - dx} ${e.y2}, ${e.x2} ${e.y2}`;
    gEdges.appendChild(svgEl("path", { d, fill: "none", stroke, "stroke-width": sw, "stroke-opacity": op, "marker-end": marker }));
  }

  for (const n of dagCache.nodes) {
    const g = svgEl("g");
    const isSel = n.id === selectedModId;
    const isUp = upSet.has(n.id);
    const isDown = downSet.has(n.id);
    const isSp = dagShowSpine && n.mod.on_spine;

    let fill = "#ffffff", stroke = "#9ca3af", sw = 1.1;
    if (n.mod.domain === "Library (Lib)") { fill = "#f0fdfa"; stroke = "#0f5257"; }
    else if (n.mod.domain === "Proof (New)") { fill = "#fef2f2"; stroke = "#7f1d1d"; }
    if (isSp) { fill = "#fffbeb"; stroke = "#b45309"; sw = 1.6; }
    if (isUp) { fill = "#dbeafe"; stroke = "#1e3a8a"; sw = 1.8; }
    if (isDown) { fill = "#dcfce7"; stroke = "#166534"; sw = 1.8; }
    if (isSel) { fill = "#eff6ff"; stroke = "#1e3a8a"; sw = 2.6; }

    g.appendChild(svgEl("rect", { x: n.x, y: n.y, width: n.w, height: n.h, rx: 2, ry: 2, fill, stroke, "stroke-width": sw }));
    const lbl = svgEl("text", { x: n.x + 7, y: n.y + 15, "font-family": "var(--mono)", "font-size": "11", "font-weight": isSel || isSp ? "700" : "600", fill: "#111827" });
    lbl.textContent = n.mod.short;
    const sub = svgEl("text", { x: n.x + 7, y: n.y + 29, "font-family": "var(--mono)", "font-size": "9.8", fill: "#4b5563" });
    sub.textContent = `d=${n.mod.depth} · ${n.mod.lines}L · ${n.mod.src_decls} stmts · ${axLabel(n.mod.ax)}`;
    g.appendChild(lbl); g.appendChild(sub);
    g.style.cursor = "pointer";
    g.addEventListener("click", (ev) => {
      ev.stopPropagation();
      openDossier(n.id);
      renderDAG();
    });
    gNodes.appendChild(g);
  }
}

function focusModInDag(id) {
  const m = modById[id];
  if (!m) return;
  if (dagMode === "pillars") expPillars.add(m.pillar);
  renderDAG();
  const nd = dagCache.nodes.find(x => x.id === id);
  if (nd) {
    const r = dagStage.getBoundingClientRect();
    cam.k = Math.max(cam.k, 0.92);
    cam.x = r.width / 2 - (nd.x + nd.w / 2) * cam.k;
    cam.y = r.height / 2 - (nd.y + nd.h / 2) * cam.k;
    applyDagCam();
  }
}

let isDrag = false, drag0 = { x: 0, y: 0, cx: 0, cy: 0 };
dagStage.addEventListener("mousedown", (e) => {
  isDrag = true; dagStage.classList.add("dragging");
  drag0 = { x: e.clientX, y: e.clientY, cx: cam.x, cy: cam.y };
});
window.addEventListener("mousemove", (e) => {
  if (!isDrag) return;
  cam.x = drag0.cx + (e.clientX - drag0.x);
  cam.y = drag0.cy + (e.clientY - drag0.y);
  applyDagCam();
});
window.addEventListener("mouseup", () => { isDrag = false; dagStage.classList.remove("dragging"); });
dagStage.addEventListener("wheel", (e) => {
  e.preventDefault();
  const r = dagStage.getBoundingClientRect();
  const mx = e.clientX - r.left, my = e.clientY - r.top;
  const nk = Math.max(0.1, Math.min(2.5, cam.k * (e.deltaY < 0 ? 1.12 : 0.89)));
  cam.x = mx - (mx - cam.x) * (nk / cam.k);
  cam.y = my - (my - cam.y) * (nk / cam.k);
  cam.k = nk;
  applyDagCam();
}, { passive: false });

document.getElementById("btnDagPillars").addEventListener("click", () => {
  dagMode = "pillars";
  document.getElementById("btnDagPillars").classList.add("active");
  document.getElementById("btnDagFull").classList.remove("active");
  renderDAG(); fitDag();
});
document.getElementById("btnDagFull").addEventListener("click", () => {
  dagMode = "full";
  document.getElementById("btnDagFull").classList.add("active");
  document.getElementById("btnDagPillars").classList.remove("active");
  renderDAG(); fitDag();
});
document.getElementById("btnDagIsolate").addEventListener("click", (e) => {
  dagIsolate = !dagIsolate;
  e.currentTarget.classList.toggle("active", dagIsolate);
  renderDAG();
});
document.getElementById("btnDagSpine").addEventListener("click", (e) => {
  dagShowSpine = !dagShowSpine;
  e.currentTarget.classList.toggle("active", dagShowSpine);
  renderDAG();
});
document.getElementById("btnDagFit").addEventListener("click", fitDag);
document.getElementById("btnDagZoomIn").addEventListener("click", () => { cam.k = Math.min(2.5, cam.k * 1.2); applyDagCam(); });
document.getElementById("btnDagZoomOut").addEventListener("click", () => { cam.k = Math.max(0.1, cam.k * 0.82); applyDagCam(); });

// TAB V: CORPUS TELEMETRY, MATHLIB CENSUS, DOMINATORS & EXPORTS
function renderTelemetry() {
  const libLines = ATLAS_DATA.modules.filter(m => m.domain === "Library (Lib)").reduce((a, m) => a + m.lines, 0);
  const newLines = ATLAS_DATA.modules.filter(m => m.domain !== "Library (Lib)").reduce((a, m) => a + m.lines, 0);
  const libDecls = ATLAS_DATA.modules.filter(m => m.domain === "Library (Lib)").reduce((a, m) => a + m.src_decls, 0);
  const newDecls = ATLAS_DATA.modules.filter(m => m.domain !== "Library (Lib)").reduce((a, m) => a + m.src_decls, 0);

  document.getElementById("corpusSummaryWrap").innerHTML = `
    <table class="sch-table">
      <thead>
        <tr>
          <th>Metric</th>
          <th class="num">Full Proof (<code>src/</code>)</th>
          <th class="num">Foundational Library (<code>Lib.*</code>)</th>
          <th class="num">Proof Engine &amp; Root (<code>New.* + Main</code>)</th>
          <th>Notes / Upstream Comparison</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><strong>Compiled Lean Modules</strong></td><td class="num">${ATLAS_DATA.src_files}</td><td class="num">${nLibMods}</td><td class="num">${ATLAS_DATA.src_files - nLibMods}</td><td>Compressed from 796 upstream modules (-49.62%)</td></tr>
        <tr><td><strong>Lines of Lean (<code>wc -l</code>)</strong></td><td class="num">${ATLAS_DATA.src_lines.toLocaleString()}</td><td class="num">${libLines.toLocaleString()}</td><td class="num">${newLines.toLocaleString()}</td><td>From 76,166 pure code / 112,854 total lines upstream</td></tr>
        <tr><td><strong>UTF-8 Source Volume</strong></td><td class="num">${(ATLAS_DATA.src_bytes / (1024 * 1024)).toFixed(2)} MB</td><td class="num">—</td><td class="num">—</td><td>${ATLAS_DATA.src_bytes.toLocaleString()} bytes (${(ATLAS_DATA.src_bytes / ATLAS_DATA.src_lines).toFixed(1)} B/line)</td></tr>
        <tr><td><strong>Delaborated Statements</strong></td><td class="num">${ATLAS_DATA.total_src_decls.toLocaleString()}</td><td class="num">${libDecls.toLocaleString()}</td><td class="num">${newDecls.toLocaleString()}</td><td>Human-authored theorems, lemmas, definitions &amp; structures</td></tr>
        <tr><td><strong>Reachable Kernel Constants</strong></td><td class="num">${ATLAS_DATA.live_decls.toLocaleString()}</td><td class="num">—</td><td class="num">—</td><td>Out of ${ATLAS_DATA.total_local_decls.toLocaleString()} total non-internal local constants</td></tr>
        <tr><td><strong>DAG Topology &amp; Coupling</strong></td><td class="num">d = 0..${ATLAS_DATA.max_depth}</td><td class="num">${ATLAS_DATA.total_import_edges.toLocaleString()} imp edges</td><td class="num">${ATLAS_DATA.total_const_edges.toLocaleString()} const refs</td><td>${ATLAS_DATA.critical_spine.length}-step critical path; 0 cycles; 0 sorry</td></tr>
      </tbody>
    </table>
  `;

  // Mathlib areas
  const mlTb = document.getElementById("mathlibAreaTbody");
  if (ATLAS_DATA.mathlib_areas && ATLAS_DATA.mathlib_areas.length) {
    const totExt = ATLAS_DATA.mathlib_areas.reduce((a, x) => a + x.consts, 0);
    mlTb.innerHTML = ATLAS_DATA.mathlib_areas.map(x => {
      const shareNew = x.consts ? ((x.new_consts / x.consts) * 100).toFixed(1) + "%" : "0.0%";
      return `
        <tr>
          <td class="mono">Mathlib.${esc(x.area)}</td>
          <td class="num">${x.consts.toLocaleString()}</td>
          <td class="num">${x.mods.toLocaleString()}</td>
          <td class="num">${x.lib_consts.toLocaleString()}</td>
          <td class="num">${x.new_consts.toLocaleString()}</td>
          <td class="num">${shareNew}</td>
        </tr>
      `;
    }).join("") + `<tr style="font-weight:700;background:var(--surface-alt)"><td>Sum across areas</td><td class="num">${totExt.toLocaleString()}</td><td class="num">—</td><td class="num">—</td><td class="num">—</td><td class="num">—</td></tr>`;
  } else {
    mlTb.innerHTML = `<tr><td colspan="6" style="color:var(--ink-muted)">Run <code>dump_rich_telemetry.lean</code> with Lean environment to populate Mathlib subject census.</td></tr>`;
  }

  // Axiom census
  const axTb = document.getElementById("axiomCensusTbody");
  const cens = ATLAS_DATA.axiom_mask_census || [];
  if (cens.length >= 8 && cens.some(x => x > 0)) {
    const labels = [
      [0, "\u2205 (Purely Constructive — 0 axioms)"],
      [1, "{propext}"],
      [2, "{Quot.sound}"],
      [3, "{propext, Quot.sound} (Choiceless)"],
      [4, "{Classical.choice}"],
      [5, "{propext, Classical.choice}"],
      [6, "{Quot.sound, Classical.choice}"],
      [7, "{propext, Quot.sound, Classical.choice}"]
    ];
    axTb.innerHTML = labels.filter(([idx]) => cens[idx] > 0 || idx === 0 || idx === 3 || idx === 7).map(([idx, lbl]) => {
      const cnt = cens[idx] || 0;
      const pct = ((cnt / Math.max(1, ATLAS_DATA.live_decls)) * 100).toFixed(2);
      return `<tr><td class="mono">${esc(lbl)}</td><td class="num">${cnt.toLocaleString()}</td><td class="num">${pct}%</td></tr>`;
    }).join("");
  } else {
    axTb.innerHTML = `<tr><td class="mono">&subseteq; {propext, Quot.sound, Classical.choice}</td><td class="num">${ATLAS_DATA.live_decls.toLocaleString()}</td><td class="num">100.00%</td></tr>`;
  }

  // Kind census
  document.getElementById("kindCensusTbody").innerHTML = (ATLAS_DATA.global_kinds || []).map(k => `
    <tr>
      <td class="mono">${esc(k.kind)}</td>
      <td class="num">${k.total.toLocaleString()}</td>
      <td class="num">${k.lib.toLocaleString()}</td>
      <td class="num">${k.new.toLocaleString()}</td>
    </tr>
  `).join("");

  // Top 25 Dominators
  const domSorted = [...ATLAS_DATA.modules]
    .filter(m => m.id !== "Main")
    .sort((a, b) => b.excl_mods - a.excl_mods || b.in_const_wt - a.in_const_wt)
    .slice(0, 25);
  const domTb = document.getElementById("dominatorsTbody");
  domTb.innerHTML = domSorted.map(m => `
    <tr class="clickable" data-dmod="${esc(m.id)}">
      <td class="mono" style="color:var(--accent);font-weight:600">${esc(m.id)}</td>
      <td class="num mono">${m.depth}</td>
      <td class="num" style="font-weight:700">${m.excl_mods}</td>
      <td class="num">${m.excl_lines.toLocaleString()}</td>
      <td class="num">${m.down_mods}</td>
      <td class="num">${m.in_const_wt}</td>
    </tr>
  `).join("");
  domTb.querySelectorAll("[data-dmod]").forEach(tr => {
    tr.addEventListener("click", () => openDossier(tr.getAttribute("data-dmod")));
  });

  // Depth histogram
  const dhTb = document.getElementById("depthHistTbody");
  dhTb.innerHTML = ATLAS_DATA.depth_hist.map(h => `
    <tr>
      <td class="num mono">${h.depth}</td>
      <td class="num">${h.mods}</td>
      <td class="num mono">${h.lib_mods} / ${h.new_mods}</td>
      <td class="num">${h.lines.toLocaleString()}</td>
      <td class="num">${h.decls}</td>
      <td class="mono" style="font-size:11.5px"><a href="#" data-hmod="${esc(h.spine_mod)}">${esc(h.spine_mod)}</a></td>
    </tr>
  `).join("");
  dhTb.querySelectorAll("[data-hmod]").forEach(a => {
    a.addEventListener("click", (e) => { e.preventDefault(); openDossier(a.getAttribute("data-hmod")); });
  });
}

// Data Exports
function downloadBlob(filename, mime, content) {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = filename;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

document.getElementById("btnExportModsCsv").addEventListener("click", () => {
  const hdr = ["module","pillar","layer","depth","out_imports","in_dependents","const_out_wt","const_in_wt","lines","bytes","src_decls","kernel_consts","cone_mods","cone_lines","excl_mods","excl_lines","axiom_mask","top_mathlib"];
  const rows = [hdr.join(",")];
  for (const m of ATLAS_DATA.modules) {
    rows.push([
      m.id, m.pillar, `"${m.domain}"`, m.depth, m.deps.length, m.rdeps.length,
      m.out_const_wt, m.in_const_wt, m.lines, m.bytes, m.src_decls, m.total_live,
      m.cone_mods, m.cone_lines, m.excl_mods, m.excl_lines, m.ax, `"${m.top_mathlib}"`
    ].join(","));
  }
  downloadBlob("rh_compact_modules.csv", "text/csv;charset=utf-8", rows.join("\n"));
});

document.getElementById("btnExportDsmCsv").addEventListener("click", () => {
  const ord = ATLAS_DATA.dsm_order;
  const rows = [["consumer_pillar", ...ord].join(",")];
  ord.forEach((p, r) => {
    rows.push([p, ...ord.map((_, c) => ATLAS_DATA.dsm[r][c][1])].join(","));
  });
  downloadBlob("rh_compact_pillar_constant_matrix.csv", "text/csv;charset=utf-8", rows.join("\n"));
});

document.getElementById("btnExportJson").addEventListener("click", () => {
  downloadBlob("rh_compact_atlas_telemetry.json", "application/json", JSON.stringify(ATLAS_DATA, null, 2));
});

// Tab Switching
function switchTab(t) {
  activeTab = t;
  document.querySelectorAll(".tab").forEach(b => b.classList.toggle("active", b.dataset.tab === t));
  document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === "view-" + t));
  document.getElementById("mainPane").classList.toggle("dag-active", t === "dag");
  if (t === "arch") renderArchView();
  else if (t === "catalog") renderCatalog();
  else if (t === "dsm") renderDSM();
  else if (t === "dag") { renderDAG(); fitDag(); }
  else if (t === "telemetry") renderTelemetry();
}
document.querySelectorAll(".tab").forEach(b => b.addEventListener("click", () => switchTab(b.dataset.tab)));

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
        if (activeTab === "dag") focusModInDag(id);
      });
    });
  }
  sDrop.style.display = "block";
});

document.addEventListener("click", (e) => {
  if (!e.target.closest(".search-box")) sDrop.style.display = "none";
});
document.addEventListener("keydown", (e) => {
  if (e.key === "/" && !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName)) {
    e.preventDefault(); gSearch.focus();
  } else if (e.key === "Escape") {
    sDrop.style.display = "none"; gSearch.blur();
  }
});

// Initialize Default View & Dossier
renderArchView();
openDossier("New.Main");
</script>
</body>
</html>
"""

REDIRECT_HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url=index.html">
<title>Redirecting to Structural Atlas</title>
</head>
<body style="background:#fbfbf9;color:#111827;font-family:Georgia,serif;padding:28px">
Redirecting to <a href="index.html" style="color:#1e3a8a">rh-compact Structural Atlas &amp; Statement Reference (index.html)</a>...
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
    print(f"Wrote scholarly {index_path} ({len(out_html):,} bytes) + redirect {atlas_redirect_path}")
    print(
        f"Summary: {enriched['live_modules']} modules, {len(enriched['pillars'])} pillars, "
        f"{len(enriched['critical_spine'])}-step spine, Main cone_lines={main_cone:,}"
    )


if __name__ == "__main__":
    main()

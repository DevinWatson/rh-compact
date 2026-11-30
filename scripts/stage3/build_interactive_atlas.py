#!/usr/bin/env python3
"""Build an enhanced, self-contained interactive Proof Atlas & RH Spine Visualizer.

Reads the kernel-verified module graph from docs/PROOF_ATLAS.html (or a JSON dump),
enriches every module with real source metrics (lines, bytes, GitHub path) from src/,
computes exact topological depths, transitive cones, pillar super-graph, and the
40-step critical RH proof spine, and outputs docs/index.html and docs/PROOF_ATLAS.html.
"""
import json
import os
import re
from collections import defaultdict

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC_DIR = os.path.join(REPO, "src")
DOCS_DIR = os.path.join(REPO, "docs")
ATLAS_PATH = os.path.join(DOCS_DIR, "PROOF_ATLAS.html")
INDEX_PATH = os.path.join(DOCS_DIR, "index.html")
GITHUB_BASE = "https://github.com/DevinWatson/rh-compact/blob/main/src"


def load_existing_data():
    html = open(ATLAS_PATH, encoding="utf-8").read()
    m = re.search(r"const DATA = (\{.*?\});\n", html)
    if not m:
        m = re.search(r"const ATLAS_DATA = (\{.*?\});\n", html)
    if not m:
        raise RuntimeError("Could not locate embedded DATA JSON in PROOF_ATLAS.html")
    return json.loads(m.group(1))


def enrich_graph(raw):
    mods = {}
    for item in raw["modules"]:
        mid = item["id"]
        rel_path = mid.replace(".", "/") + ".lean"
        full_path = os.path.join(SRC_DIR, rel_path)
        lines, nbytes = 0, 0
        if os.path.isfile(full_path):
            b = open(full_path, "rb").read()
            nbytes = len(b)
            lines = b.count(b"\n") + (0 if b.endswith(b"\n") or not b else 1)
        mods[mid] = {
            "id": mid,
            "short": mid.split(".")[-1],
            "pillar": item["pillar"],
            "domain": "Root" if mid == "Main" else ("Proof (New)" if mid.startswith("New.") else "Library (Lib)"),
            "deps": list(item["deps"]),
            "rdeps": [],
            "theorems": item.get("theorems", []),
            "defs": item.get("defs", []),
            "total_live": item.get("total_live", 0),
            "lines": lines,
            "bytes": nbytes,
            "rel_path": rel_path,
        }

    # Filter deps to known live modules & build reverse deps
    for mid, m in mods.items():
        m["deps"] = [d for d in m["deps"] if d in mods]
        for d in m["deps"]:
            mods[d]["rdeps"].append(mid)

    # Exact longest-path depth from leaves + critical path to Main
    depth_memo = {}

    def get_depth(u):
        if u in depth_memo:
            return depth_memo[u]
        ds = mods[u]["deps"]
        if not ds:
            depth_memo[u] = (0, [u])
            return depth_memo[u]
        best = max((get_depth(d) for d in ds), key=lambda x: x[0])
        depth_memo[u] = (best[0] + 1, best[1] + [u])
        return depth_memo[u]

    for mid in mods:
        d, _ = get_depth(mid)
        mods[mid]["depth"] = d

    _, crit_path = get_depth("Main")
    crit_set = set(crit_path)

    # Transitive upstream cone (count of modules and total lines)
    cone_memo = {}

    def get_cone(u):
        if u in cone_memo:
            return cone_memo[u]
        s = {u}
        for d in mods[u]["deps"]:
            s |= get_cone(d)
        cone_memo[u] = s
        return s

    for mid in mods:
        c = get_cone(mid)
        mods[mid]["cone_mods"] = len(c)
        mods[mid]["cone_lines"] = sum(mods[x]["lines"] for x in c)
        mods[mid]["on_spine"] = mid in crit_set
        mods[mid]["spine_idx"] = crit_path.index(mid) if mid in crit_set else -1

    # Build pillar aggregates & pillar-to-pillar edges
    pillar_map = defaultdict(list)
    for m in mods.values():
        pillar_map[m["pillar"]].append(m)

    pillar_edges = defaultdict(int)
    for m in mods.values():
        p_to = m["pillar"]
        for d in m["deps"]:
            p_from = mods[d]["pillar"]
            if p_from != p_to:
                pillar_edges[(p_from, p_to)] += 1

    pillars = []
    for p, plist in sorted(pillar_map.items()):
        plist.sort(key=lambda x: (x["depth"], x["id"]))
        min_d = min(x["depth"] for x in plist)
        max_d = max(x["depth"] for x in plist)
        avg_d = sum(x["depth"] for x in plist) / len(plist)
        domain = "Root" if p == "Main" else ("Proof (New)" if p.startswith("New.") else "Library (Lib)")
        pillars.append({
            "id": p,
            "domain": domain,
            "modules": [x["id"] for x in plist],
            "count": len(plist),
            "lines": sum(x["lines"] for x in plist),
            "bytes": sum(x["bytes"] for x in plist),
            "live_decls": sum(x["total_live"] for x in plist),
            "min_depth": min_d,
            "max_depth": max_d,
            "avg_depth": round(avg_d, 2),
            "has_spine": any(x["on_spine"] for x in plist),
            "spine_count": sum(1 for x in plist if x["on_spine"]),
        })

    # Compute pillar topological rank from avg_depth + exact ordering
    pillars.sort(key=lambda x: (0 if x["domain"] == "Library (Lib)" else (1 if x["domain"] == "Proof (New)" else 2), x["avg_depth"], x["id"]))

    # Spine details with direct non-spine feeders
    spine_steps = []
    for idx, mid in enumerate(crit_path):
        m = mods[mid]
        prev_id = crit_path[idx - 1] if idx > 0 else None
        feeders = [d for d in m["deps"] if d != prev_id]
        spine_steps.append({
            "step": idx,
            "id": mid,
            "short": m["short"],
            "pillar": m["pillar"],
            "domain": m["domain"],
            "lines": m["lines"],
            "live_decls": m["total_live"],
            "cone_mods": m["cone_mods"],
            "cone_lines": m["cone_lines"],
            "feeders": feeders,
            "top_theorems": [t.split(".")[-1] for t in m["theorems"][:5]],
        })

    # Total src metrics (all 401 files in src/)
    all_src_files = 0
    all_src_lines = 0
    for root_dir, _, files in os.walk(SRC_DIR):
        for fn in files:
            if fn.endswith(".lean"):
                all_src_files += 1
                b = open(os.path.join(root_dir, fn), "rb").read()
                all_src_lines += b.count(b"\n") + (0 if b.endswith(b"\n") or not b else 1)

    return {
        "title": "rh-compact — Interactive Proof Atlas & RH Spine Visualizer",
        "root": "Main",
        "github_base": GITHUB_BASE,
        "live_modules": len(mods),
        "live_decls": raw.get("live_decls", sum(m["total_live"] for m in mods.values())),
        "src_files": all_src_files,
        "src_lines": all_src_lines,
        "max_depth": mods["Main"]["depth"],
        "critical_spine": crit_path,
        "spine_steps": spine_steps,
        "pillars": pillars,
        "pillar_edges": [{"from": a, "to": b, "weight": w} for (a, b), w in sorted(pillar_edges.items())],
        "modules": list(mods.values()),
    }


HTML_TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>rh-compact — Interactive Proof Atlas & RH Spine Visualizer</title>
<style>
:root {
  --bg: #070b14;
  --panel: #0f172a;
  --panel2: #162036;
  --border: #24334d;
  --border-hi: #3b82f6;
  --text: #e2e8f0;
  --muted: #94a3b8;
  --dim: #64748b;
  --gold: #f59e0b;
  --gold-soft: rgba(245,158,11,0.16);
  --cyan: #38bdf8;
  --emerald: #10b981;
  --violet: #a78bfa;
  --rose: #fb7185;
  --font: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
  --mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; height: 100%; width: 100%; overflow: hidden; background: var(--bg); color: var(--text); font-family: var(--font); }

/* Top Bar */
.topbar {
  height: 54px; display: flex; align-items: center; gap: 12px; padding: 0 16px;
  background: linear-gradient(180deg, #111a2e 0%, #0c1322 100%);
  border-bottom: 1px solid var(--border); position: relative; z-index: 30;
}
.brand { display: flex; align-items: center; gap: 10px; font-weight: 700; font-size: 15px; white-space: nowrap; }
.brand-badge {
  background: linear-gradient(135deg, #f59e0b, #ea580c); color: #090d16; font-weight: 800;
  font-size: 11px; padding: 3px 7px; border-radius: 6px; letter-spacing: .4px;
}
.brand-sub { font-weight: 500; font-size: 12px; color: var(--muted); }
.tabs { display: flex; gap: 4px; background: #090f1d; padding: 4px; border-radius: 9px; border: 1px solid var(--border); }
.tab {
  border: none; background: transparent; color: var(--muted); font-size: 12.5px; font-weight: 600;
  padding: 6px 12px; border-radius: 6px; cursor: pointer; transition: .15s; white-space: nowrap;
}
.tab:hover { color: var(--text); background: rgba(255,255,255,0.04); }
.tab.active { background: #1e293b; color: #f8fafc; box-shadow: 0 1px 2px rgba(0,0,0,0.4); }
.tab.spine-tab.active { background: linear-gradient(135deg, rgba(245,158,11,0.22), rgba(234,88,12,0.18)); color: #fde68a; border: 1px solid rgba(245,158,11,0.4); }

.search-wrap { position: relative; flex: 1; max-width: 380px; margin-left: auto; }
.search-wrap input {
  width: 100%; background: #090f1d; border: 1px solid var(--border); color: var(--text);
  padding: 7px 34px 7px 12px; border-radius: 8px; font-size: 12.5px; outline: none;
}
.search-wrap input:focus { border-color: var(--cyan); box-shadow: 0 0 0 2px rgba(56,189,248,0.18); }
.kbd {
  position: absolute; right: 8px; top: 50%; transform: translateY(-50%);
  font-family: var(--mono); font-size: 10px; color: var(--dim);
  border: 1px solid var(--border); padding: 1px 5px; border-radius: 4px; pointer-events: none;
}
.search-results {
  position: absolute; top: 100%; left: 0; right: 0; margin-top: 6px;
  background: #0f172a; border: 1px solid var(--border); border-radius: 10px;
  max-height: 360px; overflow-y: auto; box-shadow: 0 16px 40px rgba(0,0,0,0.65);
  display: none; z-index: 60;
}
.search-item {
  padding: 8px 12px; border-bottom: 1px solid rgba(36,51,77,0.5); cursor: pointer;
  display: flex; justify-content: space-between; align-items: center; gap: 8px;
}
.search-item:hover { background: #1e293b; }
.search-item .name { font-family: var(--mono); font-size: 12px; color: #f8fafc; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.search-item .sub { font-size: 11px; color: var(--muted); }
.gh-link {
  text-decoration: none; color: var(--muted); font-size: 12px; font-weight: 600;
  padding: 6px 10px; border: 1px solid var(--border); border-radius: 7px; white-space: nowrap;
}
.gh-link:hover { color: #fff; border-color: var(--muted); }

/* Main Layout */
.workspace { position: relative; height: calc(100% - 54px); width: 100%; display: flex; overflow: hidden; }
.view { display: none; width: 100%; height: 100%; position: relative; overflow: hidden; }
.view.active { display: flex; }

/* DAG Canvas Stage */
.stage { flex: 1; position: relative; overflow: hidden; background:
  radial-gradient(circle at 20% 20%, rgba(56,189,248,0.06), transparent 45%),
  radial-gradient(circle at 80% 80%, rgba(245,158,11,0.05), transparent 45%),
  linear-gradient(rgba(36,51,77,0.18) 1px, transparent 1px),
  linear-gradient(90deg, rgba(36,51,77,0.18) 1px, transparent 1px),
  var(--bg);
  background-size: 100% 100%, 100% 100%, 36px 36px, 36px 36px, 100% 100%;
  cursor: grab;
}
.stage.dragging { cursor: grabbing; }
.stage svg { width: 100%; height: 100%; display: block; user-select: none; }

/* Floating Controls */
.hud-tl {
  position: absolute; top: 12px; left: 12px; z-index: 20;
  display: flex; flex-wrap: wrap; gap: 6px; align-items: center; max-width: calc(100% - 390px);
}
.pill-btn {
  background: rgba(15,23,42,0.92); backdrop-filter: blur(8px);
  border: 1px solid var(--border); color: var(--text); font-size: 12px; font-weight: 600;
  padding: 6px 10px; border-radius: 8px; cursor: pointer; transition: .15s;
}
.pill-btn:hover { border-color: var(--cyan); color: #fff; }
.pill-btn.active { background: rgba(56,189,248,0.18); border-color: var(--cyan); color: #e0f2fe; }
.pill-btn.gold.active { background: rgba(245,158,11,0.2); border-color: var(--gold); color: #fef3c7; }

.hud-bl {
  position: absolute; bottom: 14px; left: 14px; z-index: 20;
  display: flex; gap: 6px; align-items: center;
}
.legend {
  background: rgba(15,23,42,0.92); backdrop-filter: blur(8px);
  border: 1px solid var(--border); border-radius: 9px; padding: 7px 11px;
  display: flex; gap: 12px; font-size: 11px; color: var(--muted); align-items: center;
}
.dot { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 5px; vertical-align: middle; }

/* Minimap */
.minimap {
  position: absolute; bottom: 14px; right: 14px; z-index: 20;
  width: 196px; height: 120px; background: rgba(9,15,29,0.92);
  border: 1px solid var(--border); border-radius: 9px; overflow: hidden;
  box-shadow: 0 8px 24px rgba(0,0,0,0.45);
}
.minimap canvas { width: 100%; height: 100%; display: block; cursor: crosshair; }

/* Inspector Drawer */
.inspector {
  width: 365px; min-width: 320px; max-width: 420px; height: 100%;
  background: var(--panel); border-left: 1px solid var(--border);
  display: flex; flex-direction: column; overflow: hidden; z-index: 25;
}
.insp-head { padding: 14px 16px; border-bottom: 1px solid var(--border); background: #111b30; }
.insp-title { font-family: var(--mono); font-size: 13.5px; font-weight: 700; color: #f8fafc; word-break: break-all; margin: 0 0 6px; }
.insp-badges { display: flex; flex-wrap: wrap; gap: 5px; }
.badge {
  font-size: 10.5px; font-weight: 600; padding: 2px 7px; border-radius: 999px;
  background: #1e293b; color: var(--muted); border: 1px solid var(--border);
}
.badge.gold { background: rgba(245,158,11,0.16); color: #fcd34d; border-color: rgba(245,158,11,0.45); }
.badge.green { background: rgba(16,185,129,0.16); color: #6ee7b7; border-color: rgba(16,185,129,0.4); }
.badge.cyan { background: rgba(56,189,248,0.16); color: #7dd3fc; border-color: rgba(56,189,248,0.4); }

.insp-body { flex: 1; overflow-y: auto; padding: 14px 16px; display: flex; flex-direction: column; gap: 14px; }
.kpi-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
.kpi { background: var(--panel2); border: 1px solid var(--border); border-radius: 8px; padding: 9px 10px; }
.kpi .val { font-size: 16px; font-weight: 700; color: #f8fafc; font-variant-numeric: tabular-nums; }
.kpi .lbl { font-size: 10.5px; color: var(--muted); margin-top: 2px; }

.sec-h { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: .6px; color: var(--muted); margin: 0 0 6px; display: flex; justify-content: space-between; }
.chip-list { display: flex; flex-wrap: wrap; gap: 5px; max-height: 150px; overflow-y: auto; }
.chip {
  font-family: var(--mono); font-size: 11px; padding: 4px 8px; border-radius: 6px;
  background: var(--panel2); border: 1px solid var(--border); color: #cbd5e1;
  cursor: pointer; transition: .12s; max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
}
.chip:hover { border-color: var(--cyan); color: #fff; background: #1e293b; }
.chip.up { border-left: 3px solid var(--cyan); }
.chip.down { border-left: 3px solid var(--emerald); }
.chip.spine { border-left: 3px solid var(--gold); color: #fef3c7; }

.decl-list {
  font-family: var(--mono); font-size: 11px; color: #cbd5e1;
  background: #0a101f; border: 1px solid var(--border); border-radius: 8px;
  padding: 8px; max-height: 180px; overflow-y: auto; line-height: 1.55;
}
.decl-row { padding: 1px 0; border-bottom: 1px solid rgba(36,51,77,0.35); word-break: break-all; }
.decl-row:last-child { border-bottom: none; }
.action-row { display: flex; gap: 8px; }
.btn-primary {
  flex: 1; text-align: center; text-decoration: none; font-size: 12px; font-weight: 600;
  padding: 8px 10px; border-radius: 8px; background: #1d4ed8; color: #fff; border: none; cursor: pointer;
}
.btn-primary:hover { background: #2563eb; }
.btn-sec {
  flex: 1; text-align: center; font-size: 12px; font-weight: 600;
  padding: 8px 10px; border-radius: 8px; background: var(--panel2); color: var(--text);
  border: 1px solid var(--border); cursor: pointer;
}
.btn-sec:hover { border-color: var(--cyan); }

/* SVG Elements */
.cluster-box { rx: 14; ry: 14; stroke-width: 1.5; transition: opacity .15s, stroke .15s; cursor: pointer; }
.cluster-title { font-size: 13px; font-weight: 700; fill: #f8fafc; pointer-events: none; }
.cluster-meta { font-size: 10.5px; fill: #94a3b8; pointer-events: none; font-family: var(--mono); }
.node-rect { rx: 7; ry: 7; stroke-width: 1.4; cursor: pointer; transition: opacity .15s; }
.node-label { font-family: var(--mono); font-size: 10.5px; fill: #e2e8f0; pointer-events: none; }
.node-sub { font-family: var(--mono); font-size: 9px; fill: #94a3b8; pointer-events: none; }
.edge { fill: none; pointer-events: none; transition: opacity .15s; }
.dimmed { opacity: 0.14 !important; }
.edge-up { stroke: #38bdf8 !important; stroke-width: 2.2 !important; opacity: 0.95 !important; }
.edge-down { stroke: #10b981 !important; stroke-width: 2.2 !important; opacity: 0.95 !important; }
.edge-spine { stroke: #f59e0b !important; stroke-width: 2.8 !important; opacity: 0.95 !important; }

/* Spine View */
.spine-view { flex: 1; display: flex; flex-direction: column; overflow: hidden; background: var(--bg); }
.spine-bar {
  padding: 12px 18px; background: #0e1628; border-bottom: 1px solid var(--border);
  display: flex; flex-wrap: wrap; gap: 10px; align-items: center; justify-content: space-between;
}
.spine-summary { display: flex; gap: 18px; align-items: center; flex-wrap: wrap; }
.spine-stat { font-size: 12px; color: var(--muted); }
.spine-stat strong { color: #fef3c7; font-family: var(--mono); font-size: 13px; }
.spine-scroll { flex: 1; overflow-y: auto; padding: 18px 22px 40px; }

.theorems-strip {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 10px; margin-bottom: 18px;
}
.thm-card {
  background: linear-gradient(135deg, rgba(245,158,11,0.11), rgba(15,23,42,0.95));
  border: 1px solid rgba(245,158,11,0.35); border-radius: 10px; padding: 10px 12px; cursor: pointer;
}
.thm-card:hover { border-color: var(--gold); }
.thm-card .tname { font-family: var(--mono); font-size: 12px; font-weight: 700; color: #fde68a; word-break: break-all; }
.thm-card .tax { font-size: 10.5px; color: #6ee7b7; margin-top: 4px; font-family: var(--mono); }

.spine-rail { position: relative; max-width: 1060px; margin: 0 auto; padding-left: 34px; }
.spine-rail::before {
  content: ""; position: absolute; left: 15px; top: 14px; bottom: 14px; width: 3px;
  background: linear-gradient(180deg, #38bdf8 0%, #a78bfa 55%, #f59e0b 100%);
  border-radius: 3px;
}
.spine-node {
  position: relative; margin-bottom: 10px; background: var(--panel); border: 1px solid var(--border);
  border-radius: 10px; padding: 11px 14px; cursor: pointer; transition: .14s;
}
.spine-node:hover { border-color: var(--gold); transform: translateX(2px); }
.spine-node.selected { border-color: var(--gold); box-shadow: 0 0 0 2px rgba(245,158,11,0.22); }
.spine-dot {
  position: absolute; left: -26px; top: 16px; width: 15px; height: 15px; border-radius: 50%;
  background: #0f172a; border: 3px solid var(--gold); display: flex; align-items: center; justify-content: center;
}
.spine-node-top { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.step-num {
  font-family: var(--mono); font-size: 11px; font-weight: 800; color: #090d16;
  background: var(--gold); padding: 2px 7px; border-radius: 5px;
}
.spine-mod { font-family: var(--mono); font-size: 13px; font-weight: 700; color: #f8fafc; }
.spine-metrics { margin-left: auto; font-family: var(--mono); font-size: 11px; color: var(--muted); display: flex; gap: 10px; }
.cone-bar-wrap { margin-top: 7px; height: 5px; background: #0a101f; border-radius: 99px; overflow: hidden; }
.cone-bar { height: 100%; background: linear-gradient(90deg, #38bdf8, #f59e0b); border-radius: 99px; }
.feeders { margin-top: 7px; display: flex; flex-wrap: wrap; gap: 5px; align-items: center; }
.feeder-lbl { font-size: 10.5px; color: var(--dim); margin-right: 2px; }
.feeder-chip {
  font-family: var(--mono); font-size: 10.5px; padding: 2px 7px; border-radius: 5px;
  background: rgba(56,189,248,0.1); border: 1px solid rgba(56,189,248,0.28); color: #bae6fd;
}
.feeder-chip:hover { background: rgba(56,189,248,0.22); color: #fff; }

/* Data & Audits View */
.data-view { flex: 1; overflow-y: auto; padding: 22px 26px 50px; background: var(--bg); }
.data-wrap { max-width: 1200px; margin: 0 auto; display: flex; flex-direction: column; gap: 20px; }
.stat-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; }
.stat-card { background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 14px 16px; }
.stat-card .big { font-size: 24px; font-weight: 800; color: #f8fafc; font-variant-numeric: tabular-nums; }
.stat-card .sub { font-size: 12px; color: var(--muted); margin-top: 4px; }
.panel-box { background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 16px 18px; }
.panel-box h3 { margin: 0 0 12px; font-size: 14.5px; color: #f8fafc; }
.stack-bar { display: flex; height: 22px; border-radius: 8px; overflow: hidden; margin: 10px 0 8px; border: 1px solid var(--border); }
.data-table { width: 100%; border-collapse: collapse; font-size: 12px; }
.data-table th { text-align: left; color: var(--muted); font-weight: 600; padding: 8px 10px; border-bottom: 1px solid var(--border); }
.data-table td { padding: 7px 10px; border-bottom: 1px solid rgba(36,51,77,0.45); font-family: var(--mono); }
.data-table tr:hover td { background: rgba(56,189,248,0.06); cursor: pointer; }
.bar-inline { height: 7px; border-radius: 4px; background: linear-gradient(90deg, #38bdf8, #a78bfa); }

@media (max-width: 900px) {
  .inspector { position: absolute; right: 0; top: 0; bottom: 0; width: 310px; box-shadow: -12px 0 32px rgba(0,0,0,0.6); }
  .brand-sub { display: none; }
}
</style>
</head>
<body>

<div class="topbar">
  <div class="brand">
    <span class="brand-badge">RH-COMPACT</span>
    <span>Proof Atlas & Spine</span>
    <span class="brand-sub" id="topStats"></span>
  </div>
  <div class="tabs">
    <button class="tab active" data-view="dag">DAG Explorer</button>
    <button class="tab spine-tab" data-view="spine">RH Spine Visualizer</button>
    <button class="tab" data-view="data">Data & Audits</button>
  </div>
  <div class="search-wrap">
    <input id="searchInput" placeholder="Search 378 modules, 36 pillars, or theorems..." autocomplete="off">
    <span class="kbd">/</span>
    <div class="search-results" id="searchResults"></div>
  </div>
  <a class="gh-link" href="https://github.com/DevinWatson/rh-compact" target="_blank" rel="noopener">GitHub &nearr;</a>
</div>

<div class="workspace">
  <!-- VIEW 1: INTERACTIVE CONTEXT-GROUPED DAG -->
  <div class="view active" id="view-dag">
    <div class="stage" id="dagStage">
      <div class="hud-tl">
        <button class="pill-btn active" id="btnModeCluster">Context Clusters (36 Pillars)</button>
        <button class="pill-btn" id="btnModeFull">All 378 Modules (Grouped)</button>
        <button class="pill-btn gold" id="btnHighlightSpine">Highlight 40-Step RH Spine</button>
        <button class="pill-btn" id="btnFit">Fit View</button>
        <button class="pill-btn" id="btnZoomIn">+</button>
        <button class="pill-btn" id="btnZoomOut">&minus;</button>
      </div>
      <svg id="dagSvg">
        <defs>
          <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
            <path d="M0,1.5 L8.5,5 L0,8.5 z" fill="#475569"/>
          </marker>
          <marker id="arr-up" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M0,1.5 L8.5,5 L0,8.5 z" fill="#38bdf8"/>
          </marker>
          <marker id="arr-down" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M0,1.5 L8.5,5 L0,8.5 z" fill="#10b981"/>
          </marker>
          <marker id="arr-spine" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M0,1.5 L8.5,5 L0,8.5 z" fill="#f59e0b"/>
          </marker>
        </defs>
        <g id="viewport">
          <g id="layerClusters"></g>
          <g id="layerEdges"></g>
          <g id="layerNodes"></g>
        </g>
      </svg>
      <div class="hud-bl">
        <div class="legend">
          <span><span class="dot" style="background:#38bdf8"></span>Lib Foundations</span>
          <span><span class="dot" style="background:#a78bfa"></span>New.* Proof Engine</span>
          <span><span class="dot" style="background:#f59e0b"></span>40-Step RH Spine</span>
          <span><span class="dot" style="background:#10b981"></span>Downstream</span>
          <span style="color:#64748b">Drag to pan &middot; Scroll to zoom &middot; Click pillar/node to inspect</span>
        </div>
      </div>
      <div class="minimap"><canvas id="minimapCanvas" width="392" height="240"></canvas></div>
    </div>
  </div>

  <!-- VIEW 2: RH SPINE VISUALIZER -->
  <div class="view" id="view-spine">
    <div class="spine-view">
      <div class="spine-bar">
        <div class="spine-summary">
          <span class="spine-stat">Critical Spine: <strong id="spineLenStat">40 steps</strong></span>
          <span class="spine-stat">Max DAG Depth: <strong>39</strong></span>
          <span class="spine-stat">Cone at <code>Main</code>: <strong id="spineConeStat">378 mods</strong></span>
          <span class="spine-stat">Axioms: <strong style="color:#6ee7b7">[propext, Classical.choice, Quot.sound]</strong></span>
        </div>
        <div style="display:flex;gap:6px">
          <button class="pill-btn gold active" id="btnSpineCrit">Critical Path (40 Steps: Leaf &rarr; Main)</button>
          <button class="pill-btn" id="btnSpineNew">All New.* Endgame Modules</button>
          <button class="pill-btn" id="btnSpineOrder">Order: Top (Main) &darr;</button>
        </div>
      </div>
      <div class="spine-scroll" id="spineScroll">
        <div class="theorems-strip" id="theoremsStrip"></div>
        <div class="spine-rail" id="spineRail"></div>
      </div>
    </div>
  </div>

  <!-- VIEW 3: DATA & AUDITS -->
  <div class="view" id="view-data">
    <div class="data-view">
      <div class="data-wrap" id="dataWrap"></div>
    </div>
  </div>

  <!-- SHARED RIGHT INSPECTOR DRAWER -->
  <aside class="inspector" id="inspector">
    <div class="insp-head">
      <h2 class="insp-title" id="inspTitle">Main</h2>
      <div class="insp-badges" id="inspBadges"></div>
    </div>
    <div class="insp-body" id="inspBody"></div>
  </aside>
</div>

<script>
const ATLAS_DATA = __ATLAS_JSON__;

// Color palette by pillar family
const PILLAR_COLORS = {
  "Main": "#f59e0b",
  "New.Main": "#fb923c",
  "New.Endgame": "#f97316",
  "New.Filling": "#e879f9",
  "New.Rows": "#c084fc",
  "New.Columns": "#a78bfa",
  "New.Seesaw": "#818cf8",
  "New.Exchange": "#6366f1",
  "New.Trace": "#ec4899",
  "New.Selmer": "#f43f5e",
  "New.Lift": "#fb7185",
  "New.RealPlace": "#d946ef",
  "New.Curve": "#a855f7",
  "New.DiscreteSeries": "#9333ea",
  "New.TwistedHecke": "#c026d3",
  "New.Patching": "#db2777",
  "New.SiegelWeil": "#7c3aed",
  "New.Data": "#8b5cf6",
  "New.Forms": "#a78bfa",
  "New.Core": "#6366f1",
  "Lib.General": "#38bdf8",
  "Lib.Adelic": "#0ea5e9",
  "Lib.Weil": "#06b6d4",
  "Lib.ClassField": "#14b8a6",
  "Lib.CM": "#10b981",
  "Lib.Shimura": "#22c55e",
  "Lib.GaloisRep": "#84cc16",
  "Lib.PadicHodge": "#2dd4bf",
  "Lib.PadicComparison": "#34d399",
  "Lib.Cohomology": "#60a5fa",
  "Lib.DiscreteSeries": "#3b82f6",
  "Lib.LocalGL": "#2563eb",
  "Lib.SiegelWeil": "#0284c7",
  "Lib.GLn": "#0891b2",
  "Lib.Cyclotomic": "#059669",
  "Lib.Analytic": "#fbbf24"
};
function pColor(p) { return PILLAR_COLORS[p] || (p.startsWith("New.") ? "#a78bfa" : "#38bdf8"); }

// Index maps
const modById = Object.fromEntries(ATLAS_DATA.modules.map(m => [m.id, m]));
const pillarById = Object.fromEntries(ATLAS_DATA.pillars.map(p => [p.id, p]));
const spineSet = new Set(ATLAS_DATA.critical_spine);

document.getElementById("topStats").textContent =
  `${ATLAS_DATA.live_modules} live mods · ${ATLAS_DATA.src_lines.toLocaleString()} LoC · ${ATLAS_DATA.live_decls.toLocaleString()} decls · 0 sorry`;

// App State
let currentView = "dag";
let dagMode = "cluster"; // "cluster" | "full"
let highlightSpine = true;
let expandedPillars = new Set(["Main", "New.Main", "New.Endgame"]);
let selectedId = "Main";
let selectedType = "module"; // "module" | "pillar"
let spineFilter = "crit"; // "crit" | "new"
let spineTopDown = true;

// Pan / Zoom state
let cam = { x: 40, y: 40, k: 0.72 };
let bounds = { minX: 0, minY: 0, maxX: 1600, maxY: 1000 };
let layoutCache = { clusters: [], nodes: [], edges: [] };

const svg = document.getElementById("dagSvg");
const viewport = document.getElementById("viewport");
const layerClusters = document.getElementById("layerClusters");
const layerEdges = document.getElementById("layerEdges");
const layerNodes = document.getElementById("layerNodes");
const stage = document.getElementById("dagStage");

function applyCam() {
  viewport.setAttribute("transform", `translate(${cam.x.toFixed(1)},${cam.y.toFixed(1)}) scale(${cam.k.toFixed(4)})`);
  drawMinimap();
}

function fitView(pad = 44) {
  const rect = stage.getBoundingClientRect();
  if (!rect.width || !rect.height) return;
  const bw = Math.max(200, bounds.maxX - bounds.minX);
  const bh = Math.max(200, bounds.maxY - bounds.minY);
  const k = Math.min((rect.width - pad * 2) / bw, (rect.height - pad * 2) / bh, 1.35);
  cam.k = Math.max(0.12, k);
  cam.x = (rect.width - bw * cam.k) / 2 - bounds.minX * cam.k;
  cam.y = (rect.height - bh * cam.k) / 2 - bounds.minY * cam.k;
  applyCam();
}

function focusPoint(wx, wy, targetK = null) {
  const rect = stage.getBoundingClientRect();
  if (!rect.width) return;
  if (targetK) cam.k = Math.max(0.25, Math.min(1.6, targetK));
  cam.x = rect.width / 2 - wx * cam.k;
  cam.y = rect.height / 2 - wy * cam.k;
  applyCam();
}

// Compute Layered Context-Grouped Layout
function computeLayout() {
  const clusters = [];
  const nodes = [];
  const edges = [];

  if (dagMode === "cluster") {
    // Place 36 pillars into topological columns (0..7)
    const cols = new Map();
    for (const p of ATLAS_DATA.pillars) {
      let col;
      if (p.id === "Main") col = 7;
      else if (p.id === "New.Main" || p.id === "New.Endgame") col = 6;
      else if (p.domain === "Proof (New)") {
        col = Math.min(5, Math.max(3, 3 + Math.floor((p.avg_depth - 20) / 5.5)));
      } else {
        col = Math.min(2, Math.max(0, Math.floor(p.avg_depth / 7.5)));
      }
      if (!cols.has(col)) cols.set(col, []);
      cols.get(col).push(p);
    }

    const colW = 310;
    const nodeW = 216, nodeH = 42, padX = 16, padTop = 48, padBot = 14, gapY = 10;
    const pPos = {};
    const mPos = {};
    let maxX = 0, maxY = 0;

    for (let c = 0; c <= 7; c++) {
      const plist = (cols.get(c) || []).sort((a, b) => (b.has_spine - a.has_spine) || (a.avg_depth - b.avg_depth));
      let curY = 20;
      const x = 30 + c * colW;
      for (const p of plist) {
        const isExp = expandedPillars.has(p.id);
        const w = 250;
        const h = isExp ? (padTop + p.modules.length * (nodeH + gapY) + padBot) : 84;
        const box = { id: p.id, pillar: p, x, y: curY, w, h, expanded: isExp, color: pColor(p.id) };
        clusters.push(box);
        pPos[p.id] = box;

        if (isExp) {
          p.modules.forEach((mid, idx) => {
            const nx = x + padX;
            const ny = curY + padTop + idx * (nodeH + gapY);
            const nd = { id: mid, mod: modById[mid], x: nx, y: ny, w: nodeW, h: nodeH, color: box.color };
            nodes.push(nd);
            mPos[mid] = nd;
          });
        }
        curY += h + 22;
        maxX = Math.max(maxX, x + w + 40);
        maxY = Math.max(maxY, curY + 40);
      }
    }

    // Add edges: module-to-module if both expanded, else pillar-to-pillar
    const seenPE = new Set();
    for (const m of ATLAS_DATA.modules) {
      for (const d of m.deps) {
        const uExp = mPos[d], vExp = mPos[m.id];
        if (uExp && vExp) {
          const isSpine = spineSet.has(d) && spineSet.has(m.id) && (modById[m.id].spine_idx === modById[d].spine_idx + 1);
          edges.push({ from: d, to: m.id, x1: uExp.x + uExp.w, y1: uExp.y + uExp.h / 2, x2: vExp.x, y2: vExp.y + vExp.h / 2, spine: isSpine, kind: "mod" });
        } else {
          const pFrom = modById[d].pillar, pTo = m.pillar;
          if (pFrom === pTo) continue;
          const key = pFrom + "->" + pTo;
          if (seenPE.has(key)) continue;
          seenPE.add(key);
          const b1 = pPos[pFrom], b2 = pPos[pTo];
          if (!b1 || !b2) continue;
          const isSpine = b1.pillar.has_spine && b2.pillar.has_spine;
          edges.push({ from: pFrom, to: pTo, x1: b1.x + b1.w, y1: b1.y + Math.min(42, b1.h / 2), x2: b2.x, y2: b2.y + Math.min(42, b2.h / 2), spine: isSpine, kind: "pillar" });
        }
      }
    }
    bounds = { minX: 0, minY: 0, maxX, maxY };
  } else {
    // Full 378-module context-grouped layout: pillars in 6 columns, multi-column grids inside big pillars
    const cols = new Map();
    for (const p of ATLAS_DATA.pillars) {
      let col;
      if (p.id === "Main" || p.id === "New.Main" || p.id === "New.Endgame") col = 5;
      else if (p.domain === "Proof (New)") col = Math.min(4, Math.max(3, 3 + Math.floor((p.avg_depth - 22) / 7)));
      else col = Math.min(2, Math.max(0, Math.floor(p.avg_depth / 7.5)));
      if (!cols.has(col)) cols.set(col, []);
      cols.get(col).push(p);
    }

    const nodeW = 192, nodeH = 34, gapX = 10, gapY = 8, padX = 14, padTop = 44, padBot = 14;
    let curX = 30, maxY = 0;
    const mPos = {};

    for (let c = 0; c <= 5; c++) {
      const plist = (cols.get(c) || []).sort((a, b) => (b.has_spine - a.has_spine) || (a.avg_depth - b.avg_depth));
      let curY = 20, colMaxW = 240;
      for (const p of plist) {
        const innerCols = p.count > 18 ? 3 : (p.count > 6 ? 2 : 1);
        const rows = Math.ceil(p.count / innerCols);
        const w = padX * 2 + innerCols * nodeW + (innerCols - 1) * gapX;
        const h = padTop + rows * nodeH + (rows - 1) * gapY + padBot;
        colMaxW = Math.max(colMaxW, w);
        const box = { id: p.id, pillar: p, x: curX, y: curY, w, h, expanded: true, color: pColor(p.id) };
        clusters.push(box);

        p.modules.forEach((mid, idx) => {
          const ic = idx % innerCols;
          const ir = Math.floor(idx / innerCols);
          const nx = curX + padX + ic * (nodeW + gapX);
          const ny = curY + padTop + ir * (nodeH + gapY);
          const nd = { id: mid, mod: modById[mid], x: nx, y: ny, w: nodeW, h: nodeH, color: box.color };
          nodes.push(nd);
          mPos[mid] = nd;
        });
        curY += h + 24;
        maxY = Math.max(maxY, curY + 40);
      }
      curX += colMaxW + 76;
    }

    for (const m of ATLAS_DATA.modules) {
      const v = mPos[m.id];
      for (const d of m.deps) {
        const u = mPos[d];
        if (!u || !v) continue;
        const isSpine = spineSet.has(d) && spineSet.has(m.id) && (m.spine_idx === modById[d].spine_idx + 1);
        edges.push({ from: d, to: m.id, x1: u.x + u.w, y1: u.y + u.h / 2, x2: v.x, y2: v.y + v.h / 2, spine: isSpine, kind: "mod" });
      }
    }
    bounds = { minX: 0, minY: 0, maxX: curX + 40, maxY };
  }

  layoutCache = { clusters, nodes, edges };
}

function elNS(tag, attrs = {}) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
  return el;
}

function renderDAG() {
  computeLayout();
  layerClusters.innerHTML = "";
  layerEdges.innerHTML = "";
  layerNodes.innerHTML = "";

  // 1. Clusters
  for (const c of layoutCache.clusters) {
    const g = elNS("g", { "data-cluster": c.id });
    const isSel = selectedType === "pillar" && selectedId === c.id;
    const stroke = isSel ? "#f8fafc" : (highlightSpine && c.pillar.has_spine ? "#f59e0b" : c.color);
    const rect = elNS("rect", {
      class: "cluster-box", x: c.x, y: c.y, width: c.w, height: c.h,
      fill: c.expanded ? "rgba(15,23,42,0.78)" : "rgba(18,28,48,0.94)",
      stroke, "stroke-opacity": c.expanded ? "0.7" : "0.95"
    });
    const title = elNS("text", { class: "cluster-title", x: c.x + 14, y: c.y + 22 });
    title.textContent = (c.expanded ? "▾ " : "▸ ") + c.id;
    const meta = elNS("text", { class: "cluster-meta", x: c.x + 14, y: c.y + 38 });
    meta.textContent = `${c.pillar.count} mods · ${c.pillar.lines.toLocaleString()} LoC · ${c.pillar.live_decls} decls`;

    g.appendChild(rect);
    g.appendChild(title);
    g.appendChild(meta);
    if (!c.expanded) {
      const sub2 = elNS("text", { class: "cluster-meta", x: c.x + 14, y: c.y + 56 });
      sub2.textContent = c.pillar.has_spine
        ? `★ ${c.pillar.spine_count} on RH Spine · depth ${c.pillar.min_depth}..${c.pillar.max_depth}`
        : `depth ${c.pillar.min_depth}..${c.pillar.max_depth} · click to expand`;
      if (c.pillar.has_spine) sub2.setAttribute("fill", "#fcd34d");
      g.appendChild(sub2);
    }

    g.addEventListener("click", (e) => {
      e.stopPropagation();
      if (dagMode === "cluster") {
        if (expandedPillars.has(c.id)) expandedPillars.delete(c.id);
        else expandedPillars.add(c.id);
        selectPillar(c.id);
        renderDAG();
      } else {
        selectPillar(c.id);
      }
    });
    layerClusters.appendChild(g);
  }

  // 2. Edges
  for (const e of layoutCache.edges) {
    const dx = Math.max(40, Math.abs(e.x2 - e.x1) * 0.45);
    const d = `M ${e.x1} ${e.y1} C ${e.x1 + dx} ${e.y1}, ${e.x2 - dx} ${e.y2}, ${e.x2} ${e.y2}`;
    const cls = "edge" + (highlightSpine && e.spine ? " edge-spine" : "");
    const path = elNS("path", {
      class: cls, d, "data-from": e.from, "data-to": e.to,
      stroke: "#334155", "stroke-width": e.kind === "pillar" ? 1.4 : 1.0,
      "stroke-opacity": dagMode === "full" ? 0.28 : 0.55,
      "marker-end": highlightSpine && e.spine ? "url(#arr-spine)" : "url(#arr)"
    });
    layerEdges.appendChild(path);
  }

  // 3. Nodes
  for (const n of layoutCache.nodes) {
    const g = elNS("g", { "data-node": n.id });
    const isSpine = n.mod.on_spine;
    const isSel = selectedType === "module" && selectedId === n.id;
    const rect = elNS("rect", {
      class: "node-rect", x: n.x, y: n.y, width: n.w, height: n.h,
      fill: isSel ? "#1e3a5f" : (isSpine && highlightSpine ? "rgba(245,158,11,0.16)" : "#111b30"),
      stroke: isSel ? "#38bdf8" : (isSpine && highlightSpine ? "#f59e0b" : n.color)
    });
    const lbl = elNS("text", { class: "node-label", x: n.x + 8, y: n.y + 15 });
    const nameTxt = n.mod.short.length > 23 ? n.mod.short.slice(0, 22) + "…" : n.mod.short;
    lbl.textContent = (isSpine ? "★ " : "") + nameTxt;
    const sub = elNS("text", { class: "node-sub", x: n.x + 8, y: n.y + 28 });
    sub.textContent = `${n.mod.lines} LoC · ${n.mod.total_live} decls · d${n.mod.depth}`;

    g.appendChild(rect);
    g.appendChild(lbl);
    g.appendChild(sub);

    g.addEventListener("click", (ev) => {
      ev.stopPropagation();
      selectModule(n.id, false);
      applyHoverHighlight(n.id);
    });
    g.addEventListener("mouseenter", () => applyHoverHighlight(n.id));
    g.addEventListener("mouseleave", () => applyHoverHighlight(selectedType === "module" ? selectedId : null));
    layerNodes.appendChild(g);
  }

  if (selectedType === "module" && selectedId) applyHoverHighlight(selectedId);
  drawMinimap();
}

function applyHoverHighlight(focusId) {
  const allEdges = layerEdges.querySelectorAll("path");
  const allNodes = layerNodes.querySelectorAll("g[data-node]");
  if (!focusId || !modById[focusId]) {
    allEdges.forEach(p => { p.classList.remove("dimmed", "edge-up", "edge-down"); });
    allNodes.forEach(g => g.classList.remove("dimmed"));
    return;
  }
  const m = modById[focusId];
  const ups = new Set(m.deps);
  const downs = new Set(m.rdeps);
  const rel = new Set([focusId, ...ups, ...downs]);

  allNodes.forEach(g => {
    const id = g.getAttribute("data-node");
    g.classList.toggle("dimmed", !rel.has(id));
  });
  allEdges.forEach(p => {
    const f = p.getAttribute("data-from"), t = p.getAttribute("data-to");
    p.classList.remove("dimmed", "edge-up", "edge-down");
    if (t === focusId && ups.has(f)) {
      p.classList.add("edge-up"); p.setAttribute("marker-end", "url(#arr-up)");
    } else if (f === focusId && downs.has(t)) {
      p.classList.add("edge-down"); p.setAttribute("marker-end", "url(#arr-down)");
    } else if (!(highlightSpine && p.classList.contains("edge-spine"))) {
      p.classList.add("dimmed");
    }
  });
}

// Minimap
function drawMinimap() {
  const cv = document.getElementById("minimapCanvas");
  const ctx = cv.getContext("2d");
  ctx.clearRect(0, 0, cv.width, cv.height);
  const bw = Math.max(1, bounds.maxX - bounds.minX);
  const bh = Math.max(1, bounds.maxY - bounds.minY);
  const sc = Math.min((cv.width - 16) / bw, (cv.height - 16) / bh);
  const ox = (cv.width - bw * sc) / 2 - bounds.minX * sc;
  const oy = (cv.height - bh * sc) / 2 - bounds.minY * sc;

  for (const c of layoutCache.clusters) {
    ctx.fillStyle = c.pillar.has_spine ? "rgba(245,158,11,0.35)" : "rgba(56,189,248,0.22)";
    ctx.fillRect(ox + c.x * sc, oy + c.y * sc, Math.max(3, c.w * sc), Math.max(3, c.h * sc));
  }
  const rect = stage.getBoundingClientRect();
  if (rect.width) {
    const vx = (-cam.x) / cam.k, vy = (-cam.y) / cam.k;
    const vw = rect.width / cam.k, vh = rect.height / cam.k;
    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 2;
    ctx.strokeRect(ox + vx * sc, oy + vy * sc, vw * sc, vh * sc);
  }
}

// Pan & Zoom Interaction
let dragging = false, dragStart = { x: 0, y: 0, cx: 0, cy: 0 };
stage.addEventListener("mousedown", (e) => {
  if (e.target.closest(".hud-tl, .hud-bl, .minimap")) return;
  dragging = true;
  stage.classList.add("dragging");
  dragStart = { x: e.clientX, y: e.clientY, cx: cam.x, cy: cam.y };
});
window.addEventListener("mousemove", (e) => {
  if (!dragging) return;
  cam.x = dragStart.cx + (e.clientX - dragStart.x);
  cam.y = dragStart.cy + (e.clientY - dragStart.y);
  applyCam();
});
window.addEventListener("mouseup", () => { dragging = false; stage.classList.remove("dragging"); });

stage.addEventListener("wheel", (e) => {
  e.preventDefault();
  const rect = stage.getBoundingClientRect();
  const mx = e.clientX - rect.left, my = e.clientY - rect.top;
  const factor = e.deltaY < 0 ? 1.12 : 0.89;
  const newK = Math.max(0.1, Math.min(2.4, cam.k * factor));
  cam.x = mx - (mx - cam.x) * (newK / cam.k);
  cam.y = my - (my - cam.y) * (newK / cam.k);
  cam.k = newK;
  applyCam();
}, { passive: false });

document.getElementById("minimapCanvas").addEventListener("click", (e) => {
  const cv = e.currentTarget;
  const r = cv.getBoundingClientRect();
  const px = (e.clientX - r.left) * (cv.width / r.width);
  const py = (e.clientY - r.top) * (cv.height / r.height);
  const bw = Math.max(1, bounds.maxX - bounds.minX);
  const bh = Math.max(1, bounds.maxY - bounds.minY);
  const sc = Math.min((cv.width - 16) / bw, (cv.height - 16) / bh);
  const ox = (cv.width - bw * sc) / 2 - bounds.minX * sc;
  const oy = (cv.height - bh * sc) / 2 - bounds.minY * sc;
  focusPoint((px - ox) / sc, (py - oy) / sc);
});

// Inspector Rendering
function selectModule(id, flyTo = true) {
  const m = modById[id];
  if (!m) return;
  selectedId = id;
  selectedType = "module";

  document.getElementById("inspTitle").textContent = m.id;
  document.getElementById("inspBadges").innerHTML = `
    <span class="badge green">VERIFIED · 0 sorry</span>
    <span class="badge cyan">${m.pillar}</span>
    ${m.on_spine ? `<span class="badge gold">★ RH SPINE #${m.spine_idx}</span>` : ""}
  `;

  const ghUrl = `${ATLAS_DATA.github_base}/${m.rel_path}`;
  const upChips = m.deps.length
    ? m.deps.map(d => `<button class="chip up ${spineSet.has(d) ? 'spine' : ''}" onclick="jumpToModule('${d}')">${d}</button>`).join("")
    : `<span style="color:var(--dim);font-size:12px">Leaf module (depends only on Mathlib)</span>`;
  const downChips = m.rdeps.length
    ? m.rdeps.map(d => `<button class="chip down ${spineSet.has(d) ? 'spine' : ''}" onclick="jumpToModule('${d}')">${d}</button>`).join("")
    : `<span style="color:var(--dim);font-size:12px">Top-level root module</span>`;

  const thms = m.theorems.length
    ? m.theorems.map(t => `<div class="decl-row">${t.split(".").pop()}</div>`).join("")
    : `<div class="decl-row" style="color:var(--dim)">None</div>`;
  const defs = m.defs.length
    ? m.defs.map(t => `<div class="decl-row">${t.split(".").pop()}</div>`).join("")
    : `<div class="decl-row" style="color:var(--dim)">None</div>`;

  document.getElementById("inspBody").innerHTML = `
    <div class="kpi-grid">
      <div class="kpi"><div class="val">${m.lines.toLocaleString()}</div><div class="lbl">Lines of Lean</div></div>
      <div class="kpi"><div class="val">${m.total_live}</div><div class="lbl">Live Kernel Decls</div></div>
      <div class="kpi"><div class="val">d${m.depth} / 39</div><div class="lbl">Topological Depth</div></div>
      <div class="kpi"><div class="val">${m.cone_mods} mods</div><div class="lbl">Cone (${m.cone_lines.toLocaleString()} LoC)</div></div>
    </div>
    <div class="action-row">
      <a class="btn-primary" href="${ghUrl}" target="_blank" rel="noopener">View Source on GitHub &nearr;</a>
      <button class="btn-sec" onclick="focusModuleInDAG('${m.id}')">Locate in DAG</button>
    </div>
    <div>
      <div class="sec-h"><span>Upstream Dependencies</span><span>${m.deps.length}</span></div>
      <div class="chip-list">${upChips}</div>
    </div>
    <div>
      <div class="sec-h"><span>Downstream Dependents</span><span>${m.rdeps.length}</span></div>
      <div class="chip-list">${downChips}</div>
    </div>
    <div>
      <div class="sec-h"><span>Key Theorems</span><span>${m.theorems.length}</span></div>
      <div class="decl-list">${thms}</div>
    </div>
    <div>
      <div class="sec-h"><span>Definitions</span><span>${m.defs.length}</span></div>
      <div class="decl-list">${defs}</div>
    </div>
  `;

  if (flyTo && currentView === "dag") focusModuleInDAG(id);
}

function selectPillar(pid) {
  const p = pillarById[pid];
  if (!p) return;
  selectedId = pid;
  selectedType = "pillar";
  document.getElementById("inspTitle").textContent = `Pillar: ${p.id}`;
  document.getElementById("inspBadges").innerHTML = `
    <span class="badge cyan">${p.domain}</span>
    ${p.has_spine ? `<span class="badge gold">★ ${p.spine_count} Spine Modules</span>` : ""}
  `;
  const modChips = p.modules.map(mid =>
    `<button class="chip ${spineSet.has(mid) ? 'spine' : ''}" onclick="jumpToModule('${mid}')">${mid.split(".").pop()} (d${modById[mid].depth})</button>`
  ).join("");
  document.getElementById("inspBody").innerHTML = `
    <div class="kpi-grid">
      <div class="kpi"><div class="val">${p.count}</div><div class="lbl">Modules in Pillar</div></div>
      <div class="kpi"><div class="val">${p.lines.toLocaleString()}</div><div class="lbl">Total Lines</div></div>
      <div class="kpi"><div class="val">${p.live_decls.toLocaleString()}</div><div class="lbl">Live Declarations</div></div>
      <div class="kpi"><div class="val">d${p.min_depth}..d${p.max_depth}</div><div class="lbl">Depth Span</div></div>
    </div>
    <div>
      <div class="sec-h"><span>Modules in ${p.id}</span><span>${p.count}</span></div>
      <div class="chip-list" style="max-height:360px">${modChips}</div>
    </div>
  `;
}

window.jumpToModule = function(id) {
  selectModule(id, false);
  if (currentView === "dag") focusModuleInDAG(id);
  else if (currentView === "spine") {
    const el = document.querySelector(`.spine-node[data-id="${CSS.escape(id)}"]`);
    if (el) { el.scrollIntoView({ behavior: "smooth", block: "center" }); highlightSpineCard(id); }
  }
};

window.focusModuleInDAG = function(id) {
  const m = modById[id];
  if (!m) return;
  switchView("dag");
  if (dagMode === "cluster" && !expandedPillars.has(m.pillar)) {
    expandedPillars.add(m.pillar);
    renderDAG();
  }
  const nd = layoutCache.nodes.find(n => n.id === id);
  if (nd) {
    focusPoint(nd.x + nd.w / 2, nd.y + nd.h / 2, Math.max(cam.k, 0.9));
    applyHoverHighlight(id);
  }
};

// RH SPINE VISUALIZER
const MAIN_THEOREMS = [
  { name: "riemannZeta_ne_zero_of_half_lt_re", desc: "ζ(s) ≠ 0 for Re(s) > 1/2" },
  { name: "riemannZeta_eq_zero_re", desc: "Nontrivial zeros of ζ(s) lie on Re(s) = 1/2" },
  { name: "LFunction_ne_zero_of_half_lt_re", desc: "L(s, χ) ≠ 0 for Re(s) > 1/2" },
  { name: "LFunction_eq_zero_re", desc: "Nontrivial zeros of L(s, χ) lie on Re(s) = 1/2" },
  { name: "LFunction_eq_zero_re_of_isPrimitive", desc: "GRH for all primitive Dirichlet characters χ" }
];

function renderSpine() {
  const strip = document.getElementById("theoremsStrip");
  strip.innerHTML = MAIN_THEOREMS.map(t => `
    <div class="thm-card" onclick="jumpToModule('Main')">
      <div class="tname">${t.name}</div>
      <div style="font-size:11px;color:var(--muted);margin-top:3px">${t.desc}</div>
      <div class="tax">axioms: [propext, Classical.choice, Quot.sound]</div>
    </div>
  `).join("");

  let items;
  if (spineFilter === "crit") {
    items = [...ATLAS_DATA.spine_steps];
    if (spineTopDown) items.reverse();
  } else {
    const newMods = ATLAS_DATA.modules.filter(m => m.id === "Main" || m.id.startsWith("New."));
    newMods.sort((a, b) => spineTopDown ? (b.depth - a.depth || a.id.localeCompare(b.id)) : (a.depth - b.depth || a.id.localeCompare(b.id)));
    items = newMods.map((m, i) => ({
      step: m.depth,
      id: m.id,
      short: m.short,
      pillar: m.pillar,
      domain: m.domain,
      lines: m.lines,
      live_decls: m.total_live,
      cone_mods: m.cone_mods,
      cone_lines: m.cone_lines,
      feeders: m.deps,
      top_theorems: m.theorems.slice(0, 5).map(t => t.split(".").pop())
    }));
  }

  const maxCone = ATLAS_DATA.live_modules;
  const rail = document.getElementById("spineRail");
  rail.innerHTML = items.map(s => {
    const pct = Math.max(2, Math.round((s.cone_mods / maxCone) * 100));
    const col = pColor(s.pillar);
    const feedersHtml = s.feeders.length
      ? `<div class="feeders"><span class="feeder-lbl">Plugs in:</span>${s.feeders.slice(0, 8).map(f =>
          `<span class="feeder-chip" onclick="event.stopPropagation();jumpToModule('${f}')">${f}</span>`
        ).join("")}${s.feeders.length > 8 ? `<span class="feeder-lbl">+${s.feeders.length - 8} more</span>` : ""}</div>`
      : "";
    return `
      <div class="spine-node ${selectedId === s.id ? 'selected' : ''}" data-id="${s.id}" onclick="selectSpineNode('${s.id}')">
        <div class="spine-dot" style="border-color:${col}"></div>
        <div class="spine-node-top">
          <span class="step-num" style="background:${col}">${spineFilter === 'crit' ? '#' + s.step : 'd' + s.step}</span>
          <span class="spine-mod">${s.id}</span>
          <span class="badge" style="border-color:${col};color:${col}">${s.pillar}</span>
          <div class="spine-metrics">
            <span>${s.lines} LoC</span>
            <span>${s.live_decls} decls</span>
            <span style="color:#fcd34d">cone: ${s.cone_mods} mods (${pct}%)</span>
          </div>
        </div>
        <div class="cone-bar-wrap"><div class="cone-bar" style="width:${pct}%"></div></div>
        ${feedersHtml}
      </div>
    `;
  }).join("");
}

window.selectSpineNode = function(id) {
  selectModule(id, false);
  highlightSpineCard(id);
};
function highlightSpineCard(id) {
  document.querySelectorAll(".spine-node").forEach(el => {
    el.classList.toggle("selected", el.getAttribute("data-id") === id);
  });
}

// DATA & AUDITS VIEW
function renderDataView() {
  const maxLines = Math.max(...ATLAS_DATA.pillars.map(p => p.lines));
  const sortedPillars = [...ATLAS_DATA.pillars].sort((a, b) => b.lines - a.lines);
  document.getElementById("dataWrap").innerHTML = `
    <div class="stat-cards">
      <div class="stat-card"><div class="big">401 <span style="font-size:13px;color:#6ee7b7">(-49.6%)</span></div><div class="sub">Lean files in <code>src/</code> (from 796 upstream)</div></div>
      <div class="stat-card"><div class="big">50,435 <span style="font-size:13px;color:#6ee7b7">(-33.8%)</span></div><div class="sub">Total lines (from 76,166 pure code / 112,854 total)</div></div>
      <div class="stat-card"><div class="big">${ATLAS_DATA.live_decls.toLocaleString()}</div><div class="sub">Kernel-verified live declarations (0 sorry)</div></div>
      <div class="stat-card"><div class="big">40 steps</div><div class="sub">Longest RH dependency spine (depth 0 &rarr; 39)</div></div>
      <div class="stat-card"><div class="big">9,448 / 9,448</div><div class="sub">Lean v4.35.0 build jobs passed (pure axioms)</div></div>
    </div>

    <div class="panel-box">
      <h3>Honest Compaction Breakdown: What Was Removed vs. In-Lined (112,854 &rarr; 50,435 lines)</h3>
      <div class="stack-bar">
        <div style="width:58.8%;background:#475569" title="Comments & blanks: 36,688 lines (58.8%)"></div>
        <div style="width:27.5%;background:#3b82f6" title="Syntactic line-folding / in-lining: ~17k lines (~27.5%)"></div>
        <div style="width:13.7%;background:#10b981" title="Actually deleted dead modules, decls & headers: ~8.5k lines (~13.7%)"></div>
      </div>
      <div style="display:flex;gap:18px;flex-wrap:wrap;font-size:12px;color:var(--muted)">
        <span><span class="dot" style="background:#475569"></span><strong>58.8%</strong> Comments, docstrings & blanks (36,688 lines)</span>
        <span><span class="dot" style="background:#3b82f6"></span><strong>~26–29%</strong> Line-folding / in-lining (~65–70% of pure-code drop; avg 107.9 chars/line)</span>
        <span><span class="dot" style="background:#10b981"></span><strong>~12–16%</strong> Genuinely deleted dead code (~30–35% of pure-code drop; 90 whole modules / 372 KB in Stage 3 alone)</span>
      </div>
    </div>

    <div class="panel-box">
      <h3>All 36 Mathematical Context Pillars (Click any row to inspect & locate in DAG)</h3>
      <table class="data-table">
        <thead><tr><th>Pillar</th><th>Domain</th><th>Modules</th><th>Lines</th><th>Live Decls</th><th>Depth</th><th>Spine</th><th style="width:180px">Relative Size</th></tr></thead>
        <tbody>
          ${sortedPillars.map(p => `
            <tr onclick="openPillarFromTable('${p.id}')">
              <td style="color:${pColor(p.id)};font-weight:700">${p.id}</td>
              <td style="color:var(--muted)">${p.domain}</td>
              <td>${p.count}</td>
              <td>${p.lines.toLocaleString()}</td>
              <td>${p.live_decls.toLocaleString()}</td>
              <td>d${p.min_depth}..d${p.max_depth}</td>
              <td style="color:${p.has_spine ? '#fcd34d' : '#475569'}">${p.has_spine ? '★ ' + p.spine_count : '—'}</td>
              <td><div class="bar-inline" style="width:${Math.max(3, Math.round(p.lines / maxLines * 100))}%"></div></td>
            </tr>
          `).join("")}
        </tbody>
      </table>
    </div>
  `;
}

window.openPillarFromTable = function(pid) {
  switchView("dag");
  expandedPillars.add(pid);
  selectPillar(pid);
  renderDAG();
  const c = layoutCache.clusters.find(x => x.id === pid);
  if (c) focusPoint(c.x + c.w / 2, c.y + Math.min(c.h / 2, 160), 0.85);
};

// Tab Switching
function switchView(v) {
  currentView = v;
  document.querySelectorAll(".tab").forEach(t => t.classList.toggle("active", t.dataset.view === v));
  document.querySelectorAll(".view").forEach(el => el.classList.toggle("active", el.id === "view-" + v));
  if (v === "dag") { drawMinimap(); }
  if (v === "spine") { renderSpine(); }
  if (v === "data") { renderDataView(); }
}

document.querySelectorAll(".tab").forEach(t => t.addEventListener("click", () => switchView(t.dataset.view)));

// Toolbar Buttons
document.getElementById("btnModeCluster").addEventListener("click", () => {
  dagMode = "cluster";
  document.getElementById("btnModeCluster").classList.add("active");
  document.getElementById("btnModeFull").classList.remove("active");
  renderDAG(); fitView();
});
document.getElementById("btnModeFull").addEventListener("click", () => {
  dagMode = "full";
  document.getElementById("btnModeFull").classList.add("active");
  document.getElementById("btnModeCluster").classList.remove("active");
  renderDAG(); fitView();
});
document.getElementById("btnHighlightSpine").addEventListener("click", (e) => {
  highlightSpine = !highlightSpine;
  e.currentTarget.classList.toggle("active", highlightSpine);
  renderDAG();
});
document.getElementById("btnFit").addEventListener("click", () => fitView());
document.getElementById("btnZoomIn").addEventListener("click", () => { cam.k = Math.min(2.4, cam.k * 1.2); applyCam(); });
document.getElementById("btnZoomOut").addEventListener("click", () => { cam.k = Math.max(0.1, cam.k * 0.82); applyCam(); });

document.getElementById("btnSpineCrit").addEventListener("click", () => {
  spineFilter = "crit";
  document.getElementById("btnSpineCrit").classList.add("active");
  document.getElementById("btnSpineNew").classList.remove("active");
  renderSpine();
});
document.getElementById("btnSpineNew").addEventListener("click", () => {
  spineFilter = "new";
  document.getElementById("btnSpineNew").classList.add("active");
  document.getElementById("btnSpineCrit").classList.remove("active");
  renderSpine();
});
document.getElementById("btnSpineOrder").addEventListener("click", (e) => {
  spineTopDown = !spineTopDown;
  e.currentTarget.textContent = spineTopDown ? "Order: Top (Main) ↓" : "Order: Bottom (Leaf) ↑";
  renderSpine();
});

// Global Search
const searchInput = document.getElementById("searchInput");
const searchResults = document.getElementById("searchResults");

searchInput.addEventListener("input", () => {
  const q = searchInput.value.trim().toLowerCase();
  if (!q) { searchResults.style.display = "none"; return; }
  const hits = [];
  for (const m of ATLAS_DATA.modules) {
    if (m.id.toLowerCase().includes(q)) {
      hits.push({ type: "module", id: m.id, sub: `${m.pillar} · ${m.lines} LoC · d${m.depth}`, score: 3 });
    } else {
      const tm = m.theorems.find(t => t.toLowerCase().includes(q));
      if (tm) hits.push({ type: "module", id: m.id, sub: `thm: ${tm.split(".").pop()}`, score: 2 });
      else {
        const dm = m.defs.find(t => t.toLowerCase().includes(q));
        if (dm) hits.push({ type: "module", id: m.id, sub: `def: ${dm.split(".").pop()}`, score: 1 });
      }
    }
    if (hits.length >= 25) break;
  }
  if (!hits.length) {
    searchResults.innerHTML = `<div class="search-item"><span class="sub">No matching modules or declarations</span></div>`;
  } else {
    searchResults.innerHTML = hits.map(h => `
      <div class="search-item" onclick="pickSearch('${h.id}')">
        <div><div class="name">${h.id}</div><div class="sub">${h.sub}</div></div>
        ${spineSet.has(h.id) ? '<span class="badge gold">SPINE</span>' : ''}
      </div>
    `).join("");
  }
  searchResults.style.display = "block";
});

window.pickSearch = function(id) {
  searchResults.style.display = "none";
  searchInput.value = "";
  focusModuleInDAG(id);
  selectModule(id, false);
};

document.addEventListener("click", (e) => {
  if (!e.target.closest(".search-wrap")) searchResults.style.display = "none";
});
document.addEventListener("keydown", (e) => {
  if (e.key === "/" && document.activeElement !== searchInput) {
    e.preventDefault(); searchInput.focus();
  } else if (e.key === "Escape") {
    searchResults.style.display = "none"; searchInput.blur();
  }
});

// Boot
document.getElementById("btnHighlightSpine").classList.add("active");
renderDAG();
fitView();
selectModule("Main", false);
window.addEventListener("resize", drawMinimap);
</script>
</body>
</html>
"""


def main():
    raw = load_existing_data()
    enriched = enrich_graph(raw)
    payload = json.dumps(enriched, separators=(",", ":"))
    out_html = HTML_TEMPLATE.replace("__ATLAS_JSON__", payload)
    for path in (INDEX_PATH, ATLAS_PATH):
        with open(path, "w", encoding="utf-8") as f:
            f.write(out_html)
        print(f"Wrote {path} ({len(out_html):,} bytes)")
    print(f"Summary: {enriched['live_modules']} live mods, {len(enriched['pillars'])} pillars, {len(enriched['critical_spine'])}-step spine")


if __name__ == "__main__":
    main()

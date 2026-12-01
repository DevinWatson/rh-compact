#!/usr/bin/env python3
"""Safe single-consumer module consolidator for Lean 4 projects.

Iteratively inlines single-consumer local modules A into their unique importer B:
  - Never touches Statements, Main, or New.Main as children (or Statements/Main as parents)
  - Keeps Lib.* inside Lib.* and New.* inside New.*
  - Skips modules with `attribute [-` (to avoid attribute-erasure scope subtleties)
  - Skips pairs with any overlapping `private` declaration names
  - Caps merged file size at CAP lines (default 350) so maxHeartbeats is never strained
  - Explicitly closes any EOF-open `section`/`namespace` in A and wraps A's body in `section ... end`
  - Hoists and deduplicates A's imports into B (removing `import A` and transitive redundant imports)
"""
from __future__ import annotations
import json, os, re, shutil, sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
import rhmin

FROZEN = {"Statements", "Main"}


def extract_imports_and_body(text):
    lines = text.splitlines()
    imps, body = [], []
    has_mod_kw = False
    in_header = True
    for l in lines:
        st = l.strip()
        if in_header and st == "module":
            has_mod_kw = True
            continue
        m_imp = re.match(r"^((?:public\s+|meta\s+)*import)\s+(\S+)", l) if in_header else None
        if m_imp:
            imps.append(m_imp.group(2) if not has_mod_kw else f"{m_imp.group(1)} {m_imp.group(2)}")
        elif in_header and not st:
            continue
        else:
            in_header = False
            body.append(l)
    return imps, body


def scan_scope_stack(body_lines):
    """Track unclosed `section` / `namespace` at EOF. Returns list of (kind, name) or None if ambiguous."""
    stack = []
    for l in body_lines:
        # Only top-level or col-0 scope commands
        if not l or l[0].isspace():
            continue
        m = re.match(r"^(?:public\s+|noncomputable\s+)*namespace\s+(\S+)\s*$", l)
        if m:
            stack.append(("ns", m.group(1)))
            continue
        m = re.match(r"^(?:public\s+|noncomputable\s+)*section(?:\s+(\S+))?\s*$", l)
        if m:
            stack.append(("sec", m.group(1) or ""))
            continue
        m = re.match(r"^end(?:\s+(\S+))?\s*$", l)
        if m:
            if not stack:
                return None  # unbalanced
            ename = m.group(1) or ""
            # Lean allows closing multi-segment namespace `namespace A.B` with `end A.B` or `end B; end A`
            k, nm = stack[-1]
            if ename == "" or ename == nm:
                stack.pop()
            else:
                return None  # complex partial namespace close -> skip merging this module
    return stack


def consolidate(dump_path, in_src, out_src, cap=350, max_child=150):
    C, D, M, R = rhmin.load_dump(dump_path)
    # Build current module map directly from in_src files
    mod_text = {}
    mod_imps = {}
    mod_body = {}
    for f in rhmin.lean_files(in_src):
        rel = os.path.relpath(f, in_src)
        mod = rel[:-5].replace(os.sep, '.')
        t = open(f, encoding='utf-8').read()
        mod_text[mod] = t
        imps, body = extract_imports_and_body(t)
        mod_imps[mod] = imps
        mod_body[mod] = body

    local_mods = set(mod_text.keys())
    priv_of = defaultdict(set)
    for n, c in C.items():
        if n.startswith("_private."):
            priv_of[c["mod"]].add(n.split(".0.", 1)[-1])

    # Check merge eligibility per module
    def child_ok(m):
        if m in FROZEN or m == "New.Main":
            return False
        body = mod_body[m]
        if len(body) > max_child:
            return False
        txt = "\n".join(body)
        if "attribute [-" in txt or "macro" in txt or "syntax" in txt or "elab" in txt or "notation" in txt or "scoped " in txt or "initialize " in txt:
            return False
        if scan_scope_stack(body) is None:
            return False
        return True

    fwd = {m: {i for i in mod_imps[m] if i in local_mods} for m in local_mods}
    rev = defaultdict(set)
    for m, s in fwd.items():
        for i in s:
            rev[i].add(m)

    alive = set(local_mods)
    cur_priv = {m: set(priv_of[m]) for m in local_mods}
    merges = []

    changed = True
    while changed:
        changed = False
        # Sort smallest children first
        cands = sorted(list(alive), key=lambda m: (len(mod_body[m]), m))
        for m in cands:
            if m not in alive:
                continue
            if not child_ok(m):
                continue
            if len(rev[m]) != 1:
                continue
            parent = next(iter(rev[m]))
            if parent not in alive or parent in FROZEN:
                continue
            # Same top-level library root (Lib -> Lib, New -> New)
            if m.split('.')[0] != parent.split('.')[0]:
                continue
            if len(mod_body[m]) + len(mod_body[parent]) > cap:
                continue
            if cur_priv[m] & cur_priv[parent]:
                continue
            stack = scan_scope_stack(mod_body[m])
            if stack is None:
                continue

            # Inline m into parent!
            close_lines = [f"end {nm}".rstrip() for _, nm in reversed(stack)]
            inlined = ["section"] + mod_body[m] + close_lines + ["end"]
            mod_body[parent] = inlined + mod_body[parent]

            # Update imports of parent: replace `m` with `mod_imps[m]`, deduplicate preserving order
            new_imps = []
            seen = set()
            for imp in mod_imps[parent]:
                if imp == m:
                    for cimp in mod_imps[m]:
                        if cimp != parent and cimp not in seen:
                            seen.add(cimp); new_imps.append(cimp)
                else:
                    if imp not in seen:
                        seen.add(imp); new_imps.append(imp)
            mod_imps[parent] = new_imps

            # Update graph
            alive.remove(m)
            cur_priv[parent] |= cur_priv[m]
            fwd[parent].discard(m)
            for dep in list(fwd[m]):
                rev[dep].discard(m)
                if dep != parent:
                    fwd[parent].add(dep)
                    rev[dep].add(parent)
            merges.append((m, parent))
            changed = True

    # Strip any newly redundant transitive local imports after merging
    trans = {}
    def get_t(m):
        if m in trans: return trans[m]
        s = set()
        for i in mod_imps[m]:
            s.add(i)
            if i in alive:
                s |= get_t(i)
        trans[m] = s
        return s
    for m in alive:
        get_t(m)

    if os.path.exists(out_src):
        shutil.rmtree(out_src)
    extra_red = 0
    for m in sorted(alive):
        q = rhmin.mod_path(out_src, m)
        os.makedirs(os.path.dirname(q), exist_ok=True)
        if m in FROZEN:
            open(q, 'w', encoding='utf-8').write(mod_text[m])
            continue
        imps = mod_imps[m]
        kept_imps = []
        for imp in imps:
            if imp in alive and any(imp2 != imp and imp2 in alive and imp in trans[imp2] for imp2 in imps):
                extra_red += 1
                continue
            if imp not in kept_imps:
                kept_imps.append(imp)
        out_lines = [f"import {i}" for i in kept_imps] + mod_body[m]
        open(q, 'w', encoding='utf-8').write("\n".join(out_lines) + "\n")

    st = rhmin.stats(out_src)
    st["merged_count"] = len(merges)
    st["extra_redundant_imports_removed"] = extra_red
    print(json.dumps(st))
    open(out_src + ".merges.json", "w").write(json.dumps(merges, indent=1))


if __name__ == "__main__":
    cap = int(sys.argv[4]) if len(sys.argv) > 4 else 350
    max_child = int(sys.argv[5]) if len(sys.argv) > 5 else 150
    consolidate(sys.argv[1], sys.argv[2], sys.argv[3], cap=cap, max_child=max_child)

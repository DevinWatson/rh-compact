#!/usr/bin/env python3
"""RH Lean project minimizer (source-level, read-only on inputs).

Subcommands:
  stats  <srcdir> [--json out]               file/line/byte telemetry of a src tree
  closure <dump.tsv> <report.json>           compute reachable closure from the env dump
  prune  <dump.tsv> <in_src> <out_src> --level {1,2}
  strip  <in_src> <out_src>                  comment/docstring/blank-line stripping (column-preserving)
"""
from __future__ import annotations
import json, os, re, sys, shutil
from collections import defaultdict, deque

FROZEN = {"Statements", "Main"}

# ---------------------------------------------------------------- lexer
def lex_mask(text):
    """Return list of flags per char: 'c' code, 'm' comment (incl. docstrings), 's' string."""
    n = len(text)
    mask = ['c'] * n
    i = 0
    while i < n:
        ch = text[i]
        if ch == '-' and i + 1 < n and text[i + 1] == '-':
            j = text.find('\n', i)
            j = n if j < 0 else j
            for k in range(i, j):
                mask[k] = 'm'
            i = j
            continue
        if ch == '/' and i + 1 < n and text[i + 1] == '-':
            depth = 0
            j = i
            while j < n:
                if text.startswith('/-', j):
                    depth += 1; j += 2; continue
                if text.startswith('-/', j):
                    depth -= 1; j += 2
                    if depth == 0:
                        break
                    continue
                j += 1
            for k in range(i, min(j, n)):
                if text[k] != '\n':
                    mask[k] = 'm'
            i = j
            continue
        if ch == '"':
            j = i + 1
            while j < n and text[j] != '"':
                if text[j] == '\\':
                    j += 1
                j += 1
            for k in range(i, min(j + 1, n)):
                if text[k] != '\n':
                    mask[k] = 's'
            i = j + 1
            continue
        if ch == "'" and i + 2 < n and (i == 0 or not (text[i - 1].isalnum() or text[i - 1] in "_'.!?₀₁₂₃₄₅₆₇₈₉")):
            # char literal 'x' or '\n'
            if text[i + 1] == '\\' and i + 3 < n and text[i + 3] == "'":
                for k in range(i, i + 4): mask[k] = 's'
                i += 4; continue
            if text[i + 2] == "'" and text[i + 1] != "'":
                for k in range(i, i + 3): mask[k] = 's'
                i += 3; continue
        if ch == '«':
            j = text.find('»', i)
            if j > 0 and '\n' not in text[i:j]:
                i = j + 1
                continue
        i += 1
    return mask


_FAST_LEX_RE = re.compile(
    r'("(?:\\.|[^"\\])*")'          # group 1: string literal
    r"|('(?:\\.|[^'\\])')"          # group 2: char literal
    r"|(«[^»\n]*»)"                 # group 3: guillemet identifier
    r"|(--[^\n]*)"                  # group 4: line comment
    r"|(/\-)"                       # group 5: block comment start
)


def strip_comments(text: str) -> str:
    """Fast C-regex-accelerated Lean 4 comment & blank-line stripper (~20x faster than char-by-char)."""
    if "--" not in text and "/-" not in text:
        lines = [l.rstrip() for l in text.split("\n") if l.strip()]
        return "\n".join(lines) + "\n"
    out: list[str] = []
    pos = 0
    n = len(text)
    while pos < n:
        m = _FAST_LEX_RE.search(text, pos)
        if m is None:
            out.append(text[pos:])
            break
        start = m.start()
        if start > pos:
            out.append(text[pos:start])
        if m.group(1) or m.group(2) or m.group(3):
            out.append(m.group(0))
            pos = m.end()
        elif m.group(4):
            # line comment -> single space (preserves token separation before \n)
            out.append(" ")
            pos = m.end()
        else:
            # Nested block comment /- ... -/
            depth = 1
            j = m.end()
            nl_count = 0
            while j < n and depth > 0:
                c = text[j]
                if c == "\n":
                    nl_count += 1
                    j += 1
                elif c == "/" and j + 1 < n and text[j + 1] == "-":
                    depth += 1
                    j += 2
                elif c == "-" and j + 1 < n and text[j + 1] == "/":
                    depth -= 1
                    j += 2
                else:
                    j += 1
            out.append("\n" * nl_count if nl_count else " ")
            pos = j
    joined = "".join(out)
    lines = [l.rstrip() for l in joined.split("\n") if l.strip()]
    return "\n".join(lines) + "\n"


def code_line_flags(text):
    """For each line: (nonblank, has_code)."""
    mask = lex_mask(text)
    res = []
    pos = 0
    for line in text.split('\n'):
        seg = mask[pos:pos + len(line)]
        nb = bool(line.strip())
        code = any(m == 'c' and not c.isspace() for c, m in zip(line, seg)) or any(m == 's' for m in seg)
        res.append((nb, code))
        pos += len(line) + 1
    return res

# ---------------------------------------------------------------- stats
def lean_files(src):
    out = []
    for root, _, files in os.walk(src):
        for f in files:
            if f.endswith('.lean'):
                out.append(os.path.join(root, f))
    return sorted(out)


def stats(src, extra=()):
    files = lean_files(src) + [e for e in extra if os.path.exists(e)]
    tot = dict(files=0, lines=0, nonblank=0, code=0, bytes=0)
    for f in files:
        b = open(f, 'rb').read()
        t = b.decode('utf-8')
        fl = code_line_flags(t)
        if t.endswith('\n'):
            fl = fl[:-1]
        tot['files'] += 1
        tot['lines'] += len(fl)
        tot['nonblank'] += sum(1 for nb, _ in fl if nb)
        tot['code'] += sum(1 for _, c in fl if c)
        tot['bytes'] += len(b)
    return tot

# ---------------------------------------------------------------- dump / closure
def split_name(s):
    comps, cur, i = [], '', 0
    while i < len(s):
        c = s[i]
        if c == '«':
            j = s.find('»', i)
            cur += s[i:j + 1]; i = j + 1; continue
        if c == '.':
            comps.append(cur); cur = ''; i += 1; continue
        cur += c; i += 1
    comps.append(cur)
    return comps


def load_dump(path):
    C, D, M, R = {}, defaultdict(list), {}, []
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            p = line.rstrip('\n').split('\t')
            if p[0] == 'C':
                C[p[1]] = dict(mod=p[2], kind=p[3], l0=int(p[4]), c0=int(p[5]), l1=int(p[6]), c1=int(p[7]), meta=p[8] == '1')
            elif p[0] == 'D':
                D[p[1]].append(p[2])
            elif p[0] == 'M':
                M[p[1]] = [x for x in p[2].split(',') if x] if len(p) > 2 else []
            elif p[0] == 'R':
                R.append(p[1])
    return C, D, M, R


def mod_path(src, mod):
    return os.path.join(src, *mod.split('.')) + '.lean'


def compute(C, D, M, R):
    # owners
    owner = {}
    for n, c in C.items():
        if c['l0'] > 0:
            owner[n] = n; continue
        comps = split_name(n)
        o = None
        for k in range(len(comps) - 1, 0, -1):
            p = '.'.join(comps[:k])
            if p in C and C[p]['l0'] > 0:
                o = p; break
        owner[n] = o
    # units per module: maximal ranges
    units = {}            # unit id -> (mod, l0, c0, l1, c1)
    unit_of_ranged = {}
    by_mod = defaultdict(list)
    for n, c in C.items():
        if c['l0'] > 0:
            by_mod[c['mod']].append(n)
    for mod, ns in by_mod.items():
        ns.sort(key=lambda n: ((C[n]['l0'], C[n]['c0']), (-C[n]['l1'], -C[n]['c1'])))
        cur = None
        for n in ns:
            c = C[n]
            s, e = (c['l0'], c['c0']), (c['l1'], c['c1'])
            if cur is not None and s >= units[cur][1] and e <= units[cur][2]:
                unit_of_ranged[n] = cur
                continue
            uid = f"{mod}@{c['l0']}:{c['c0']}"
            if uid in units:
                unit_of_ranged[n] = uid
                # same start: extend
                u = units[uid]
                units[uid] = (mod, u[1], max(u[2], e))
                continue
            units[uid] = (mod, s, e)
            unit_of_ranged[n] = uid
            cur = uid
    unit_of = {}
    members = defaultdict(list)
    unowned = []
    for n in C:
        o = owner[n]
        if o is None:
            unowned.append(n); continue
        u = unit_of_ranged[o]
        unit_of[n] = u
        members[u].append(n)
    # closure
    roots = list(R)
    for n, c in C.items():
        if c['mod'] in FROZEN:
            roots.append(n)
        elif c['meta']:
            roots.append(n)
    reached = set()
    kept_units = set()
    dq = deque(r for r in roots if r in C)
    while dq:
        n = dq.popleft()
        if n in reached:
            continue
        reached.add(n)
        for d in D.get(n, ()):
            if d not in reached:
                dq.append(d)
        u = unit_of.get(n)
        if u is not None and u not in kept_units:
            kept_units.add(u)
            for m in members[u]:
                if m not in reached:
                    dq.append(m)
    # strict term-level reachability (without unit/meta closure) for reporting
    strict = set()
    dq = deque(r for r in R if r in C)
    while dq:
        n = dq.popleft()
        if n in strict: continue
        strict.add(n)
        for d in D.get(n, ()):
            if d not in strict: dq.append(d)
    return dict(owner=owner, units=units, unit_of=unit_of, members=members, unowned=unowned,
                reached=reached, kept_units=kept_units, strict=strict)


def module_closure(M, start='Main'):
    seen, st = set(), [start]
    while st:
        m = st.pop()
        if m in seen or m not in M: continue
        seen.add(m)
        st.extend(M[m])
    return seen

# ---------------------------------------------------------------- pruning helpers
PREFIX_IN = re.compile(r'^\s*(set_option\s+\S+\s+\S+|open\s+.+|omit\s+.+|include\s+.+|attribute\s+\[.*\]\s+.+)\s+in\s*$')
IMPORT_RE = re.compile(r'^((?:public\s+|meta\s+)*import)\s+(\S+)\s*$')


def rewrite_imports(text, keep_mod, M, kept_mods):
    """Replace imports of dead local modules by their (recursively expanded) imports."""
    memo = {}
    def expand(m):
        if m in memo: return memo[m]
        if m not in M or m in kept_mods:
            memo[m] = [m]; return memo[m]
        memo[m] = []
        res = []
        for i in M[m]:
            for x in expand(i):
                if x not in res: res.append(x)
        memo[m] = res
        return res
    lines = text.split('\n')
    out, seen = [], set()
    for l in lines:
        mm = IMPORT_RE.match(l)
        if mm:
            kw, target = mm.group(1), mm.group(2)
            for x in expand(target):
                key = (kw, x)
                if key not in seen:
                    seen.add(key); out.append(f'{kw} {x}')
            continue
        out.append(l)
    return '\n'.join(out)


def resolve_candidates(name, ns, opens, mod):
    parts = ns.split('.') if ns else []
    cands = []
    if name.startswith('_root_.'):
        cands.append(name[len('_root_.'):])
    else:
        for k in range(len(parts), -1, -1):
            cands.append('.'.join(parts[:k] + [name]))
        for o in opens:
            cands.append(o + '.' + name)
    priv = [f'_private.{mod}.0.{c}' for c in cands]
    return cands + priv


def prune_file_text(text, mod, del_units, units, deleted_names, kept_names, log):
    lines = text.split('\n')
    mask = lex_mask(text)
    # line start offsets
    offs = [0]
    for l in lines:
        offs.append(offs[-1] + len(l) + 1)
    def line_code(i):  # 0-based line -> code-only string
        a, b = offs[i], offs[i] + len(lines[i])
        return ''.join(ch if mask[a + k] != 'm' else ' ' for k, ch in enumerate(lines[i]))
    kill = [False] * len(lines)
    # kept-unit line spans (to avoid deleting shared lines)
    for uid in del_units:
        _, (l0, c0), (l1, c1) = units[uid]
        a, b = l0 - 1, l1 - 1
        pre = line_code(a)[:c0]
        post = line_code(b)[c1:]
        if post.strip():
            log.append(f'SKIP(trailing code) {uid}: {post.strip()[:60]}')
            continue
        if pre.strip() and not re.match(r'^\s*(set_option\s+\S+\s+\S+|open\s+[^\n]+?|omit\s+[^\n]+?|include\s+[^\n]+?)\s+in\s+$', pre):
            log.append(f'SKIP(leading code) {uid}: {pre.strip()[:60]}')
            continue
        for k in range(a, b + 1):
            kill[k] = True
        # preceding docstring / `... in` prefixes / blank-only comment lines
        k = a - 1
        while k >= 0:
            lc = line_code(k)
            raw = lines[k]
            if not raw.strip():
                k -= 1; continue
            if not lc.strip():
                # pure comment line: if it is (part of) a docstring directly attached, kill it
                stripped = raw.strip()
                # find comment block start
                j = k
                while j >= 0 and lines[j].strip() and not line_code(j).strip() and not lines[j].lstrip().startswith(('/-', '--')):
                    j -= 1
                if j >= 0 and lines[j].lstrip().startswith('/--') and not line_code(j).strip():
                    for t in range(j, k + 1): kill[t] = True
                    k = j - 1; continue
                break
            if PREFIX_IN.match(lc):
                kill[k] = True; k -= 1; continue
            break
    # examples and #commands at column 0
    i = 0
    while i < len(lines):
        lc = line_code(i)
        if not kill[i] and re.match(r'^(example\b|#(check|eval|print|reduce|guard|synth|lint|exit|help|find|simp|norm_num)\b)', lc) and not lc.startswith('#align'):
            j = i + 1
            while j < len(lines) and (not lines[j].strip() or lines[j][0].isspace() or not line_code(j).strip()):
                j += 1
            # do not swallow trailing comment/blank lines beyond the last code line
            last = i
            for t in range(i + 1, j):
                if line_code(t).strip(): last = t
            for t in range(i, last + 1): kill[t] = True
            # kill `... in` prefixes above
            k = i - 1
            while k >= 0 and PREFIX_IN.match(line_code(k)):
                kill[k] = True; k -= 1
            log.append(f'DROP example/#cmd at {mod}:{i+1}')
            i = last + 1; continue
        i += 1
    # attribute / export / open (...) commands referencing deleted names
    ns_stack = []
    opens = set()
    for i, l in enumerate(lines):
        if kill[i]: continue
        lc = line_code(i)
        m = re.match(r'^(?:noncomputable\s+)?namespace\s+(\S+)', lc)
        if m:
            ns_stack.append(('ns', m.group(1))); continue
        m = re.match(r'^(?:noncomputable\s+)?section\b\s*(\S*)', lc)
        if m:
            ns_stack.append(('sec', m.group(1))); continue
        m = re.match(r'^end\b\s*(\S*)', lc)
        if m and ns_stack:
            ns_stack.pop(); continue
        m = re.match(r'^open\s+(.*)$', lc)
        if m and ' in' not in lc[-3:]:
            for x in re.findall(r'[^\s()]+', m.group(1)):
                if x not in ('scoped', 'in', 'hiding', 'renaming', 'Classical'):
                    opens.add(x)
        m = re.match(r'^(\s*attribute\s+\[[^\]]*\]\s+)(.*?)(\s+in)?\s*$', lc)
        if m:
            ns = '.'.join(x for t, x in ns_stack if t == 'ns')
            names = m.group(2).split()
            keep = []
            for nm in names:
                cands = resolve_candidates(nm, ns, opens, mod)
                if any(c in deleted_names for c in cands) and not any(c in kept_names for c in cands):
                    log.append(f'ATTR drop {nm} at {mod}:{i+1}')
                    continue
                keep.append(nm)
            if not keep:
                kill[i] = True
            elif len(keep) != len(names):
                lines[i] = m.group(1) + ' '.join(keep) + (m.group(3) or '')
    out = [l for l, k in zip(lines, kill) if not k]
    return '\n'.join(out)


def cmd_prune(dump, src, out, level):
    C, D, M, R = load_dump(dump)
    r = compute(C, D, M, R)
    reached, kept_units, units = r['reached'], r['kept_units'], r['units']
    mods_with_kept = {C[n]['mod'] for n in reached}
    # a module is kept if it has any kept unit or reached constant, or is frozen
    kept_mods = set(mods_with_kept) | {u[0] for k, u in units.items() if k in kept_units} | (FROZEN & set(M))
    clos = module_closure(M)
    kept_mods &= clos | FROZEN
    if os.path.exists(out):
        shutil.rmtree(out)
    log = []
    deleted_names = {n for n in C if n not in reached}
    kept_names = set(reached)
    del_by_mod = defaultdict(list)
    for uid, u in units.items():
        if uid not in kept_units:
            del_by_mod[u[0]].append(uid)
    for mod in sorted(kept_mods):
        p = mod_path(src, mod)
        text = open(p, encoding='utf-8').read()
        if mod not in FROZEN:
            text = rewrite_imports(text, mod, M, kept_mods)
            if level >= 2:
                text = prune_file_text(text, mod, del_by_mod.get(mod, []), units, deleted_names, kept_names, log)
        q = mod_path(out, mod)
        os.makedirs(os.path.dirname(q), exist_ok=True)
        open(q, 'w', encoding='utf-8').write(text)
    rep = dict(level=level, kept_modules=len(kept_mods), import_closure_modules=len(clos),
               local_modules=len(M), consts=len(C), reached=len(reached), strict=len(r['strict']),
               units=len(units), kept_units=len(kept_units), unowned=len(r['unowned']),
               unowned_reached=sorted(n for n in r['unowned'] if n in reached)[:200])
    open(out + '.prune.log', 'w').write('\n'.join(log) + '\n')
    open(out + '.prune.json', 'w').write(json.dumps(rep, indent=1))
    open(out + '.kept_modules.txt', 'w').write('\n'.join(sorted(kept_mods)) + '\n')
    print(json.dumps({k: v for k, v in rep.items() if k != 'unowned_reached'}))


def cmd_closure(dump, outp):
    C, D, M, R = load_dump(dump)
    r = compute(C, D, M, R)
    clos = module_closure(M)
    reached, strict = r['reached'], r['strict']
    lib = lambda n: C[n]['mod'] not in FROZEN
    permod = defaultdict(lambda: dict(consts=0, ranged=0, reached=0, strict=0, units=0, kept_units=0))
    for n, c in C.items():
        pm = permod[c['mod']]
        pm['consts'] += 1
        pm['ranged'] += c['l0'] > 0
        pm['reached'] += n in reached
        pm['strict'] += n in strict
    for uid, u in r['units'].items():
        permod[u[0]]['units'] += 1
        permod[u[0]]['kept_units'] += uid in r['kept_units']
    dead_units = defaultdict(list)
    for uid, u in r['units'].items():
        if uid not in r['kept_units']:
            # representative name: ranged member with exact start
            reps = [m for m in r['members'][uid] if C[m]['l0'] == u[1][0] and C[m]['c0'] == u[1][1]]
            dead_units[u[0]].append(f"L{u[1][0]}-{u[2][0]} {reps[0] if reps else r['members'][uid][0]}")
    res = dict(
        local_modules=len(M), import_closure_of_Main=len(clos),
        modules_with_reached=len({C[n]['mod'] for n in reached}),
        modules_with_strict=len({C[n]['mod'] for n in strict}),
        consts=len(C), ranged=sum(1 for c in C.values() if c['l0'] > 0),
        reached=len(reached), strict=len(strict),
        ranged_reached=sum(1 for n in reached if C[n]['l0'] > 0),
        ranged_strict=sum(1 for n in strict if C[n]['l0'] > 0),
        units=len(r['units']), kept_units=len(r['kept_units']),
        meta_consts=sorted(n for n, c in C.items() if c['meta'] and c['mod'] not in FROZEN),
        unowned=len(r['unowned']), unowned_reached=sorted(n for n in r['unowned'] if n in reached),
        dead_modules_in_closure=sorted(m for m in clos if m not in {C[n]['mod'] for n in reached} and m not in FROZEN),
        modules_outside_closure=sorted(set(M) - clos),
        per_module=permod, dead_units=dead_units)
    json.dump(res, open(outp, 'w'), indent=1)
    print(json.dumps({k: (v if not isinstance(v, (list, dict)) else len(v)) for k, v in res.items()}))


def cmd_strip(src, out):
    if os.path.exists(out):
        shutil.rmtree(out)
    for f in lean_files(src):
        rel = os.path.relpath(f, src)
        q = os.path.join(out, rel)
        os.makedirs(os.path.dirname(q), exist_ok=True)
        t = open(f, encoding='utf-8').read()
        if rel in ('Statements.lean', 'Main.lean'):
            open(q, 'w', encoding='utf-8').write(t)
        else:
            open(q, 'w', encoding='utf-8').write(strip_comments(t))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'stats':
        extra = a[2:]
        print(json.dumps(stats(a[1], extra)))
    elif a[0] == 'closure':
        cmd_closure(a[1], a[2])
    elif a[0] == 'prune':
        cmd_prune(a[1], a[2], a[3], int(a[5]) if len(a) > 5 else 2)
    elif a[0] == 'strip':
        cmd_strip(a[1], a[2])

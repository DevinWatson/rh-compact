#!/usr/bin/env python3
"""Lean 4 source compressor (100% AST-verified):
  - Strips redundant transitive local imports (provably implied by another direct import)
  - Strips comments, docstrings, and blank lines
  - Alignment-aware indentation compaction (preserves inline `by <tactic>` column alignment!)
  - Safe continuation-line folding (never crosses `have`/`let`/`by`/`where`/`calc`/`match`)
  - Safe token-spacing compaction (delimiters, :=, =, :, unambiguous Unicode ops, left of →/≤/≥)
  - Never modifies frozen files (Statements.lean, Main.lean, Challenge.lean)
"""
from __future__ import annotations
import json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(__file__))
import rhmin

FROZEN_FILES = {"Statements.lean", "Main.lean", "Challenge.lean"}

COLON_KEYWORDS = {
    "instance", "theorem", "lemma", "def", "abbrev", "structure", "class", "inductive",
    "where", "have", "let", "show", "fun", "match", "in", "by", "do", "example",
    "noncomputable", "public", "meta", "private", "protected", "partial", "unsafe", "opaque", "axiom",
    "suffices", "obtain", "rcases", "rintro", "intro", "set", "with", "extends",
    "deriving", "variable", "universe", "open", "export", "import", "attribute",
    "namespace", "section", "end", "if", "then", "else", "for", "return", "from",
    "calc", "at", "using", "via", "as", "of", "to", "by_cases", "wlog", "conv",
    "exact", "apply", "refine", "change", "simpa", "simp", "rw", "erw", "rwa"
}

UNI_OPS_BOTH = "↦↔≠∈∉⊆⊇∩∪∧∨∘•⊗⊕×≃≅≈≡≢∣∤"
UNI_OPS_LEFT = "→≤≥"
RE_UNI_BOTH_L = re.compile(r"(?<![ \t]) +([" + UNI_OPS_BOTH + r"])")
RE_UNI_BOTH_R = re.compile(r"([" + UNI_OPS_BOTH + r"]) +")
RE_UNI_LEFT_L = re.compile(r"(?<![ \t]) +([" + UNI_OPS_LEFT + r"])")

LCH = r"[A-Za-z0-9_'\)\]\}\⟩₀-₉⁻¹]"
RCH = r"[A-Za-z0-9_\(\[\{\⟨∀∃∏∑∫ℕℤℚℝℂ_]"
RE_DEF_EQ = re.compile(rf"(?<={LCH}) +:= +(?={RCH})")
RE_EQ = re.compile(rf"(?<={LCH}) += +(?={RCH})")
RE_COLON_CAND = re.compile(r"([A-Za-z0-9_'\)\]\}\⟩₀-₉⁻¹]+) +: +(?=" + RCH + r")")
RE_COMMA_SP = re.compile(r", +(?=[A-Za-z0-9_\(\[\{\⟨←↓↑¬∀∃∏∑∫ℕℤℚℝℂ·'«])")
RE_SEMI_SP = re.compile(r"; +(?=[A-Za-z0-9_\(\[\{\⟨←↓↑¬∀∃∏∑∫ℕℤℚℝℂ·'«])")
# Level 4 aggressive AST-exact rules (tested by check_parse.lean!)
# Note: exclude standalone `_` on left of `*` so `_ * x` never turns into scoped notation `_*`!
RE_BINOP_STAR = re.compile(r"(?<=[A-Za-z0-9'\)\]\}\⟩₀-₉⁻¹]) +\* +(?=" + RCH + r")")
RE_BINOP_PLUS = re.compile(rf"(?<={LCH}) +\+ +(?={RCH})")
RE_BINOP_POW  = re.compile(rf"(?<={LCH}) +\^ +(?={RCH})")
RE_PREFIX_UNI = re.compile(r"([←↓↑∀∃]) +(?=[A-Za-z0-9_\(\[\{\⟨_])")
RE_ADJ_BRACK  = re.compile(r"([\]\}⟩]) +([\[\{⟨\(])")
RE_ADJ_PAREN  = re.compile(r"\) +([\[\{⟨])")

LAYOUT_KW_RE = re.compile(r"(?:^|[\s(\[{⟨:=,;])(?:by|have|let|obtain|match|calc|do|where|with|suffices|wlog|induction|cases|rcases|conv|by_cases|show|set)(?:\s|$)")
INLINE_BY_RE = re.compile(r"(?:^|[\s(\[{⟨:=,;])by\s+\S")


def split_code_strings(s):
    out, i, n, cur = [], 0, len(s), []
    while i < n:
        ch = s[i]
        if ch == '"':
            if cur: out.append(('c', ''.join(cur))); cur = []
            j = i + 1
            while j < n and s[j] != '"':
                if s[j] == '\\': j += 1
                j += 1
            out.append(('s', s[i:j + 1]))
            i = j + 1; continue
        if ch == '«':
            j = s.find('»', i)
            if j > 0:
                if cur: out.append(('c', ''.join(cur))); cur = []
                out.append(('s', s[i:j + 1]))
                i = j + 1; continue
        if ch == "'" and i + 2 < n and (i == 0 or not (s[i-1].isalnum() or s[i-1] in "_'.!?₀₁₂₃₄₅₆₇₈₉")):
            if s[i+1] == '\\' and i + 3 < n and s[i+3] == "'":
                if cur: out.append(('c', ''.join(cur))); cur = []
                out.append(('s', s[i:i+4])); i += 4; continue
            if s[i+2] == "'" and s[i+1] != "'":
                if cur: out.append(('c', ''.join(cur))); cur = []
                out.append(('s', s[i:i+3])); i += 3; continue
        cur.append(ch); i += 1
    if cur: out.append(('c', ''.join(cur)))
    return out


def has_layout_kw(s):
    for k, c in split_code_strings(s):
        if k == 'c' and LAYOUT_KW_RE.search(c):
            return True
    return False


def has_by_kw(s):
    for k, c in split_code_strings(s):
        if k == 'c' and re.search(r'(?:^|[\s(\[{⟨:=,;])by(?:\s|$)', c):
            return True
    return False


def has_inline_by(s):
    for k, c in split_code_strings(s):
        if k == 'c' and INLINE_BY_RE.search(c):
            return True
    return False


def colon_sub(m):
    tok = m.group(1)
    return m.group(0) if tok in COLON_KEYWORDS else tok + ":"


def compact_code_chunk(p, level=3, allow_colon=True):
    p = re.sub(r"  +", " ", p)
    p = re.sub(r"([(\[{⟨]) +(?![*\-/])", r"\1", p)
    p = re.sub(r" +([)\]}⟩,;])", r"\1", p)
    p = RE_COMMA_SP.sub(",", p)
    p = RE_SEMI_SP.sub(";", p)
    if level >= 3:
        p = RE_UNI_BOTH_L.sub(r"\1", p)
        p = RE_UNI_BOTH_R.sub(r"\1", p)
        p = RE_UNI_LEFT_L.sub(r"\1", p)
        p = RE_DEF_EQ.sub(":=", p)
        p = RE_EQ.sub("=", p)
        if allow_colon:
            p = RE_COLON_CAND.sub(colon_sub, p)
    if level >= 4:
        p = RE_BINOP_STAR.sub("*", p)
        p = RE_BINOP_PLUS.sub("+", p)
        p = RE_BINOP_POW.sub("^", p)
    return p


def compact_line(body, level=3):
    # Avoid stripping spaces around `:` on lines containing `$` (congr antiquotation `$(...) : T`)
    allow_colon = ('$' not in body)
    return ''.join(compact_code_chunk(c, level=level, allow_colon=allow_colon) if k == 'c' else c for k, c in split_code_strings(body))


def block_has_col_alignment(blk):
    """True if any line in the declaration block has inline `by <tac>` or `| ` or `· ` or `calc ` or `match `
    followed by a more-indented continuation line (where column alignment matters)."""
    for i, l in enumerate(blk):
        if i + 1 < len(blk):
            c0 = len(l) - len(l.lstrip(' '))
            c1 = len(blk[i + 1]) - len(blk[i + 1].lstrip(' '))
            if c1 > c0:
                if has_inline_by(l):
                    return True
                s = l.strip()
                if s.startswith(('· ', '| ', 'calc ')) or ' calc ' in s or ' match ' in s:
                    return True
    return False


def compact_blocks(lines, level=3):
    """Compact each top-level (col 0) declaration block safely, preserving column alignment when needed."""
    blocks, cur = [], []
    for l in lines:
        col = len(l) - len(l.lstrip(' '))
        if col == 0 and cur:
            blocks.append(cur); cur = []
        cur.append(l)
    if cur: blocks.append(cur)

    out = []
    for blk in blocks:
        if len(blk) == 1 and blk[0].startswith("import "):
            out.append(blk[0]); continue
        if block_has_col_alignment(blk):
            # Preserve exact leading indents AND track inline `by <tac>` column shift on aligned followers!
            i = 0
            while i < len(blk):
                l = blk[i]
                if l.startswith("import "):
                    out.append(l); i += 1; continue
                col = len(l) - len(l.lstrip(' '))
                # Check if this line has inline `by <tac>` followed by a line indented to `<tac>`'s exact column
                m = re.search(r'(?:^|[\s(\[{⟨:=,;])by\s+(\S)', l)
                if m and i + 1 < len(blk):
                    old_tac_col = m.start(1)
                    next_col = len(blk[i + 1]) - len(blk[i + 1].lstrip(' '))
                    if next_col >= old_tac_col:
                        # Compact this line and measure new_tac_col; shift following aligned lines by exact delta!
                        new_l = ' ' * col + compact_line(l[col:], level=level)
                        m2 = re.search(r'(?:^|[\s(\[{⟨:=,;])by\s+(\S)', new_l)
                        if m2:
                            delta = m2.start(1) - old_tac_col
                            out.append(new_l)
                            i += 1
                            while i < len(blk):
                                nc = len(blk[i]) - len(blk[i].lstrip(' '))
                                if nc < old_tac_col:
                                    break
                                adj = max(col + 1, nc + delta)
                                out.append(' ' * adj + compact_line(blk[i][nc:], level=level))
                                i += 1
                            continue
                out.append(' ' * col + compact_line(l[col:], level=level))
                i += 1
        else:
            # Safe monotonic indent compaction!
            cols = sorted({len(l) - len(l.lstrip(' ')) for l in blk})
            cmap = {c: idx for idx, c in enumerate(cols)}
            for l in blk:
                if l.startswith("import "):
                    out.append(l)
                else:
                    col = len(l) - len(l.lstrip(' '))
                    out.append(' ' * cmap[col] + compact_line(l[col:], level=level))
    return out


def strip_redundant_imports(text, mod, local_mods, trans):
    lines = text.splitlines()
    # Under Lean 4.35 `module` system, non-public `import` is not transitively re-exported; skip naive stripping.
    if any(l.strip() == "module" for l in lines[:5]):
        return text, 0
    imp_indices, imps = [], []
    for i, l in enumerate(lines):
        if l.startswith("import "):
            imp_indices.append(i); imps.append(l.split()[1])
    keep_imps, removed = [], 0
    for imp in imps:
        if imp in local_mods and any(imp2 != imp and imp2 in local_mods and imp in trans[imp2] for imp2 in imps):
            removed += 1; continue
        if imp not in keep_imps:
            keep_imps.append(imp)
    if removed == 0:
        return text, 0
    out, imp_set, emitted = [], set(imp_indices), False
    for i, l in enumerate(lines):
        if i in imp_set:
            if not emitted:
                for imp in keep_imps: out.append(f"import {imp}")
                emitted = True
            continue
        out.append(l)
    return '\n'.join(out) + '\n', removed


def update_bracket_stack(stack, s):
    kw_set = {"by", "have", "let", "obtain", "match", "calc", "do", "where", "with", "suffices", "show"}
    for kind, chunk in split_code_strings(s):
        if kind != 'c': continue
        i, n = 0, len(chunk)
        while i < n:
            ch = chunk[i]
            if ch in '([{⟨':
                stack.append(False); i += 1
            elif ch in ')]}⟩':
                if stack: stack.pop()
                i += 1
            elif ch.isalpha() or ch == '_':
                j = i + 1
                while j < n and (chunk[j].isalnum() or chunk[j] in "_'"): j += 1
                if chunk[i:j] in kw_set and stack:
                    stack[-1] = True
                i = j
            else:
                i += 1


def minify_text(text, level=3, fold=True):
    nc = rhmin.strip_comments(text)
    lines = [l.rstrip() for l in nc.splitlines() if l.strip()]
    if fold:
        folded = []
        bstack = []
        in_by = False
        in_where = False
        for idx, l in enumerate(lines):
            s = l.strip()
            col = len(l) - len(l.lstrip(' '))
            if col == 0:
                in_by = False
                in_where = False
                bstack = []
            can_join = False
            if folded and col > 0 and not in_where:
                prev_s = folded[-1].rstrip()
                prev_col = len(folded[-1]) - len(folded[-1].lstrip(' '))
                next_col = (len(lines[idx + 1]) - len(lines[idx + 1].lstrip(' '))) if idx + 1 < len(lines) else 0
                starts_layout = (
                    s.startswith(('|', '·', 'where', 'with', 'deriving', 'end', 'section', 'namespace',
                                  'if ', 'else', 'then '))
                    or s in ('where', 'with', 'by', 'else', 'in')
                    or has_layout_kw(s)
                )
                prev_ends_layout = (
                    prev_s.endswith(('where', 'with', 'by', 'calc', 'do', '·', '=>'))
                    or bool(re.search(r'(?:^|\s)in$', prev_s))
                    or prev_s.startswith(('import ', 'open ', 'variable ', 'attribute ', 'set_option ', 'namespace ', 'section ', 'end', 'include ', 'omit '))
                    or has_layout_kw(prev_s)
                )
                if not starts_layout and not prev_ends_layout and next_col <= col:
                    if bstack and not any(bstack):
                        can_join = True
                    elif not in_by and not bstack and col > prev_col:
                        can_join = True
            if can_join:
                folded[-1] = folded[-1].rstrip() + ' ' + s
            else:
                folded.append(l)
            if has_by_kw(s):
                in_by = True
            if re.match(r'^(?:@\[.*?\]\s*)*(?:private\s+|protected\s+|noncomputable\s+)?(?:structure|class|inductive)\b', s) or re.search(r'(?:^|\s)where\s*$', s):
                in_where = True
            update_bracket_stack(bstack, s)
        lines = folded

    out = compact_blocks(lines, level=level)
    return '\n'.join(out) + '\n'


def build_trans(M):
    local_mods = set(M.keys())
    trans = {}
    def get_t(m):
        if m in trans: return trans[m]
        s = set()
        for imp in M.get(m, []):
            s.add(imp)
            if imp in local_mods:
                s |= get_t(imp)
        trans[m] = s
        return s
    for m in local_mods: get_t(m)
    return local_mods, trans


def run_dir(dump_path, in_src, out_src, mode, fallback_set=()):
    C, D, M, R = rhmin.load_dump(dump_path)
    local_mods, trans = build_trans(M)
    if os.path.exists(out_src):
        shutil.rmtree(out_src)
    tot_red_imps = 0
    for f in rhmin.lean_files(in_src):
        rel = os.path.relpath(f, in_src)
        mod = rel[:-5].replace(os.sep, '.')
        q = os.path.join(out_src, rel)
        os.makedirs(os.path.dirname(q), exist_ok=True)
        t = open(f, encoding='utf-8').read()
        if rel in FROZEN_FILES:
            open(q, 'w', encoding='utf-8').write(t)
            continue
        t, red = strip_redundant_imports(t, mod, local_mods, trans)
        tot_red_imps += red
        if mode == 's1':
            res = t
        elif mode == 's3a':
            if rel in fallback_set:
                res = rhmin.strip_comments(t)
            else:
                res = minify_text(t, level=3, fold=True)
        elif mode == 's3max':
            if rel in fallback_set:
                res = rhmin.strip_comments(t)
            else:
                res = minify_text(t, level=4, fold=True)
        else:
            raise ValueError(mode)
        open(q, 'w', encoding='utf-8').write(res)
    st = rhmin.stats(out_src)
    st['redundant_imports_removed'] = tot_red_imps
    print(json.dumps(st))


if __name__ == '__main__':
    fb = set()
    if len(sys.argv) > 5 and os.path.exists(sys.argv[5]):
        for l in open(sys.argv[5]):
            parts = l.strip().split('\t')
            if len(parts) >= 2:
                fb.add(parts[1].split(' ')[0])
    run_dir(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], fb)

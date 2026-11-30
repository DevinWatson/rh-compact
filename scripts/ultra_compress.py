#!/usr/bin/env python3
"""Stage 2 Cut 2 Ultra-Compressor v3 for Lean 4 RH proof:
  Pass 1: Full bracket-stack-aware continuation folding (uses innermost bracket `not bstack[-1]`,
          folds multi-line signatures ending with `by`, AND folds wrapped multi-line tactics
          inside `by` blocks without crossing sub-blocks!).
  Pass 2: Safe `;`-chaining of consecutive same-indent tactics inside `by` blocks (only blocks on
          depth-0 `by` unless safely parenthesizable as `:=(by ...)`, and collapses `:= by\n <tac>`
          -> `:= by <tac>`!).
  Pass 3: Safe micro-tightening (`:=by rfl` -> `:=rfl`, empty `section\nend` removal),
          plus AST-verified token-spacing compaction (with `_ *` safety fix!).
  Supports per-declaration fallback so even a 1,400-line file compresses 99%+ of its declarations!
"""
import json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(__file__))
import rhmin
import minify_lean as ml

FROZEN_FILES = {"Statements.lean", "Main.lean", "Challenge.lean"}

TOP_BLOCK_START = re.compile(
    r"^(?:@\[.*?\]\s*)*(?:private\s+|protected\s+|noncomputable\s+)?(?:structure|class|inductive)\b"
)
END_BLOCK_KW = re.compile(r"(?:\bby|\bwith|\bwhere|\bcalc|\bdo|\bmatch|\bin|=>|·|\||<;>|\?_|\?)\s*$")
START_LAYOUT_LINE = re.compile(
    r"^(?:\||·|where\b|with\b|deriving\b|end\b|section\b|namespace\b|calc\b|match\b|"
    r"if\b|then\b|else\b|induction\b|induction'\b|cases\b|cases'\b|conv\b|wlog\b|suffices\b|"
    r"focus\b|all_goals\b|any_goals\b|have\b|let\b|obtain\b|set\b|show\b)"
)
CMD_NO_FOLD = re.compile(
    r"^(?:import|namespace|section|end|noncomputable\s+section)\b"
)
CHAIN_SAFE_START = re.compile(
    r"^(?:exact|apply|refine|rw|erw|rwa|simp|simpa|dsimp|simp_all|simp_rw|ring|ring_nf|"
    r"linarith|nlinarith|omega|lia|grind|positivity|norm_num|norm_cast|push_cast|push_neg|"
    r"field_simp|field|bound|tauto|trivial|rfl|aesop|fun_prop|measurability|continuity|"
    r"subst|clear|rename_i|ext|congr|congr!|grw|gcongr|nth_rw|nth_grw|abel|group|module|"
    r"decide|assumption|contradiction|exfalso|left|right|constructor|use|exists|swap|"
    r"rotate_left|rotate_right|symm|trans|change|unfold|delta|beta_reduce|rcases|obtain|"
    r"intro|intros|rintro|revert|generalize|specialize|injection|split|split_ifs|"
    r"by_contra|by_contra!|contrapose|contrapose!|mod_cast|exact_mod_cast|qify|zify|rify|nify|push|pull|"
    r"have|let|set|show|choose|filter_upwards|convert|convert!|refine'|apply_rules|try|repeat|"
    r"all_goals|any_goals|by_cases|cases'|induction'|subst_vars|classical|fin_cases|interval_cases|ext1|peel|gconvert|suffices)\b"
)


def scan_depth(s, init_depth=0):
    d = init_depth
    saw_by0 = False
    by0_pos = -1
    for kind, chunk in ml.split_code_strings(s):
        if kind != 'c':
            continue
        i, n = 0, len(chunk)
        while i < n:
            ch = chunk[i]
            if ch in '([{⟨':
                d += 1; i += 1
            elif ch in ')]}⟩':
                d = max(0, d - 1); i += 1
            elif ch.isalpha() or ch == '_':
                j = i + 1
                while j < n and (chunk[j].isalnum() or chunk[j] in "_'"):
                    j += 1
                if d == 0 and chunk[i:j] == 'by':
                    saw_by0 = True
                    by0_pos = i
                i = j
            else:
                i += 1
    return d, saw_by0


def has_depth0_by(s):
    _, saw = scan_depth(s, 0)
    return saw


def last_semi_segment(ps):
    d, last_semi, i, n = 0, -1, 0, len(ps)
    while i < n:
        ch = ps[i]
        if ch == '"':
            i += 1
            while i < n and ps[i] != '"':
                if ps[i] == '\\': i += 1
                i += 1
            i += 1; continue
        if ch == '«':
            j = ps.find('»', i)
            if j > 0: i = j + 1; continue
        if ch in '([{⟨': d += 1; i += 1; continue
        if ch in ')]}⟩': d = max(0, d - 1); i += 1; continue
        if d == 0 and ch == ';':
            last_semi = i
        i += 1
    return ps[:last_semi + 1], ps[last_semi + 1:].lstrip()


def wrap_trailing_by(ps):
    """If the LAST `;`-separated tactic in `ps` has `have/let/obtain/set/show ... := by <tacs>`
    at depth 0, wrap `by <tacs>` as `(by <tacs>)` so a following `; next_tac` stays OUTSIDE!"""
    head, tail = last_semi_segment(ps)
    if not re.match(r"^(?:have|let|obtain|set|show)\b", tail):
        return None
    d, i, n = 0, 0, len(tail)
    while i < n:
        ch = tail[i]
        if ch == '"':
            i += 1
            while i < n and tail[i] != '"':
                if tail[i] == '\\': i += 1
                i += 1
            i += 1; continue
        if ch == '«':
            j = tail.find('»', i)
            if j > 0: i = j + 1; continue
        if ch in '([{⟨': d += 1; i += 1; continue
        if ch in ')]}⟩': d = max(0, d - 1); i += 1; continue
        if d == 0 and tail.startswith(':=', i):
            rest = tail[i + 2:]
            m = re.match(r"^(\s*)by\s+(\S.*)$", rest)
            if m:
                inner = m.group(2)
                return head + tail[:i + 2] + "(by " + inner + ")"
        i += 1
    return None


def has_term_have_let(s):
    for kind, chunk in ml.split_code_strings(s):
        if kind == 'c' and re.search(r'(?:^|[\s(\[{⟨:=,;])(?:have|let)\b', chunk):
            return True
    return False


def compress_decl_block(blk, do_fold=True, do_chain=True, level=4):
    first_s = blk[0].strip()
    if blk[0].startswith("import "):
        return blk
    if TOP_BLOCK_START.match(first_s) or re.search(r'(?:^|\s)where\s*$', first_s):
        return ml.compact_blocks(blk, level=level)

    lines = list(blk)
    if do_fold and len(lines) > 1:
        folded = []
        depth = 0
        in_by = False
        in_where = False
        bstack = []
        for idx, l in enumerate(lines):
            s = l.strip()
            col = len(l) - len(l.lstrip(' '))
            next_col = (len(lines[idx + 1]) - len(lines[idx + 1].lstrip(' '))) if idx + 1 < len(lines) else 0
            can_join = False
            if folded and col > 0 and not in_where:
                prev = folded[-1]
                prev_s = prev.rstrip()
                prev_col = len(prev) - len(prev.lstrip(' '))
                prev_st = prev_s.strip()
                if (not CMD_NO_FOLD.match(prev_st)
                    and not START_LAYOUT_LINE.match(s)
                    and not END_BLOCK_KW.search(prev_s)):
                    if bstack and not bstack[-1]:
                        # Inside an unclosed bracket whose INNERMOST level has NO layout kw!
                        if not has_term_have_let(prev_s) or in_by:
                            can_join = True
                    elif not in_by and depth == 0 and col > prev_col and not has_term_have_let(prev_s) and not ml.has_inline_by(prev_s):
                        # Signature or term-mode continuation — allow ending with `by` or single-line `:= by ...`!
                        if next_col <= col or re.search(r'(?:^|\s)by\s*$', s):
                            can_join = True
                    elif in_by and depth == 0 and prev_col > 0 and col > prev_col and not ml.has_inline_by(prev_s):
                        # Wrapped continuation of a tactic inside `by`
                        if not re.search(r'\b(?:calc|match|with|where)\b', prev_s) and not prev_st.startswith(('·', '|')) and (next_col <= col):
                            can_join = True
            if can_join:
                folded[-1] = folded[-1].rstrip() + ' ' + s
            else:
                folded.append(l)

            depth, saw_by0 = scan_depth(s, depth)
            if saw_by0:
                in_by = True
            if re.search(r'(?:^|\s)where\s*$', s):
                in_where = True
            ml.update_bracket_stack(bstack, s)
        lines = folded

    if do_chain and len(lines) > 1:
        chained = []
        depth = 0
        in_by = False
        in_where = False
        for idx, l in enumerate(lines):
            s = l.strip()
            col = len(l) - len(l.lstrip(' '))
            next_col = (len(lines[idx + 1]) - len(lines[idx + 1].lstrip(' '))) if idx + 1 < len(lines) else 0
            joined = False
            if in_by and not in_where and chained and col > 0:
                prev = chained[-1]
                pcol = len(prev) - len(prev.lstrip(' '))
                ps = prev.strip()
                p_end_depth, _ = scan_depth(ps, 0)
                _, p_tail = last_semi_segment(ps)
                _, p_by0 = scan_depth(p_tail, 0)
                c_end_depth, _ = scan_depth(s, 0)
                if (col == pcol
                    and p_end_depth == 0
                    and (c_end_depth == 0 or (c_end_depth < 0 and depth + c_end_depth == 0))
                    and next_col <= col
                    and CHAIN_SAFE_START.match(p_tail)
                    and CHAIN_SAFE_START.match(s)
                    and not END_BLOCK_KW.search(p_tail)
                    and not END_BLOCK_KW.search(s)
                    and '·' not in p_tail and '·' not in s
                    and '|' not in p_tail and '|' not in s
                    and 'calc ' not in p_tail and 'match ' not in p_tail
                    and 'calc ' not in s and 'match ' not in s):
                    if not p_by0:
                        chained[-1] = prev.rstrip() + ';' + s
                        joined = True
                    else:
                        wrapped = wrap_trailing_by(ps)
                        if wrapped is not None:
                            chained[-1] = ' ' * pcol + wrapped + ';' + s
                            joined = True
            if not joined:
                chained.append(l)
                depth, saw_by0 = scan_depth(s, depth)
                if saw_by0 or re.search(r'(?:^|[\s(\[{⟨:=,;])by\s*$', s):
                    in_by = True
                if re.search(r'(?:^|\s)where\s*$', s):
                    in_where = True
            else:
                depth, _ = scan_depth(s, depth)

        # Collapse `... := by\n <single_line_tac>` -> `... := by <single_line_tac>`
        if (len(chained) == 2
            and re.search(r'(?::=|↦)\s*by\s*$', chained[0])
            and not chained[1].strip().startswith(('·', '|', 'calc', 'match'))
            and '·' not in chained[1]):
            chained = [chained[0].rstrip() + ' ' + chained[1].strip()]
        lines = chained

    out = ml.compact_blocks(lines, level=level)
    return [re.sub(r":=\s*by\s+(?:exact\s+)?rfl\s*$", ":=rfl", l) for l in out]


def ultra_compress_text(text, do_fold=True, do_chain=True, level=4):
    nc = rhmin.strip_comments(text)
    lines = [l.rstrip() for l in nc.splitlines() if l.strip()]
    # Remove empty `section\nend` and join `omit/set_option/open ... in` + standalone `@[...]` onto decl line
    PREFIX_JOIN = re.compile(r"^(?:(?:omit|include|set_option|open|attribute)\s+.*\bin|@\[[^\]]+\])$")
    cleaned = []
    i = 0
    while i < len(lines):
        if lines[i].strip() == 'section' and i + 1 < len(lines) and lines[i + 1].strip() == 'end':
            i += 2; continue
        if not lines[i][0].isspace() and PREFIX_JOIN.match(lines[i].strip()) and i + 1 < len(lines) and not lines[i + 1][0].isspace():
            lines[i + 1] = lines[i].strip() + ' ' + lines[i + 1].lstrip()
            i += 1; continue
        cleaned.append(lines[i]); i += 1
    lines = cleaned

    blocks, cur = [], []
    for l in lines:
        col = len(l) - len(l.lstrip(' '))
        if col == 0 and cur:
            blocks.append(cur); cur = []
        cur.append(l)
    if cur: blocks.append(cur)

    out = []
    for blk in blocks:
        out.extend(compress_decl_block(blk, do_fold=do_fold, do_chain=do_chain, level=level))
    return '\n'.join(out) + '\n'


def run_dir(in_src, out_src, fallback_path=None):
    fb = set()
    if fallback_path and os.path.exists(fallback_path):
        for l in open(fallback_path):
            parts = l.strip().split('\t')
            if len(parts) >= 2:
                fb.add(parts[1].split(' ')[0])
    if os.path.exists(out_src):
        shutil.rmtree(out_src)
    for f in rhmin.lean_files(in_src):
        rel = os.path.relpath(f, in_src)
        q = os.path.join(out_src, rel)
        os.makedirs(os.path.dirname(q), exist_ok=True)
        t = open(f, encoding='utf-8').read()
        if rel in FROZEN_FILES or rel in fb:
            open(q, 'w', encoding='utf-8').write(t)
        else:
            open(q, 'w', encoding='utf-8').write(ultra_compress_text(t, do_fold=True, do_chain=True, level=4))
    print(json.dumps(rhmin.stats(out_src)))


if __name__ == '__main__':
    run_dir(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)

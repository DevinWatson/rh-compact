#!/usr/bin/env python3
"""Analyze dead declarations, redundant imports, module consolidation, and minification savings."""
from __future__ import annotations

import argparse
import os
import re
import sys
import zlib
import lzma
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
import rhmin


def minify_safe(text: str, aggressive_ops: bool = False) -> str:
    uni_ops = "↦→↔≤≥≠∈∉⊆⊇∩∪∧∨∘•⊗⊕×≃≅≈≡≢∣∤"
    op_re_l = re.compile(r" +([" + uni_ops + r"])")
    op_re_r = re.compile(r"([" + uni_ops + r"]) +")
    nc = rhmin.strip_comments(text)
    lines = nc.splitlines()
    folded: list[str] = []
    depth = 0
    in_by = False
    for l in lines:
        s = l.strip()
        if not s:
            continue
        col = len(l) - len(l.lstrip(" "))
        if col == 0:
            in_by = False
        can_join = False
        if folded and col > 0:
            if depth > 0 and not s.startswith(("|", "·", "where", "with", "deriving", "end", "section", "namespace")):
                can_join = True
            elif not in_by and not s.startswith(
                ("|", "·", "where", "with", "deriving", "end", "section", "namespace",
                 "calc", "by", "have", "let", "obtain", "set", "show", "match", "if", "else")
            ):
                if not folded[-1].rstrip().endswith(("where", "with", "in", "by")):
                    can_join = True
        if can_join:
            folded[-1] = folded[-1].rstrip() + " " + s
        else:
            folded.append(l)
        if re.search(r"(?:^|\s)by(?:\s|$)", s):
            in_by = True
        in_str = False
        for k, ch in enumerate(s):
            if ch == '"' and (k == 0 or s[k - 1] != "\\"):
                in_str = not in_str
            if not in_str:
                if ch in "([{⟨":
                    depth += 1
                elif ch in ")]}⟩":
                    depth = max(0, depth - 1)
    out = []
    for l in folded:
        lead = len(l) - len(l.lstrip(" "))
        body = l[lead:]
        parts = re.split(r'("[^"]*")', body)
        for idx in range(0, len(parts), 2):
            p = parts[idx]
            p = re.sub(r"([(\[{⟨]) +", r"\1", p)
            p = re.sub(r" +([)\]}⟩,;])", r"\1", p)
            p = re.sub(r", +", ",", p)
            p = re.sub(r"; +", ";", p)
            if aggressive_ops:
                p = op_re_l.sub(r"\1", p)
                p = op_re_r.sub(r"\1", p)
                p = re.sub(r" +:= +", ":=", p)
                p = re.sub(r" += +", "=", p)
            p = re.sub(r"  +", " ", p)
            parts[idx] = p
        out.append(" " * ((lead + 1) // 2) + "".join(parts))
    return "\n".join(out) + "\n"


def main() -> None:
    repo_default = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    ap = argparse.ArgumentParser(description="Analyze reachability dump and source compression metrics.")
    ap.add_argument("--src", default=os.path.join(repo_default, "src"), help="Source directory to analyze")
    ap.add_argument("--dump", default="", help="Optional reachability_dump.tsv path for dead-span analysis")
    args = ap.parse_args()

    if args.dump and os.path.isfile(args.dump):
        C, D, M, R = rhmin.load_dump(args.dump)
        r = rhmin.compute(C, D, M, R)
        strict = r["strict"]
        strict_by_mod = defaultdict(list)
        for n in strict:
            if C[n]["l0"] > 0:
                strict_by_mod[C[n]["mod"]].append((C[n]["l0"], C[n]["l1"], n))
        dead_decls = []
        for n, c in C.items():
            if n in strict or c["l0"] == 0 or c["mod"] in ("Statements", "Main"):
                continue
            a, b = c["l0"], c["l1"]
            if any(not (b < x or a > y) for x, y, _ in strict_by_mod[c["mod"]]):
                continue
            p = rhmin.mod_path(args.src, c["mod"])
            if not os.path.isfile(p):
                continue
            lines = open(p, encoding="utf-8").read().splitlines()
            head = lines[a - 1].strip() if a - 1 < len(lines) else ""
            prev = lines[a - 2].strip() if a >= 2 else ""
            is_inst = "instance" in head or "Coe" in n or "inst" in n.split(".")[-1][:4]
            is_attr = prev.startswith("@[") or head.startswith("@[")
            dead_decls.append(
                dict(
                    name=n, mod=c["mod"], kind=c["kind"], l0=a, l1=b, nlines=b - a + 1,
                    is_inst=is_inst, is_attr=is_attr, head=head[:100], prev=prev[:60],
                )
            )
        seen_span = set()
        uniq_dead = []
        for d in sorted(dead_decls, key=lambda x: (x["mod"], x["l0"])):
            k = (d["mod"], d["l0"], d["l1"])
            if k not in seen_span:
                seen_span.add(k)
                uniq_dead.append(d)
        print(f"Unique non-overlapping strict-dead source spans: {len(uniq_dead)}, lines: {sum(d['nlines'] for d in uniq_dead)}")

    files = rhmin.lean_files(args.src)
    base_st = rhmin.stats(args.src)
    print(f"Baseline ({args.src}): {base_st['files']} files, {base_st['lines']:,d} lines, {base_st['bytes']:,d} bytes")
    for label, agg in [("Safe-Fold+Delim", False), ("Safe-Fold+Delim+Ops", True)]:
        tl = tb = 0
        buf = bytearray()
        for f in files:
            t = open(f, encoding="utf-8").read()
            m = t if os.path.basename(f) in ("Statements.lean", "Main.lean") else minify_safe(t, agg)
            b = m.encode("utf-8")
            tl += m.count("\n")
            tb += len(b)
            buf.extend(b)
        print(
            f"{label:22s}: {tl:6,d} lines, {tb:9,d} bytes, "
            f"gz={len(zlib.compress(bytes(buf), 9)):,d}, xz={len(lzma.compress(bytes(buf), preset=9)):,d}"
        )


if __name__ == "__main__":
    main()

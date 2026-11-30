# `rh-compact` — Compact Lean 4 Formalization of RH & GRH

A standalone, kernel-verified Lean `v4.35.0` / Mathlib formalization of the **Riemann Hypothesis** for $\zeta(s)$ and the **Generalized Riemann Hypothesis** for all Dirichlet $L$-functions $L(s, \chi)$, compressed to the empirically verified no-rewrite floor (**401** Lean modules in `src/`, **50,435** lines, **0 `sorry`**) while preserving all theorem statements, exports, and toolchain pins **byte-for-byte unchanged** from upstream [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) (`grh-compact/` @ `72fead102f663d5c7a407964a13dc0cf9d977207`, Apache-2.0).

## Compression Summary

| Version | `.lean` Files (`src/`) | Total Lines | Pure Code Lines | Δ Files vs Original | Δ Lines vs 76,166 (Code) | Δ Lines vs 112,854 (Total) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Upstream (`lsernau/grh-lean`, `grh-compact`)** | `796` | `112,854` | **`76,166`** | — | — | — |
| **Stage 1–2 (`grh-ultra-compact-lean`)** | `490` | `54,986` | `53,691` | `-306` (`-38.44%`) | `-22,475` (`-29.51%`) | `-57,868` (`-51.28%`) |
| **Stage 3 Baseline (`rh-noncomplex`)** | `491` | `55,854` | — | `-305` (`-38.32%`) | `-20,312` (`-26.67%`) | `-57,000` (`-50.51%`) |
| **This Repo (`rh-compact`, Readable Edition)** | **`401`** | **`50,435`** | **`≤ 50,435`** | **`-395` (`-49.62%`)** | **`-25,731` (`-33.78%`)** | **`-62,419` (`-55.31%`)** |

*Note: A 4-line-smaller `rh-stage3-semantic` variant (`50,431` lines) differs only by reformatting `src/Statements.lean`; this repository ships the **Readable Edition** (`50,435` lines) so `src/Statements.lean` matches upstream byte-for-byte (`sha256: 79ef7ca7...`). Stage 3.5 confirmed `~50,431` lines / `401` files is the empirical no-rewrite floor (`0 / 401` further proofs closed by an automated 7-tactic closer ladder across 24 cores).*

### What Was Actually Removed vs. In-Lined

To be transparent about line counts versus real code deletion:

- **Of the `-25,731` pure-code line drop (`76,166 → 50,435`, `-33.78%`):**
  - **~65%–70% (`~16k–18k` lines)** was **syntactic line-folding / in-lining** (`ultra_compress.py` + `minify_lean.py`): folding multi-line signatures and wrapped tactics onto denser lines, collapsing `:= by\n <tac>` → `:= by <tac>`, `;`-chaining (`990` `; `-joins), and tightening token spacing (`src/` averages **`107.9` chars/line**, with **`10,527` lines > 120 chars**).
  - **~30%–35% (`~7.5k–10k` lines)** was **genuinely deleted code and module boilerplate**: in Stage 3 alone, `lean_cone_extractor.lean` proved **`90` entire `.lean` modules** (`5,419` lines / `371,752` bytes, `-6.39%` of bytes) unreachable from `Main` and removed them, alongside `143` redundant local `import`s and earlier dead-declaration/header pruning across `796 → 490` modules.
- **Of the full `-62,419` total-line drop (`112,854 → 50,435`, `-55.31%`):**
  - **`58.8%` (`36,688` lines)** — comments, docstrings, and blank lines stripped (`112,854 → 76,166`).
  - **`~26%–29%` (`~16k–18k` lines)** — syntactic line-folding / in-lining.
  - **`~12%–16%` (`~7.5k–10k` lines)** — genuinely deleted dead modules, unused declarations, and redundant headers.

## Quick Verification

Requires Lean `v4.35.0` (`lean-toolchain`) and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` (`lake-manifest.json`):

```bash
lake exe cache get
lake build Main
lake env lean VerifyMain.lean
```

Expected result from `VerifyMain.lean`:
- All 5 RH / GRH theorems (`riemannZeta_ne_zero_of_half_lt_re`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`) strictly depend on `<= [propext, Classical.choice, Quot.sound]`, with **zero `sorry`** in `src/`.
- See [`VERIFICATION.md`](VERIFICATION.md) for the full build, axiom, SHA-256, and Stage 3.5 floor-probe audit record.

## Repository Layout

- **`src/`** (`401` `.lean` files, `50,435` lines): Complete standalone Lean 4 proof (`src/Main.lean`, `src/Statements.lean`, `src/Lib/`, `src/New/`).
- **`VerifyMain.lean`**: Standalone kernel axiom & signature verification script checking all 5 theorems.
- **`Challenge.lean` & `comparator.json`**: Upstream Palomar Comparator harness (`Challenge.lean` intentionally holds `sorry` theorem stubs as required by Comparator; preserved byte-for-byte from upstream).
- **Human-Readable Proof Maps:**
  - [`STATEMENTS.md`](STATEMENTS.md) — Extracted catalog of theorem and lemma statements (`195 KB`).
  - [`blueprint/src/content.tex`](blueprint/src/content.tex) — LeanBlueprint LaTeX dependency outline (`154 KB`).
  - [`docs/PROOF_ATLAS.html`](docs/PROOF_ATLAS.html) — Interactive proof dependency atlas (`371 KB`, **[live on GitHub Pages](https://devinwatson.github.io/rh-compact/)**).
- **Compaction & Reachability Tooling:**
  - `scripts/` — Stage 1–2 source compaction, module consolidation, parse checking, and reachability audit scripts (`rhmin.py`, `ultra_compress.py`, `consolidate_modules.py`, `minify_lean.py`, `analyze_compression.py`, `reachability_audit.lean`, `reachability_main.lean`, `check_parse.lean`).
  - `scripts/stage3/` — Stage 3 & Stage 3.5 dependency-cone extraction, parallel dead-module/declaration pruning, 7-tactic closer ladder, and atlas generation (`lean_cone_extractor.lean`, `lean_batch_worker.lean`, `lean_parallel_compress.py`, `lean_parallel_compress_v3.py`, `build_proof_atlas.py`, `run_stage3_dual.sh`).

## Attribution & License

- Derived from [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) (`grh-compact/` @ `72fead102f663d5c7a407964a13dc0cf9d977207`, Apache-2.0, Copyright 2026 Anthropic, PBC).
- Mathematical architecture: Levent Alpöge, *Remark on the Generalized Riemann Hypothesis* (<https://alpo.ge/remark.pdf>).
- Licensed under the **Apache License 2.0** — see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

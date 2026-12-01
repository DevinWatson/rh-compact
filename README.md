# `rh-compact` — Compact Lean 4 Formalization of RH & GRH

A standalone, kernel-verified Lean `v4.35.0` / Mathlib formalization of the **Riemann Hypothesis** for $\zeta(s)$ and the **Generalized Riemann Hypothesis** for all Dirichlet $L$-functions $L(s, \chi)$ (**401** Lean modules in `src/`, **50,435** lines / **50,425** pure code lines, **0 `sorry`**), preserving all theorem statements, top-level exports, Comparator configuration, and toolchain/Mathlib pins **byte-for-byte unchanged** from upstream [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) (`grh-compact/` @ `72fead102f663d5c7a407964a13dc0cf9d977207`, Apache-2.0).

> **Note on Readability:** Like upstream `grh-compact/`, the `.lean` source files in `src/` are compacted for size rather than human prose reading (for a commented `~300,000`-line exposition, see `grh/` in [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean)). To explore the architecture interactively, use the **[Live Proof Atlas & RH Spine Visualizer](https://devinwatson.github.io/rh-compact/)** (`docs/index.html`) and [`STATEMENTS.md`](STATEMENTS.md).

## Compaction Summary

| Edition | `.lean` Files (`src/`) | Total Lines | Pure Code Lines | Δ Files vs Upstream | Δ Code Lines vs 76,166 | Δ Total Lines vs 112,854 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Upstream (`lsernau/grh-lean`, `grh-compact`)** | `796` | `112,854` | **`76,166`** | — | — | — |
| **Stage 1–2 (`grh-ultra-compact-lean`)** | `490` | `54,986` | `53,691` | `-306` (`-38.44%`) | `-22,475` (`-29.51%`) | `-57,868` (`-51.28%`) |
| **This Repo (`rh-compact`, Statements-Preserved Compact Edition)** | **`401`** | **`50,435`** | **`50,425`** | **`-395` (`-49.62%`)** | **`-25,741` (`-33.80%`)** | **`-62,419` (`-55.31%`)** |

### What Was Removed vs. Syntactically Folded

- **Of the `-62,419` total-line reduction (`112,854 → 50,435`):**
  - **`36,688` lines** — comments, docstrings, and blank lines stripped (`112,854 → 76,166`; `src/` retains only the 9 blank lines and 1 attribution comment inside byte-for-byte frozen `src/Main.lean` and `src/Statements.lean`, plus inline Apache-2.0 modification notices on `import` line 1 of the 399 modified modules).
  - **`-25,741` pure-code lines (`76,166 → 50,425`):** combines genuine dead-code/boilerplate deletion (**90 unreachable `.lean` modules** removed via kernel dependency-cone extraction, single-consumer module consolidation from `796 → 490`, dead-declaration pruning, and redundant `import` elimination) with AST-preserving syntactic line-folding, `;`-chaining, and token-spacing tightening (`src/` averages **`100.9` Unicode chars/line** / `108.4` UTF-8 bytes/line, with **`10,613`** lines > 120 chars).

## Quick Verification

Requires Lean `v4.35.0` (`lean-toolchain`) and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` (`lake-manifest.json`):

```bash
lake exe cache get
lake build Main
lake env lean VerifyMain.lean
```

Expected result from `VerifyMain.lean`:
- All 5 RH / GRH theorems (`riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`) strictly depend on `<= [propext, Classical.choice, Quot.sound]`, with **zero `sorry`** in `src/`.
- See [`VERIFICATION.md`](VERIFICATION.md) for the verbatim `VerifyMain.lean` output, SHA-256 verification table, and dependency-cone audit record.

## Repository Layout

- **`src/`** (`401` `.lean` files, `50,435` lines): Complete standalone Lean 4 proof (`src/Main.lean`, `src/Statements.lean`, `src/Lib/`, `src/New/`).
- **`VerifyMain.lean`**: Standalone kernel axiom & expanded-signature verification gate checking all 5 headline theorems.
- **`Challenge.lean` & `comparator.json`**: Upstream Palomar Comparator harness (`Challenge.lean` intentionally holds `sorry` theorem stubs as required by Comparator; both files preserved byte-for-byte from upstream, while `lakefile.toml` adds `"-j1"` to `moreLeanArgs` for multi-core build stability).
- **Proof Maps & Statement Catalogs (100% synchronized across all `401` modules):**
  - [`docs/index.html`](docs/index.html) — Scholarly structural atlas & 5-mode Three.js WebGL / 60fps motion / WebAudio visual lab (3D deductive proof cone, Holten radial edge bundling, 6-stage alluvial constant-flow Sankey, 3D $\zeta(s)$ critical strip + Alpöge barrier simulator, and a 9-movement non-symbolic audio-visual sensory proof transmission), 37×37 pillar constant-flow matrix, endgame deduction explorer, and 401-module statement directory (`5767 KB`, **[live on GitHub Pages](https://devinwatson.github.io/rh-compact/)**; `docs/PROOF_ATLAS.html` redirects to `docs/index.html`).
  - [`STATEMENTS.md`](STATEMENTS.md) — Extracted catalog of delaborated Lean theorem, lemma, definition, and structure signatures across all `401` modules (`836 KB`).
  - [`blueprint/src/content.tex`](blueprint/src/content.tex) — Auto-generated module-level LaTeX dependency outline with `\lean{}` tags keyed to real kernel constants (`663 KB`).
- **Compaction & Reachability Tooling (Repo-Agnostic, Including `AxiomMath/CFSG`):**
  - [`docs/COMPRESSION_GUIDE.md`](docs/COMPRESSION_GUIDE.md) — Architecture, performance optimizations, and step-by-step guide for running the compaction & cone-extraction suite on arbitrary Lean `v4.35.0` repositories (including `AxiomMath/CFSG` under `requiresModuleSystem = true`).
  - `scripts/` — Stage 1–2 source compaction, module consolidation, AST parse checking, and reachability audit scripts (`rhmin.py`, `ultra_compress.py`, `consolidate_modules.py`, `minify_lean.py`, `analyze_compression.py`, `reachability_audit.lean`, `reachability_main.lean`, `check_parse.lean`).
  - `scripts/stage3/` — Local `.olean`/`.olean.private` cone extraction, `MetaM` kernel telemetry & signature delaboration, 1-pass `lean --json` speculative tactic golfing, scholarly atlas generation, and automated audit verification (`lean_cone_extractor.lean`, `dump_rich_telemetry.lean`, `compress_fallback_files.py`, `lean_parallel_compress.py`, `lean_parallel_compress_v3.py`, `build_proof_atlas.py`, `build_interactive_atlas.py`, `generate_docs_and_audit.py`, `adversarial_self_check.py`, `run_cloud_remediation.sh`).

## Attribution & License

- Derived from [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean) (`grh-compact/` @ `72fead102f663d5c7a407964a13dc0cf9d977207`, Apache-2.0, Copyright 2026 Anthropic, PBC).
- Mathematical architecture: Levent Alpöge, *Remark on the Generalized Riemann Hypothesis* (<https://alpo.ge/remark.pdf>).
- Adapts declarations from [Mathlib](https://github.com/leanprover-community/mathlib4) (Apache-2.0, Copyright the Mathlib authors) — see [`LICENSE`](LICENSE), [`NOTICE`](NOTICE), and [`ATTRIBUTION.md`](ATTRIBUTION.md).

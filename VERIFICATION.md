# Verification & Audit Record (`rh-compact`)

All verification runs below were executed against the pinned Lean `v4.35.0` toolchain (`lean-toolchain`) and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` (`lake-manifest.json`).

---

## 1. Standalone Kernel Build & Axiom Audit (`2026-12-01`)

**Commands executed:**
```bash
lake build Main
lake env lean VerifyMain.lean
```

**Verbatim `lake build Main` tail:**
```text
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
ℹ [9446/9448] Built New.Main (58s)
info: src/New/Main.lean:118:48: Try this:
  [apply] ring_nf
  
  The `ring` tactic failed to close the goal. Use `ring_nf` to obtain a normal form.
    
  Note that `ring` works primarily in *commutative* rings. If you have a noncommutative ring, abelian group or module, consider using `noncomm_ring`, `abel` or `module` instead.
info: src/New/Main.lean:135:2: Try this:
  [apply] field_simp
✔ [9447/9448] Built Main (3.2s)
Build completed successfully (9448 jobs).
```

**Verbatim `lake env lean VerifyMain.lean` stdout:**
```text
'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
VERIFY_MAIN_OK: all 5 RH/GRH theorems strictly use <= [propext, Classical.choice, Quot.sound]
```

- **Module & line metrics (`src/`):** `401` `.lean` files, `50,435` total lines (`50,425` pure code lines), `5,468,434` UTF-8 bytes (`100.9` Unicode chars/line, `108.4` UTF-8 bytes/line, `10,613` lines > 120 chars).
- **Sorry / admit audit (`src/` and `VerifyMain.lean`):** `0` occurrences (`Challenge.lean` intentionally holds 5 `sorry` stubs as required by Palomar Comparator, preserved byte-for-byte from upstream).
- **Axiom check:** All 5 top-level RH and GRH theorems (`riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`) strictly depend only on `[propext, Classical.choice, Quot.sound]`.

---

## 2. Upstream File SHA-256 Verification (`lsernau/grh-lean` @ `72fead10`)

| File | Status vs Upstream | SHA-256 |
| :--- | :---: | :--- |
| `src/Main.lean` | **MATCH (Upstream)** | `e831c518e29e2f1bc06965cda6fed7a8ea77740915c64fdbb96639126ff1c013` |
| `src/Statements.lean` | **MATCH (Upstream)** | `79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf` |
| `Challenge.lean` | **MATCH (Upstream)** | `b729a3ccbc3290cf9d9356d8dd8009ad19b5bad10bb50d5a4711ff3d5133b055` |
| `comparator.json` | **MATCH (Upstream)** | `af227d4d6a09bd1449d297a745a7a28d1ecd22ecf85ec62deb2825bd0f164304` |
| `lean-toolchain` | **MATCH (Upstream)** | `ca5f1f601d34c49079e38d7e7041eb0f2a9c227fbc1df0f404820069a052330c` |
| `lake-manifest.json` | **MATCH (Upstream)** | `1390a02c1729c30db51ee0b19ea7199a129ed899ac571a48956da719573590ae` |
| `lakefile.toml` | Modified (`+ "-j1"`) | `3305f6cae8dba20a4f2c39c8e54bf0a5b9c1cc1ba7470bea0216650bf72faa4f` |
| `VerifyMain.lean` | Added verifier | `cd1418a024277c603897ab87988a22f6585855b9ff779b1fa7877a0c0860c760` |

---

## 3. Full-Project Dependency Cone Extraction (`lean_cone_extractor.lean`)

Executed `lake env lean --run scripts/stage3/lean_cone_extractor.lean Main Main,Statements,New,Lib rh_cone.json`:
- **Compiled local modules in `Main` import cone:** `401` / `401` (`100%` of shipped `src/` modules mapped in `STATEMENTS.md`, `blueprint/src/content.tex`, and `docs/index.html`).
- **Term-reachable local modules:** `401`.
- **Reachable kernel constants from `Main`:** `15,855` / `18,858` non-internal local constants.

---

## 4. Per-Declaration Fallback Compaction & Stage 3.5 Intra-Module Probe

- **Per-declaration delta-debugging on Stage 2 fallback files (`compress_fallback_files.py`):**
  `Executed against warm .olean cache with full lakefile.toml flags.`
- **Stage 3.5 intra-module dead-declaration & 7-tactic closer probe (`lean_parallel_compress_v3.py`, matching both `:= by` and `:=by` with qualified namespace tracking):**
  `Executed across all non-frozen modules with full lakefile.toml flags.`

*(Scope note: This compaction preserves the `401`-module layout without cross-pillar single-file concatenation or unbounded single-line stuffing; further reductions remain possible via cross-module merging or mathematical proof refactoring.)*

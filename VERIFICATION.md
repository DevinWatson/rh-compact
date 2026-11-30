# Verification & Audit Record (`rh-compact`)

All verification runs below were executed on cloud Linux (`gcp-math-worker-2`, `c3-highmem-44`, 44 vCPU / 352 GB RAM) using the pinned Lean `v4.35.0` toolchain and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

---

## 1. Stage 3 Standalone Build & Axiom Audit (Job `#1208`, `2026-11-30`)

**Commands executed:**
```bash
lake build Main
lake env lean VerifyMain.lean
```

**Observed output:**
```text
=== VERIFYING EDITION: READABLE_EDITION (/mnt/math/work/rh-readable-lean) ===
Build completed successfully (9448 jobs).
'riemannZeta_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
VERIFY_MAIN_OK: all 5 RH/GRH theorems strictly use <= [propext, Classical.choice, Quot.sound]
METRICS_READABLE_EDITION: files=401 lines=50435 bytes=5444095 sorry_grep=0
RH_STAGE3_DUAL_VERIFICATION_COMPLETE_OK
```

- **Proof build:** `9,448 / 9,448` Lake build jobs succeeded with exit code `0`.
- **Sorry / admit audit (`src/` and `VerifyMain.lean`):** `0` occurrences. *(Note: `Challenge.lean` intentionally contains 5 `sorry` stubs as the statement-only challenge file for Palomar Comparator, preserved byte-for-byte from upstream.)*
- **Axiom check:** All 5 top-level RH and GRH theorems strictly use only the standard Lean axioms `[propext, Classical.choice, Quot.sound]`.

---

## 2. Frozen Upstream File SHA-256 Verification

Verified byte-for-byte match against the upstream baseline (`MATCH` on every frozen file):

| File | Status vs Upstream | SHA-256 |
| :--- | :---: | :--- |
| `src/Main.lean` | **MATCH** | `e831c518e29e2f1bc06965cda6fed7a8ea77740915c64fdbb96639126ff1c013` |
| `src/Statements.lean` | **MATCH** | `79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf` |
| `Challenge.lean` | **MATCH** | `b729a3ccbc3290cf9d9356d8dd8009ad19b5bad10bb50d5a4711ff3d5133b055` |
| `lean-toolchain` | **MATCH** | `ca5f1f601d34c49079e38d7e7041eb0f2a9c227fbc1df0f404820069a052330c` |
| `VerifyMain.lean` | Added verifier | `3f01d20f5380d7d705463469e15cd2c3866fbcd7ba64db95f8682eb40b4f9751` |

---

## 3. Dependency Cone Extraction (`lean_cone_extractor.lean`, Job `#1200`)

Executed `lake env lean --run scripts/stage3/lean_cone_extractor.lean Main Main,New,Lib rh_cone.json` against the pre-Stage-3 repository:
- **Reachable declarations from `Main`:** `15,851 / 18,854` live declarations (`3,003` unreferenced declarations across `378` live modules).
- **Whole-module pruning (Stage 3):** Removed **90** unreachable `.lean` modules (`491 → 401` files in `src/`, `-5,419` lines from `55,854 → 50,435`).

---

## 4. Stage 3.5 Empirical No-Rewrite Floor Probe (Job `#1209`, `2026-11-30`)

To test whether `~50,431`–`50,435` lines could be reduced further without mathematically rewriting proofs, `scripts/stage3/lean_parallel_compress_v3.py` was run across all **401** live files on **24 cores** (`2,184.9s` wall-clock):

1. **7-Tactic Single-Closer Golfing Ladder** (`by grind`, `by aesop`, `by simp_all`, `by omega`, `by ring`, `by linarith`, `by positivity`):
   - Result: **`golfed_proofs = 0 / 401`** — zero remaining multi-line proofs could be collapsed to a single closer without breaking elaboration/type-checking.
2. **Attribute-Safe Dead-Declaration Pruning** (filtering out `@[simp]`, `@[instance]`, `@[ext]`, `@[coe]`, etc.):
   - Result: Even the single remaining non-attributed dead-declaration candidate (`CharacterDefs.lean`, 1 line) broke downstream module `SplittingCharOnU1` (indirect typeclass/elaboration dependency) and was reverted.

**Conclusion:** **`401` files / `50,435` lines** (or `50,431` lines without preserving `src/Statements.lean` formatting) is empirically the **no-rewrite compression floor** for this formalization. Any further reduction requires genuine mathematical refactoring or proof rewriting.

# rh-compact — Formalization of the Generalized Riemann Hypothesis — Module & Statement Catalog

- **Root Module:** `Main`
- **Compiled Modules in `Main` Import Cone:** `401` / `401`
- **Delaborated Mathematical Declarations:** `10,265`
- **Reachable Kernel Constants in `Main` Cone:** `11,487`

## Pillar Overview

| Pillar | Modules | Mathematical Declarations | Reachable Kernel Constants |
|---|---:|---:|---:|
| `Lib.Adelic` | 42 | 926 | 1264 |
| `Lib.Analytic` | 2 | 41 | 61 |
| `Lib.CM` | 7 | 185 | 298 |
| `Lib.ClassField` | 36 | 741 | 1003 |
| `Lib.Cohomology` | 16 | 804 | 8 |
| `Lib.Cyclotomic` | 2 | 39 | 63 |
| `Lib.DiscreteSeries` | 25 | 731 | 975 |
| `Lib.GLn` | 6 | 133 | 151 |
| `Lib.GaloisRep` | 17 | 187 | 296 |
| `Lib.General` | 51 | 1009 | 1003 |
| `Lib.LocalGL` | 10 | 259 | 371 |
| `Lib.PadicComparison` | 7 | 218 | 1 |
| `Lib.PadicHodge` | 17 | 507 | 717 |
| `Lib.Shimura` | 27 | 519 | 167 |
| `Lib.SiegelWeil` | 9 | 167 | 248 |
| `Lib.Weil` | 41 | 1097 | 1339 |
| `Main` | 1 | 5 | 5 |
| `New.Columns` | 4 | 116 | 159 |
| `New.Core` | 1 | 9 | 10 |
| `New.Curve` | 2 | 51 | 66 |
| `New.Data` | 1 | 211 | 309 |
| `New.DiscreteSeries` | 2 | 52 | 79 |
| `New.Endgame` | 1 | 30 | 37 |
| `New.Exchange` | 8 | 232 | 339 |
| `New.Filling` | 18 | 554 | 756 |
| `New.Forms` | 1 | 19 | 23 |
| `New.Lift` | 4 | 140 | 0 |
| `New.Main` | 1 | 11 | 24 |
| `New.Patching` | 1 | 8 | 17 |
| `New.RealPlace` | 8 | 278 | 375 |
| `New.Rows` | 10 | 241 | 309 |
| `New.Seesaw` | 9 | 360 | 461 |
| `New.Selmer` | 8 | 217 | 319 |
| `New.SiegelWeil` | 1 | 7 | 11 |
| `New.Trace` | 3 | 65 | 88 |
| `New.TwistedHecke` | 1 | 92 | 131 |
| `Statements` | 1 | 4 | 4 |

## Lib.Adelic

### `Lib.Adelic.Adeles.AdditiveCharBasic` (`src/Lib/Adelic/Adeles/AdditiveCharBasic.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.General.NumberTheory.Embeddings`
- **Declarations:** `11` theorems/lemmas, `0` definitions/inductives (`17` reachable kernel constants)
```lean
theorem isOfFinOrder_ψf.{u_1} {E : Type u_1} [Field E] [NumberField E] (x : 𝔸f E) : IsOfFinOrder ↑((ψf E) x) -- L6
theorem continuous_ψf.{u_1} {E : Type u_1} [Field E] [NumberField E] : Continuous ⇑(ψf E) -- L7
theorem continuous_stdAddChar.{u_1} {E : Type u_1} [Field E] [NumberField E] : Continuous ⇑(stdAddChar E) -- L8
theorem forall_ψf_mul_eq_one.{u_1} {E : Type u_1} [Field E] [NumberField E] {x : 𝔸f E} : (∀ u ∈ Ô E, (ψf E) (u * x) = 1) ↔ ∀ d ∈ differentIdeal ℤ (NumberField.RingOfIntegers E), (algebraMap E (𝔸f E)) ↑d * x ∈ Ô E -- L9
theorem ψf_star.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (x : 𝔸f E) : (ψf E) x = (ψf E) (star x) -- L12
theorem abs_norm_eq_prod_norm_sq.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsTotallyComplex E] [PlaceEmbedding E] (x : E) : |↑((Algebra.norm ℚ) x)| = ∏ v, ‖(Φ v) x‖ ^ 2 -- L14
-- ... (+5 additional declarations in src/Lib/Adelic/Adeles/AdditiveCharBasic.lean)
```

### `Lib.Adelic.Adeles.AdditiveCharDefs` (`src/Lib/Adelic/Adeles/AdditiveCharDefs.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.Groups.ValuationPair`
- **Declarations:** `7` theorems/lemmas, `3` definitions/inductives (`27` reachable kernel constants)
```lean
def volÔ.{u_1} (E : Type u_1) [Field E] [NumberField E] : NNReal -- L7
def ψf.{u_1} (E : Type u_1) [Field E] [NumberField E] : AddChar (𝔸f E) Circle -- L8
def stdAddChar.{u_1} (E : Type u_1) [Field E] [NumberField E] : AddChar (𝔸 E) Circle -- L9
theorem fourierChar_eq_one {t : ℝ} : Real.fourierChar t = 1 ↔ ∃ n, t = ↑n -- L6
theorem volume_LocInt.{u_1} {E : Type u_1} [Field E] [NumberField E] (w : FinPlace E) : MeasureTheory.volume ↑(LocInt w) = 1 -- L15
theorem volÔ_ne_zero.{u_1} {E : Type u_1} [Field E] [NumberField E] : volÔ E ≠ 0 -- L16
theorem volume_Ô.{u_1} {E : Type u_1} [Field E] [NumberField E] : MeasureTheory.volume ↑(Ô E) = ↑(volÔ E) -- L19
theorem ψf_eq.{u_1} {E : Type u_1} [Field E] [NumberField E] (a : E) : (ψf E) ((algebraMap E (𝔸f E)) a) = Real.fourierChar ↑((Algebra.trace ℚ E) a) -- L20
-- ... (+2 additional declarations in src/Lib/Adelic/Adeles/AdditiveCharDefs.lean)
```

### `Lib.Adelic.Adeles.AdeleIdempotent` (`src/Lib/Adelic/Adeles/AdeleIdempotent.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.CoprimeValuation`, `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `41` theorems/lemmas, `1` definitions/inductives (`57` reachable kernel constants)
```lean
def idem.{u_1} {E : Type u_1} [Field E] [NumberField E] (S : Set (FinPlace E)) : 𝔸f E -- L64
theorem residue_eq_iff_valuation_sub_lt_one.{u_2, u_3} {F : Type u_2} {Γ : Type u_3} [Field F] [LinearOrderedCommGroupWithZero Γ] {v : Valuation F Γ} {a b : ↥v.valuationSubring} : (IsLocalRing.residue ↥v.valuationSubring) a = (IsLocalRing.residue ↥v.valuationSubring) b ↔ v (↑a - ↑b) < 1 -- L8
theorem algebraMap_ResField_eq_zero.{u_1} {E : Type u_1} [Field E] [NumberField E] {w : FinPlace E} {x : NumberField.RingOfIntegers E} : (algebraMap (NumberField.RingOfIntegers E) (ResField w)) x = 0 ↔ x ∈ w.asIdeal -- L9
theorem isOpen_v_lt.{u_1} {E : Type u_1} [Field E] [NumberField E] (w : FinPlace E) (γ : WithZero (Multiplicative ℤ)) : IsOpen {x | Valued.v x < γ} -- L10
theorem algebraMap_ResField_surjective.{u_1} {E : Type u_1} [Field E] [NumberField E] (w : FinPlace E) : Function.Surjective ⇑(algebraMap (NumberField.RingOfIntegers E) (ResField w)) -- L12
theorem card_ResField.{u_1} {E : Type u_1} [Field E] [NumberField E] (w : FinPlace E) : Nat.card (ResField w) = w.q -- L13
theorem compactSpace_LocInt.{u_1} {E : Type u_1} [Field E] [NumberField E] (w : FinPlace E) : CompactSpace ↥(LocInt w) -- L16
-- ... (+35 additional declarations in src/Lib/Adelic/Adeles/AdeleIdempotent.lean)
```

### `Lib.Adelic.Adeles.AdeleSelfDual` (`src/Lib/Adelic/Adeles/AdeleSelfDual.lean`)
- **Imports (1):** `Lib.Adelic.Adeles.AdditiveCharBasic`
- **Declarations:** `4` theorems/lemmas, `0` definitions/inductives (`4` reachable kernel constants)
```lean
theorem ψf_half.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (x : 𝔸f E) : (ψf E) ((algebraMap E (𝔸f E)) 2⁻¹ * (x + star x)) = (ψf E) x -- L7
theorem stdAddChar_half.{u_1} {E : Type u_1} [Field E] [CMType E] (x : 𝔸 E) : (stdAddChar E) (toAdele 2⁻¹ * (x + star x)) = (stdAddChar E) x -- L8
theorem isDualFamily_ratAdeles.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsTotallyComplex E] [PlaceEmbedding E] : IsDualFamily (ratAdeles E) fun x1 x2 ↦ ↑((stdAddChar E) (toAdele x1 * x2)) -- L10
theorem isDualFamily_ratMatrices.{u_1, u_2, u_3} {E : Type u_1} {m : Type u_2} {n : Type u_3} [Field E] [NumberField E] [NumberField.IsTotallyComplex E] [PlaceEmbedding E] [Fintype m] [Fintype n] : IsDualFamily (ratMatrices E m n) fun x1 x2 ↦ ↑((stdAddChar E) (x1.map ⇑toAdele * x2).trace) -- L11
```

### `Lib.Adelic.Adeles.AdelicModulus` (`src/Lib/Adelic/Adeles/AdelicModulus.lean`)
- **Imports (5):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.Adelic.Unitary.SpaceGram`, `Lib.ClassField.HeckeL.EulerProduct`, `Lib.General.Algebra.GeneralisedIndex`, `Lib.Weil.DualPair.Kronecker`
- **Declarations:** `18` theorems/lemmas, `2` definitions/inductives (`21` reachable kernel constants)
```lean
def ideleAbs.{u_1} {E : Type u_1} [Field E] [NumberField E] : (𝔸 E)ˣ →* ℝ -- L37
def finIdeleAbs.{u_1} {E : Type u_1} [Field E] [NumberField E] : (𝔸f E)ˣ →* ℝ -- L53
theorem isSplit_of_q_prime.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] [StablyUnram E] {w : FinPlace E} (h : Nat.Prime w.q) : w.IsSplit -- L31
theorem ideleAbs_pos.{u_1} {E : Type u_1} [Field E] [NumberField E] {x : (𝔸 E)ˣ} : 0 < ideleAbs x -- L39
theorem ideleAbs_eq_prod_of_v_eq_one.{u_1} {E : Type u_1} [Field E] [NumberField E] {x : (𝔸 E)ˣ} : (∀ (w : IsDedekindDomain.HeightOneSpectrum (NumberField.RingOfIntegers E)), Valued.v ((↑x).2 w) = 1) → ideleAbs x = ∏ w, ‖(↑x).1 w‖ ^ 2 -- L40
theorem continuous_ideleAbs.{u_1} {E : Type u_1} [Field E] [NumberField E] : Continuous ⇑ideleAbs -- L41
theorem ideleAbs_toAdele.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsTotallyComplex E] [PlaceEmbedding E] (x : Eˣ) : ideleAbs ((Units.map ↑toAdele) x) = 1 -- L42
theorem ideleAbs_star.{u_1} {E : Type u_1} [Field E] [NumberField E] {x : (𝔸 E)ˣ} [NumberField.IsCMField E] : ideleAbs (star x) = ideleAbs x -- L43
-- ... (+12 additional declarations in src/Lib/Adelic/Adeles/AdelicModulus.lean)
```

### `Lib.Adelic.Adeles.CoprimeValuation` (`src/Lib/Adelic/Adeles/CoprimeValuation.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `36` theorems/lemmas, `25` definitions/inductives (`79` reachable kernel constants)
```lean
inductive PlaceEmbedding.{u_1} (E : Type u_1) [Field E] : Type u_1 -- L4
def PlaceEmbedding.Φ.{u_1} {E : Type u_1} {inst✝ : Field E} [self : PlaceEmbedding E] : NumberField.InfinitePlace E → E →+* ℂ -- L5
def CMType.toPlaceEmbedding.{u_1} {E : Type u_1} {inst✝ : Field E} [self : CMType E] : PlaceEmbedding E -- L10
inductive CMType.{u_1} (E : Type u_1) [Field E] : Type u_1 -- L10
theorem PlaceEmbedding.mk_Φ.{u_1} {E : Type u_1} {inst✝ : Field E} [self : PlaceEmbedding E] (w : NumberField.InfinitePlace E) : NumberField.InfinitePlace.mk (Φ w) = w -- L6
theorem CMType.toIsCMField.{u_1} {E : Type u_1} {inst✝ : Field E} [self : CMType E] : NumberField.IsCMField E -- L10
theorem CMType.toNumberField.{u_1} {E : Type u_1} {inst✝ : Field E} [self : CMType E] : NumberField E -- L10
theorem toAdele_apply_snd.{u_1} {E : Type u_1} [Field E] [NumberField E] [PlaceEmbedding E] (x : E) : (toAdele x).2 = (algebraMap E (𝔸f E)) x -- L15
-- ... (+53 additional declarations in src/Lib/Adelic/Adeles/CoprimeValuation.lean)
```

### `Lib.Adelic.Adeles.ExtensionByZero` (`src/Lib/Adelic/Adeles/ExtensionByZero.lean`)
- **Imports (2):** `Lib.General.NumberTheory.LocalProduct`, `Lib.Weil.MixedModel.AdelicSum`
- **Declarations:** `5` theorems/lemmas, `2` definitions/inductives (`7` reachable kernel constants)
```lean
def evalPlaces {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) : 𝔸f E →+* LocProd P -- L6
def adeleOfLocal {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) : LocProd P →ₙ+* 𝔸f E -- L7
theorem evalPlaces_apply {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) (x : 𝔸f E) (b : ↥P) : (evalPlaces P) x b = x ↑b -- L6
theorem continuous_adeleOfLocal {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) : Continuous ⇑(adeleOfLocal P) -- L8
theorem continuous_evalPlaces {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) : Continuous ⇑(evalPlaces P) -- L9
theorem evalPlaces_adeleOfLocal {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) (x : LocProd P) : (evalPlaces P) ((adeleOfLocal P) x) = x -- L10
theorem adeleOfLocal_evalPlaces {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) (x : 𝔸f E) : (adeleOfLocal P) ((evalPlaces P) x) = idem ↑P * x -- L11
```

### `Lib.Adelic.Adeles.FinitePlaceDensity` (`src/Lib/Adelic/Adeles/FinitePlaceDensity.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.ExtensionByZero`, `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.SiegelWeil.Mass.TorusMajorant`
- **Declarations:** `36` theorems/lemmas, `9` definitions/inductives (`60` reachable kernel constants)
```lean
def integralOff {E : Type} [Field E] [NumberField E] (S : Finset (FinPlace E)) : Subring (𝔸f E) -- L9
def ratToPlaces {E : Type} [Field E] [NumberField E] (S : Finset (FinPlace E)) : E →+* LocProd S -- L10
def Filling.ratIntegralOff {E : Type} [Field E] [NumberField E] (S : Finset (FinPlace E)) : Subring E -- L11
def Finset.StarStable {E : Type} [Field E] [NumberField E] (S : Finset (FinPlace E)) [NumberField.IsCMField E] : Prop -- L34
theorem mem_integralOff {E : Type} [Field E] [NumberField E] (S : Finset (FinPlace E)) {x : 𝔸f E} : x ∈ integralOff S ↔ ∀ w ∉ S, Valued.v (x w) ≤ 1 -- L12
theorem isOpen_integralOff {E : Type} [Field E] [NumberField E] (S : Finset (FinPlace E)) : IsOpen ↑(integralOff S) -- L13
theorem adeleOfLocal_mem_integralOff {E : Type} [Field E] [NumberField E] (S : Finset (FinPlace E)) (x : LocProd S) : (adeleOfLocal S) x ∈ integralOff S -- L15
theorem adeleOfLocal_evalPlaces_mul {E : Type} [Field E] [NumberField E] (S : Finset (FinPlace E)) (a : LocProd S) (b : 𝔸f E) : (adeleOfLocal S) ((evalPlaces S) b * a) = b * (adeleOfLocal S) a -- L16
-- ... (+37 additional declarations in src/Lib/Adelic/Adeles/FinitePlaceDensity.lean)
```

### `Lib.Adelic.Adeles.IdeleHilbert90` (`src/Lib/Adelic/Adeles/IdeleHilbert90.lean`)
- **Imports (1):** `Lib.GaloisRep.Hilbert90.TameDescent`
- **Declarations:** `14` theorems/lemmas, `5` definitions/inductives (`26` reachable kernel constants)
```lean
def letterMinor.{u_1, u_2, u_3, u_4} {Φ : Type u_1} {l : Type u_2} {n : Type u_3} {n' : Type u_4} [Fintype l] (τ : Φ) (i : l → n') (j : l → n) : MvPolynomial (Φ × n' × n) ℂ -- L5
def trivialHecke (q m : ℕ) (X : ℂ) : ℂ -- L7
def heckePolyCoeff.{u_1, u_2} {n : Type u_1} {k : Type u_2} [Field k] (X : ℂ) (U : Submodule k (n → k)) : ℂ -- L8
def adeleAlgebra.{u_1, u_2} {K : Type u_1} {L : Type u_2} [Field K] [NumberField K] [Field L] [NumberField L] [Algebra K L] : Algebra (𝔸f K) (𝔸f L) -- L31
theorem q_binomial_submodule.{u_1, u_2} (n : Type u_1) (k : Type u_2) [Finite n] [Field k] [Finite k] (W : Submodule k (n → k)) (X : ℂ) : ∑ U with U ≤ W, heckePolyCoeff X U = trivialHecke (Nat.card k) (Module.finrank k (SubmoduleElem W)) X -- L9
theorem adeleMap_adeleMap.{u_1, u_2, u_3} {K : Type u_2} {L : Type u_1} {M : Type u_3} [Field K] [NumberField K] [Field L] [Field M] [NumberField M] (g : L →+* M) (f : K →+* L) [NumberField L] (x : 𝔸f K) : (adeleMap g) ((adeleMap f) x) = (adeleMap (g.comp f)) x -- L20
theorem adeleMap_id.{u_1} {K : Type u_1} [Field K] [NumberField K] (x : 𝔸f K) : (adeleMap (RingHom.id K)) x = x -- L21
theorem FinPlace.comap_surjective.{u_1, u_2} {K : Type u_2} {L : Type u_1} [Field K] [Field L] (f : K →+* L) : Function.Surjective (FinPlace.comap f) -- L23
-- ... (+11 additional declarations in src/Lib/Adelic/Adeles/IdeleHilbert90.lean)
```

### `Lib.Adelic.Adeles.LocalComponents` (`src/Lib/Adelic/Adeles/LocalComponents.lean`)
- **Imports (1):** `Lib.Adelic.Unitary.SpaceDefs`
- **Declarations:** `31` theorems/lemmas, `4` definitions/inductives (`36` reachable kernel constants)
```lean
def Set.conjClosure.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (S : Set (FinPlace E)) : Set (FinPlace E) -- L12
def Set.IsConjDisjoint.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (S : Set (FinPlace E)) : Prop -- L14
def Gf.componentOn.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] (n : Type u_2) [Fintype n] [NumberField.IsCMField E] (S : Set (FinPlace E)) : Gf E n →* Gf E n -- L35
def atSplits.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] [NumberField.IsCMField E] {S : Finset (FinPlace E)} (hS : ∀ w ∈ S, star w ∉ S) : ((i : ↥S) → GL n (LocField ↑i)) →* Gf E n -- L52
theorem exists_congruenceGL_subset.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] {s : Set (GL n (𝔸f E))} (h : s ∈ nhds 1) : ∃ M, M ≠ 0 ∧ ∀ g ∈ congruenceGL (↥(Ô E) ∙ ↑M) id, g ∈ s -- L5
theorem map_evalAt_cutGL.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] (w : FinPlace E) (S : Set (FinPlace E)) [Decidable (w ∈ S)] (g : GL n (𝔸f E)) : (Matrix.GeneralLinearGroup.map (evalAt w)) ((cutGL ⋯) g) = if w ∈ S then (Matrix.GeneralLinearGroup.map (evalAt w)) g else 1 -- L7
theorem mem_intGL_Ô.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] {g : GL n (𝔸f E)} : g ∈ intGL n (Ô E) ↔ ∀ (w : FinPlace E), (Matrix.GeneralLinearGroup.map (evalAt w)) g ∈ Kw n w -- L8
theorem isOpen_Kw.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] (w : FinPlace E) : (Kw n w).IsOpen -- L9
-- ... (+27 additional declarations in src/Lib/Adelic/Adeles/LocalComponents.lean)
```

### `Lib.Adelic.Adeles.MatrixApprox` (`src/Lib/Adelic/Adeles/MatrixApprox.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.AdeleSelfDual`, `Lib.Adelic.Adeles.IdeleHilbert90`
- **Declarations:** `2` theorems/lemmas, `1` definitions/inductives (`5` reachable kernel constants)
```lean
def idemAdele.{u_1} {E : Type u_1} [Field E] [NumberField E] (S : Set (FinPlace E)) : (NumberField.InfinitePlace E → ℂ) × 𝔸f E -- L6
theorem denseRange_Φ.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsTotallyComplex E] [PlaceEmbedding E] : DenseRange ⇑(RingHom.pi Φ) -- L11
theorem denseRange_rat_matrix_add.{u_1, u_2, u_3} {E : Type u_1} {m : Type u_2} {n : Type u_3} [Field E] [CMType E] [Fintype n] {S : Set (FinPlace E)} (h : S.Nonempty) (x : GL n (𝔸 E)) : DenseRange fun p ↦ ↑x⁻¹ * p.1.map ⇑toAdele + idemAdele S • p.2 -- L12
```

### `Lib.Adelic.Adeles.NormAbsValue` (`src/Lib/Adelic/Adeles/NormAbsValue.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.ClassField.Places.AdeleNorm`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`4` reachable kernel constants)
```lean
theorem finIdeleAbs_adeleNorm.{u_1, u_2} {K : Type u_2} {L : Type u_1} [Field K] [NumberField K] [Field L] [NumberField L] [Algebra K L] (y : (𝔸f L)ˣ) : finIdeleAbs ((Units.map (adeleNorm K L)) y) = finIdeleAbs y -- L5
theorem norm_localNorm.{u_1, u_2} {K : Type u_2} {L : Type u_1} [Field K] [NumberField K] [Field L] [NumberField L] [Algebra K L] {w : FinPlace L} (y : (LocField w)ˣ) : ‖↑((localNorm K w) y)‖ = ‖↑y‖ -- L6
theorem v_localNorm.{u_1, u_2} {K : Type u_1} {L : Type u_2} [Field K] [NumberField K] [Field L] [NumberField L] [Algebra K L] {w : FinPlace L} {f : ℕ} (hf : (FinPlace.below K w).q ^ f = w.q) (y : (LocField w)ˣ) : Valued.v ↑((localNorm K w) y) = Valued.v ↑y ^ f -- L7
```

### `Lib.Adelic.Adeles.OneSidedPoisson` (`src/Lib/Adelic/Adeles/OneSidedPoisson.lean`)
- **Imports (1):** `Lib.Adelic.Adeles.AdeleSelfDual`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem IsDualFamily.sum_le_of_fourier.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsTotallyComplex E] [PlaceEmbedding E] {S : ℝ} {F : 𝔸 E → ℝ} (hF : MeasureTheory.Integrable F MeasureTheory.volume) (h₀ : 0 ≤ F) (T : Finset ↥(ratAdeles E)) (hT : ∀ t ∈ T, LowerSemicontinuousAt F ↑t) (hS : ∀ (Y : Finset E), ∑ i ∈ Y, ‖∫ (x : 𝔸 E), ↑((stdAddChar E) (toAdele i * -x)) * ↑(F x)‖ ≤ S) : ∑ t ∈ T, F ↑t ≤ S -- L3
```

### `Lib.Adelic.Adeles.RationalPoints` (`src/Lib/Adelic/Adeles/RationalPoints.lean`)
- **Imports (2):** `Lib.Adelic.Unitary.SpaceDefs`, `Lib.General.Analysis.FundamentalDomain`
- **Declarations:** `29` theorems/lemmas, `6` definitions/inductives (`46` reachable kernel constants)
```lean
def ratAdeles.{u_1} (E : Type u_1) [Field E] [PlaceEmbedding E] [NumberField E] : AddSubgroup (𝔸 E) -- L8
def ratVectors.{u_1, u_4} (E : Type u_1) [Field E] [PlaceEmbedding E] [NumberField E] (n : Type u_4) : AddSubgroup (n → 𝔸 E) -- L9
def ratMatrices.{u_1, u_2, u_3} (E : Type u_1) [Field E] [PlaceEmbedding E] [NumberField E] (m : Type u_2) (n : Type u_3) : AddSubgroup (Matrix m n (𝔸 E)) -- L10
def HasFundDomain.{u_4, u_5} {B : Type u_4} {I : Type u_5} [AddCommGroup B] [AddCommGroup I] [TopologicalSpace B] (f : I →+ B) (C : Set B) [MeasureTheory.MeasureSpace B] : Prop -- L11
theorem Φ_eq_or.{u_1} {E : Type u_1} [Field E] [PlaceEmbedding E] (φ : E →+* ℂ) : Φ (NumberField.InfinitePlace.mk φ) = φ ∨ star (Φ (NumberField.InfinitePlace.mk φ)) = φ -- L6
theorem IsCovolOneLattice.toIsProbabilityMeasure.{u_4} {B : Type u_4} {inst✝ : AddCommGroup B} {inst✝¹ : TopologicalSpace B} {inst✝² : MeasureTheory.MeasureSpace B} {Λ : AddSubgroup B} [self : IsCovolOneLattice Λ] : MeasureTheory.IsProbabilityMeasure (Λ.qms MeasureTheory.volume) -- L12
theorem IsCovolOneLattice.exists_compact_cover.{u_4} {B : Type u_4} {inst✝ : AddCommGroup B} {inst✝¹ : TopologicalSpace B} {inst✝² : MeasureTheory.MeasureSpace B} (Λ : AddSubgroup B) [self : IsCovolOneLattice Λ] : Λ.Cocpt -- L12
theorem IsCovolOneLattice.toCompactSpace.{u_4} {B : Type u_4} {inst✝ : AddCommGroup B} {inst✝¹ : TopologicalSpace B} {inst✝² : MeasureTheory.MeasureSpace B} {Λ : AddSubgroup B} [self : IsCovolOneLattice Λ] : CompactSpace (B ⧸ Λ) -- L12
-- ... (+27 additional declarations in src/Lib/Adelic/Adeles/RationalPoints.lean)
```

### `Lib.Adelic.Cartan.ProjectiveModules` (`src/Lib/Adelic/Cartan/ProjectiveModules.lean`)
- **Imports (1):** `Lib.ClassField.GaloisCohomology.DiscreteUnits`
- **Declarations:** `5` theorems/lemmas, `3` definitions/inductives (`19` reachable kernel constants)
```lean
def DiscreteModule.IsHigmanProjective {R G : Type} [CommRing R] [Group G] [TopologicalSpace G] (Q : Subgroup G) [i : Finite (G ⧸ Q)] (A : DiscreteModule R G) : Prop -- L5
def DiscreteModule.TrivialOn {R G : Type} [CommRing R] [Group G] [TopologicalSpace G] (Q : Subgroup G) (A : DiscreteModule R G) : Prop -- L6
def DiscreteModule.FiniteKilledFixedInj {R G : Type} [CommRing R] [Group G] [TopologicalSpace G] (n : ℕ) (Q : Subgroup G) (z : G) (m : ℕ) (A : DiscreteModule R G) : Prop -- L7
theorem DiscreteModule.FiniteKilledFixedInj.of_isShortExact {R G : Type} [CommRing R] [Group G] [TopologicalSpace G] {n : ℕ} {Q : Subgroup G} {z : G} {m : ℕ} {A B M : DiscreteModule R G} {ι : A.Hom B} {π : B.Hom M} (s : DiscreteModule.IsShortExact ι π) : DiscreteModule.FiniteKilledFixedInj n Q z m B → DiscreteModule.FiniteKilledFixedInj n Q z m A ∧ DiscreteModule.FiniteKilledFixedInj n Q z m M -- L11
theorem DiscreteModule.FiniteKilledFixedInj.isHigmanProjective_of_coprime {R G : Type} [CommRing R] [Group G] [TopologicalSpace G] {n : ℕ} {Q : Subgroup G} {i : Finite (G ⧸ Q)} {z : G} {m : ℕ} {A : DiscreteModule R G} (c : DiscreteModule.FiniteKilledFixedInj n Q z m A) (h : n.Coprime Q.index) : DiscreteModule.IsHigmanProjective Q A -- L12
theorem DiscreteModule.devissage_induction {R G : Type} [CommRing R] [Group G] [TopologicalSpace G] {l n : ℕ} [F : Fact (Nat.Prime l)] {z : G} {m j : ℕ} (e : l ^ j = n) (P Q : Subgroup G) [P.Normal] {p : (A : DiscreteModule R G) → DiscreteModule.FiniteKilledFixedInj n Q z m A → Prop} (H : ∀ g ∈ P, ∃ i, g ^ l ^ i ∈ Q) (h : ∀ (A : DiscreteModule R G) (c : DiscreteModule.FiniteKilledFixedInj n Q z m A), DiscreteModule.FiniteKilledFixedInj l P z m A → p A c) (k : ∀... -- L13
theorem DiscreteModule.exists_open_sylow {G : Type} [Group G] [TopologicalSpace G] (l : ℕ) [F : Fact (Nat.Prime l)] (U : OpenNormalSubgroup G) [IsTopologicalGroup G] [CompactSpace G] : ∃ P, ↑U.toOpenSubgroup ≤ ↑P ∧ l.Coprime (↑P).index ∧ ∀ g ∈ P, ∃ k, g ^ l ^ k ∈ U -- L15
theorem DiscreteModule.exists_permModule_isHigmanProjective (R : Type) {G : Type} [CommRing R] [Group G] [TopologicalSpace G] (l : ℕ) [F : Fact (Nat.Prime l)] (U : OpenNormalSubgroup G) {z : G} [IsTopologicalGroup G] [CompactSpace G] (w : ∀ (g : G), ⁅z, g⁆ ∈ U) : ∃ S, ∃ (x : S.Normal), ∀ {A : DiscreteModule R G}, DiscreteModule.FiniteKilledFixedInj l (↑U.toOpenSubgroup) z 1 A → ∀ (Y : Type) [inst : Finite Y] [inst_1 : MulAction ((G ⧸ ↑U.toOpenSubgroup) ⧸ S) Y],... -- L17
```

### `Lib.Adelic.CuspForms.AlgebraicForms` (`src/Lib/Adelic/CuspForms/AlgebraicForms.lean`)
- **Imports (2):** `Lib.Adelic.CuspForms.WeightParameter`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `11` theorems/lemmas, `2` definitions/inductives (`14` reachable kernel constants)
```lean
def Space.toAlgForm {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {l : NumberField.InfinitePlace E → n → ℤ} {s : n → ℤˣ} (V : Space E n s) [i : V.IsStd] (h : IsHCParam κ e l) : V.Form (typeKernel l s) ≃ₗ[ℂ] SubmoduleElem (AlgForm n κ e) -- L19
def Space.algFormEquiv {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {l : NumberField.InfinitePlace E → n → ℤ} {s : n → ℤˣ} (V : Space E n s) [i : V.IsStd] (h : IsHCParam κ e l) (K : Subgroup (Gf E n)) : SubmoduleElem (levelSpace (algFormRep κ e) K) ≃ₗ[ℂ] SubmoduleElem (levelSpace (V.formRep (typeKernel l s)) K) -- L23
theorem eval_heckePoly.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [NumberField E] [Fintype n] (w : FinPlace E) (t : ℕ → ℂ) {x : ℂ} (h : x ≠ 0) : Polynomial.eval x (heckePoly w.q (Fintype.card n) t) = x ^ Fintype.card n * heckePolyEval n w t x⁻¹ -- L6
theorem isStd_signedSpace {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} [StablyUnram E] (hs : s = 1) : (signedSpace E s).IsStd -- L8
theorem Space.algFormCoeff_algFormRep {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {s : n → ℤˣ} {φ : SubmoduleElem (AlgForm n κ e)} (L : (WeylIndex n κ → ℂ) →ₗ[ℂ] ℂ) (a : Gf E n) (g : G E s) : (algFormCoeff s L) (((algFormRep κ e) a) φ) g = (algFormCoeff s L) φ (g * (1, a)) -- L10
theorem Space.integral_eq_classIntegral_of_isLevel {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} [i : V.IsStd] {F : G E s → ℂ} (hF : V.IsAutomorphic F) {K : Subgroup (Gf E n)} (o : IsLevel K) : ∫ (g : G E s), F g ∂V.quotMeasure = (↑(stdLevelIndex K))⁻¹ * classIntegral stdRatPoints K fun x ↦ ∫ (x_1 : GInf E s), F (x_1, x) -- L12
theorem Space.isAutomorphic_algFormCoeff {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {s : n → ℤˣ} {V : Space E n s} [i : V.IsStd] (ψ : SubmoduleElem (AlgForm n κ e)) {L : (WeylIndex n κ → ℂ) →ₗ[ℂ] ℂ} : V.IsAutomorphic ((algFormCoeff s L) ψ) -- L14
theorem Space.star_ofAlgForm {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {l : NumberField.InfinitePlace E → n → ℤ} {s : n → ℤˣ} {φ : SubmoduleElem (AlgForm n κ e)} (h : s = 1) (x : GInf E s) (g : Gf E n) : star ((ofAlgForm l s) φ (x, g)) = (gramForm (↑φ g)) (((conjWeylRep κ e) x) (highestVector κ l)) -- L15
-- ... (+5 additional declarations in src/Lib/Adelic/CuspForms/AlgebraicForms.lean)
```

### `Lib.Adelic.CuspForms.BaseLevel` (`src/Lib/Adelic/CuspForms/BaseLevel.lean`)
- **Imports (1):** `Lib.GaloisRep.Main.SphericalAllRanks`
- **Declarations:** `18` theorems/lemmas, `21` definitions/inductives (`49` reachable kernel constants)
```lean
def EllAdicIntegers {ℓ : ℕ} [ThePrime ℓ] : Type -- L6
def endPreserving.{u_1} {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {W : Type u_1} [AddCommGroup W] [_root_.Module ℂ W] [_root_.Module EllAdicIntegers W] [IsScalarTower EllAdicIntegers ℂ W] (M : Submodule EllAdicIntegers W) : Subalgebra EllAdicIntegers (Module.End ℂ W) -- L9
def localGroupAlgebra {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E n : Type} [Field E] [CMType E] [Fintype n] {V : Space E n 1} {κ : Weight E} (w : FinPlace E) : Subalgebra EllAdicIntegers (↥(V.forms κ) →ₗ[ℂ] ↥(V.forms κ)) -- L11
def eigenformsAt {E n : Type} [Field E] [CMType E] [Fintype n] (V : Space E n 1) (κ : Weight E) (w : FinPlace E) (t : ℕ → ℂ) : Submodule ℂ ↥(V.forms κ) -- L13
theorem iota_ell_algebraMap {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] (a : EllAdicIntegers) : ιℓ ((algebraMap EllAdicIntegers ℂ) a) = (algebraMap EllAdicIntegers (PadicAlgCl ℓ)) a -- L8
theorem commute_of_mem_localGroupAlgebra {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E n : Type} [Field E] [CMType E] [Fintype n] {V : Space E n 1} {κ : Weight E} {a : ↥(V.forms κ) →ₗ[ℂ] ↥(V.forms κ)} {w : FinPlace E} (ha : a ∈ localGroupAlgebra w) {y : Gf E n} (h : y ∈ Gf.trivialOn n {w}) : Commute ((V.formTranslation κ) y) a -- L16
theorem heckeFun_mem_localGroupAlgebra.{u_1} {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E n : Type} [Field E] [CMType E] [Fintype n] {V : Space E n 1} {κ : Weight E} {w : FinPlace E} {G : Type u_1} [Group G] (hw : w.IsSplit) (θ : G →* GL n (LocField w)) {K : Subgroup G} {s : Set G} : heckeFun ((MonoidHom.comp (V.formTranslation κ) (atSplit hw)).comp θ) K (s.indicator 1) ∈ localGroupAlgebra w -- L17
theorem hasHeckePolyAt_of_mem_eigenformsAt {E n : Type} [Field E] [CMType E] [Fintype n] {V : Space E n 1} {κ : Weight E} {f : ↥(V.forms κ)} {w : FinPlace E} {t : ℕ → ℂ} (h : f ∈ eigenformsAt V κ w t) (hw : star w ≠ w) : HasHeckePolyAt (↑f) w hw (heckePoly w.q (Fintype.card n) t) -- L18
-- ... (+31 additional declarations in src/Lib/Adelic/CuspForms/BaseLevel.lean)
```

### `Lib.Adelic.CuspForms.ClassReps` (`src/Lib/Adelic/CuspForms/ClassReps.lean`)
- **Imports (2):** `Lib.Adelic.Landherr.WeakApprox`, `Lib.GLn.SchurModule.WeightRepBasic`
- **Declarations:** `14` theorems/lemmas, `4` definitions/inductives (`20` reachable kernel constants)
```lean
def GaugeLe {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {p : ℕ} [Fact (Nat.Prime p)] (d : Gf E n) [ι : PadicPlace p] (c : ℝ) (φ : SubmoduleElem (AlgForm n κ e)) : Prop -- L15
def embValRing {p : ℕ} [Fact (Nat.Prime p)] [ι : PadicPlace p] : ValuationSubring ℂ -- L16
def integralFormsAt {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {p : ℕ} [Fact (Nat.Prime p)] [ι : PadicPlace p] (S : Submodule ℂ (SubmoduleElem (AlgForm n κ e))) (d : Gf E n) : Submodule (↥embValRing) (SubmoduleElem (AlgForm n κ e)) -- L17
def StdClasses {E n : Type} [Field E] [CMType E] [Fintype n] (K : Subgroup (Gf E n)) : Type -- L24
theorem adeleExtension_mem_intGL {E n : Type} [Field E] [CMType E] [Fintype n] {p : ℕ} [Fact (Nat.Prime p)] (σ : E →+* ℂ_[p]) {k : Gf E n} (hk : k ∈ integralAbove n p) : (Matrix.GeneralLinearGroup.map (adeleExtension σ)) ↑k ∈ intGL n NormedField.valuation.integer -- L6
theorem exists_mul_mem_integralAbove {E n : Type} [Field E] [CMType E] [Fintype n] (p : ℕ) [Fact (Nat.Prime p)] (g d : Gf E n) (V : Space E n 1 := stdSpace E n) : ∃ γ, V.embFin γ * g ∈ integralAbove n p ∧ d * (V.embFin γ * g) * d⁻¹ ∈ integralAbove n p -- L8
theorem weylGauge_embFin {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {p : ℕ} [Fact (Nat.Prime p)] (g : Gf E n) [ι : PadicPlace p] {ξ : WeylIndex n κ → ℂ} (γ : ↥(U (stdSpace E n).J)) : weylGauge κ e ((stdSpace E n).embFin γ * g) (((Space.weightRep κ e (stdSpace E n)) γ) ξ) = weylGauge κ e g ξ -- L10
theorem weylGauge_mul {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {p : ℕ} [Fact (Nat.Prime p)] (g : Gf E n) {k : Gf E n} [ι : PadicPlace p] {ξ : WeylIndexFam (fun τ ↦ n) κ → ℂ} (hk : k ∈ integralAbove n p) : weylGauge κ e (g * k) ξ = weylGauge κ e g ξ -- L11
-- ... (+10 additional declarations in src/Lib/Adelic/CuspForms/ClassReps.lean)
```

### `Lib.Adelic.CuspForms.CuspStep` (`src/Lib/Adelic/CuspForms/CuspStep.lean`)
- **Imports (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.Weil.MixedModel.AdaptedSplitting`
- **Declarations:** `4` theorems/lemmas, `2` definitions/inductives (`14` reachable kernel constants)
```lean
def Reduction.IsIntBounded.{u_1, u_2} {n : Type u_1} [Fintype n] {E : Type u_2} [Field E] [CMType E] (r' : ℝ) (a' : Matrix n n (𝔸 E)) : Prop -- L16
def cuspConst (E n : Type) [Field E] [CMType E] [Fintype n] (N : ℕ) : ℝ -- L21
theorem Reduction.IsIntBounded.star.{u_1, u_2} {n : Type u_1} [Fintype n] {E : Type u_2} [Field E] [CMType E] {r : ℝ} {a : Matrix n n (𝔸 E)} (h : Reduction.IsIntBounded r a) : Reduction.IsIntBounded r a.conjTranspose -- L17
theorem Reduction.IsIntBounded.nsmul.{u_1, u_2} {n : Type u_1} [Fintype n] {E : Type u_2} [Field E] [CMType E] {r : ℝ} {a : Matrix n n (𝔸 E)} (h : Reduction.IsIntBounded r a) (M : ℕ) : Reduction.IsIntBounded (↑M * r) (M • a) -- L18
theorem one_le_cuspConst (E n : Type) [Field E] [CMType E] [Fintype n] (N : ℕ) : 1 ≤ cuspConst E n N -- L22
theorem Space.IsForm.norm_le_of_firstMinimum_lt {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} {F : G E s → ℂ} {B : ℕ} {e : GInf E s → ℂ} (hF : V.IsForm e F) (he : IsCuspKernel B e) {N : ℕ} [NeZero N] (hN' : ↑N ∈ differentIdeal ℤ (NumberField.RingOfIntegers E)) {M : ℕ} (hM : M ≠ 0) (hK : HasLevel F (principalLevel n ↑M)) {δ : ℝ} (h0 : 0 < δ) (h1 : δ ≤ 1) {g : G E s} {C : ℝ} (h : (V.move g).firstMinimum < (δ / (↑M * cuspConst E n N ... -- L26
```

### `Lib.Adelic.CuspForms.DeltaForms` (`src/Lib/Adelic/CuspForms/DeltaForms.lean`)
- **Imports (2):** `Lib.Adelic.Hecke.ClassMean`, `Lib.GLn.Branching.BranchingVector`
- **Declarations:** `8` theorems/lemmas, `4` definitions/inductives (`15` reachable kernel constants)
```lean
def SmoothForm.{u_1, u_2, u_3} {G : Type u_1} {Γ : Type u_2} {W : Type u_3} [Group G] [Group Γ] [AddCommGroup W] [_root_.Module ℂ W] [TopologicalSpace G] [IsTopologicalGroup G] (e : Γ →* G) (ρ : Representation ℂ Γ W) : Submodule ℂ (G → W) -- L6
def smoothFormRep.{u_1, u_2, u_3} {G : Type u_1} {Γ : Type u_2} {W : Type u_3} [Group G] [Group Γ] [AddCommGroup W] [_root_.Module ℂ W] [TopologicalSpace G] [IsTopologicalGroup G] (e : Γ →* G) (ρ : Representation ℂ Γ W) : Representation ℂ G ↥(SmoothForm e ρ) -- L7
def deltaForm.{u_1, u_2, u_3} {G : Type u_1} {Γ : Type u_2} {W : Type u_3} [Group G] [Group Γ] {K : Subgroup G} [AddCommGroup W] [_root_.Module ℂ W] (e : Γ →* G) (ρ : Representation ℂ Γ W) (χ : ↥K →* ℂ) [TopologicalSpace G] [IsTopologicalGroup G] [o : Fact (⇑χ =ᶠ[nhds 1] 1)] [H : HasFiniteType e.range K] [i : Fact (Function.Injective ⇑e)] (x : G) : W →ₗ[ℂ] SubmoduleElem (levelSpace (smoothFormRep e ρ) K χ) -- L26
def freeLevelEquiv.{u_1, u_2, u_3} {G : Type u_1} {Γ : Type u_2} {W : Type u_3} [Group G] [Group Γ] {K : Subgroup G} [AddCommGroup W] [_root_.Module ℂ W] (e : Γ →* G) (ρ : Representation ℂ Γ W) (χ : ↥K →* ℂ) [TopologicalSpace G] [IsTopologicalGroup G] [o : Fact (⇑χ =ᶠ[nhds 1] 1)] [H : HasFiniteType e.range K] [i : Fact (Function.Injective ⇑e)] (h : ∀ (g : G), classAut e.range K g = ⊥) {r : DoubleCoset.Quotient ↑e.range ↑K → G} (hr : ∀ (c : DoubleCoset.Quoti... -- L30
theorem smoothFormRep_apply_apply_coe.{u_1, u_2, u_3} {G : Type u_1} {Γ : Type u_2} {W : Type u_3} [Group G] [Group Γ] [AddCommGroup W] [_root_.Module ℂ W] [TopologicalSpace G] [IsTopologicalGroup G] (e : Γ →* G) (ρ : Representation ℂ Γ W) (g : G) (c : ↥(SmoothForm e ρ)) : ↑(((smoothFormRep e ρ) g) c) = ((rightRegular ℂ G W) g) ↑c -- L7
theorem PolyRep.schur_conjTranspose_weylGram_schur {Φ : Type} [Fintype Φ] {n n' : Φ → Type} [(τ : Φ) → Fintype (n τ)] [(τ : Φ) → Fintype (n' τ)] {κ : Φ → ℕ → ℕ} (hF : FitsRanks n n' κ) (w z : (τ : Φ) → Matrix (n' τ) (n τ) ℂ) : (schur κ w).conjTranspose * ((weylGram n' κ).map Int.cast * schur κ z) = (∏ τ, ((w τ).conjTranspose * z τ).det ^ schurDetExp n n' κ τ) • (weylGramOver * schur κ fun τ ↦ (w τ).conjTranspose * z τ) -- L8
theorem weylNormSq_schur_le {Φ : Type} [Fintype Φ] {n n' : Φ → Type} [(τ : Φ) → Fintype (n τ)] [(τ : Φ) → Fintype (n' τ)] {κ : Φ → ℕ → ℕ} (hF : FitsRanks n n' κ) (z : (τ : Φ) → Matrix (n' τ) (n τ) ℂ) : ∃ ρ, (∀ (τ : Φ), ↑((Finset.range (rankAt n τ)).sum (ρ τ)) ≤ ∑ a, ∑ b, ‖z τ a b‖ ^ 2) ∧ ∀ (ξ : WeylIndexFam n κ → ℂ), weylNormSq ((schur κ z).mulVec ξ) ≤ ↑(∏ τ, ∏ i ∈ Finset.range (rankAt n τ), ρ τ i ^ (diagramWeight (rankAt n') κ) (τ, i)) * weylNormSq ξ -- L9
theorem levelSpace_smoothFormRep_apply.{u_1, u_2, u_3} {G : Type u_1} {Γ : Type u_2} {W : Type u_3} [Group G] [Group Γ] {K : Subgroup G} [AddCommGroup W] [_root_.Module ℂ W] {e : Γ →* G} {ρ : Representation ℂ Γ W} {χ : ↥K →* ℂ} [TopologicalSpace G] [IsTopologicalGroup G] {φ : ↥(SmoothForm e ρ)} (h : φ ∈ levelSpace (smoothFormRep e ρ) K χ) (γ : Γ) (g : G) (k : ↥K) : ↑φ (e γ * g * ↑k) = χ k • (ρ γ) (↑φ g) -- L21
-- ... (+4 additional declarations in src/Lib/Adelic/CuspForms/DeltaForms.lean)
```

### `Lib.Adelic.CuspForms.LevelForms` (`src/Lib/Adelic/CuspForms/LevelForms.lean`)
- **Imports (5):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.Adelic.CuspForms.SmoothFormPairing`, `Lib.DiscreteSeries.FlenstedJensen.TailBounds`, `Lib.General.LinearAlgebra.BlockMatrices`, `Lib.Weil.Unramified.UniformiserScalar`
- **Declarations:** `41` theorems/lemmas, `26` definitions/inductives (`87` reachable kernel constants)
```lean
def mixedWeight.{u_1, u_2} {Φ : Type u_1} (n : Type u_2) [Fintype n] (kp km : Φ → ℕ → ℕ) (τ : Φ) (i : ℕ) : ℕ -- L11
inductive PolyRep.MixedCartanEmbedding {Φ : Type} (n : Type) [Fintype Φ] [Fintype n] (kp km l : Φ → ℕ → ℕ) : Type -- L12
def PolyRep.MixedCartanEmbedding.matrix {Φ n : Type} [Fintype Φ] [Fintype n] {kp km l : Φ → ℕ → ℕ} (self : PolyRep.MixedCartanEmbedding n kp km l) : Matrix (WeylIndex n kp × WeylIndex n km) (WeylIndex n l) ℤ -- L13
def mixedCartan {Φ : Type} (n : Type) [Fintype Φ] [Fintype n] (kp km : Φ → ℕ → ℕ) : PolyRep.MixedCartanEmbedding n kp km (mixedWeight n kp km) -- L22
theorem PolyRep.MixedCartanEmbedding.hasLeftInv {Φ n : Type} [Fintype Φ] [Fintype n] {kp km l : Φ → ℕ → ℕ} (self : PolyRep.MixedCartanEmbedding n kp km l) : HasLeftInv self.matrix -- L14
theorem PolyRep.MixedCartanEmbedding.gram_eq {Φ n : Type} [Fintype Φ] [Fintype n] {kp km l : Φ → ℕ → ℕ} (self : PolyRep.MixedCartanEmbedding n kp km l) : self.matrix.transpose * Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) (weylGram (fun x ↦ n) kp) (weylGram (fun x ↦ n) km) * self.matrix = weylGram (fun x ↦ n) l -- L15
theorem PolyRep.MixedCartanEmbedding.top {Φ n : Type} [Fintype Φ] [Fintype n] {kp km l : Φ → ℕ → ℕ} (self : PolyRep.MixedCartanEmbedding n kp km l) (R : Type) [Field R] [CharZero R] : let v := fun {κ} p ↦ weylEval (fun x ↦ n) κ (permArray fun x a ↦ p ((Fintype.equivFin n) a)); (self.matrix.map Int.cast).mulVec (v Fin.val) = (Matrix.vecMulVec (v fun x ↦ ↑x.rev) (v Fin.val)).vec -- L16
theorem PolyRep.MixedCartanEmbedding.intertwines {Φ n : Type} [Fintype Φ] [Fintype n] {kp km l : Φ → ℕ → ℕ} (self : PolyRep.MixedCartanEmbedding n kp km l) {R : Type} [Field R] [CharZero R] (g : Φ → GL n R) (v : WeylIndexFam (fun x ↦ n) l → R) : (self.matrix.map Int.cast).mulVec (((weylRep l fun x ↦ -↑(∑ i ∈ Finset.Ico 1 (Fintype.card n), km x i)) g).mulVec v) = (Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) (schur kp fun x ↦ ↑(g x)) (schur km fun τ ↦ (↑(g τ)⁻¹).tr... -- L19
-- ... (+59 additional declarations in src/Lib/Adelic/CuspForms/LevelForms.lean)
```

### `Lib.Adelic.CuspForms.Petersson` (`src/Lib/Adelic/CuspForms/Petersson.lean`)
- **Imports (1):** `Lib.Adelic.CuspForms.RealConvolution`
- **Declarations:** `11` theorems/lemmas, `0` definitions/inductives (`14` reachable kernel constants)
```lean
theorem ThetaKernel.exists_norm_le_of_isCompact.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] {S : Space E n s} {V : Space E n' t} (Θ : ThetaKernel X S V) {K : Set (G E s × G E t)} (hK : IsCompact K) : ∃ C, ∀ k ∈ K, ‖Θ.ω k‖ ≤ C -- L16
theorem ThetaKernel.exists_rat_norm_le_height.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] {S : Space E n s} {V : Space E n' t} (Θ : ThetaKernel X S V) (g₀ : G E s) : ∀ᶠ (a : ℕ) in Filter.atTop, ∀ (g : G E t), ∃ γ ∈ V.Γ, ‖Θ.ω (g₀, γ * g)‖ ≤ 2 ^ a * V.height g ^ a -- L17
theorem Space.IsForm.norm_le_dist {E n : Type} {s : n → ℤˣ} [Field E] [CMType E] [Fintype n] [Nonempty n] {V : Space E n s} {F : G E s → ℂ} {B : ℕ} {e : GInf E s → ℂ} {a : Matrix n n (𝔸 E)} {K : Set (G E s)} {g : G E s} {D : ℝ} (he : IsCuspKernel B e) (hA : a.conjTranspose * (stdForm E s * a) = 0) (z : ∀ (w : NumberField.InfinitePlace E), a.map ⇑(evalInf w) ≠ 0) (hK : IsCompact K) (d : ∀ x ∈ K, dist (F (g * x)) (F g) ≤ D) (k : V.IsForm e F) : have N := Subgroup... -- L36
theorem Space.integral_comp_mul_right {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} {F : G E s → ℂ} (x : G E s) (a : V.Γ.FixesLeft F) (c : Continuous F := by fun_prop) : ∫ (g : G E s), F (g * x) ∂V.quotMeasure = ∫ (g : G E s), F g ∂V.quotMeasure ∧ (MeasureTheory.Integrable (fun x_1 ↦ F (x_1 * x)) V.quotMeasure ↔ MeasureTheory.Integrable F V.quotMeasure) -- L53
theorem Space.inner_eq_petersson {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} {e : GInf E s → ℂ} (y y' : V.Form e) : inner ℂ y y' = V.petersson ↑y ↑y' -- L54
theorem Space.inner_formRep {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} {e : GInf E s → ℂ} (k : Gf E n) (y y' : V.Form e) : inner ℂ (((V.formRep e) k) y) (((V.formRep e) k) y') = inner ℂ y y' -- L56
-- ... (+5 additional declarations in src/Lib/Adelic/CuspForms/Petersson.lean)
```

### `Lib.Adelic.CuspForms.RealConvolution` (`src/Lib/Adelic/CuspForms/RealConvolution.lean`)
- **Imports (3):** `Lib.Adelic.Reduction.Defs`, `Lib.Adelic.Transference.MassBasic`, `Lib.DiscreteSeries.Rigidity.KernelFixes`
- **Declarations:** `27` theorems/lemmas, `3` definitions/inductives (`39` reachable kernel constants)
```lean
def Space.rapidFunctions {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} : Subrepresentation (finRightRep E s) -- L33
def bumpProduct.{u_1} {E : Type u_1} {n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (α : NumberField.InfinitePlace E → SubmoduleElem (Bumps s)) : CompactlySupportedContinuousMap (GInf E s) ℂ -- L72
inductive IsCuspKernel.{u_1} {E : Type u_1} {n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (B : ℕ) (e : GInf E s → ℂ) : Prop -- L76
theorem inf_le_firstMinimum_sum.{u_1, u_2, u_3} {E : Type u_1} {n : Type u_2} {n' : Type u_3} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} {g : G E s} {h : G E s'} {V : Space E n s} {W : Space E n' s'} : min (V.move g).firstMinimum (W.move h).firstMinimum ≤ ((V.sum W).move (G.sum (g, h))).firstMinimum -- L6
theorem Space.one_le_height {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} (g : G E s) : 1 ≤ V.height g -- L13
theorem Space.height_pos {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} (g : G E s) : 0 < V.height g -- L14
theorem Space.exists_height_le_mul {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} {K : Set (G E s)} (h : IsCompact K) : ∃ C ≥ 1, ∀ (γ : ↥(U V.J)) (g k : G E s), g⁻¹ * V.ratEmbed γ * k ∈ K → V.height k ≤ C * V.height g -- L16
theorem Space.exists_mul_height_pow_le {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} {B : ℕ} {K : Set (G E s)} (h : IsCompact K) (C : ℝ) : ∃ D, ∀ (g γ : G E s), γ ∈ V.Γ → γ * g ∈ K → C * V.height g ^ B ≤ D -- L24
-- ... (+22 additional declarations in src/Lib/Adelic/CuspForms/RealConvolution.lean)
```

### `Lib.Adelic.CuspForms.ReproducingKernel` (`src/Lib/Adelic/CuspForms/ReproducingKernel.lean`)
- **Imports (1):** `Lib.Adelic.CuspForms.CuspStep`
- **Declarations:** `6` theorems/lemmas, `0` definitions/inductives (`14` reachable kernel constants)
```lean
theorem Space.exists_norm_mul_height_pow_le {E n : Type} {s : n → ℤˣ} [Field E] [CMType E] [Fintype n] {V : Space E n s} {e : GInf E s → ℂ} {B : ℕ} (he : IsCuspKernel B e) (K : OpenSubgroup (Gf E n)) (A : ℕ) : ∃ R, ∀ {F : G E s → ℂ} {c : ℝ}, V.IsForm e F → HasLevel F K → (∀ (g : G E s), ‖F g‖ ≤ c) → ∀ (g : G E s), ‖F g‖ * V.height g ^ A ≤ c * R -- L5
theorem Space.IsForm.mem_rapidFunctions {E n : Type} {s : n → ℤˣ} [Field E] [CMType E] [Fintype n] {V : Space E n s} {e : GInf E s → ℂ} {F : G E s → ℂ} {B : ℕ} (he : IsCuspKernel B e) (h : V.IsForm e F) : F ∈ Space.rapidFunctions -- L21
theorem Space.finite_levelSpace {E n : Type} {s : n → ℤˣ} [Field E] [CMType E] [Fintype n] {V : Space E n s} {e : GInf E s → ℂ} {B : ℕ} (he : IsCuspKernel B e) (K : OpenSubgroup (Gf E n)) : Module.Finite ℂ (SubmoduleElem (levelSpace (V.formRep e) ↑K)) -- L22
theorem Space.isForm_realConv {E n : Type} {s : n → ℤˣ} [Field E] [CMType E] [Fintype n] {V : Space E n s} {e : GInf E s → ℂ} {F : G E s → ℂ} {B : ℕ} (he : IsCuspKernel B e) : V.IsAutomorphic F → (∀ (g : GInf E s × Gf E n), MeasureTheory.Integrable (fun x ↦ e x * F (g * (x, 1))) MeasureTheory.volume) → V.IsForm e (realConv e F) -- L23
theorem Space.exists_form_eq_tsum.{u_1} {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} {e : GInf E s → ℂ} (he : IsIdempotentKernel e) (K : OpenSubgroup (Gf E n)) {ι : Type u_1} [Countable ι] {W : ι → G E s → ℂ} (hc : ∀ (i : ι), Measurable (W i)) {c : G E s → ℂ} (hK : HasLevel c K) (hP : ∀ (g : G E s), ∑' (γ : ↥V.Γ), c (↑γ * g) = ∑' (i : ι), W i g) {M : ENNReal} (hM : M ≠ ⊤) (h : ∀ (g : G E s), ∑' (i : ι), ‖W i g‖ₑ ≤ M) : ∃ y, ↑↑y =... -- L25
theorem Space.exists_kernel_form {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {e : GInf E s → ℂ} {B : ℕ} (he : IsCuspKernel B e) (x : G E s) (K : Subgroup (Gf E n)) [l : IsLevel K] : ∃ k, ∀ (g : G E s), (starRingEnd ℂ) (↑↑k g) = ∑' (γ : ↥V.Γ), e (x * ↑γ * g).1 * (↑K).indicator 1 (x * ↑γ * g).2 -- L30
```

### `Lib.Adelic.CuspForms.SmoothFormPairing` (`src/Lib/Adelic/CuspForms/SmoothFormPairing.lean`)
- **Imports (3):** `Lib.Adelic.CuspForms.RealConvolution`, `Lib.GLn.SchurModule.WeightRepBasic`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `5` theorems/lemmas, `3` definitions/inductives (`10` reachable kernel constants)
```lean
def Space.forms {E n : Type} [Field E] [CMType E] [Fintype n] (V : Space E n 1) (κ : Weight E) : Submodule ℂ (Gf E n → WeylIndex n κ.1 → ℂ) -- L12
def Space.formTranslation {E n : Type} [Field E] [CMType E] [Fintype n] (V : Space E n 1) (κ : Weight E) : Representation ℂ (Gf E n) ↥(V.forms κ) -- L13
def smoothPairing {E n : Type} [Field E] [CMType E] [Fintype n] {V : Space E n 1} {κ : Weight E} {σ : ℂ →+* ℂ} (B : (WeylIndex n κ.1 → ℂ) →ₛₗ[σ] (WeylIndex n κ.1 → ℂ) →ₗ[ℂ] ℂ) (hB : ∀ (γ : ↥(U V.J)) (v v' : WeylIndex n κ.1 → ℂ), (B (((Space.weightRep κ.1 κ.2 V) γ) v)) (((Space.weightRep κ.1 κ.2 V) γ) v') = (B v) v') : SubmoduleElem (V.forms κ) →ₛₗ[σ] SubmoduleElem (V.forms κ) →ₗ[ℂ] ℂ -- L17
theorem sub_one_mem_span_iff_atPlace {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {a : NumberField.RingOfIntegers E} {g : Gf E n} {i j : n} (hg : g ∈ Kf E n) : (↑↑g - 1) i j ∈ ↥(Ô E) ∙ (algebraMap (NumberField.RingOfIntegers E) (𝔸f E)) a ↔ ∀ (u : FinPlace E), a ∈ u.asIdeal → Valued.v ((↑((Gf.atPlace u) g) - 1) i j) ≤ (IsDedekindDomain.HeightOneSpectrum.intValuation u) a -- L7
theorem inf_supportedOn_le_principalLevel {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {a : NumberField.RingOfIntegers E} {S : Set (FinPlace E)} (h : ∀ w ∈ S, a ∉ w.asIdeal ∧ a ∉ (star w).asIdeal) : Kf E n ⊓ Gf.supportedOn n S ≤ principalLevel n a -- L8
theorem Space.formTranslation_apply_apply_coe {E n : Type} [Field E] [CMType E] [Fintype n] (V : Space E n 1) (κ : Weight E) (g : Gf E n) (c : ↥(V.forms κ)) : ↑(((V.formTranslation κ) g) c) = ((rightRegular ℂ (Gf E n) (WeylIndex n κ.1 → ℂ)) g) ↑c -- L13
theorem pairing_mem_smoothInvariants {E n : Type} [Field E] [CMType E] [Fintype n] {V : Space E n 1} {κ : Weight E} {σ : ℂ →+* ℂ} {B : (WeylIndex n κ.1 → ℂ) →ₛₗ[σ] (WeylIndex n κ.1 → ℂ) →ₗ[ℂ] ℂ} (hB : ∀ (γ : ↥(U V.J)) (v v' : WeylIndex n κ.1 → ℂ), (B (((Space.weightRep κ.1 κ.2 V) γ) v)) (((Space.weightRep κ.1 κ.2 V) γ) v') = (B v) v') (φ ψ : SubmoduleElem (V.forms κ)) : (fun g ↦ (B (↑φ g)) (↑ψ g)) ∈ smoothInvariants V.Γf -- L15
theorem smoothPairing_formTranslation {E n : Type} [Field E] [CMType E] [Fintype n] {V : Space E n 1} {κ : Weight E} {σ : ℂ →+* ℂ} {B : (WeylIndex n κ.1 → ℂ) →ₛₗ[σ] (WeylIndex n κ.1 → ℂ) →ₗ[ℂ] ℂ} (hB : ∀ (γ : ↥(U V.J)) (v v' : WeylIndex n κ.1 → ℂ), (B (((Space.weightRep κ.1 κ.2 V) γ) v)) (((Space.weightRep κ.1 κ.2 V) γ) v') = (B v) v') (a : Gf E n) (φ φ' : ↥(V.forms κ)) : ((smoothPairing B hB) (((V.formTranslation κ) a) φ)) (((V.formTranslation κ) a) φ') = ((sm... -- L18
```

### `Lib.Adelic.CuspForms.WeightParameter` (`src/Lib/Adelic/CuspForms/WeightParameter.lean`)
- **Imports (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.GLn.SchurModule.SchurOrthogonality`
- **Declarations:** `9` theorems/lemmas, `0` definitions/inductives (`12` reachable kernel constants)
```lean
theorem hcParameter_strictAnti {Φ : Type} [Fintype Φ] {κ : Φ → ℕ → ℕ} {e : Φ → ℤ} {N : ℕ} {w : Φ} : StrictAnti (hcParameter κ e N w) -- L6
theorem isHCParam_hcParameter {Φ : Type} [Fintype Φ] (n : Type) [Fintype n] (κ : Φ → ℕ → ℕ) (e : Φ → ℤ) : IsHCParam κ e fun w i ↦ hcParameter κ e (Fintype.card n) w ↑((Fintype.equivFin n) i) -- L7
theorem hcParameter_eq_of_steps {Φ : Type} [Fintype Φ] {κ : Φ → ℕ → ℕ} {e : Φ → ℤ} {N : ℕ} (w : Φ) (L : ℕ → ℤ) (hs : ∀ (p : ℕ), p + 1 < N → L p = L (p + 1) + 2 * ↑(κ w (p + 1)) + 2) {q : ℕ} (h₀ : q < N) (h : L q = hcParameter κ e N w q) (p : ℕ) : p < N → hcParameter κ e N w p = L p -- L8
theorem highestVector_cyclic {Φ n : Type} [Fintype Φ] [Fintype n] {κ : Φ → ℕ → ℕ} {l : Φ → HCParam 1} (h : ∀ (w : Φ), Function.Injective (l w)) (e : Φ → ℤ) (f : (WeylIndex n κ → ℂ) →ₗ[ℂ] ℂ) (u : WeylIndex n κ → ℂ) : ((∀ (x : Φ → ↥(USign 1)), (gramForm (highestVector κ l)) (((conjWeylRep κ e) x) u) = 0) ∨ ∀ (x : Φ → ↥(USign 1)), f (((conjWeylRep κ e) x) (highestVector κ l)) = 0) → f u = 0 -- L10
theorem IsHCParam.exists_decrPosition_eq {Φ n : Type} [Fintype Φ] [Fintype n] {κ : Φ → ℕ → ℕ} {e : Φ → ℤ} {l : Φ → HCParam 1} (h : IsHCParam κ e l) (w : Φ) {q : ℕ} (hq : q < Fintype.card n) : ∃ i, decrPosition (l w) i = q ∧ l w i = hcParameter κ e (Fintype.card n) w q ∧ ∀ x < l w i, q < {k | x < l w k}.card -- L17
theorem IsHCParam.hasGap {Φ n : Type} [Fintype Φ] [Fintype n] {κ : Φ → ℕ → ℕ} {e : Φ → ℤ} {l : Φ → HCParam 1} (h : IsHCParam κ e l) (w : Φ) (c : ℝ) : (l w).HasGap c -- L18
-- ... (+3 additional declarations in src/Lib/Adelic/CuspForms/WeightParameter.lean)
```

### `Lib.Adelic.Hecke.ClassMean` (`src/Lib/Adelic/Hecke/ClassMean.lean`)
- **Imports (1):** `Lib.General.Measure.SubgroupIntegral`
- **Declarations:** `21` theorems/lemmas, `5` definitions/inductives (`29` reachable kernel constants)
```lean
def rightStab.{u_1, u_2} {G : Type u_1} {W : Type u_2} [Group G] (f : G → W) : Subgroup G -- L5
def classIntegral.{u_1, u_2} {G : Type u_1} {W : Type u_2} [Group G] (Γ K : Subgroup G) [AddCommGroup W] [_root_.Module ℚ W] (f : G → W) : W -- L9
inductive HasFiniteType.{u_1} {G : Type u_1} [Group G] (Γ K : Subgroup G) [TopologicalSpace G] : Prop -- L10
def smoothInvariants.{u_1, u_2} {G : Type u_1} {W : Type u_2} [Group G] (Γ : Subgroup G) [TopologicalSpace G] : Set (G → W) -- L20
theorem HasFiniteType.finite_classes.{u_1} {G : Type u_1} {inst✝ : Group G} {Γ K : Subgroup G} {inst✝¹ : TopologicalSpace G} [self : HasFiniteType Γ K] : Finite (DoubleCoset.Quotient ↑Γ ↑K) -- L11
theorem HasFiniteType.finite_aut.{u_1} {G : Type u_1} {inst✝ : Group G} {Γ K : Subgroup G} {inst✝¹ : TopologicalSpace G} [self : HasFiniteType Γ K] (g : G) : Finite ↥(classAut Γ K g) -- L12
theorem HasFiniteType.isOpen.{u_1} {G : Type u_1} {inst✝ : Group G} (Γ : Subgroup G) {K : Subgroup G} {inst✝¹ : TopologicalSpace G} [self : HasFiniteType Γ K] : IsOpen ↑K -- L13
theorem HasFiniteType.isCompact.{u_1} {G : Type u_1} {inst✝ : Group G} (Γ : Subgroup G) {K : Subgroup G} {inst✝¹ : TopologicalSpace G} [self : HasFiniteType Γ K] : IsCompact ↑K -- L14
-- ... (+18 additional declarations in src/Lib/Adelic/Hecke/ClassMean.lean)
```

### `Lib.Adelic.Hecke.ClassSumBounds` (`src/Lib/Adelic/Hecke/ClassSumBounds.lean`)
- **Imports (6):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.Cohomology.Etale.TestRings`, `Lib.LocalGL.Green.LabelIdempotents`, `Lib.SiegelWeil.Formula.ZeroTermHeight`, `Lib.Weil.Construction.FockThetaFunctions`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem sqrt_weylNormSq_classSum_le.{u_1} {E V : Type} [Field E] [CMType E] [Fintype V] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {G : Type u_1} [Group G] [TopologicalSpace G] {Γ K : Subgroup G} [HasFiniteType Γ K] {B : ℝ} {f : G → WeylIndex V κ → ℂ} (σ : ℂ ≃+* ℂ) (h : ∀ (x : G), √(weylNormSq (⇑σ ∘ f x)) ≤ B) : √(weylNormSq (⇑σ ∘ classSum Γ K f)) ≤ ↑(Nat.card (DoubleCosets Γ K)) * B -- L10
```

### `Lib.Adelic.Landherr.Landherr` (`src/Lib/Adelic/Landherr/Landherr.lean`)
- **Imports (1):** `Lib.ClassField.Global.CMNorms`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`11` reachable kernel constants)
```lean
theorem exists_sq_add_sq_quadraticAlgebra {E : Type} [Field E] [CMType E] [StablyUnram E] (p q B : ↥(NumberField.maximalRealSubfield E)) {S : Set (FinPlace E)} (t : IsTotallyPositive p) (a : ∀ w ∉ S, (IsDedekindDomain.HeightOneSpectrum.valuation E w) ↑p = 1) (c : ∀ w ∈ S.conjClosure, (IsDedekindDomain.HeightOneSpectrum.valuation E w) ↑q = 1) : ∃ z, QuadraticAlgebra.norm z = { re := p, im := 0 } -- L4
theorem exists_form_eq_one.{u_1} {E : Type} {n : Type u_1} [Field E] [CMType E] [Fintype n] [StablyUnram E] (K : Matrix n n E) (j : K.conjTranspose = K) (z : Matrix n Unit (𝔸 E)) (k : z.conjTranspose * K.map ⇑toAdele * z = 1) : ∃ w, w.conjTranspose * K * w = 1 -- L32
theorem exists_rat_frame_of_adelic.{u_1} {E : Type} {n : Type u_1} {s : n → ℤˣ} [Field E] [CMType E] [Fintype n] [StablyUnram E] (t : Finset n) ⦃J : Matrix n n E⦄ ⦃X : Matrix n n (𝔸 E)⦄ : J.conjTranspose = J ∧ X.conjTranspose * J.map ⇑toAdele * X = ∑ i ∈ t, Matrix.single i i ↑↑(s i) → ∃ A, A.conjTranspose * J * A = ∑ i ∈ t, Matrix.single i i ↑↑(s i) -- L49
theorem Space.landherr.{u_1} {E : Type} {n : Type u_1} {s : n → ℤˣ} [Field E] [CMType E] [Fintype n] [StablyUnram E] (V W : Space E n s) : ∃ a, (↑a).conjTranspose * V.J * ↑a = W.J -- L72
theorem Space.exists_eq_move.{u_1} {E : Type} {n : Type u_1} {s : n → ℤˣ} [Field E] [CMType E] [Fintype n] [StablyUnram E] (V W : Space E n s) : ∃ a g, ∃ (h : (↑a).conjTranspose * V.J * ↑a = W.J), W.x = ((Matrix.GeneralLinearGroup.map toAdele) a)⁻¹ * V.x * ↑(G.toUnitary g) ∧ ∀ (γ : ↥(U W.J)), V.ratEmbed ((U.conj a h) γ) = g * W.ratEmbed γ * g⁻¹ -- L77
```

### `Lib.Adelic.Landherr.WeakApprox` (`src/Lib/Adelic/Landherr/WeakApprox.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.MatrixApprox`, `Lib.Adelic.Unitary.SpaceBasic`
- **Declarations:** `2` theorems/lemmas, `1` definitions/inductives (`4` reachable kernel constants)
```lean
def Space.cayleyMap.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) (c : ↥(unitary E)) (A : Matrix n n E) : G E s -- L7
theorem Space.eventually_tendsto_cayleyMap.{u_1, u_2, u_3} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) (g : G E s) (e : 𝔸 E) {K : Type u_3} [NormedField K] (f : 𝔸 E →+* K) (t : Continuous ⇑f) (h : f e = 0 ∧ f (star e) = 0) : ∀ᶠ (c : ↥(unitary E)) in Filter.cofinite, Filter.Tendsto (fun x ↦ (V.cayleyMap c x.1).mat.map ⇑f) (Filter.comap (fun p ↦ p.1.map ⇑toAdele + e • p.2) (nhds ↑↑(V.toRatCoords g))) (nhds (g.mat.... -- L11
theorem Space.weak_approximation.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {S : Set (FinPlace E)} (hS : S.Finite) : DenseRange fun p ↦ ↑p.1 * (1, ↑p.2) -- L19
```

### `Lib.Adelic.QuotientMeasure.PeriodicMean` (`src/Lib/Adelic/QuotientMeasure/PeriodicMean.lean`)
- **Imports (2):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.Weil.Construction.SubmoduleNormedSpace`
- **Declarations:** `9` theorems/lemmas, `3` definitions/inductives (`16` reachable kernel constants)
```lean
def IsContPeriodic.{u_1} {B : Type u_1} [AddCommGroup B] [TopologicalSpace B] (B₀ : AddSubgroup B) (F : B → ℂ) : Prop -- L4
def IsDualFamily.quotMeasurableSpace.{u_1} {B : Type u_1} [AddCommGroup B] [TopologicalSpace B] (B₀ : AddSubgroup B) : MeasurableSpace (B ⧸ B₀) -- L5
def quotMean.{u_1} {B : Type u_1} [AddCommGroup B] [TopologicalSpace B] [IsTopologicalAddGroup B] (B₀ : AddSubgroup B) [CompactSpace (B ⧸ B₀)] (F : B → ℂ) : ℂ -- L9
theorem norm_quotMean_le.{u_1} {B : Type u_1} [AddCommGroup B] [TopologicalSpace B] [IsTopologicalAddGroup B] (B₀ : AddSubgroup B) [CompactSpace (B ⧸ B₀)] {F : B → ℂ} {C : ℝ} (h : ∀ (x : B), ‖F x‖ ≤ C) : ‖quotMean B₀ F‖ ≤ C -- L10
theorem quotMean_const_mul.{u_1} {B : Type u_1} [AddCommGroup B] [TopologicalSpace B] [IsTopologicalAddGroup B] {B₀ : AddSubgroup B} [CompactSpace (B ⧸ B₀)] (c : ℂ) (F : B → ℂ) : (quotMean B₀ fun x ↦ c * F x) = c * quotMean B₀ F -- L13
theorem quotMean_const.{u_1} {B : Type u_1} [AddCommGroup B] [TopologicalSpace B] [IsTopologicalAddGroup B] {B₀ : AddSubgroup B} [CompactSpace (B ⧸ B₀)] (c : ℂ) : (quotMean B₀ fun x ↦ c) = c -- L14
theorem IsContPeriodic.apply_out_mk.{u_1} {B : Type u_1} [AddCommGroup B] [TopologicalSpace B] {B₀ : AddSubgroup B} {F : B → ℂ} (h : IsContPeriodic B₀ F) (x : B) : F (Quotient.out ↑x) = F x -- L16
theorem IsContPeriodic.continuous_out.{u_1} {B : Type u_1} [AddCommGroup B] [TopologicalSpace B] {B₀ : AddSubgroup B} {F : B → ℂ} (h : IsContPeriodic B₀ F) : Continuous fun x ↦ F (Quotient.out x) -- L17
-- ... (+4 additional declarations in src/Lib/Adelic/QuotientMeasure/PeriodicMean.lean)
```

### `Lib.Adelic.QuotientMeasure.Unimodular` (`src/Lib/Adelic/QuotientMeasure/Unimodular.lean`)
- **Imports (2):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.General.Measure.SubgroupIntegral`
- **Declarations:** `37` theorems/lemmas, `1` definitions/inductives (`62` reachable kernel constants)
```lean
def cosetProdEquiv.{u_1} {G : Type u_1} [Group G] (N : Subgroup G) : (G ⧸ N) × ↥N ≃ G -- L72
theorem identDistrib_addOrbitMeasure_of_unfold.{u_1, u_2, u_3, u_4, u_5} {H : Type u_1} {X : Type u_2} {Y : Type u_5} [MeasurableSpace H] [MeasurableSpace X] [MeasurableSpace Y] {F : X → Y} [VAdd H X] [MeasurableVAdd₂ H X] {ν : MeasureTheory.Measure H} {μ : MeasureTheory.Measure X} {Z : Type u_3} {L : Type u_4} [MeasurableSpace Z] [MeasurableSpace L] {ρ : MeasureTheory.Measure L} [MeasureTheory.SFinite ρ] [c : HasAddCutoff ν X] {σ : L → H} (s : MeasureTheory.Me... -- L7
theorem identDistrib_orbitMeasure_of_unfold.{u_1, u_2, u_3, u_4, u_5} {H : Type u_1} {X : Type u_2} {Y : Type u_5} [MeasurableSpace H] [MeasurableSpace X] [MeasurableSpace Y] {F : X → Y} [SMul H X] [MeasurableSMul₂ H X] {ν : MeasureTheory.Measure H} {μ : MeasureTheory.Measure X} {Z : Type u_3} {L : Type u_4} [MeasurableSpace Z] [MeasurableSpace L] {ρ : MeasureTheory.Measure L} [MeasureTheory.SFinite ρ] [c : HasCutoff ν X] {σ : L → H} (s : MeasureTheory.MeasureP... -- L7
theorem measurePreserving_smul_prod.{u_1, u_2} {H : Type u_1} {X : Type u_2} [MeasurableSpace H] [MeasurableSpace X] [Group H] [MulAction H X] [MeasurableInv H] [MeasurableSMul₂ H X] {ν : MeasureTheory.Measure H} [MeasureTheory.SFinite ν] {μ : MeasureTheory.Measure X} [MeasureTheory.SFinite μ] [MeasureTheory.SMulInvariantMeasure H X μ] {β : X → ENNReal} (m : Measurable β) : MeasureTheory.MeasurePreserving (fun p ↦ p.2 • p.1) ((μ.withDensity β).prod ν) (μ.withDe... -- L13
theorem measurePreserving_vadd_sum.{u_1, u_2} {H : Type u_1} {X : Type u_2} [MeasurableSpace H] [MeasurableSpace X] [AddGroup H] [AddAction H X] [MeasurableNeg H] [MeasurableVAdd₂ H X] {ν : MeasureTheory.Measure H} [MeasureTheory.SFinite ν] {μ : MeasureTheory.Measure X} [MeasureTheory.SFinite μ] [MeasureTheory.VAddInvariantMeasure H X μ] {β : X → ENNReal} (m : Measurable β) : MeasureTheory.MeasurePreserving (fun p ↦ p.2 +ᵥ p.1) ((μ.withDensity β).prod ν) (μ.wit... -- L13
theorem IsCutoff.measurePreserving.{u_1, u_2} {H : Type u_1} {X : Type u_2} [MeasurableSpace H] [MeasurableSpace X] [Group H] [MulAction H X] [MeasurableInv H] [MeasurableSMul₂ H X] {ν : MeasureTheory.Measure H} [MeasureTheory.SFinite ν] {μ : MeasureTheory.Measure X} [MeasureTheory.SFinite μ] [MeasureTheory.SMulInvariantMeasure H X μ] {β : X → ENNReal} [ν.IsInvInvariant] : IsCutoff ν β → MeasureTheory.MeasurePreserving (fun p ↦ p.2 • p.1) ((μ.withDensity β).pro... -- L17
theorem IsAddCutoff.measurePreserving.{u_1, u_2} {H : Type u_1} {X : Type u_2} [MeasurableSpace H] [MeasurableSpace X] [AddGroup H] [AddAction H X] [MeasurableNeg H] [MeasurableVAdd₂ H X] {ν : MeasureTheory.Measure H} [MeasureTheory.SFinite ν] {μ : MeasureTheory.Measure X} [MeasureTheory.SFinite μ] [MeasureTheory.VAddInvariantMeasure H X μ] {β : X → ENNReal} [ν.IsNegInvariant] : IsAddCutoff ν β → MeasureTheory.MeasurePreserving (fun p ↦ p.2 +ᵥ p.1) ((μ.withDens... -- L17
-- ... (+31 additional declarations in src/Lib/Adelic/QuotientMeasure/Unimodular.lean)
```

### `Lib.Adelic.Reduction.Defs` (`src/Lib/Adelic/Reduction/Defs.lean`)
- **Imports (2):** `Lib.Adelic.Reduction.MahlerForms`, `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Declarations:** `19` theorems/lemmas, `13` definitions/inductives (`59` reachable kernel constants)
```lean
def Space.quotMeasure {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) : MeasureTheory.Measure (G E s) -- L10
def typeKernel {E n : Type} [Field E] [CMType E] [Fintype n] (l : NumberField.InfinitePlace E → n → ℤ) (s : n → ℤˣ) (x : GInf E s) : ℂ -- L62
def realConv {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (k : GInf E s → ℂ) (F : G E s → ℂ) (g : G E s) : ℂ -- L63
def finRightRep (E : Type) {n : Type} [Field E] [CMType E] [Fintype n] (s : n → ℤˣ) : Representation ℂ (Gf E n) (G E s → ℂ) -- L64
theorem encard_hermitian_le.{u_1, u_2} {E' : Type u_1} {n' : Type u_2} [Field E'] [CMType E'] [Fintype n'] {B : Set (Matrix n' n' (𝔸 E'))} (hB : IsCompact B) : ∃ C, C ≠ ⊤ ∧ ∀ (x : n' → ℤ), ↑{T | T.conjTranspose = T ∧ (Matrix.of fun i j ↦ ↑(twoAtInfinity E' ^ (-(x i + x j))) * toAdele (T i j)) ∈ B}.encard ≤ C * ENNReal.ofReal ((2 ^ numInfPlaces E') ^ ∑ i, ∑ j, (x i + x j).toNat) -- L12
theorem Space.ideleAbs_det_x.{u_1, u_2} {E' : Type u_1} {n' : Type u_2} [Field n'] [CMType n'] [Fintype E'] {s : E' → ℤˣ} (V : Space n' E' s) : ideleAbs (Matrix.GeneralLinearGroup.det V.x) = 1 -- L20
theorem Space.lintegral_encard_ne_top.{u_3} {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {t : Type u_3} [Fintype t] {Ω : Set (Matrix n t (𝔸 E))} (hΩ : IsCompact Ω) (z : Nonempty n → 2 * Fintype.card t < Fintype.card n) : ∫⁻ (g : G E s), ↑{ξ | ↑(↑(V.toRatCoords g))⁻¹ * ξ.map ⇑toAdele ∈ Ω}.encard ∂V.quotMeasure ≠ ⊤ -- L21
theorem Space.isFiniteMeasure_quotMeasure {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) : MeasureTheory.IsFiniteMeasure V.quotMeasure -- L60
-- ... (+24 additional declarations in src/Lib/Adelic/Reduction/Defs.lean)
```

### `Lib.Adelic.Reduction.FirstMinimum` (`src/Lib/Adelic/Reduction/FirstMinimum.lean`)
- **Imports (1):** `Lib.Adelic.Unitary.SpaceBasic`
- **Declarations:** `11` theorems/lemmas, `0` definitions/inductives (`15` reachable kernel constants)
```lean
theorem Space.stdForm_dotProduct_fst.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (a b : n → 𝔸 E) (w : NumberField.InfinitePlace E) : (star a ⬝ᵥ (stdForm E s).mulVec b).1 w = (star fun x ↦ (a x).1 w) ⬝ᵥ (signMatrix s).mulVec fun x ↦ (b x).1 w -- L7
theorem Space.move_vecAtPoint.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} (g : G E s) (ξ : n → E) : (V.move g).vecAtPoint ξ = g⁻¹.mat.mulVec (V.vecAtPoint ξ) -- L10
theorem Space.exists_smul_mem_baseLattice.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} (ξ : n → E) : ∃ N, N ≠ 0 ∧ N • ξ ∈ V.baseLattice -- L11
theorem Space.le_firstMinimum_iff.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} {l : ℝ} : l ≤ V.firstMinimum ↔ l ≤ 1 ∧ ∀ y ∈ V.baseLattice, y ≠ 0 → l ≤ ‖V.archCoords y‖ -- L13
theorem Space.firstMinimum_le.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} {y : n → E} : y ∈ V.baseLattice → y ≠ 0 → V.firstMinimum ≤ ‖V.archCoords y‖ -- L14
theorem Space.firstMinimum_le_one.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} : V.firstMinimum ≤ 1 -- L15
-- ... (+5 additional declarations in src/Lib/Adelic/Reduction/FirstMinimum.lean)
```

### `Lib.Adelic.Reduction.MahlerForms` (`src/Lib/Adelic/Reduction/MahlerForms.lean`)
- **Imports (1):** `Lib.Adelic.Unitary.SpaceBasic`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`11` reachable kernel constants)
```lean
theorem exists_eq_zero_of_zpow_mul_mem.{u_1} {E : Type u_1} [Field E] [CMType E] {B : Set (𝔸 E)} (hB : IsCompact B) : ∃ c, ∀ e < c, ∀ {a : E}, ↑(twoAtInfinity E ^ (-e)) * toAdele a ∈ B → a = 0 -- L4
theorem isCompact_setOf_le_ideleAbs_det.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {M : Set (Matrix n n (𝔸 E))} (hM : IsCompact M) {c : ℝ} (hc : 0 < c) : IsCompact {A | ↑A ∈ M ∧ c ≤ ideleAbs (Matrix.GeneralLinearGroup.det A)} -- L9
theorem exists_compact_gram_entry.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {M : Set (GL n (𝔸 E))} {K : Set (Matrix n n (𝔸 E))} (hM : IsCompact M) (hK : IsCompact K) : ∃ B, IsCompact B ∧ ∀ {J : Matrix n n E} {y : GL n (𝔸 E)} {x : n → ℤ} {Y : GL n E}, (↑y).conjTranspose * J.map ⇑toAdele * ↑y ∈ K → Y ∈ profileBases M x y → ∀ (i j : n), ↑(twoAtInfinity E ^ (-(x i + x j))) * toAdele (((↑Y).conjTranspose * J * ↑Y) i j) ∈ B -- L14
theorem exists_isCompact_profileBases.{u_1, u_2} (E : Type u_1) [Field E] [CMType E] (n : Type u_2) [Fintype n] : ∃ M c, IsCompact M ∧ ∀ (y : GL n (𝔸 E)), ∃ x, ∃ Y ∈ profileBases M x y, 1 ≤ ideleAbs (Matrix.GeneralLinearGroup.det y) → ∑ i, x i ≤ c -- L16
theorem exists_finite_gram.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {K : Set (GL n (𝔸 E))} (hK : IsCompact K) : ∃ F C, F.Finite ∧ IsCompact C ∧ ∀ (J : GL n E) (y : GL n (𝔸 E)), star y * (Matrix.GeneralLinearGroup.map toAdele) J * y ∈ K → ∃ Y d, have W := (star Y * J)⁻¹; have Z := ↑W * Matrix.diagonal d; (∀ (i j : { i // d i ≠ 1 }), ((↑Y).conjTranspose * ↑J * ↑Y) ↑i ↑j = 0) ∧ ((Matrix.GeneralLinearGroup.map (RingHom.snd (NumberFi... -- L22
```

### `Lib.Adelic.Transference.MassBasic` (`src/Lib/Adelic/Transference/MassBasic.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.AdditiveCharBasic`, `Lib.Adelic.Reduction.FirstMinimum`, `Lib.Adelic.Reduction.MahlerForms`
- **Declarations:** `14` theorems/lemmas, `1` definitions/inductives (`29` reachable kernel constants)
```lean
def Space.shortBasisConst.{u_3, u_4} (E : Type u_3) (n : Type u_4) [Field E] [NumberField E] [Fintype n] (N : ℕ) : ℕ -- L37
theorem Space.exists_norm_sub_archCoords_le.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {d : NumberField.RingOfIntegers E} (hd : d ≠ 0) (h : d ∈ differentIdeal ℤ (NumberField.RingOfIntegers E)) (u : EuclideanSpace ℂ (NumberField.InfinitePlace E × n)) : ∃ a ∈ V.baseLattice, ‖u - V.archCoords ((2 / ↑d) • a)‖ ≤ (2 * (↑(numInfPlaces E) * ↑(Fintype.card n))) ^ 2 / V.firstMinimum -- L9
theorem Space.exists_short_basis.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {N : ℕ} [NeZero N] (h : ↑N ∈ differentIdeal ℤ (NumberField.RingOfIntegers E)) : ∃ Y, ∀ (j : n), (↑Y).col j ∈ V.latticeBall (↑(Space.shortBasisConst E n N) / V.firstMinimum) -- L39
theorem Space.exists_short_basis_stdSpace.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] {N : ℕ} [NeZero N] (h : ↑N ∈ differentIdeal ℤ (NumberField.RingOfIntegers E)) (g : Gf E n) : ∃ Y, IsIntMatrix (Ô E) (↑↑g⁻¹ * (↑Y).map ⇑(algebraMap E (𝔸f E))) ∧ ∀ (φ : E →+* ℂ) (i j : n), ‖φ (↑Y i j)‖ ≤ ↑(Space.shortBasisConst E n N) -- L50
theorem exists_rat_near_of_mem_differentIdeal {E : Type} [Field E] [CMType E] {d : NumberField.RingOfIntegers E} (hd : d ≠ 0) (hN' : d ∈ differentIdeal ℤ (NumberField.RingOfIntegers E)) (z : NumberField.InfinitePlace E → ℂ) (y : 𝔸f E) : ∃ a, y - (algebraMap E (𝔸f E)) a ∈ Ô E ∧ ∀ (w : NumberField.InfinitePlace E), ‖z w - (Φ w) a‖ ≤ (2 * ↑(numInfPlaces E)) ^ 2 * ‖(Φ w) ↑d‖ -- L55
theorem Space.exists_short_basis_matrix.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) : ∃ c, ∀ (g : G E s), ∃ Y, ∀ (j : n), (↑Y).col j ∈ (V.move g).latticeBall (↑c * V.height g) -- L58
theorem Space.exists_isCompact_of_bounded_frame.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {C : Set (Matrix n n (𝔸 E))} (c : IsCompact C) (H : Subgroup (GL n E)) : ∃ K, IsCompact K ∧ ∀ (g : G E s) (r : ↥H), ↑↑(V.toRatCoords g⁻¹) * (↑↑r).map ⇑toAdele ∈ C → ∃ γ, V.ratEmbed γ * g ∈ K ∧ ↑γ ∈ H -- L59
-- ... (+8 additional declarations in src/Lib/Adelic/Transference/MassBasic.lean)
```

### `Lib.Adelic.Unitary.CongruenceLevel` (`src/Lib/Adelic/Unitary/CongruenceLevel.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.Adelic.Hecke.ClassMean`, `Lib.General.LinearAlgebra.ColumnLattices`
- **Declarations:** `56` theorems/lemmas, `19` definitions/inductives (`96` reachable kernel constants)
```lean
inductive IsSmoothRep.{u_1, u_2} {G : Type u_1} {V : Type u_2} [Group G] [AddCommGroup V] [_root_.Module ℂ V] [TopologicalSpace G] (ρ : Representation ℂ G V) : Prop -- L8
def IsUnitary.{u_1, u_2} {G : Type u_1} {V : Type u_2} [Group G] [AddCommGroup V] [_root_.Module ℂ V] (ρ : Representation ℂ G V) (B : V →ₗ⋆[ℂ] V →ₗ[ℂ] ℂ) : Prop -- L9
def compactMean.{u_1, u_2} {G : Type u_1} {V : Type u_2} [Group G] [AddCommGroup V] [_root_.Module ℂ V] (ρ : Representation ℂ G V) (H : Subgroup G) [TopologicalSpace G] [IsTopologicalGroup G] [IsSmoothRep ρ] [CompactSpace ↥H] : Module.End ℂ V -- L15
def reduceGL.{u_1, u_5} {n : Type u_1} {E : Type u_5} [Fintype n] [Field E] [NumberField E] {w : FinPlace E} : ↥(intGL n Valued.v.integer) →* GL n (ResField w) -- L36
theorem IsSmoothRep.eventually_fixed.{u_1, u_2} {G : Type u_1} {V : Type u_2} {inst✝ : Group G} {inst✝¹ : AddCommGroup V} {inst✝² : _root_.Module ℂ V} {inst✝³ : TopologicalSpace G} {ρ : Representation ℂ G V} [self : IsSmoothRep ρ] (x : V) : ∀ᶠ (g : G) in nhds 1, (ρ g) x = x -- L8
theorem apply_compactMean.{u_1, u_2} {G : Type u_1} {V : Type u_2} [Group G] [AddCommGroup V] [_root_.Module ℂ V] {ρ : Representation ℂ G V} {H : Subgroup G} [TopologicalSpace G] [IsTopologicalGroup G] [IsSmoothRep ρ] [CompactSpace ↥H] {h : G} (hh : h ∈ H) (x : V) : (ρ h) ((compactMean ρ H) x) = (compactMean ρ H) x -- L18
theorem compactMean_apply.{u_1, u_2} {G : Type u_1} {V : Type u_2} [Group G] [AddCommGroup V] [_root_.Module ℂ V] {ρ : Representation ℂ G V} {H : Subgroup G} [TopologicalSpace G] [IsTopologicalGroup G] [IsSmoothRep ρ] [CompactSpace ↥H] {h : G} (hh : h ∈ H) (x : V) : (compactMean ρ H) ((ρ h) x) = (compactMean ρ H) x -- L19
theorem map_compactMean_of_const.{u_1, u_2, u_3} {G : Type u_1} {V : Type u_3} {W : Type u_2} [Group G] [AddCommGroup V] [_root_.Module ℂ V] [AddCommGroup W] [_root_.Module ℂ W] {ρ : Representation ℂ G V} {H : Subgroup G} {x : V} [TopologicalSpace G] [IsTopologicalGroup G] [IsSmoothRep ρ] [CompactSpace ↥H] {σ : ℂ →+* ℂ} (φ : V →ₛₗ[σ] W) {c : W} (h : ∀ h ∈ H, φ ((ρ h) x) = c) : φ ((compactMean ρ H) x) = c -- L20
-- ... (+67 additional declarations in src/Lib/Adelic/Unitary/CongruenceLevel.lean)
```

### `Lib.Adelic.Unitary.SpaceBasic` (`src/Lib/Adelic/Unitary/SpaceBasic.lean`)
- **Imports (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.GaloisRep.BaseChange.OrbitClassSum`
- **Declarations:** `30` theorems/lemmas, `10` definitions/inductives (`46` reachable kernel constants)
```lean
def dilationGroup.{u_1, u_2, u_3} {n : Type u_3} [Fintype n] {R : Type u_1} [CommRing R] [StarRing R] {m : Type u_2} (A : Matrix n m R) {J : Matrix n n R} : Subgroup (↥(U J) × Rˣ) -- L21
def Space.archCoords.{u_1, u_2} {n : Type u_1} [Fintype n] {E : Type u_2} [Field E] [CMType E] {s : n → ℤˣ} (V : Space E n s) : (n → E) →+ EuclideanSpace ℂ (NumberField.InfinitePlace E × n) -- L23
def Space.latticeBall.{u_1, u_2} {n : Type u_1} [Fintype n] {E : Type u_2} [Field E] [CMType E] {s : n → ℤˣ} (V : Space E n s) (r : ℝ) : Set (n → E) -- L24
def Space.firstMinimum.{u_1, u_2} {n : Type u_1} [Fintype n] {E : Type u_2} [Field E] [CMType E] {s : n → ℤˣ} (V : Space E n s) : ℝ -- L25
theorem lintegral_encard_rat_points.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] (y : GL n (𝔸 E)) {S : Set (n → 𝔸 E)} (hS : MeasurableSet S) : ENNReal.ofReal (ideleAbs (Matrix.GeneralLinearGroup.det y)) * MeasureTheory.volume S = ∫⁻ (x : n → 𝔸 E), ↑{ξ | (↑y⁻¹).mulVec (⇑toAdele ∘ ξ + x) ∈ S}.encard ∂(ratVectors E n).qms MeasureTheory.volume -- L8
theorem minkowski_first.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] (y : GL n (𝔸 E)) : ENNReal.ofReal (ideleAbs (Matrix.GeneralLinearGroup.det y)) ≤ ENNReal.ofReal (((2 * NumberField.rootDiscr E) ^ numInfPlaces E) ^ Fintype.card n) * ↑{ξ | ∀ (i : n), (↑y⁻¹).mulVec (⇑toAdele ∘ ξ) i ∈ Metric.ball 0 1 ×ˢ ↑(Ô E)}.encard -- L12
theorem exists_ne_zero_inv_mulVec_mem.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] (y : GL n (𝔸 E)) (h : ((2 * NumberField.rootDiscr E) ^ numInfPlaces E) ^ Fintype.card n < ideleAbs (Matrix.GeneralLinearGroup.det y)) : ∃ ξ, (∀ (i : n), (↑y⁻¹).mulVec (⇑toAdele ∘ ξ) i ∈ Metric.ball 0 1 ×ˢ ↑(Ô E)) ∧ ξ ≠ 0 -- L19
theorem G.isClosedEmbedding_mat.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} : Topology.IsClosedEmbedding G.mat -- L30
-- ... (+32 additional declarations in src/Lib/Adelic/Unitary/SpaceBasic.lean)
```

### `Lib.Adelic.Unitary.SpaceDefs` (`src/Lib/Adelic/Unitary/SpaceDefs.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.LinearAlgebra.ValuedMatrix`, `Lib.General.Measure.SubgroupIntegral`
- **Declarations:** `28` theorems/lemmas, `37` definitions/inductives (`94` reachable kernel constants)
```lean
def evalInf.{u_1} {E : Type u_1} [Field E] [NumberField E] (v : NumberField.InfinitePlace E) : 𝔸 E →+* ℂ -- L9
def locGL.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] (w : FinPlace E) : GL n (LocField w) →* GL n (𝔸f E) -- L11
def Kw.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] (n : Type u_2) [Fintype n] (w : FinPlace E) : Subgroup (GL n (LocField w)) -- L23
def basicDoubleCoset.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] (n : Type u_2) [Fintype n] (w : FinPlace E) (j : ℕ) : Set (GL n (LocField w)) -- L24
theorem matrix_ext_evalAt.{u_1, u_3, u_4} {E : Type u_1} [Field E] [NumberField E] {m : Type u_3} {n : Type u_4} {M N : Matrix m n (𝔸f E)} (h : ∀ (u : FinPlace E), M.map ⇑(evalAt u) = N.map ⇑(evalAt u)) : M = N -- L8
theorem evalInf_apply.{u_1} {E : Type u_1} [Field E] [NumberField E] (v : NumberField.InfinitePlace E) (x : (NumberField.InfinitePlace E → ℂ) × 𝔸f E) : (evalInf v) x = x.1 v -- L9
theorem matrix_ext_𝔸.{u_1, u_3, u_4} {E : Type u_1} [Field E] [NumberField E] {m : Type u_3} {n : Type u_4} {M N : Matrix m n (𝔸 E)} (h₁ : ∀ (w : NumberField.InfinitePlace E), M.map ⇑(evalInf w) = N.map ⇑(evalInf w)) (h₂ : M.map ⇑(RingHom.snd (NumberField.InfinitePlace E → ℂ) (𝔸f E)) = N.map ⇑(RingHom.snd (NumberField.InfinitePlace E → ℂ) (𝔸f E))) : M = N -- L10
theorem evalAt_locGL.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] (w : FinPlace E) (g : GL n (LocField w)) : (Matrix.GeneralLinearGroup.map (evalAt w)) ((locGL w) g) = g -- L12
-- ... (+57 additional declarations in src/Lib/Adelic/Unitary/SpaceDefs.lean)
```

### `Lib.Adelic.Unitary.SpaceGram` (`src/Lib/Adelic/Unitary/SpaceGram.lean`)
- **Imports (2):** `Lib.Adelic.Unitary.SpaceDefs`, `Lib.Weil.GaussSum.LocalHomUnit`
- **Declarations:** `11` theorems/lemmas, `0` definitions/inductives (`11` reachable kernel constants)
```lean
theorem stdForm_mul_self.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} : stdForm E s * stdForm E s = 1 -- L6
theorem stdForm_one.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} : stdForm E 1 = 1 -- L8
theorem isUnit_stdForm.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} : IsUnit (stdForm E s) -- L9
theorem stdForm_conjTranspose.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} {s : n → ℤˣ} : (stdForm E s).conjTranspose = stdForm E s -- L12
theorem conjTranspose_map_toAdele.{u_1, u_2, u_3} {E : Type u_1} [Field E] [CMType E] {m : Type u_2} {k : Type u_3} (a : Matrix m k E) : (a.map ⇑toAdele).conjTranspose = a.conjTranspose.map ⇑toAdele -- L13
theorem Space.map_J.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) : V.J.map ⇑toAdele = (↑V.x⁻¹).conjTranspose * stdForm E s * ↑V.x⁻¹ -- L14
-- ... (+5 additional declarations in src/Lib/Adelic/Unitary/SpaceGram.lean)
```

### `Lib.Adelic.Witt.FrameAction` (`src/Lib/Adelic/Witt/FrameAction.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Declarations:** `22` theorems/lemmas, `4` definitions/inductives (`37` reachable kernel constants)
```lean
def HasLeftInv.{u_1, u_2, u_3} {R : Type u_1} {n : Type u_2} {k : Type u_3} [CommRing R] [Fintype n] (X : Matrix n k R) : Prop -- L7
def colSpan.{u_1, u_2, u_3} {R : Type u_1} {n : Type u_2} {k : Type u_3} [CommRing R] (X : Matrix n k R) [Fintype k] : Submodule R (n → R) -- L8
def IsPrimitiveMatrix.{u_1, u_2, u_3} {R : Type u_1} {n : Type u_2} {k : Type u_3} [CommRing R] [Fintype n] (O : Subring R) (X : Matrix n k R) : Prop -- L9
def quasiReflection.{u_1, u_2} {R : Type u_1} {n : Type u_2} [CommRing R] [Fintype n] [StarRing R] {J : Matrix n n R} (hJ : J.conjTranspose = J) (hJ' : IsUnit J) (v : n → R) (σ : Rˣ) (h : ↑σ + star ↑σ = star v ⬝ᵥ J.mulVec v) : ↥(U J) -- L14
theorem star_form.{u_1, u_2} {R : Type u_1} {n : Type u_2} [CommRing R] [Fintype n] [StarRing R] {J : Matrix n n R} (hJ : J.conjTranspose = J) (u v : n → R) : star (star u ⬝ᵥ J.mulVec v) = star v ⬝ᵥ J.mulVec u -- L12
theorem transvectionGL_mem_intGL.{u_1, u_2} {A : Type u_2} {n : Type u_1} [CommRing A] {R : Subring A} [Fintype n] {i j : n} {a : A} (h : i ≠ j) : a ∈ R → transvectionGL h a ∈ intGL n R -- L20
theorem isValuationPair_top.{u_1} {A : Type u_1} [CommRing A] [IsDomain A] [ValuationRing A] : IsValuationPair ⊤ -- L22
theorem IsValuationPair.hermite.{u_1, u_2, u_3} {A : Type u_3} {n : Type u_1} {k : Type u_2} [CommRing A] {R : Subring A} [Fintype n] [Fintype k] (val : IsValuationPair R) (ι : k ↪ n) (y : Matrix n k A) (wt : k → ℕ := 0) : ∃ U ∈ intGL n R, ∃ D, D.BlockTriangular wt ∧ y = (↑U).submatrix id ⇑ι * D ∧ (↑U⁻¹).submatrix (⇑ι) id * y = D -- L25
-- ... (+18 additional declarations in src/Lib/Adelic/Witt/FrameAction.lean)
```

### `Lib.Adelic.Witt.SpaceOperations` (`src/Lib/Adelic/Witt/SpaceOperations.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.DiscreteSeries.Bruhat.EichlerMaps`, `Lib.GaloisRep.Hilbert90.UnitaryHilbert90`
- **Declarations:** `22` theorems/lemmas, `16` definitions/inductives (`46` reachable kernel constants)
```lean
def blockGL.{u_1, u_2, u_3} {m : Type u_1} {n : Type u_2} {R : Type u_3} [Fintype m] [Fintype n] [CommRing R] : GL m R × GL n R →* GL (m ⊕ n) R -- L60
def reindexGL.{u_1, u_2, u_3} {m : Type u_1} {n : Type u_2} {R : Type u_3} [Fintype m] [Fintype n] [CommRing R] (e : m ≃ n) : GL m R ≃* GL n R -- L67
def U.sum.{u_1, u_2, u_3} {m : Type u_1} {n : Type u_2} {R : Type u_3} [Fintype m] [Fintype n] [CommRing R] [StarRing R] {J : Matrix m m R} {J' : Matrix n n R} {J'' : Matrix (m ⊕ n) (m ⊕ n) R} (h : Matrix.fromBlocks J 0 0 J' = J'') : ↥(U J) × ↥(U J') →* ↥(U J'') -- L68
def U.blockSumOne.{u_1, u_2, u_3} {m : Type u_1} {n : Type u_2} {R : Type u_3} [Fintype m] [Fintype n] [CommRing R] [StarRing R] : ↥(U 1) × ↥(U 1) →* ↥(U 1) -- L70
theorem IsPrimitiveMatrix.exists_map_subtype_eq.{u_2, u_3, u_4} {n : Type u_2} {k : Type u_3} [Fintype n] {R : Type u_4} [CommRing R] {O : Subring R} {X : Matrix n k R} : IsPrimitiveMatrix O X → ∃ Y, HasLeftInv Y ∧ Y.map ⇑O.subtype = X -- L9
theorem isPrimitiveMatrix_iff.{u_2, u_4} {n : Type u_2} [Fintype n] {R : Type u_4} [CommRing R] {O : Subring R} {g : Matrix n n R} : IsPrimitiveMatrix O g ↔ ∃ x ∈ intGL n O, ↑x = g -- L11
theorem exists_isUnit_sub_star_Ohat.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] [StablyUnram E] : ∃ z, IsUnit (z - star z) -- L13
theorem witt_Ô.{u_1, u_2, u_3} {E : Type u_1} {n : Type u_2} {k : Type u_3} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] [Fintype k] [StablyUnram E] {X Y : Matrix n k (𝔸f E)} (hX : IsPrimitiveMatrix (Ô E) X) (hY : IsPrimitiveMatrix (Ô E) Y) (h : X.conjTranspose * X = Y.conjTranspose * Y) : ∃ g ∈ Kf E n, ↑↑g * X = Y -- L15
-- ... (+30 additional declarations in src/Lib/Adelic/Witt/SpaceOperations.lean)
```

## Lib.Analytic

### `Lib.Analytic.Landau.PolarLandau` (`src/Lib/Analytic/Landau/PolarLandau.lean`)
- **Imports (1):** `Lib.General.NumberTheory.QuadFieldSplitting`
- **Declarations:** `10` theorems/lemmas, `1` definitions/inductives (`14` reachable kernel constants)
```lean
def IsPolar (E : ℝ → ℝ) (r : ℂ → ℂ) : Prop -- L12
theorem quadTwist_apply {N : ℕ} (χ : DirichletCharacter ℂ N) (d : ℕ) [Fact (Nat.Prime d)] (n : ℤ) : (quadTwist χ d) ↑n = χ ↑n * ↑(legendreSym d n) -- L5
theorem quadTwist_ne_one {N : ℕ} (χ : DirichletCharacter ℂ N) (d : ℕ) [Fact (Nat.Prime d)] (hd : d ≠ 2) (h : N.Coprime d) : quadTwist χ d ≠ 1 -- L8
theorem integrableOn_laplace_of_abs_le {E : ℝ → ℝ} {s : ℂ} {C : ℝ} (m : Measurable E) (h : ∀ v ≥ 0, |E v| ≤ C * Real.exp v) (hs : 2 < s.re) : MeasureTheory.IntegrableOn (fun v ↦ ↑(E v) * Complex.exp ((1 - s) * ↑v)) (Set.Ioi 0) MeasureTheory.volume -- L16
theorem laplace_pow {s : ℂ} (h : (-s).re < 0) (k : ℕ) : ∫ (t : ℝ) in Set.Ioi 0, ↑t ^ k * Complex.exp (-s * ↑t) = ↑k.factorial / s ^ (k + 1) -- L20
theorem analyticAt_entireL {N : ℕ} (χ : DirichletCharacter ℂ N) [NeZero N] (s : ℂ) : AnalyticAt ℂ (entireL χ) s -- L24
theorem entireL_ne_zero {N : ℕ} (χ : DirichletCharacter ℂ N) [NeZero N] {s : ℂ} (hs : 1 ≤ s.re) : entireL χ s ≠ 0 -- L26
-- ... (+4 additional declarations in src/Lib/Analytic/Landau/PolarLandau.lean)
```

### `Lib.Analytic.QuadraticTwist.ZeroFreeTwist` (`src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean`)
- **Imports (2):** `Lib.Analytic.Landau.PolarLandau`, `Lib.General.NumberTheory.ZeroSymmetry`
- **Declarations:** `26` theorems/lemmas, `4` definitions/inductives (`47` reachable kernel constants)
```lean
def gaussianMonomial (j : Fin 2) (x : ℝ) : ℝ -- L46
def gaussianTheta (j : Fin 2) (c : ℕ → ℂ) (t : ℝ) : ℂ -- L47
def thetaTailIntegral (j : Fin 2) (c : ℕ → ℂ) (r : ℝ) : ℝ -- L48
def gaussianMellin (j : Fin 2) : ℂ → ℂ -- L49
theorem entireL.fun_cases_unfolding {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) (motive : (ℂ → ℂ) → Prop) (case1 : χ = 1 → motive (DirichletCharacter.LFunctionTrivChar₁ N)) (case2 : ¬χ = 1 → motive (DirichletCharacter.LFunction χ)) : motive (entireL χ)
theorem norm_gaussSum_of_isPrimitive {q : ℕ} [NeZero q] {χ : DirichletCharacter ℂ q} (hχ : χ.IsPrimitive) : ‖gaussSum χ ZMod.stdAddChar‖ = √↑q -- L8
theorem polya_vinogradov {q : ℕ} [NeZero q] {χ : DirichletCharacter ℂ q} (h : χ ≠ 1) (X : ℕ) : ‖∑ v ∈ Finset.Ioc 0 X, χ ↑v‖ ≤ 2 * √↑q * (1 + Real.log ↑q) -- L12
theorem mellin_differentiableOn_and_bounded {D : ℝ} {f : ℝ → ℂ} (b : ∀ {t : ℝ}, 0 < t → ‖f t‖ ≤ D * Real.exp (-t)) (m : MeasureTheory.AEStronglyMeasurable f MeasureTheory.volume := by fun_prop (disch := simp) [gaussianTheta, gaussianMonomial]) : DifferentiableOn ℂ (mellin f) {z | 0 < z.re} ∧ ∃ G, ∀ (z : ℂ), z.re ∈ Set.Icc 2⁻¹ 2 → ‖mellin f z‖ ≤ G -- L51
-- ... (+22 additional declarations in src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean)
```

## Lib.CM

### `Lib.CM.FormalGroup.FormalHeight` (`src/Lib/CM/FormalGroup/FormalHeight.lean`)
- **Imports (2):** `Lib.CM.Genus.QuadraticZeta`, `Lib.CM.LocalHeight.EulerAdditionFormula`
- **Declarations:** `10` theorems/lemmas, `1` definitions/inductives (`19` reachable kernel constants)
```lean
def CMLattice.galConjugate {d : ℕ} (C : CMLattice d) [PrimeSevenModEight d] (σ : Gal(ℂ/↥(QuadField d))) : CMLattice d -- L46
theorem conj_isogeny_mem_lattice {d d' : ℕ} {C D : CMLattice d} {a : ℂ} [PrimeSevenModEight d] (σ : Gal(ℂ/↥(QuadField d))) {C' D' : CMLattice d'} {N : ℕ} (h : C'.a₁ = σ C.a₁) (k : D'.a₁ = σ D.a₁) (ha : C.IsIsogeny D.periodPair a N) : (∀ l ∈ C'.Λ, σ a * l ∈ D'.Λ) ∧ (σ a * C'.t ∈ D'.Λ → a * C.t ∈ D.Λ) ∧ ∀ [PrimeSevenModEight d'], a ≠ 0 → C'.IsIsogeny D'.periodPair (σ a) N → (PowerSeries.rescale (σ a)) (thetaQuotient D σ.toRingEquiv D') = thetaQuotient C σ.toRingE... -- L9
theorem map_eq_self_of_mem_quadInt {d : ℕ} {a : ℂ} (σ : Gal(ℂ/↥(QuadField d))) : a ∈ quadInt d → σ a = a -- L25
theorem CMLattice.thetaQuotient_eq_one {d : ℕ} {C D : CMLattice d} [PrimeSevenModEight d] (σ : Gal(ℂ/↥(QuadField d))) (h : D.a₁ = σ C.a₁) : thetaQuotient C σ.toRingEquiv D = 1 -- L27
theorem CMLattice.exists_galConjugate {d : ℕ} (C : CMLattice d) [PrimeSevenModEight d] (σ : Gal(ℂ/↥(QuadField d))) : ∃ C', C'.a₁ = σ C.a₁ -- L37
theorem CMLattice.exists_taylorVia_twistedTranslate_theta {d : ℕ} (C D : CMLattice d) [PrimeSevenModEight d] (σ : Gal(ℂ/↥(QuadField d))) (e : D.a₁ = σ C.a₁) (Ω : ℂ) (H : ∀ {z : ℂ}, z ∈ C.latticeModule ↔ ∃ a ∈ quadInt d, Ω * a = z) (S : Finset ↥(QuadField d)) : ∃ v ∈ D.latticeModule, ∀ x ∈ S, taylorVia (↑σ) (C.twistedTranslate 1 (↑x * Ω) C.θ) = taylorAtZero (D.twistedTranslate 1 (↑x * v) D.θ) -- L47
theorem CMLattice.complex_multiplication_theta {d : ℕ} [PrimeSevenModEight d] (C : CMLattice d) (σ : Gal(ℂ/↥(QuadField d))) {Ω₀ : ℂˣ} (h₀ : C.latticeModule = (QuadField.scaledIdeal d) (Ω₀, 1)) : have D := C.galConjugate σ; ∃ Ω, D.area = ‖↑Ω‖ ^ 2 * √↑d / 2 ∧ ∃ e, ↑Ω * ↑↑e ∈ D.latticeModule ∧ ∃ β a, MapClusterPt β Filter.atTop (⇑(algebraMap (↥(QuadField d)) (𝔸f ↥(QuadField d))) ∘ a) ∧ ∀ (S : Finset ↥(QuadField d)), ∀ x ∈ S, taylorVia (↑σ) (C.twistedTranslate 1 (↑... -- L83
-- ... (+4 additional declarations in src/Lib/CM/FormalGroup/FormalHeight.lean)
```

### `Lib.CM.Genus.QuadraticZeta` (`src/Lib/CM/Genus/QuadraticZeta.lean`)
- **Imports (2):** `Lib.Analytic.Landau.PolarLandau`, `Lib.GaloisRep.Main.LocalEmbedding`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`8` reachable kernel constants)
```lean
theorem isAlgebraic_of_padic {x : ℂ} {c : ℝ} (h : ∀ (ι : ℂ ≃+* PadicAlgCl 2), ‖(complexToCp ι) x‖ ≤ c) : IsAlgebraic ℚ x -- L3
theorem QuadField.classGroup_sq_bijective {d : ℕ} [PrimeSevenModEight d] : Function.Bijective fun x ↦ x ^ 2 -- L19
theorem QuadField.eulerProd_one_eq_zeta_mul {d : ℕ} [PrimeSevenModEight d] {s : ℝ} (h : 1 < s) : eulerProd 1 s = riemannZeta ↑s * entireL (quadTwist 1 d) ↑s -- L38
```

### `Lib.CM.LocalHeight.EulerAdditionFormula` (`src/Lib/CM/LocalHeight/EulerAdditionFormula.lean`)
- **Imports (2):** `Lib.CM.LocalHeight.IsogenyIntegrality`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Declarations:** `8` theorems/lemmas, `2` definitions/inductives (`14` reachable kernel constants)
```lean
def normPairClosure {p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p] (d : ℕ) : Set (ℂ_[p] × ℂ_[p]) -- L71
def CMLattice.multiPhiRing {d : ℕ} {C : CMLattice d} {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] {I X : Type} [Fintype I] [Fintype X] (μ : I → X → ℂ_[p]) : Subring (MvPowerSeries X ℂ_[p]) -- L137
theorem kronecker_limit (L : PeriodPair) (k : ℝ) (hk : 0 < k) : ∃ F, F 1 = Real.pi * k ∧ HasDerivWithinAt F (F 1 * (2 * Real.eulerMascheroniConstant - Real.log (L.area / k / Real.pi ^ 2) - Real.log ‖L.g₂ ^ 3 - 27 * L.g₃ ^ 2‖ / 6)) (Set.Ioi 1) 1 ∧ ∀ s ∈ Set.Ioo 1 2, HasSum (fun l ↦ (s - 1) * (‖↑l‖ ^ 2 / k / L.area) ^ (-s)) (F s) -- L6
theorem map_sqrt_neg_sq {p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p] (d : ℕ) : ιₚ (Complex.I * ↑√↑d) ^ 2 = -↑d -- L70
theorem sqrt_neg_mem_quadInt (d : ℕ) [PrimeSevenModEight d] : Complex.I * ↑√↑d ∈ quadInt d -- L72
theorem QuadField.exists_map_eq_and_map_star_eq_pow.{u_1} {p : ℕ} [hp : Fact (Nat.Prime p)] (d : ℕ) [PrimeSevenModEight d] {k : Type u_1} [Field k] [CharP k p] (φ : NumberField.RingOfIntegers ↥(QuadField d) →+* k) (z : k) (h : z ^ primeNorm d p = z) : ∃ a, φ a = z ∧ φ (star a) = z ^ p -- L74
theorem mem_normPairClosure_of_pow_eq {p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p] (d : ℕ) [PrimeSevenModEight d] {ζ : ℂ_[p]} (N : ‖ζ‖ = 1) (h : ζ ^ primeNorm d p = ζ) : (ζ, ζ ^ (p + 1)) ∈ normPairClosure d -- L81
theorem CMLattice.exists_log_theta {p d : ℕ} [Fact (Nat.Prime p)] [PrimeSevenModEight d] (C : CMLattice d) [PadicPlace p] : ∃ L L₂, PowerSeries.constantCoeff L = 0 ∧ (PowerSeries.coeff 1) L = 0 ∧ taylorVia ιₚ C.θ = expSubst (-L) ∧ PowerSeries.derivative (PowerSeries.derivative L) = PowerSeries.C L₂ + taylorVia ιₚ C.translatedWp ∧ ‖ιₚ (Complex.I * ↑√↑d) * L₂‖ ≤ 1 ∧ ∀ x ∈ normPairClosure d, (PowerSeries.rescale x.1) (taylorVia ιₚ C.translatedWpDeriv) ∈ C.phiSerie... -- L100
-- ... (+2 additional declarations in src/Lib/CM/LocalHeight/EulerAdditionFormula.lean)
```

### `Lib.CM.LocalHeight.IsogenyIntegrality` (`src/Lib/CM/LocalHeight/IsogenyIntegrality.lean`)
- **Imports (2):** `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.Algebra.JetChainRule`
- **Declarations:** `43` theorems/lemmas, `6` definitions/inductives (`63` reachable kernel constants)
```lean
def expSubst.{u_1} {p : ℕ} [hp : Fact (Nat.Prime p)] {σ : Type u_1} (a : MvPowerSeries σ ℂ_[p]) : MvPowerSeries σ ℂ_[p] -- L6
def CMLattice.naiveHeight {d : ℕ} (C : CMLattice d) {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] (w : ℂ) : ℝ -- L89
def IsSeriesGenerator {p : ℕ} [Fact (Nat.Prime p)] (A : Subring (PowerSeries ℂ_[p])) (T : PowerSeries ℂ_[p]) : Prop -- L133
def CMLattice.phiSeriesRing {p : ℕ} [Fact (Nat.Prime p)] {d : ℕ} (C : CMLattice d) [PadicPlace p] : Subring (PowerSeries ℂ_[p]) -- L171
theorem constantCoeff_subst_mv.{u_1} {p : ℕ} [hp : Fact (Nat.Prime p)] {σ : Type u_1} (a : MvPowerSeries σ ℂ_[p]) (ha : MvPowerSeries.constantCoeff a = 0) (f : PowerSeries ℂ_[p]) : MvPowerSeries.constantCoeff (PowerSeries.subst a f) = PowerSeries.constantCoeff f -- L7
theorem expSubst_add.{u_1} {p : ℕ} [hp : Fact (Nat.Prime p)] {σ : Type u_1} (a : MvPowerSeries σ ℂ_[p]) {b : MvPowerSeries σ ℂ_[p]} (ha : MvPowerSeries.constantCoeff a = 0) (hb : MvPowerSeries.constantCoeff b = 0) : expSubst (a + b) = expSubst a * expSubst b -- L9
theorem expSubst_sum.{u_1, u_2} {p : ℕ} [hp : Fact (Nat.Prime p)] {σ : Type u_2} {I : Type u_1} {t : Finset I} {a : I → MvPowerSeries σ ℂ_[p]} (h : ∀ (i : I), MvPowerSeries.constantCoeff (a i) = 0) : expSubst (t.sum a) = ∏ i ∈ t, expSubst (a i) -- L13
theorem norm_natCast_eq_inv_pow_padicValNat {p : ℕ} [hp : Fact (Nat.Prime p)] {n : ℕ} : n ≠ 0 → ‖↑n‖ = (↑p)⁻¹ ^ padicValNat p n -- L15
-- ... (+41 additional declarations in src/Lib/CM/LocalHeight/IsogenyIntegrality.lean)
```

### `Lib.CM.Reciprocity.SemilinearWeilLaw` (`src/Lib/CM/Reciprocity/SemilinearWeilLaw.lean`)
- **Imports (1):** `Lib.Weil.Lift.Staircase`
- **Declarations:** `3` theorems/lemmas, `1` definitions/inductives (`5` reachable kernel constants)
```lean
def multiplierRatio {E : Type} [Field E] [CMType E] [WeilData E] {n : Type} [Fintype n] (σ : ℂ →+* ℂ) (g : Gf E n) : ℂ -- L6
theorem map_finMultiplier_mul_conj {E : Type} [Field E] [CMType E] [WeilData E] {n : Type} [Fintype n] (σ : ℂ →+* ℂ) (g : Gf E n) : σ (finMultiplier g) * σ ((starRingEnd ℂ) (finMultiplier g)) = finMultiplier g * (starRingEnd ℂ) (finMultiplier g) -- L7
theorem multiplierRatio_sq {E : Type} [Field E] [CMType E] [WeilData E] {n : Type} [Fintype n] (σ : ℂ →+* ℂ) (g : Gf E n) : multiplierRatio σ g ^ 2 = ↑(↑WeilData.upsilonU1 (detFin 1 g)) / σ ↑(↑WeilData.upsilonU1 (detFin 1 g)) -- L11
theorem Space.semilinear_intertwines_weil {E : Type} [Field E] [CMType E] [WeilData E] {n : Type} [Fintype n] {s : n → ℤˣ} {V : Space E n s} {σ : ℂ →+* ℂ} {L : 𝒮 V →ₛₗ[σ] SubmoduleElem V.finitePart} (b : 𝔸f E) {R : Set (FinPlace E)} (hR : R.IsConjDisjoint) (hψ : ∀ (z : 𝔸f E), σ ((stdLattice.psi₀ E) z) = (stdLattice.psi₀ E) (b * star b * z)) (hL : ∀ f ∈ V.finitePart, ∀ (x : n → 𝔸f E), ↑(L ((V.ϱ (finVec x)) f)) = (V.ϱ (finVec (b • x))) ↑(L f)) : IsUnit b ∧ ∃ c z,... -- L14
```

### `Lib.CM.Sigma.PadicSeriesDefs` (`src/Lib/CM/Sigma/PadicSeriesDefs.lean`)
- **Imports (3):** `Lib.CM.Sigma.SigmaFunction`, `Lib.General.NumberTheory.QuadFieldSplitting`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`
- **Declarations:** `63` theorems/lemmas, `24` definitions/inductives (`163` reachable kernel constants)
```lean
def taylorAtZero (f : ℂ → ℂ) : PowerSeries ℂ -- L31
def taylorVia.{u_1} {K : Type u_1} [Semiring K] (ι : ℂ →+* K) (f : ℂ → ℂ) : PowerSeries K -- L32
def linearSeries.{u_1, u_2} {ι : Type u_1} {R : Type u_2} [Fintype ι] [CommSemiring R] (c : ι → R) : MvPowerSeries ι R -- L33
def quadGen (d : ℕ) : ℂ -- L34
theorem PeriodPair.exists_weierstrassP_eq_of_cubic (L : PeriodPair) (x y : ℂ) : y ^ 2 = 4 * x ^ 3 - L.g₂ * x - L.g₃ → ∃ z ∉ L.lattice, L.weierstrassP z = x ∧ L.derivWeierstrassP z = y -- L11
theorem analyticAt_℘ (L : PeriodPair) {z : ℂ} (hz : z ∉ L.lattice) : AnalyticAt ℂ L.weierstrassP z -- L17
theorem analyticAt_℘' (L : PeriodPair) {z : ℂ} (hz : z ∉ L.lattice) : AnalyticAt ℂ L.derivWeierstrassP z -- L18
theorem sigma_two_mul (L : PeriodPair) {z : ℂ} (hz : z ∉ L.lattice) : L.σ (2 * z) = -L.derivWeierstrassP z * L.σ z ^ 4 -- L19
-- ... (+79 additional declarations in src/Lib/CM/Sigma/PadicSeriesDefs.lean)
```

### `Lib.CM.Sigma.SigmaFunction` (`src/Lib/CM/Sigma/SigmaFunction.lean`)
- **Imports (2):** `Lib.General.LinearAlgebra.HuaIntegral`, `Lib.Shimura.ComplexTheta.ThetaDimension`
- **Declarations:** `16` theorems/lemmas, `5` definitions/inductives (`26` reachable kernel constants)
```lean
def PeriodPair.area (L : PeriodPair) : ℝ -- L17
def PeriodPair.hermitianForm (L : PeriodPair) : LatticeForm L.lattice -- L18
def PeriodPair.IsIsogeny (L M : PeriodPair) (a : ℂ) (N : ℕ) : Prop -- L19
def sigmaSign (L : PeriodPair) (w : ℂ) : ℂ -- L22
theorem area_pos (L : PeriodPair) : 0 < L.area -- L20
theorem hermitianForm_apply (L : PeriodPair) (l z : ℂ) : (L.hermitianForm l) z = ↑Real.pi / ↑L.area * (z * (starRingEnd ℂ) l) -- L23
theorem riemannForm_hermitianForm (L : PeriodPair) (u v : ℂ) : ((riemannForm L.hermitianForm) u) v = ((starRingEnd ℂ) u * v).im / L.area -- L25
theorem exists_riemannForm_periods_eq_sign (L : PeriodPair) : ∃ k ∈ [1, -1], ((riemannForm L.hermitianForm) L.ω₁) L.ω₂ = ↑k -- L27
-- ... (+13 additional declarations in src/Lib/CM/Sigma/SigmaFunction.lean)
```

## Lib.ClassField

### `Lib.ClassField.Chebotarev.FrobeniusFilter` (`src/Lib/ClassField/Chebotarev/FrobeniusFilter.lean`)
- **Imports (2):** `Lib.ClassField.Global.NormTheorems`, `Lib.GaloisRep.Pseudocharacter.FibreSum`
- **Declarations:** `8` theorems/lemmas, `6` definitions/inductives (`21` reachable kernel constants)
```lean
inductive FrobeniusDatum (E : Type) [Field E] [EmbeddedNumberField E] : Type -- L19
def FrobeniusDatum.valRing {E : Type} [Field E] [EmbeddedNumberField E] (self : FrobeniusDatum E) : ClosurePlace -- L20
def FrobeniusDatum.w {E : Type} [Field E] [EmbeddedNumberField E] (self : FrobeniusDatum E) : FinPlace E -- L20
def FrobeniusDatum.frob {E : Type} [Field E] [EmbeddedNumberField E] (self : FrobeniusDatum E) : Gal(Ω/E) -- L20
theorem chebotarev {K : Type} [Field K] [NumberField K] [Algebra K Ω] {W : Set Gal(Ω/K)} (hW : IsOpen W) (h : W.Nonempty) {S : Set (FinPlace K)} (hS : S.Finite) : ∃ v ∉ S, Nat.Prime v.q ∧ ∃ A, IsPlaceOver A v ∧ ∃ σ ∈ W, IsFrob A v.q σ ∧ ∀ (τ : Gal(Ω/K)), IsFrob A v.q τ → τ ∈ W -- L4
theorem FrobeniusDatum.prime_q {E : Type} [Field E] [EmbeddedNumberField E] (self : FrobeniusDatum E) : Nat.Prime self.w.q -- L20
theorem FrobeniusDatum.isPlaceOver {E : Type} [Field E] [EmbeddedNumberField E] (self : FrobeniusDatum E) : IsPlaceOver self.valRing self.w -- L20
theorem FrobeniusDatum.isFrob {E : Type} [Field E] [EmbeddedNumberField E] (self : FrobeniusDatum E) : IsFrob self.valRing self.w.q self.frob⁻¹ -- L21
-- ... (+6 additional declarations in src/Lib/ClassField/Chebotarev/FrobeniusFilter.lean)
```

### `Lib.ClassField.GaloisCohomology.CupProduct` (`src/Lib/ClassField/GaloisCohomology/CupProduct.lean`)
- **Imports (1):** `Lib.ClassField.GaloisCohomology.DiscreteUnits`
- **Declarations:** `2` theorems/lemmas, `4` definitions/inductives (`12` reachable kernel constants)
```lean
def unitsModule (Γ : Type) [Group Γ] [TopologicalSpace Γ] {K Ω : Type} [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] : DiscreteModule ℤ Γ -- L7
def pairingAnnihilator {A B C : Type} [AddCommGroup A] [AddCommGroup B] [AddCommGroup C] (b : A →+ B →+ C) (L : AddSubgroup A) : AddSubgroup B -- L12
def cupProduct {R R' S Γ : Type} [CommRing R] [CommRing R'] [CommRing S] [Group Γ] [TopologicalSpace Γ] (W : DiscreteModule S Γ) (M : DiscreteModule R Γ) (N : DiscreteModule R' Γ) (b : M.V →+ N.V →+ W.V) (e : ∀ (g : Γ) (x : M.V) (y : N.V), (b ((M.ρ g) x)) ((N.ρ g) y) = (W.ρ g) ((b x) y)) : SubmoduleElem (Z1 M.ρ) →+ SubmoduleElem (Z1 N.ρ) →+ W.H2 -- L26
def DiscreteModule.cartierDual {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] {K Ω : Type} [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] (M : DiscreteModule R Γ) [Finite M.V] : DiscreteModule ℤ Γ -- L35
theorem card_pairingAnnihilator_mul_card {A B C : Type} [AddCommGroup A] [AddCommGroup B] [AddCommGroup C] (b : A →+ B →+ C) (e : QZ ≃+ C) (L : AddSubgroup A) : Nat.card ↥(pairingAnnihilator b L) * Nat.card ↥L = Nat.card B * Nat.card ↥(b.ker ⊓ L) -- L16
theorem cupProduct_flip {R R' S Γ : Type} [CommRing R] [CommRing R'] [CommRing S] [Group Γ] [TopologicalSpace Γ] {W : DiscreteModule S Γ} {M : DiscreteModule R Γ} {N : DiscreteModule R' Γ} (b : M.V →+ N.V →+ W.V) (e : ∀ (g : Γ) (x : M.V) (y : N.V), (b ((M.ρ g) x)) ((N.ρ g) y) = (W.ρ g) ((b x) y)) (x : SubmoduleElem (Z1 M.ρ)) (y : SubmoduleElem (Z1 N.ρ)) : ((cupProduct W N M b.flip ⋯) y) x = -((cupProduct W M N b e) x) y -- L30
```

### `Lib.ClassField.GaloisCohomology.CyclicClass` (`src/Lib/ClassField/GaloisCohomology/CyclicClass.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `27` theorems/lemmas, `29` definitions/inductives (`73` reachable kernel constants)
```lean
def Ω : Type -- L5
def ClosurePlace : Type -- L7
def IsComplexConj.{u_1} {Γ : Type u_1} [SMul Γ Ω] (c : Γ) : Prop -- L8
def DiscreteUnits.{u_4} (Ω : outParam (Type u_4)) [Field Ω] : Type u_4 -- L10
theorem IsProGalois.toTotallyDisconnectedSpace.{u_2, u_3, u_4} {Γ : Type u_2} {K : outParam (Type u_3)} {Ω : outParam (Type u_4)} {inst✝ : Group Γ} {inst✝¹ : Field K} {inst✝² : Field Ω} {inst✝³ : Algebra K Ω} {inst✝⁴ : MulSemiringAction Γ Ω} {inst✝⁵ : TopologicalSpace Γ} [self : IsProGalois Γ K Ω] : TotallyDisconnectedSpace Γ -- L13
theorem IsProGalois.toIsGalois.{u_2, u_3, u_4} (Γ : Type u_2) {K : outParam (Type u_3)} {Ω : outParam (Type u_4)} {inst✝ : Group Γ} {inst✝¹ : Field K} {inst✝² : Field Ω} {inst✝³ : Algebra K Ω} {inst✝⁴ : MulSemiringAction Γ Ω} {inst✝⁵ : TopologicalSpace Γ} [self : IsProGalois Γ K Ω] : IsGalois K Ω -- L13
theorem IsProGalois.toIsTopologicalGroup.{u_2, u_3, u_4} {Γ : Type u_2} {K : outParam (Type u_3)} {Ω : outParam (Type u_4)} {inst✝ : Group Γ} {inst✝¹ : Field K} {inst✝² : Field Ω} {inst✝³ : Algebra K Ω} {inst✝⁴ : MulSemiringAction Γ Ω} {inst✝⁵ : TopologicalSpace Γ} [self : IsProGalois Γ K Ω] : IsTopologicalGroup Γ -- L13
theorem IsProGalois.toIsGaloisGroup.{u_2, u_3, u_4} {Γ : Type u_2} {K : outParam (Type u_3)} {Ω : outParam (Type u_4)} {inst✝ : Group Γ} {inst✝¹ : Field K} {inst✝² : Field Ω} {inst✝³ : Algebra K Ω} {inst✝⁴ : MulSemiringAction Γ Ω} {inst✝⁵ : TopologicalSpace Γ} [self : IsProGalois Γ K Ω] : IsGaloisGroup Γ K Ω -- L13
-- ... (+48 additional declarations in src/Lib/ClassField/GaloisCohomology/CyclicClass.lean)
```

### `Lib.ClassField.GaloisCohomology.CyclicNorm` (`src/Lib/ClassField/GaloisCohomology/CyclicNorm.lean`)
- **Imports (2):** `Lib.ClassField.GaloisCohomology.SylowReduction`, `Lib.ClassField.GreenbergWiles.ExtendCharacter`
- **Declarations:** `6` theorems/lemmas, `0` definitions/inductives (`11` reachable kernel constants)
```lean
theorem cokerKerIndex_local_units {Γ L Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field L] [Field Ω] [Algebra L Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} (h : IsLocalGalois Γ L A) (l : ℕ) [NeZero l] {Y : Type} [AddCommGroup Y] (y : Y ≃+ Additive Lˣ) : cokerKerIndex ↑l ≠ 0 ∧ cokerKerIndex ↑l = ↑l * ↑(Nat.card (↥(valRingBelow L A) ⧸ Ideal.span {↑l})) -- L8
theorem tate_index_formula_norm {K L : Type} [Field K] [Field L] [Algebra K L] [FiniteDimensional K L] [IsGalois K L] (l : ℕ) (hL : Module.finrank K L = l) [Fact (Nat.Prime l)] (U : Subgroup Lˣ) (V : Subgroup Kˣ) (hV : V = Subgroup.comap (Units.map ↑(algebraMap K L)) U) (hU : ∀ (g : Gal(L/K)), ∀ y ∈ U, g • y ∈ U) (h : ∀ (z : Lˣ), (∀ (g : Gal(L/K)), g • z / z ∈ U) → ∃ x, (Units.map ↑(algebraMap K L)) x / z ∈ U) (iV : cokerKerIndex ↑l ≠ 0) : ↑((Subgroup.map (Unit... -- L53
theorem IsProGalois.of_fixingSubgroup_eq {Γ K Ω L : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] [Field L] [Algebra K L] [Algebra L Ω] [IsScalarTower K L Ω] {U : Subgroup Γ} (h : fixingSubgroup Γ (Set.range ⇑(algebraMap L Ω)) = U) [IsClosed ↑U] : IsProGalois (↥U) L Ω -- L72
theorem QZChar.cyclicClass_spec {Γ K Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] (χ : SubmoduleElem (QZChar Γ)) : have U := { toSubgroup := QZChar.ker χ, isOpen' := ⋯ }; (∀ (x : (unitsModule Γ).H2), ((unitsModule Γ).resH2 ↑U) x = 0 ↔ ∃ w, x = ((cyclicClass unitsRep) χ) ((DiscreteUnits.ofBase Γ Ω) (Additive.ofMul w))) ∧ ∀ (w : SubmoduleElem (unitsModule Γ).H0), ((cyclicClass (unitsModule ... -- L77
theorem corestrictH0_ofBase_eq_norm {Γ K Ω L : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] [Field L] [Algebra K L] [Algebra L Ω] [IsScalarTower K L Ω] [IsAlgClosed Ω] [Module.Finite K L] [Algebra.IsSeparable K L] (U : OpenSubgroup Γ) [J : IsProGalois (↥↑U) L Ω] (y : Lˣ) : DiscreteModule.corestrictH0 U ((DiscreteUnits.ofBase (↥↑U) Ω) (Additive.ofMul y)) = ↑((DiscreteUnits.ofBase Γ Ω) (Additiv... -- L106
theorem cyclicClass_eq_zero_iff_norm {Γ K Ω L : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] [Field L] [Algebra K L] [Algebra L Ω] [IsScalarTower K L Ω] [IsAlgClosed Ω] [Module.Finite K L] [Algebra.IsSeparable K L] {χ : SubmoduleElem (QZChar Γ)} [J : IsProGalois (↥(QZChar.ker χ)) L Ω] (x : Kˣ) : ((cyclicClass unitsRep) χ) ((DiscreteUnits.ofBase Γ Ω) (Additive.ofMul x)) = 0 ↔ ∃ z, (Units.map (... -- L113
```

### `Lib.ClassField.GaloisCohomology.DiscreteUnits` (`src/Lib/ClassField/GaloisCohomology/DiscreteUnits.lean`)
- **Imports (2):** `Lib.ClassField.Places.ProfiniteGalois`, `Lib.General.Groups.RatModInt`
- **Declarations:** `13` theorems/lemmas, `24` definitions/inductives (`39` reachable kernel constants)
```lean
inductive DiscreteModule (R Γ : Type) [CommRing R] [Group Γ] [TopologicalSpace Γ] : Type 1 -- L19
def DiscreteModule.V {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] (self : DiscreteModule R Γ) : Type -- L20
def DiscreteModule.addCommGroup {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] (self : DiscreteModule R Γ) : AddCommGroup self.V -- L21
def DiscreteModule.moduleR {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] (self : DiscreteModule R Γ) : _root_.Module R self.V -- L22
theorem DiscreteModule.discrete {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] (self : DiscreteModule R Γ) : DiscreteTopology self.V -- L24
theorem DiscreteModule.continuous {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] (self : DiscreteModule R Γ) : Continuous (Function.uncurry fun x1 x2 ↦ (self.ρ x1) x2) -- L26
theorem DiscreteModule.IsShortExact.restrictAlong {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] {M N P : DiscreteModule R Γ} {G : Type} [Group G] [TopologicalSpace G] {ι : M.Hom N} {π : N.Hom P} (φ : G →ₜ* Γ) : DiscreteModule.IsShortExact ι π → DiscreteModule.IsShortExact { toLinearMap := ι.toLinearMap, isIntertwining' := ⋯ } { toLinearMap := π.toLinearMap, isIntertwining' := ⋯ } -- L46
theorem DiscreteModule.isShortExact_submodule {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] (A : DiscreteModule R Γ) (W : Submodule R A.V) (h : ∀ (g : Γ), W ≤ Submodule.comap (A.ρ g) W) : DiscreteModule.IsShortExact { toLinearMap := W.subtype, isIntertwining' := ⋯ } { toLinearMap := W.mkQ, isIntertwining' := ⋯ } -- L48
-- ... (+29 additional declarations in src/Lib/ClassField/GaloisCohomology/DiscreteUnits.lean)
```

### `Lib.ClassField.GaloisCohomology.SylowReduction` (`src/Lib/ClassField/GaloisCohomology/SylowReduction.lean`)
- **Imports (2):** `Lib.ClassField.GaloisCohomology.CupProduct`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Declarations:** `17` theorems/lemmas, `4` definitions/inductives (`27` reachable kernel constants)
```lean
def QZChar.comap.{u_1} {Γ : Type} {H : Type u_1} [Group Γ] [TopologicalSpace Γ] [Group H] [TopologicalSpace H] (φ : H →ₜ* Γ) : SubmoduleElem (QZChar Γ) →+ SubmoduleElem (QZChar H) -- L9
def DiscreteModule.shapiroZ1 {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] {M : DiscreteModule R Γ} [CompactSpace Γ] (U : OpenSubgroup Γ) : SubmoduleElem (Z1 (M.funModule ↑U).ρ) →+ SubmoduleElem (Z1 (M.restrictTo ↑U).ρ) -- L16
def DiscreteModule.shapiroH2 {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] {M : DiscreteModule R Γ} [CompactSpace Γ] (U : OpenSubgroup Γ) : H2 (M.funModule ↑U).ρ →ₗ[R] H2 (M.restrictTo ↑U).ρ -- L17
def DiscreteModule.corestrictH0 {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] {M : DiscreteModule R Γ} [CompactSpace Γ] (U : OpenSubgroup Γ) (y : SubmoduleElem (M.restrictTo ↑U).H0) : M.V -- L18
theorem QZChar.exists_ker_eq_of_isCyclic {Γ : Type} [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] [CompactSpace Γ] (U : OpenSubgroup Γ) [(↑U).Normal] (h : IsCyclic (Γ ⧸ ↑U)) : ∃ χ, QZChar.ker χ = ↑U -- L10
theorem DiscreteModule.funModule_apply_one {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] {M : DiscreteModule R Γ} [CompactSpace Γ] (U : OpenSubgroup Γ) (u : ↥↑U) (F : (M.funModule ↑U).V) : ((M.funModule ↑U).ρ ↑u) F ⟦1⟧ = ((M.restrictTo ↑U).ρ u) (F ⟦1⟧) -- L14
theorem DiscreteModule.exists_coset_section {Γ : Type} [Group Γ] [TopologicalSpace Γ] (U : OpenSubgroup Γ) : ∃ s, (∀ g ∈ ↑U, s ↑g = 1) ∧ (∀ (x : Γ ⧸ ↑U), (s x)⁻¹ • x = ⟦1⟧) ∧ ∀ (x : Γ ⧸ ↑U) (g : Γ), (s x)⁻¹ * g * s (g⁻¹ • x) ∈ ↑U -- L20
theorem DiscreteModule.shapiro_H0 {R Γ : Type} [CommRing R] [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] {M : DiscreteModule R Γ} [CompactSpace Γ] (U : OpenSubgroup Γ) (F : SubmoduleElem (M.funModule ↑U).H0) : ∃ y, (fun x ↦ (M.ρ (Quotient.out x)) ↑y) = ↑F -- L23
-- ... (+13 additional declarations in src/Lib/ClassField/GaloisCohomology/SylowReduction.lean)
```

### `Lib.ClassField.GaloisCohomology.TameCocycles` (`src/Lib/ClassField/GaloisCohomology/TameCocycles.lean`)
- **Imports (1):** `Lib.ClassField.GreenbergWiles.SelmerMembership`
- **Declarations:** `4` theorems/lemmas, `2` definitions/inductives (`11` reachable kernel constants)
```lean
def localCocycles.{u_1, u_2, u_3} {E : Type} {O : Type u_1} {n : Type u_2} [Field E] [EmbeddedNumberField E] [CommRing O] [Fintype n] (ρ : Gal(Ω/E) →* Matrix n n O) (L : Set (Gal(Ω/E) →₀ Matrix n n O)) (A : ClosurePlace) (B : Type u_3) [AddCommGroup B] [_root_.Module O B] : Submodule O (↥(decompGroup Gal(Ω/E) A) → n → B) -- L6
def affineAction.{u_1, u_2, u_3, u_4} {E : Type u_1} {O : Type u_2} {n : Type u_3} [Field E] [EmbeddedNumberField E] [CommRing O] [Fintype n] {ρ : Gal(Ω/E) →* Matrix n n O} {B : Type u_4} [AddCommGroup B] [_root_.Module O B] {c : Gal(Ω/E) → n → B} (hc : ∀ (g h : Gal(Ω/E)), c (g * h) = c g + ρ g • c h) : Gal(Ω/E) →* Equiv.Perm (n → B) -- L8
theorem cocycle_apply_inv.{u_1, u_2, u_3, u_4} {E : Type u_1} {O : Type u_4} {n : Type u_2} [Field E] [EmbeddedNumberField E] [CommRing O] [Fintype n] {ρ : Gal(Ω/E) →* Matrix n n O} {B : Type u_3} [AddCommGroup B] [_root_.Module O B] {c : Gal(Ω/E) → n → B} (hc : ∀ (g h : Gal(Ω/E)), c (g * h) = c g + ρ g • c h) (g : Gal(Ω/E)) : c g⁻¹ = -(ρ g⁻¹ • c g) -- L11
theorem tame_affineAction.{u_1, u_2, u_3} {ℓ : ℕ} {E : Type} {O : Type u_3} {n : Type u_1} [Field E] [EmbeddedNumberField E] [CommRing O] [Fintype n] {ρ : Gal(Ω/E) →* Matrix n n O} {A : ClosurePlace} {B : Type u_2} [AddCommGroup B] [_root_.Module O B] {M : ℕ} (hB : ∀ (b : B), ℓ ^ M • b = 0) {P : FinPlace E} (hA : IsPlaceOver A P) {c : Gal(Ω/E) → n → B} (hc : ∀ (g h : Gal(Ω/E)), c (g * h) = c g + ρ g • c h) {m : ℕ} (hm : ∀ i ∈ inertiaGroup Gal(Ω/E) A, ρ (i ^ m) ... -- L14
theorem length_localCocycles_le.{u_1, u_2, u_3} {ℓ : ℕ} {E : Type} {O : Type u_1} {n : Type u_2} [Field E] [EmbeddedNumberField E] [CommRing O] [Fintype n] {ρ : Gal(Ω/E) →* Matrix n n O} {L : Set (Gal(Ω/E) →₀ Matrix n n O)} {A : ClosurePlace} {B : Type u_3} [AddCommGroup B] [_root_.Module O B] {M : ℕ} (hB : ∀ (b : B), ℓ ^ M • b = 0) {P : FinPlace E} (hA : IsPlaceOver A P) {m : ℕ} (hm : ∀ i ∈ inertiaGroup Gal(Ω/E) A, ρ (i ^ m) = 1) (ho : ∀ᶠ (g : Gal(Ω/E)) in nhd... -- L19
theorem exists_conj_side_detects.{u_1, u_2, u_3} {ℓ : ℕ} {E : Type} {O : Type u_1} {n : Type u_2} [Field E] [EmbeddedNumberField E] [CommRing O] [Fintype n] {ρ : Gal(Ω/E) →* Matrix n n O} {A : ClosurePlace} {B : Type u_3} [AddCommGroup B] [_root_.Module O B] {M : ℕ} (hB : ∀ (b : B), ℓ ^ M • b = 0) {P : FinPlace E} (hA : IsPlaceOver A P) [NumberField.IsCMField E] {γ : Gal(Ω/E)} (t : ↑hA.tameGenerator = γ) {v : FinPlace E} (l : P ∉ placesDividing E ℓ) (u : ∀ g ∈ ... -- L27
```

### `Lib.ClassField.Global.AlbertBrauerHasseNoether` (`src/Lib/ClassField/Global/AlbertBrauerHasseNoether.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.NormAbsValue`, `Lib.ClassField.HeckeL.HeckeContinuation`, `Lib.ClassField.Local.ArtinMapAtPlace`
- **Declarations:** `22` theorems/lemmas, `0` definitions/inductives (`29` reachable kernel constants)
```lean
theorem FinPlace.ncard_above_mul_ef_eq_finrank.{u_1, u_2} {K : Type u_1} {L : Type u_2} [Field K] [Field L] [NumberField K] [NumberField L] [Algebra K L] (w : FinPlace L) [IsGalois K L] : {u | FinPlace.below K u = FinPlace.below K w}.ncard * (w.asIdeal.ramificationIdx (NumberField.RingOfIntegers K) * w.asIdeal.inertiaDeg (NumberField.RingOfIntegers K)) = Module.finrank K L -- L8
theorem exists_mul_prod_eq_one.{u_1, u_2} {G : Type u_1} {ι : Type u_2} [Monoid G] [Fintype ι] (ψ : G →* ℂ) (c : ι → G →* ℂ) (h : ∀ (x : G), (∀ (i : ι), (c i) x ≠ -1) → ψ x = 1) : ∃ T, ψ * T.prod c = 1 -- L12
theorem exists_hasPrimeDensity_ray_char.{u_1} {K : Type u_1} [Field K] [NumberField K] {W : Subgroup (𝔸f K)ˣ} (h : W.IsOpen) (h' : ∀ (x : Kˣ), IsTotallyPositive ↑x → principalIdele x ∈ W) (f : AddChar (Additive ((𝔸f K)ˣ ⧸ W)) ℂ) : ∃ m, HasPrimeDensity (fun v ↦ f (Additive.ofMul ⟦(locIdele v) (uniformizer v)⟧)) ((if f = 0 then 1 else 0) - ↑m) -- L17
theorem second_inequality.{u_1, u_2} {K : Type u_2} [Field K] [NumberField K] {W : Subgroup (𝔸f K)ˣ} (L : Type u_1) [Field L] [NumberField L] [Algebra K L] [IsGalois K L] (h : W.IsOpen) (h' : ∀ (x : Kˣ), IsTotallyPositive ↑x → principalIdele x ∈ W) (h₁ : ∀ (y : (𝔸f L)ˣ), (Units.map (adeleNorm K L)) y ∈ W) : W.FiniteIndex ∧ W.index ≤ Module.finrank K L ∧ ∀ (a : (𝔸f K)ˣ), ∃ᶠ (v : FinPlace K) in Filter.cofinite, Nat.Prime v.q ∧ (locIdele v) (uniformizer v) / a ∈ W -- L28
theorem IsPlaceOver.ncard_above_mul_relIndex.{u_1} {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [EmbeddedNumberField K] {A : ClosurePlace} {v : FinPlace K} {L : Type u_1} [Field L] [EmbeddedNumberField L] [Algebra K L] (h : IsPlaceOver A v) [MulSemiringAction Γ Ω] [G : IsProGalois Γ K Ω] (U : Subgroup Γ) [IsGalois K L] [IsScalarTower K L Ω] [Fact U.IsOpen] [IsProGalois (↥U) L Ω] : {u | FinPlace.below K u = v}.ncard * U.relIndex (decompGroup Γ A) = Modu... -- L47
theorem IsPlaceOver.split_completely.{u_1} {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [EmbeddedNumberField K] {A : ClosurePlace} {v : FinPlace K} {L : Type u_1} [Field L] [EmbeddedNumberField L] [Algebra K L] (h : IsPlaceOver A v) [MulSemiringAction Γ Ω] [G : IsProGalois Γ K Ω] {U : Subgroup Γ} [IsGalois K L] [IsScalarTower K L Ω] [Fact U.IsOpen] [IsProGalois (↥U) L Ω] (H : decompGroup Γ A ≤ U) (u : FinPlace L) (k : FinPlace.below K u = v) : u.q = v.... -- L50
-- ... (+16 additional declarations in src/Lib/ClassField/Global/AlbertBrauerHasseNoether.lean)
```

### `Lib.ClassField.Global.Avatars` (`src/Lib/ClassField/Global/Avatars.lean`)
- **Imports (1):** `Lib.ClassField.Chebotarev.FrobeniusFilter`
- **Declarations:** `13` theorems/lemmas, `2` definitions/inductives (`21` reachable kernel constants)
```lean
def idelesPowAt {K : Type} [Field K] [NumberField K] (S : Set (FinPlace K)) (n' : ℕ) : Subgroup (𝔸f K)ˣ -- L9
def AlgHeckeChar.avatar {K' : Type} [Field K'] [EmbeddedNumberField K'] {p : ℕ} [Fact (Nat.Prime p)] [PadicIso p] [NumberField.IsTotallyComplex K'] : AlgHeckeChar K' →* Gal(Ω/K') →* (PadicAlgCl p)ˣ -- L197
theorem adeleNorm_adeleNorm.{u_1, u_2} {K : Type} [Field K] [NumberField K] {L : Type u_2} {M : Type u_1} [Field L] [NumberField L] [Algebra K L] [Field M] [NumberField M] [Algebra K M] [Algebra L M] [IsScalarTower K L M] (y : 𝔸f M) : (adeleNorm K L) ((adeleNorm L M) y) = (adeleNorm K M) y -- L6
theorem index_range_pow_eq {Y : Type} [CommGroup Y] {n t : ℕ} (h : have q := cokerKerIndex ↑n; q ≠ 0 ∧ q = ↑t) : have f := powMonoidHom n; f.range.index ≠ 0 ∧ f.range.index = t * Nat.card ↥f.ker -- L10
theorem index_pow_local_le {K : Type} [Field K] [NumberField K] (n : ℕ) [NeZero n] (v : FinPlace K) : have i := (powMonoidHom n).range.index; i ≠ 0 ∧ i ≤ n ^ 2 * Ideal.absNorm (v.asIdeal ^ multiplicity v.asIdeal (Ideal.span {↑n})) -- L13
theorem index_pow_at_places_le {K : Type} [Field K] [NumberField K] (n : ℕ) [NeZero n] (S : Set (FinPlace K)) [Fintype ↑S] : (idelesPowAt S n).index ≠ 0 ∧ (idelesPowAt S n).index ≤ n ^ (2 * S.ncard + Module.finrank ℚ K) -- L25
theorem QZChar.sup_le_ker_abelianLift_artinMap {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [NumberField K] (S : Set (FinPlace K)) [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] (n : ℕ) (χ : SubmoduleElem (QZChar Γ)) (hc : ∀ {c : Γ}, IsComplexConj c → ↑χ c = 0) (h : ∀ w ∈ S, ∀ g ∈ decompGroup Γ (placeOver w), n • ↑χ g = 0) (h' : ∀ w ∉ S, ∀ g ∈ inertiaGroup Γ (placeOver w), ↑χ g = 0) : principalIdele.range ⊔ idelesPowAt S n ⊓ idelesUnitOff S ... -- L34
theorem sum_ord_smul_frob_eq_zero.{u_1} {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [NumberField K] [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] {n : ℕ} {χ : SubmoduleElem (QZChar Γ)} (hn : n • χ = 0) {x : Kˣ} (hc : (QZChar.abelianLift χ) ((artinMap Γ) (principalIdele x)) = 1) {J : Type u_1} [Fintype J] {w : J → FinPlace K} (i : Function.Injective w) {A : J → ClosurePlace} {s : J → Γ} (hA : ∀ (j : J), IsPlaceOver (A j) (w j) ∧ IsFrob (A j... -- L51
-- ... (+7 additional declarations in src/Lib/ClassField/Global/Avatars.lean)
```

### `Lib.ClassField.Global.CMNorms` (`src/Lib/ClassField/Global/CMNorms.lean`)
- **Imports (3):** `Lib.Adelic.Reduction.FirstMinimum`, `Lib.ClassField.Global.NormTheorems`, `Lib.General.NumberTheory.UpsilonValues`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`7` reachable kernel constants)
```lean
theorem finAdeleIncl_adeleNorm_eq_mul_star {L : Type} [Field L] [NumberField L] [NumberField.IsCMField L] (y : 𝔸f L) : (finAdeleIncl (↥(NumberField.maximalRealSubfield L)) L) ((adeleNorm (↥(NumberField.maximalRealSubfield L)) L) y) = y * star y -- L8
theorem bijective_cmType_restrict {L : Type} [Field L] [CMType L] : Function.Bijective fun x ↦ (Φ x).comp (NumberField.maximalRealSubfield L).subtype -- L13
theorem exists_eq_principalIdele_mul_norm {L : Type} [Field L] [CMType L] : (∀ {t : (𝔸f L)ˣ}, star ↑t = ↑t → ∀ (s : NumberField.InfinitePlace L → ℤˣ), ∏ w, s w = 1 → ∃ x z, (t = 1 → ∀ (φ : L →+* ℂ), 0 < ↑↑(s (NumberField.InfinitePlace.mk φ)) * φ ↑x) ∧ t = principalIdele x * (z * star z)) ∧ (∀ (a : Lˣ) (z : (𝔸f L)ˣ), star ↑a = ↑a → principalIdele a * (z * star z) = 1 → 0 < ∏ w, (Φ w) ↑a) ∧ ∀ [inst : SplittingChar L] (w : FinPlace L), star w = w → SplittingChar.υ... -- L16
```

### `Lib.ClassField.Global.NormTheorems` (`src/Lib/ClassField/Global/NormTheorems.lean`)
- **Imports (1):** `Lib.ClassField.Global.AlbertBrauerHasseNoether`
- **Declarations:** `10` theorems/lemmas, `0` definitions/inductives (`21` reachable kernel constants)
```lean
theorem artin_reciprocity_cyclotomic {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [EmbeddedNumberField K] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] {q : ℕ} [P : Fact (Nat.Prime q)] (hq : Fact (2 < q)) : ∃ χ, QZChar.ker χ = (cycCharMod Ω q).ker ∧ ∀ (x : Kˣ), (QZChar.abelianLift χ) ((artinMap Γ) (principalIdele x)) = 1 ↔ 0 < (Algebra.norm ℚ) ↑x -- L6
theorem artin_reciprocity {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [EmbeddedNumberField K] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] {ξ : SubmoduleElem (QZChar Γ)} {x : Kˣ} (U : OpenSubgroup Γ) (c : ∀ (c : Γ), IsComplexConj c → c ∈ U) (e : ((unitsModule Γ).resH2 ↑U) (((cyclicClass (unitsModule Γ).ρ) ξ) ((DiscreteUnits.ofBase Γ Ω) (Additive.ofMul x))) = 0) : (QZChar.abelianLift ξ) ((artinMap Γ) (principalIdele x)) = 1 -- L49
theorem char_artinMap_principalIdele_eq_one {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [EmbeddedNumberField K] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] (χ : SubmoduleElem (QZChar Γ)) (x : Kˣ) (h : ∀ (c : Γ), IsComplexConj c → ↑χ c = 0) : (QZChar.abelianLift χ) ((artinMap Γ) (principalIdele x)) = 1 -- L90
theorem artinMap_principalIdele {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [EmbeddedNumberField K] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] {x : Kˣ} (h : IsTotallyPositive ↑x) : (artinMap Γ) (principalIdele x) = 1 -- L91
theorem char_artinMap_principalIdele_eq_one_iff {Γ K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [EmbeddedNumberField K] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] {χ : SubmoduleElem (QZChar Γ)} (h : ∀ (c : Γ), IsComplexConj c → ↑χ c ≠ 0) (b : Kˣ) : (QZChar.abelianLift χ) ((artinMap Γ) (principalIdele b)) = 1 ↔ 0 < (Algebra.norm ℚ) ↑b -- L93
theorem artinMap_surjective (Γ : Type) {K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [EmbeddedNumberField K] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] : Function.Surjective ⇑(artinMap Γ) -- L104
-- ... (+4 additional declarations in src/Lib/ClassField/Global/NormTheorems.lean)
```

### `Lib.ClassField.GreenbergWiles.ExtendCharacter` (`src/Lib/ClassField/GreenbergWiles/ExtendCharacter.lean`)
- **Imports (2):** `Lib.ClassField.GaloisCohomology.CupProduct`, `Lib.ClassField.Places.CyclotomicCharacter`
- **Declarations:** `7` theorems/lemmas, `1` definitions/inductives (`11` reachable kernel constants)
```lean
def cokerKerIndex {A B : Type} [AddCommGroup A] [AddCommGroup B] (f : A →ₗ[ℤ] B) : ℚ -- L8
theorem cokerKerIndex_comp {A B C : Type} [AddCommGroup A] [AddCommGroup B] [AddCommGroup C] (f : A →ₗ[ℤ] B) (g : B →ₗ[ℤ] C) : cokerKerIndex (g ∘ₗ f) = ↑g.range.cardQuot * (↑(f.range ⊔ g.ker).cardQuot / ↑(Nat.card (SubmoduleElem (f.range ⊓ g.ker)))) / ↑(Nat.card (SubmoduleElem f.ker)) ∧ (cokerKerIndex f ≠ 0 ∨ cokerKerIndex g ≠ 0 → cokerKerIndex (g ∘ₗ f) = cokerKerIndex f * cokerKerIndex g) -- L9
theorem cokerKerIndex_mul_of_exact {l : ℕ} {A B C : Type} [AddCommGroup A] [AddCommGroup B] [AddCommGroup C] (f : A →ₗ[ℤ] B) (g : B →ₗ[ℤ] C) (hf : Function.Injective ⇑f) (h : Function.Exact ⇑f ⇑g) (hg : Function.Surjective ⇑g) : cokerKerIndex ↑l ≠ 0 → cokerKerIndex ↑l = cokerKerIndex ↑l * cokerKerIndex ↑l -- L14
theorem cokerKerIndex_natCast_eq_of_ne_zero {l : ℕ} {A B : Type} [AddCommGroup A] [AddCommGroup B] (f : A →ₗ[ℤ] B) (h : cokerKerIndex f ≠ 0) : cokerKerIndex ↑l = cokerKerIndex ↑l -- L24
theorem cokerKerIndex_eq_pow_finrank {l : ℕ} {A : Type} [AddCommGroup A] [NeZero l] [Module.Finite ℤ A] : cokerKerIndex ↑l ≠ 0 ∧ cokerKerIndex ↑l = ↑l ^ Module.finrank ℤ A -- L28
theorem card_hom_lattice_eq_card_equivariant {B C : Type} [AddCommGroup B] [AddCommGroup C] (l : ℕ) [NeZero l] [Module.Finite ℤ C] {Δ Z : Type} [Group Δ] [Fintype Δ] [Finite B] [MulAction Δ Z] [Fact (Nat.Prime l)] {σ : Representation ℤ Δ B} {τ : B →+ B} (hτ : ∀ (a : B), ∑ g, (σ g) (τ ((σ g⁻¹) a)) = a) [_root_.Module (ZMod l) B] {ρ : Representation ℤ Δ C} {Λ : Z → C →ₗ[ℤ] ℝ} (h : ∀ (g : Δ) (z : Z) (y : C), (Λ z) ((ρ g⁻¹) y) = (Λ (g • z)) y) (hi : LinearIndepende... -- L32
theorem Tate.index_formula {B C : Type} [AddCommGroup B] [AddCommGroup C] (s : B →ₗ[ℤ] C) (j : C →ₗ[ℤ] B) {l : ℕ} [Fact (Nat.Prime l)] (σ : Module.End ℤ B) (iV : cokerKerIndex ↑l ≠ 0) (hσ : σ ^ l = 1) (hj : Function.Injective ⇑j) (h0 : Function.Exact ⇑j ⇑(σ - 1)) (h1 : Function.Exact ⇑(σ - 1) ⇑s) (e : s ∘ₗ j = ↑l) : ↑s.range.cardQuot ^ (l - 1) * cokerKerIndex ↑l = cokerKerIndex ↑l ^ l -- L63
-- ... (+1 additional declarations in src/Lib/ClassField/GreenbergWiles/ExtendCharacter.lean)
```

### `Lib.ClassField.GreenbergWiles.SelmerMembership` (`src/Lib/ClassField/GreenbergWiles/SelmerMembership.lean`)
- **Imports (1):** `Lib.Cyclotomic.Stickelberger.GaussSums`
- **Declarations:** `27` theorems/lemmas, `12` definitions/inductives (`79` reachable kernel constants)
```lean
def IsTameGeneratorFor {G K : Type} [Group G] [TopologicalSpace G] [Field K] [EmbeddedNumberField K] [MulSemiringAction G Ω] [IsProGalois G K Ω] (m : ℕ) [NeZero m] (A : ClosurePlace) (γ : G) : Prop -- L6
def PlaceAboveS (N : ℕ) : Type -- L11
def selmerZ1 {K R : Type} [Field K] [EmbeddedNumberField K] [CommRing R] (V : DiscreteModule R Gal(Ω/K)) (S : Set (FinPlace K)) (A : FinPlace K → ClosurePlace) (L : (i : FinPlace K) → Submodule R (↥(decompGroup Gal(Ω/K) (A i)) → V.V)) (P : Set (FinPlace K)) : Submodule R (Gal(Ω/K) → V.V) -- L20
def sUnits (N : ℕ) : Submodule ℤ (DiscreteUnits Ω) -- L35
theorem exists_isTameGeneratorFor (G : Type) {K : Type} [Group G] [TopologicalSpace G] [Field K] [EmbeddedNumberField K] [MulSemiringAction G Ω] [IsProGalois G K Ω] (m : ℕ) [NeZero m] {v : FinPlace K} {B : ClosurePlace} (h : IsPlaceOver B v) : ∃ γ, IsTameGeneratorFor m B γ -- L8
theorem selmerZ1.finite_unramified_cocycles {K R : Type} [Field K] [EmbeddedNumberField K] [CommRing R] (V : DiscreteModule R Gal(Ω/K)) [Finite V.V] {S : Set (FinPlace K)} (hS : S.Finite := by toFinite_tac) : (Z1 V.ρ ⊓ Submodule.pi (inertiaAbove Sᶜ) ⊥).carrier.Finite -- L21
theorem SplitPlaces.cyc_eq_one {G K : Type} [Group G] [TopologicalSpace G] [Field K] [EmbeddedNumberField K] [MulSemiringAction G Ω] [IsProGalois G K Ω] {m N : ℕ} [NeZero m] {I : Set G} {U : OpenNormalSubgroup G} {ι : Type} (self : SplitPlaces m N I U ι) (g : G) : g ∈ U → (cycCharMod Ω m) g = 1 -- L41
theorem SplitPlaces.dvd_level {G K : Type} [Group G] [TopologicalSpace G] [Field K] [EmbeddedNumberField K] [MulSemiringAction G Ω] [IsProGalois G K Ω] {m N : ℕ} [NeZero m] {I : Set G} {U : OpenNormalSubgroup G} {ι : Type} (self : SplitPlaces m N I U ι) : m ∣ N -- L42
-- ... (+31 additional declarations in src/Lib/ClassField/GreenbergWiles/SelmerMembership.lean)
```

### `Lib.ClassField.Grunwald.Grunwald` (`src/Lib/ClassField/Grunwald/Grunwald.lean`)
- **Imports (2):** `Lib.ClassField.Places.Conjugation`, `Lib.GaloisRep.WeightCongruence.WeightCongruence`
- **Declarations:** `2` theorems/lemmas, `2` definitions/inductives (`5` reachable kernel constants)
```lean
def QZChar.symmetrise {E : Type} [Field E] [NumberField E] [Algebra E Ω] [NumberField.IsCMField E] (χ : SubmoduleElem (QZChar Gal(Ω/E))) : SubmoduleElem (QZChar Gal(Ω/E)) -- L35
def QZChar.ideleChar {E : Type} [Field E] [NumberField E] [Algebra E Ω] (χ : SubmoduleElem (QZChar Gal(Ω/E))) : (𝔸f E)ˣ →* ℂˣ -- L36
theorem grunwald {E : Type} [Field E] [NumberField E] [Algebra E Ω] [NumberField.IsTotallyComplex E] {p : ℕ} {S : Set (FinPlace E)} (hp : Nat.Prime p) (hS : S.Finite) (ψ : (𝔸f E)ˣ →* Multiplicative QZ) (c : ψ.ker.IsOpen) (t : ∀ (a : (𝔸f E)ˣ), ψ a ^ p = 1) : ∃ χ, p • χ = 0 ∧ ∀ (u : FinPlace E) (x : (LocField u)ˣ), u ∈ S ∨ ¬Nat.Prime u.q ∧ Valued.v ↑x = 1 → (QZChar.abelianLift χ) ((artinMap Gal(Ω/E)) ((locIdele u) x)) = ψ ((locIdele u) x) -- L5
theorem QZChar.abelianLift_symmetrise {E : Type} [Field E] [NumberField E] [Algebra E Ω] [NumberField.IsCMField E] (χ : SubmoduleElem (QZChar Gal(Ω/E))) (a : (𝔸f E)ˣ) : (QZChar.abelianLift (QZChar.symmetrise χ)) ((artinMap Gal(Ω/E)) a) = (QZChar.abelianLift χ) ((artinMap Gal(Ω/E)) a) * (QZChar.abelianLift χ) ((artinMap Gal(Ω/E)) (star a)) -- L37
```

### `Lib.ClassField.HeckeCharacter.CharacterDefs` (`src/Lib/ClassField/HeckeCharacter/CharacterDefs.lean`)
- **Imports (1):** `Lib.ClassField.HeckeL.EulerProduct`
- **Declarations:** `3` theorems/lemmas, `8` definitions/inductives (`13` reachable kernel constants)
```lean
def charsTrivialOnRat.{u_1, u_2} (E : Type u_1) [Field E] [CMType E] (G : Type u_2) [Monoid G] [TopologicalSpace G] (f : G → 𝔸 E) : Subgroup (G →ₜ* Circle) -- L6
def HeckeChar.{u_1} (E : Type u_1) [Field E] [CMType E] : Type u_1 -- L8
def AutChar.{u_1} (E : Type u_1) [Field E] [CMType E] : Type u_1 -- L9
def HeckeChar.finPart.{u_1} {E : Type u_1} [Field E] [CMType E] : HeckeChar E →* (𝔸f E)ˣ →* ℂˣ -- L12
theorem AutChar.baseChange_apply_coe_toFun.{u_1} {E : Type u_1} [Field E] [CMType E] (μ : AutChar E) (x : (𝔸 E)ˣ) : ↑(AutChar.baseChange μ) x = ↑μ (divStar x) -- L18
theorem AutChar.HasWeight.finite_ramified.{u_1} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : CMType E} (μ : AutChar E) {e : outParam (NumberField.InfinitePlace E → ℤ)} {ψ : outParam ((w : FinPlace E) → MulChar (ResField w) ℂ)} [self : μ.HasWeight e ψ] : {w | ψ w ≠ 1}.Finite -- L23
theorem AutChar.HasWeight.apply_eq.{u_1} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : CMType E} {μ : AutChar E} {e : outParam (NumberField.InfinitePlace E → ℤ)} {ψ : outParam ((w : FinPlace E) → MulChar (ResField w) ℂ)} [self : μ.HasWeight e ψ] (u : ↥(unitary (𝔸 E))) (h : (↑u).2 ∈ Ô E) : ↑(↑μ u) = (∏ v, (↑u).1 v ^ e v) * ∏ᶠ (w : FinPlace E), (ψ w) ((reduceAt w) ⟨(↑u).2, h⟩) -- L24
-- ... (+4 additional declarations in src/Lib/ClassField/HeckeCharacter/CharacterDefs.lean)
```

### `Lib.ClassField.HeckeCharacter.CharacterLevels` (`src/Lib/ClassField/HeckeCharacter/CharacterLevels.lean`)
- **Imports (2):** `Lib.ClassField.HeckeCharacter.CharacterDefs`, `Lib.ClassField.Places.AdeleNorm`
- **Declarations:** `4` theorems/lemmas, `3` definitions/inductives (`9` reachable kernel constants)
```lean
def rationalU1.{u_1} {E : Type u_1} [Field E] [CMType E] : Subgroup ↥(unitary (𝔸 E)) -- L7
def integralU1.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (S : Finset (FinPlace E)) : Subgroup ↥(unitary (𝔸 E)) -- L8
def reduceU1.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (w : FinPlace E) : ↥(integralU1 ∅) →* (ResField w)ˣ -- L23
theorem isOpen_integralU1.{u_1} {E : Type u_1} [Field E] [CMType E] (S : Finset (FinPlace E)) : (integralU1 S).IsOpen -- L12
theorem mem_integralU1_of_snd_eq_one.{u_1} {E : Type u_1} [Field E] [CMType E] (u : ↥(unitary (𝔸 E))) {S : Finset (FinPlace E)} : (↑u).2 = 1 → u ∈ integralU1 S -- L16
theorem exists_divStar.{u_1} {E : Type u_1} [Field E] [CMType E] (u : ↥(unitary (𝔸 E))) : ∃ y, (↑(u / divStar (finIdeleIncl y))).2 = 1 -- L19
theorem finite_u1_classGroup.{u_1} {E : Type u_1} [Field E] [CMType E] (S : Finset (FinPlace E)) : Finite (↥(unitary (𝔸 E)) ⧸ rationalU1 ⊔ integralU1 S) -- L25
```

### `Lib.ClassField.HeckeCharacter.LevelModulus` (`src/Lib/ClassField/HeckeCharacter/LevelModulus.lean`)
- **Imports (3):** `Lib.Adelic.CuspForms.LevelForms`, `Lib.Weil.CompactLift.BranchingPeriod`, `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Declarations:** `15` theorems/lemmas, `7` definitions/inductives (`26` reachable kernel constants)
```lean
def liftMod {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {𝔪 : Modulus E} (g : GL n 𝔪.ResRing) : ↥(Kf E n) -- L17
def Modulus.levelOfSubgroup {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] (𝔪 : Modulus E) (H : Subgroup (GL n 𝔪.ResRing)) : Subgroup (Gf E n) -- L21
def Modulus.charOfTamePart {E : Type} [Field E] [NumberField E] [NumberField.IsCMField E] (𝔪 : Modulus E) (ψ : (w : FinPlace E) → MulChar (ResField w) ℂ) : MulChar 𝔪.ResRing ℂ -- L34
def IsTameFor {E : Type} [Field E] [CMType E] (𝔪 : Modulus E) (ν : AutChar E) (e : NumberField.InfinitePlace E → ℤ) (χ : MulChar 𝔪.ResRing ℂ) : Prop -- L39
theorem exists_reductionK₀_eq {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {𝔪 : Modulus E} (g : GL n 𝔪.ResRing) : ∃ k, ↑k ∈ Gf.supportedOn n 𝔪.places ∧ 𝔪.reductionK₀ k = g -- L8
theorem reductionK₀_liftMod {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {𝔪 : Modulus E} (g : GL n 𝔪.ResRing) : 𝔪.reductionK₀ (liftMod g) = g -- L18
theorem reductionK₀_surjective {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {𝔪 : Modulus E} : Function.Surjective ⇑𝔪.reductionK₀ -- L20
theorem Modulus.principalLevel_le_levelOfSubgroup {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {𝔪 : Modulus E} {a : NumberField.RingOfIntegers E} {H : Subgroup (GL n 𝔪.ResRing)} (h : a ∈ 𝔪.ideal) : principalLevel n a ≤ 𝔪.levelOfSubgroup H -- L22
-- ... (+14 additional declarations in src/Lib/ClassField/HeckeCharacter/LevelModulus.lean)
```

### `Lib.ClassField.HeckeCharacter.LocalCharacters` (`src/Lib/ClassField/HeckeCharacter/LocalCharacters.lean`)
- **Imports (5):** `Lib.Adelic.Adeles.ExtensionByZero`, `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.General.LinearAlgebra.PartnerAlgebra`, `Lib.SiegelWeil.SingularForms.AdaptedHom`, `Lib.Weil.DualPair.PairReal`
- **Declarations:** `46` theorems/lemmas, `29` definitions/inductives (`88` reachable kernel constants)
```lean
def stdColDatum {F : Type} [SemilocalField F] {b n : Type} [Fintype b] [Fintype n] (χ : MulChar F ℂ) (s : Matrix b n F) (y : Matrix n b F) : ℂ -- L15
def stdRowDatum {F : Type} [SemilocalField F] {a b n : Type} [Fintype n] (e : b ⊕ a ≃ n) (χ : MulChar F ℂ) (s : Matrix b n F) (x : Matrix a n F) : ℂ -- L16
inductive IntegralFrame.{u_1} (F : Type u_1) [SemilocalField F] (m n p : Type) [Fintype m] [Fintype n] [Fintype p] : Type u_1 -- L32
def IntegralFrame.K'.{u_1} {F : Type u_1} [SemilocalField F] {m n p : Type} [Fintype m] [Fintype n] [Fintype p] (self : IntegralFrame F m n p) : Matrix p m F -- L33
theorem TameLocalChar.invOnUnits_unif_mul_add {F : Type} [SemilocalField F] {χ : MulChar F ℂ} [h : TameLocalChar χ] {s : F} (hs : s ∈ SemilocalField.O) (x : F) : invOnUnits χ (↑SemilocalField.ϖ * s + x) = invOnUnits χ x -- L9
theorem TameLocalChar.norm_eq_one {F : Type} [SemilocalField F] {χ : MulChar F ℂ} [h : TameLocalChar χ] {t : F} (u : IsIntegralUnit t) : ‖χ t‖ = 1 -- L10
theorem TameLocalChar.isLocallyConstant_invOnUnits {F : Type} [SemilocalField F] {χ : MulChar F ℂ} [h : TameLocalChar χ] : IsLocallyConstant (invOnUnits χ) -- L11
theorem invOnUnits_mul {F : Type} [V : SemilocalField F] {χ : MulChar F ℂ} {x y : F} (hx : x ∈ SemilocalField.O) (hy : y ∈ SemilocalField.O) : invOnUnits χ (x * y) = invOnUnits χ x * invOnUnits χ y -- L12
-- ... (+67 additional declarations in src/Lib/ClassField/HeckeCharacter/LocalCharacters.lean)
```

### `Lib.ClassField.HeckeCharacter.SplittingCharExists` (`src/Lib/ClassField/HeckeCharacter/SplittingCharExists.lean`)
- **Imports (1):** `Lib.ClassField.Global.CMNorms`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma nonempty_splittingChar {E:Type} [Field E] [CMType E] [StablyUnram E] (hE:∀ y,IsOfFinOrder y→ ∃ δ : (𝓞 E)ˣ,∏ w, Φ w (δ : E)=1∧y*star (δ : E) = δ):Nonempty (SplittingChar E) -- L3
```

### `Lib.ClassField.HeckeCharacter.SplittingCharOnU1` (`src/Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean`)
- **Imports (4):** `Lib.ClassField.GreenbergWiles.ExtendCharacter`, `Lib.ClassField.HeckeCharacter.CharacterLevels`, `Lib.ClassField.Places.UnramifiedCharacters`, `Lib.Weil.Construction.PairDefs`
- **Declarations:** `29` theorems/lemmas, `1` definitions/inductives (`42` reachable kernel constants)
```lean
def AutChar.tameChars.{u_1} {E : Type u_1} [Field E] [CMType E] (S : Finset (FinPlace E)) : Subgroup (AutChar E × ((w : FinPlace E) → MulChar (ResField w) ℂ)) -- L55
theorem isUnit_reduceAt_unitary.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (u : ↥(unitary (𝔸 E))) (h : (↑u).2 ∈ Ô E) (w : FinPlace E) : IsUnit ((reduceAt w) ⟨(↑u).2, h⟩) -- L10
theorem norm_map_unitary.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (φ : E →+* ℂ) (γ : ↥(unitary E)) : ‖φ ↑γ‖ = 1 -- L12
theorem norm_unitary_fst.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (u : ↥(unitary (𝔸 E))) (v : NumberField.InfinitePlace E) : ‖(↑u).1 v‖ = 1 -- L13
theorem pow_torsionOrder_eq_one.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (γ : ↥(unitary E)) (h : IsIntegral ℤ ↑γ) : ↑γ ^ NumberField.Units.torsionOrder E = 1 -- L15
theorem finprod_tame_eq_prod_reduceU1.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {ψ : (w : FinPlace E) → MulChar (ResField w) ℂ} (u : ↥(unitary (𝔸 E))) {S : Finset (FinPlace E)} (hS : ∀ w ∉ S, ψ w = 1) (h : (↑u).2 ∈ Ô E) : ∏ᶠ (w : FinPlace E), (ψ w) ((reduceAt w) ⟨(↑u).2, h⟩) = ∏ w ∈ S, (ψ w) ↑((reduceU1 w) ⟨u, ⋯⟩) -- L18
theorem exists_unitary_of_mem_rationalU1.{u_1} {E : Type u_1} [Field E] [CMType E] {u : ↥(unitary (𝔸 E))} : u ∈ rationalU1 → ∃ y, toAdele ↑y = ↑u -- L25
-- ... (+23 additional declarations in src/Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean)
```

### `Lib.ClassField.HeckeL.AutCharLFunction` (`src/Lib/ClassField/HeckeL/AutCharLFunction.lean`)
- **Imports (2):** `Lib.ClassField.HeckeCharacter.SplittingCharOnU1`, `Lib.ClassField.HeckeL.HeckeContinuation`
- **Declarations:** `9` theorems/lemmas, `3` definitions/inductives (`13` reachable kernel constants)
```lean
def IsHeckeOfType.toAlgebraic {E : Type} [Field E] [CMType E] {ψ : (𝔸f E)ˣ →* ℂˣ} {m : (E →+* ℂ) → ℤ} {k : ℤ} (hk : ∀ (w : NumberField.InfinitePlace E), m (Φ w) + m (star (Φ w)) = k) (H : IsHeckeOfType ψ fun w ↦ m (Φ w) - m (star (Φ w))) : AlgHeckeChar E -- L7
def AutChar.L.{u_1} {E : Type u_1} [Field E] [CMType E] (ν : AutChar E) (S : Set (FinPlace E)) : ℝ → ℂ -- L23
def AutChar.HasWeight.toAlgebraic {E : Type} [Field E] [CMType E] {e : NumberField.InfinitePlace E → ℤ} {ν : AutChar E} {ψ : (w : FinPlace E) → MulChar (ResField w) ℂ} [h : ν.HasWeight e ψ] [WeilData E] (k j : ℤ) : AlgHeckeChar E -- L40
theorem IsHeckeOfType.toAlgebraic_locIdele {E : Type} [Field E] [CMType E] {ψ : (𝔸f E)ˣ →* ℂˣ} {m : (E →+* ℂ) → ℤ} {k : ℤ} (hk : ∀ (w : NumberField.InfinitePlace E), m (Φ w) + m (star (Φ w)) = k) (H : IsHeckeOfType ψ fun w ↦ m (Φ w) - m (star (Φ w))) (w : FinPlace E) (x : (LocField w)ˣ) : ↑((↑(IsHeckeOfType.toAlgebraic hk H)).1 ((locIdele w) x)) = ↑(ψ ((locIdele w) x)) * ↑√↑w.q ^ (k * (Valued.v ↑x).log) -- L14
theorem HeckeChar.isHeckeOfType_finPart.{u_1} {E : Type u_1} [Field E] [CMType E] {n : NumberField.InfinitePlace E → ℤ} (χ : HeckeChar E) (h : ∀ (z : (NumberField.InfinitePlace E → ℂ)ˣ), ↑(↑χ ((Units.map (MonoidHom.inl (NumberField.InfinitePlace E → ℂ) (𝔸f E))) z)) = ∏ w, (↑z w / ↑‖↑z w‖) ^ n w) : IsHeckeOfType (HeckeChar.finPart χ) n -- L18
theorem WeilData.charUnramifiedAt_upsilon.{u_1} {E : Type u_1} [Field E] [CMType E] [SplittingChar E] (v : FinPlace E) : CharUnramifiedAt (HeckeChar.finPart SplittingChar.υ) v -- L21
theorem AutChar.HasWeight.baseChange_apply_inf.{u_1} {E : Type u_1} [Field E] [CMType E] {e : NumberField.InfinitePlace E → ℤ} {ν : AutChar E} {ψ : (w : FinPlace E) → MulChar (ResField w) ℂ} [h : ν.HasWeight e ψ] (z : (NumberField.InfinitePlace E → ℂ)ˣ) : ↑(↑(AutChar.baseChange ν) ((Units.map (MonoidHom.inl (NumberField.InfinitePlace E → ℂ) (𝔸f E))) z)) = ∏ w, (↑z w / ↑‖↑z w‖) ^ (2 • e) w -- L27
theorem AutChar.HasWeight.isHeckeOfType.{u_1} {E : Type u_1} [Field E] [CMType E] {e : NumberField.InfinitePlace E → ℤ} {ν : AutChar E} {ψ : (w : FinPlace E) → MulChar (ResField w) ℂ} [h : ν.HasWeight e ψ] : IsHeckeOfType (HeckeChar.finPart (AutChar.baseChange ν)) (2 • e) -- L29
-- ... (+4 additional declarations in src/Lib/ClassField/HeckeL/AutCharLFunction.lean)
```

### `Lib.ClassField.HeckeL.EulerProduct` (`src/Lib/ClassField/HeckeL/EulerProduct.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.ClassField.GaloisCohomology.CyclicClass`
- **Declarations:** `34` theorems/lemmas, `13` definitions/inductives (`54` reachable kernel constants)
```lean
def unitsMapNonUnital.{u_1, u_2} {K : Type u_1} {R : Type u_2} [Ring K] [Ring R] (f : K →ₙ+* R) : Kˣ →* Rˣ -- L7
def principalIdele.{u_1} {K : Type u_1} [Field K] [NumberField K] : Kˣ →* (𝔸f K)ˣ -- L13
def locIdele.{u_1} {K : Type u_1} [Field K] [NumberField K] (v : FinPlace K) : (LocField v)ˣ →* (𝔸f K)ˣ -- L15
def finIdeleIncl.{u_1} {K : Type u_1} [Field K] [NumberField K] : (𝔸f K)ˣ →* (𝔸 K)ˣ -- L16
theorem sum_out_mul.{u_1, u_2} {G : Type u_1} {B : Type u_2} [Group G] [AddCommMonoid B] (H : Subgroup G) [Fintype (G ⧸ H)] (f : G → B) (hf : ∀ (x y : G), y ∈ H → f (x * y) = f x) (a : G) : ∑ q, f (a * Quotient.out q) = ∑ q, f (Quotient.out q) -- L4
theorem mem_span_fixed.{u_1, u_2, u_3, u_4, u_5} {G : Type u_1} {Γ : Type u_2} {A : Type u_3} {V : Type u_4} {R : Type u_5} [Group G] [Group Γ] [L : Field A] [AddCommGroup V] [_root_.Module A V] [MulSemiringAction G A] [Semiring R] [_root_.Module R V] (j : Γ →* G) {U : Subgroup G} [Finite (G ⧸ U)] (τ : Representation R Γ V) (s : ∀ (g : Γ) (a : A) (x : V), (τ g) (a • x) = (j g • a) • (τ g) x) {y : V} (h : ∀ (g : Γ), j g ∈ U → (τ g) y = y) (h' : fixingSubgroup G ... -- L5
theorem val_unitsMapNonUnital_apply.{u_1, u_2} {K : Type u_1} {R : Type u_2} [Ring K] [Ring R] (f : K →ₙ+* R) (u : Kˣ) : ↑((unitsMapNonUnital f) u) = 1 + (f ↑u - f 1) -- L7
theorem exists_GL_col_mem_of_span.{u_1, u_2} {K : Type u_1} {n : Type u_2} [Field K] [Fintype n] (s : Set (n → K)) (h : ⊤ ≤ Submodule.span K s) : ∃ U, ∀ (i : n), (↑U).col i ∈ s -- L8
-- ... (+39 additional declarations in src/Lib/ClassField/HeckeL/EulerProduct.lean)
```

### `Lib.ClassField.HeckeL.HeckeContinuation` (`src/Lib/ClassField/HeckeL/HeckeContinuation.lean`)
- **Imports (4):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.Adelic.Adeles.MatrixApprox`, `Lib.ClassField.Places.AdeleNorm`, `Lib.General.Analysis.HolomorphicIntegral`
- **Declarations:** `16` theorems/lemmas, `3` definitions/inductives (`26` reachable kernel constants)
```lean
def principalIdeles.{u_1} (K : Type u_1) [Field K] [NumberField K] : Subgroup ((NumberField.mixedEmbedding.mixedSpace K)ˣ × (𝔸f K)ˣ) -- L8
def ideleModule.{u_1} {K : Type u_1} [Field K] [NumberField K] : (NumberField.mixedEmbedding.mixedSpace K)ˣ × (𝔸f K)ˣ →* ℝ -- L10
def adelicTent.{u_1} {K : Type u_1} [Field K] [NumberField K] (r : ℝ) (d : (𝔸f K)ˣ) (x : NumberField.mixedEmbedding.mixedSpace K × 𝔸f K) : ℝ -- L11
theorem ideleModule_pos.{u_1} {K : Type u_1} [Field K] [NumberField K] (a : (NumberField.mixedEmbedding.mixedSpace K)ˣ × (𝔸f K)ˣ) : 0 < ideleModule a -- L13
theorem continuous_ideleModule.{u_1} {K : Type u_1} [Field K] [NumberField K] : Continuous ⇑ideleModule -- L14
theorem continuous_adelicTent.{u_1} {K : Type u_1} [Field K] [NumberField K] (r : ℝ) (d : (𝔸f K)ˣ) : Continuous (adelicTent r d) -- L15
theorem measurePreserving_idele_mul.{u_1} {K : Type u_1} [Field K] [NumberField K] (a : (NumberField.mixedEmbedding.mixedSpace K)ˣ × (𝔸f K)ˣ) : MeasureTheory.MeasurePreserving (fun x ↦ Prod.map Units.val Units.val a * x) MeasureTheory.volume (ENNReal.ofReal (ideleModule a)⁻¹ • MeasureTheory.volume) -- L17
theorem ideleModule_principal_eq_one.{u_1} {K : Type u_1} [Field K] [NumberField K] (γ : ↥(principalIdeles K)) : ideleModule ↑γ = 1 -- L22
-- ... (+11 additional declarations in src/Lib/ClassField/HeckeL/HeckeContinuation.lean)
```

### `Lib.ClassField.Local.ArtinMapAtPlace` (`src/Lib/ClassField/Local/ArtinMapAtPlace.lean`)
- **Imports (5):** `Lib.Adelic.Cartan.ProjectiveModules`, `Lib.ClassField.GaloisCohomology.CyclicNorm`, `Lib.ClassField.Places.AdeleNorm`, `Lib.ClassField.Places.DecompositionLocal`, `Lib.ClassField.Places.TameInertia`
- **Declarations:** `35` theorems/lemmas, `2` definitions/inductives (`60` reachable kernel constants)
```lean
def inertiaAbove {K : Type} [Field K] [Algebra K Ω] (S : Set (FinPlace K)) : Set Gal(Ω/K) -- L184
def IsPlaceOver.tameGenerator {K : Type} [Field K] [NumberField K] {w : FinPlace K} [Algebra K Ω] {A : ClosurePlace} (h : IsPlaceOver A w) [IsGalois K Ω] : ↥(inertiaGroup Gal(Ω/K) A) -- L320
theorem IsLocalGalois.mem_zmultiples_of_resH2_eq_zero {Γ k Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] (V : OpenSubgroup Γ) {A : ValuationSubring Ω} [L : IsLocalGalois Γ k A] [(↑V).Normal] {β x : (unitsModule Γ).H2} (b : ((unitsModule Γ).resH2 ↑V) β = 0) (H : ∀ (n : ℕ), n • β = 0 → (↑V).index ∣ n) (a : ((unitsModule Γ).resH2 ↑V) x = 0) : x ∈ AddSubgroup.zmultiples β -- L12
theorem IsLocalGalois.isClassOfInv_classOfInv {Γ k Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} [L : IsLocalGalois Γ k A] : IsClassOfInv Γ k A (classOfInv Γ k A) -- L35
theorem IsLocalGalois.pairMapH2_classOfInv {Γ k Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} [L : IsLocalGalois Γ k A] {Γ' k' Ω' : Type} [Group Γ'] [TopologicalSpace Γ'] [Field k'] [Field Ω'] [Algebra k' Ω'] [MulSemiringAction Γ' Ω'] {A' : ValuationSubring Ω'} [L' : IsLocalGalois Γ' k' A'] (φ : Γ' →ₜ* Γ) (j : Ω →+* Ω') (hA : A'.comap j = A) (H : ∀ (g : Γ') (x : Ω), j (φ g • x) = g • ... -- L53
theorem resH2_classOfInv {Γ k Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] (V : OpenSubgroup Γ) {A : ValuationSubring Ω} [L : IsLocalGalois Γ k A] {r : QZ} : ((unitsModule Γ).resH2 ↑V) ((classOfInv Γ k A) r) = (classOfInv (↥↑V) (↥(fixedFieldOf ↑V)) A) ((↑V).index • r) -- L60
theorem IsLocalGalois.resH2_classOfInv_eq_zero {Γ k Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] (V : OpenSubgroup Γ) {A : ValuationSubring Ω} [L : IsLocalGalois Γ k A] {r : QZ} (h : (↑V).index • r = 0) : ((unitsModule Γ).resH2 ↑V) ((classOfInv Γ k A) r) = 0 -- L64
theorem IsLocalGalois.classOfInv_bijective {Γ k Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} [L : IsLocalGalois Γ k A] : Function.Bijective ⇑(classOfInv Γ k A) -- L65
-- ... (+29 additional declarations in src/Lib/ClassField/Local/ArtinMapAtPlace.lean)
```

### `Lib.ClassField.LocalDuality.CrystallineDuality` (`src/Lib/ClassField/LocalDuality/CrystallineDuality.lean`)
- **Imports (3):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.PadicHodge.BlochKato.BlochKato`, `Lib.Weil.Construction.FockThetaFunctions`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma exists_perfect_pairing:∃ f:Dual _ R,Bijective ((restrictScalarsₗ ℤ_[ℓ] R L R ℤ_[ℓ]).compr₂ f) -- L9
lemma IsPotCrys.index_mul_index_dual m:(pPowMultiples (crysCocycles L.ρ) m).index*(pPowMultiples (crysCocycles L'.ρ) m).index=((ℓ ^ m)^finrank ℤ_[ℓ] L)^(2 + 𝒥.toGp.range.index) -- L23
lemma IsPotCrys.relIndex_dvd_of_orthogonal [IsTopologicalGroup Γ] {m} {V:DiscreteModule ℤ_[ℓ] Γ} [Finite V] {q:L→+ V} (l:IsLinearMap ℤ_[ℓ] q) (e₀:∀ g x,q (L.ρ g x)=V.ρ g (q x)) (o:Surjective q) (k:q.ker=pPowMultiples L m) {H S:AddSubgroup (Γ→ _)} (hZ:((crysCocycles L.ρ).toAddSubgroup.map (q.compLeft Γ)).carrier∪S⊆Z1 V.ρ) (hH:∀ s∈((crysCocycles L.ρ).toAddSubgroup.map (q.compLeft Γ)).carrier∪S,∃ a,q∘a=s∧∀ c∈H,(fun x... -- L31
```

### `Lib.ClassField.Places.AdeleNorm` (`src/Lib/ClassField/Places/AdeleNorm.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.IdeleHilbert90`, `Lib.Adelic.Adeles.RationalPoints`, `Lib.General.Groups.ArtinDefs`
- **Declarations:** `17` theorems/lemmas, `2` definitions/inductives (`23` reachable kernel constants)
```lean
def adeleNorm.{u_1, u_2} (K' : Type u_1) (L : Type u_2) [Field K'] [NumberField K'] [Field L] [NumberField L] [Algebra K' L] : 𝔸f L →* 𝔸f K' -- L69
def localNorm.{u_1, u_2} (K' : Type u_1) {L : Type u_2} [Field K'] [NumberField K'] [Field L] [NumberField L] [Algebra K' L] (w : FinPlace L) : (LocField w)ˣ →* (LocField (FinPlace.below K' w))ˣ -- L78
theorem exists_idele_divisor_hom.{u_1} {K : Type u_1} [Field K] [NumberField K] : ∃ d, (∀ (a : (𝔸f K)ˣ) (w : IsDedekindDomain.HeightOneSpectrum (NumberField.RingOfIntegers K)), Valued.v (↑a w) ≤ 1 ↔ 0 ≤ FractionalIdeal.count K w ↑(d a)) ∧ d.ker = idelesUnitOff ∅ ∧ (∀ (v : FinPlace K), d ((locIdele v) (uniformizer v)) = (FractionalIdeal.mk0 K) ⟨v.asIdeal, ⋯⟩) ∧ ∀ (x : Kˣ), d (principalIdele x) = (toPrincipalIdeal (NumberField.RingOfIntegers K) K) x -- L12
theorem exists_idele_classGroup_hom.{u_1} {K : Type u_1} [Field K] [NumberField K] : ∃ c, c.ker = principalIdele.range ⊔ idelesUnitOff ∅ -- L26
theorem pow_classNumber_mem_principal_sup.{u_1} {K : Type u_1} [Field K] [NumberField K] (a : (𝔸f K)ˣ) : a ^ NumberField.classNumber K ∈ principalIdele.range ⊔ idelesUnitOff ∅ -- L28
theorem exists_valuation_eq_of_mem_sup.{u_1} {K : Type u_1} [Field K] [NumberField K] {S : Set (FinPlace K)} {a : (𝔸f K)ˣ} : a ∈ principalIdele.range ⊔ idelesUnitOff S → ∃ x, ∀ w ∉ S, (IsDedekindDomain.HeightOneSpectrum.valuation K w) ↑x = Valued.v (↑a w) -- L30
theorem exists_sup_idelesUnitOff_eq_top.{u_1} {K : Type u_1} [Field K] [NumberField K] {R : Set (FinPlace K)} (hR : R.Finite) (R' : Set (FinPlace K) := ∅) (h : R'.Finite := by simp) : ∃ S, S.Finite ∧ R ⊆ S ∧ (∀ v ∈ R', v ∈ S → v ∈ R) ∧ principalIdele.range ⊔ idelesUnitOff S = ⊤ -- L32
theorem finiteIndex_idele_subgroup_of_isOpen.{u_1} {K : Type u_1} [Field K] [NumberField K] (H : Subgroup (𝔸f K)ˣ) (h : H.IsOpen) (h' : ∀ (x : Kˣ), IsTotallyPositive ↑x → principalIdele x ∈ H) : H.FiniteIndex -- L39
-- ... (+11 additional declarations in src/Lib/ClassField/Places/AdeleNorm.lean)
```

### `Lib.ClassField.Places.Conjugation` (`src/Lib/ClassField/Places/Conjugation.lean`)
- **Imports (2):** `Lib.ClassField.Global.Avatars`, `Lib.ClassField.Places.SelmerDefs`
- **Declarations:** `10` theorems/lemmas, `2` definitions/inductives (`17` reachable kernel constants)
```lean
def idOrConjInv {E : Type} [Field E] [EmbeddedNumberField E] [NumberField.IsCMField E] (b : Bool) (g : Gal(Ω/E)) : Gal(Ω/E) -- L7
def conjPlace (A : ClosurePlace) : ValuationSubring Ω -- L16
theorem conjGal_conjGal {E : Type} [Field E] [EmbeddedNumberField E] [NumberField.IsCMField E] (g : Gal(Ω/E)) : conjGal (conjGal g) = g -- L8
theorem cmConj_conjGal_smul {E : Type} [Field E] [EmbeddedNumberField E] [NumberField.IsCMField E] (g : Gal(Ω/E)) (x : Ω) : cmConj.toRingEquiv.toRingHom (conjGal g • x) = g • cmConj.toRingEquiv.toRingHom x -- L9
theorem continuous_conjGal {E : Type} [Field E] [EmbeddedNumberField E] [NumberField.IsCMField E] : Continuous ⇑conjGal -- L10
theorem cycChar_conjGal {ℓ : ℕ} [ThePrime ℓ] {E : Type} [Field E] [EmbeddedNumberField E] [NumberField.IsCMField E] (g : Gal(Ω/E)) : (cycChar Ω ℓ) (conjGal g) = (cycChar Ω ℓ) g -- L11
theorem artinMap_star {E : Type} [Field E] [EmbeddedNumberField E] [NumberField.IsCMField E] (g : Gal(Ω/E)) {x : (𝔸f E)ˣ} (h : (artinMap Gal(Ω/E)) x = ↑g) : (artinMap Gal(Ω/E)) (star x) = ↑(conjGal g) -- L12
theorem conjPlace_conjPlace {A : ClosurePlace} : conjPlace (conjPlace A) = A -- L18
-- ... (+4 additional declarations in src/Lib/ClassField/Places/Conjugation.lean)
```

### `Lib.ClassField.Places.CyclotomicCharacter` (`src/Lib/ClassField/Places/CyclotomicCharacter.lean`)
- **Imports (1):** `Lib.ClassField.Places.ProfiniteGalois`
- **Declarations:** `26` theorems/lemmas, `3` definitions/inductives (`34` reachable kernel constants)
```lean
def rootPowHom.{u_2} (Ω : Type u_2) [Field Ω] (N : ℕ) [IsAlgClosed Ω] [CharZero Ω] [NeZero N] : { f // Function.Injective ⇑f ∧ ∀ (y : DiscreteUnits Ω), y ∈ f.range ↔ N • y = 0 } -- L72
def cycloGalGroup (N : ℕ) [NeZero N] : Subgroup Gal(Ω/ℚ) -- L78
def cycloField (N : ℕ) [NeZero N] : IntermediateField ℚ Ω -- L79
theorem isClosed_decompGroup.{u_1, u_2, u_3} {Γ : Type u_1} {Ω : Type u_2} [Group Γ] [Field Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} {K : Type u_3} [Field K] [Algebra K Ω] [TopologicalSpace Γ] [IsProGalois Γ K Ω] : IsClosed ↑(decompGroup Γ A) -- L7
theorem decompGroup.val_smul.{u_1, u_2, u_3} {Γ : Type u_1} {Ω : Type u_2} [Group Γ] [Field Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} {σ : Γ} {K : Type u_3} [Field K] [Algebra K Ω] [TopologicalSpace Γ] [IsProGalois Γ K Ω] (h : σ ∈ decompGroup Γ A) (x : Ω) : A.valuation (σ • x) = A.valuation x -- L10
theorem isClosed_inertiaGroup.{u_1, u_2, u_3} {Γ : Type u_1} {Ω : Type u_2} [Group Γ] [Field Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} {K : Type u_3} [Field K] [Algebra K Ω] [TopologicalSpace Γ] [IsProGalois Γ K Ω] : IsClosed ↑(inertiaGroup Γ A) -- L15
theorem cycCharMod_spec.{u_1, u_2} {Γ : Type u_1} {Ω : Type u_2} [Group Γ] [Field Ω] [MulSemiringAction Γ Ω] {N : ℕ} {ζ : Ω} [IsAlgClosed Ω] [CharZero Ω] [NeZero N] (g : Γ) (h : ζ ^ N = 1) : g • ζ = ζ ^ (↑((cycCharMod Ω N) g)).val -- L27
theorem cycCharMod_eq_of_isPrimitiveRoot.{u_1, u_2} {Γ : Type u_1} {Ω : Type u_2} [Group Γ] [Field Ω] [MulSemiringAction Γ Ω] {N : ℕ} {g : Γ} {ζ : Ω} [IsAlgClosed Ω] [CharZero Ω] [NeZero N] {a : ℕ} (h : IsPrimitiveRoot ζ N) (e : g • ζ = ζ ^ a) : ↑((cycCharMod Ω N) g) = ↑a -- L28
-- ... (+21 additional declarations in src/Lib/ClassField/Places/CyclotomicCharacter.lean)
```

### `Lib.ClassField.Places.DecompositionLocal` (`src/Lib/ClassField/Places/DecompositionLocal.lean`)
- **Imports (1):** `Lib.ClassField.Places.FrobeniusOnRoots`
- **Declarations:** `27` theorems/lemmas, `6` definitions/inductives (`45` reachable kernel constants)
```lean
inductive EmbeddedNumberField.{u_1} (K : Type u_1) [Field K] : Type u_1 -- L3
def EmbeddedNumberField.toAlgebra.{u_1} {K : Type u_1} {inst✝ : Field K} [self : EmbeddedNumberField K] : Algebra K Ω -- L3
inductive IsPadicAt.{u_1} {K : Type u_1} [Field K] [EmbeddedNumberField K] (v : FinPlace K) (p : ℕ) [f : Fact (Nat.Prime p)] (A : ClosurePlace) [a : Algebra (LocField v) (PadicAlgCl p)] (j : Ω →+* PadicAlgCl p) : Prop -- L6
def IsCompletionEmb.toMulSemiringAction.{u_1, u_2} {K : Type u_1} {inst✝ : Field K} {inst✝¹ : EmbeddedNumberField K} (v : FinPlace K) {p : ℕ} {f : Fact (Nat.Prime p)} {Γ : Type u_2} {inst✝² : Group Γ} {inst✝³ : TopologicalSpace Γ} {inst✝⁴ : MulSemiringAction Γ Ω} {A : ClosurePlace} {a : Algebra (LocField v) (PadicAlgCl p)} (j : Ω →+* PadicAlgCl p) [self : IsCompletionEmb v p Γ A j] : MulSemiringAction (↥(decompGroup Γ A)) (PadicAlgCl p) -- L11
theorem EmbeddedNumberField.toNumberField.{u_1} {K : Type u_1} {inst✝ : Field K} [self : EmbeddedNumberField K] : NumberField K -- L3
theorem IsPadicAt.continuous.{u_1} {K : Type u_1} [Field K] [EmbeddedNumberField K] {v : FinPlace K} {p : ℕ} [f : Fact (Nat.Prime p)] {A : ClosurePlace} [a : Algebra (LocField v) (PadicAlgCl p)] {j : Ω →+* PadicAlgCl p} (self : IsPadicAt v p A j) : Continuous ⇑(algebraMap (LocField v) (PadicAlgCl p)) -- L7
theorem IsPadicAt.valRingBelow_eq.{u_1} {K : Type u_1} [Field K] [EmbeddedNumberField K] {v : FinPlace K} {p : ℕ} [f : Fact (Nat.Prime p)] {A : ClosurePlace} [a : Algebra (LocField v) (PadicAlgCl p)] {j : Ω →+* PadicAlgCl p} (self : IsPadicAt v p A j) : valRingBelow (IsDedekindDomain.HeightOneSpectrum.adicCompletion K v) (intQpBar p) = LocInt v -- L8
theorem IsPadicAt.comap_eq.{u_1} {K : Type u_1} [Field K] [EmbeddedNumberField K] {v : FinPlace K} {p : ℕ} [f : Fact (Nat.Prime p)] {A : ClosurePlace} [a : Algebra (LocField v) (PadicAlgCl p)] {j : Ω →+* PadicAlgCl p} (self : IsPadicAt v p A j) : (intQpBar p).comap j = A -- L9
-- ... (+25 additional declarations in src/Lib/ClassField/Places/DecompositionLocal.lean)
```

### `Lib.ClassField.Places.FrobeniusOnRoots` (`src/Lib/ClassField/Places/FrobeniusOnRoots.lean`)
- **Imports (1):** `Lib.ClassField.Places.PadicDecomposition`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`3` reachable kernel constants)
```lean
theorem isUniformiser_ell {ℓ : ℕ} [Fact (Nat.Prime ℓ)] : IsUniformiser (intQpBar ℓ) ↑(Units.mk0 ↑ℓ ⋯) -- L3
theorem valuation_natCast_eq_one {ℓ : ℕ} [Fact (Nat.Prime ℓ)] {M : ℕ} : ¬ℓ ∣ M → (intQpBar ℓ).valuation ↑M = 1 -- L4
theorem apply_eq_pow_of_isFrob {ℓ : ℕ} [Fact (Nat.Prime ℓ)] {φ : Gp ℓ} {q M : ℕ} {z : PadicAlgCl ℓ} (hφ : IsFrob (intQpBar ℓ) q φ) (hM : ¬ℓ ∣ M) : z ^ M = 1 → φ z = z ^ q -- L5
```

### `Lib.ClassField.Places.LocalDefs` (`src/Lib/ClassField/Places/LocalDefs.lean`)
- **Imports (2):** `Lib.ClassField.GaloisCohomology.CyclicClass`, `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `0` theorems/lemmas, `14` definitions/inductives (`14` reachable kernel constants)
```lean
def IsUniformiser.{u_1, u_2} {K : Type u_1} {Ω : Type u_2} [Field K] [Field Ω] [Algebra K Ω] (A : ValuationSubring Ω) (π : K) : Prop -- L6
def fixedFieldOf.{u_1, u_2, u_3} {Γ : Type u_1} {K : Type u_2} {Ω : Type u_3} [Group Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [TopologicalSpace Γ] [IsProGalois Γ K Ω] (H : Subgroup Γ) : IntermediateField K Ω -- L7
def cycCharMod.{u_1, u_2} {Γ : Type u_1} (Ω : Type u_2) [Group Γ] [Field Ω] [MulSemiringAction Γ Ω] (N : ℕ) [NeZero N] [HasEnoughRootsOfUnity Ω N] : Γ →* (ZMod N)ˣ -- L10
def QZChar.toHom.{u_1} {Γ : Type u_1} [Group Γ] [TopologicalSpace Γ] (χ : SubmoduleElem (QZChar Γ)) : Γ →* Multiplicative QZ -- L11
-- ... (+10 additional declarations in src/Lib/ClassField/Places/LocalDefs.lean)
```

### `Lib.ClassField.Places.PadicDecomposition` (`src/Lib/ClassField/Places/PadicDecomposition.lean`)
- **Imports (2):** `Lib.ClassField.Places.UnramifiedCharacters`, `Lib.PadicHodge.PeriodRings.CpIntegers`
- **Declarations:** `11` theorems/lemmas, `2` definitions/inductives (`18` reachable kernel constants)
```lean
def IsCompletionGroup.{u_1, u_2} {p : ℕ} [Fact (Nat.Prime p)] {K : Type u_1} [Field K] {Γ : Type u_2} [Group Γ] [TopologicalSpace Γ] (e : K →+* PadicAlgCl p) (j : Γ →* Gp p) : Prop -- L29
def InducesPlace.{u_1, u_2} {p : ℕ} [Fact (Nat.Prime p)] {Γ : Type u_1} [Group Γ] [TopologicalSpace Γ] [MulSemiringAction Γ Ω] (K : Type u_2) [Field K] [Algebra K Ω] (A : ClosurePlace) (e : Ω →+* PadicAlgCl p) (j : ↥(decompGroup Γ A) →* Gp p) : Prop -- L33
theorem norm_zeta_sub_one_pow.{u_1} {F : Type u_1} [NormedField F] [IsUltrametricDist F] {ζ : F} {p : ℕ} [Fact (Nat.Prime p)] {m : ℕ} (h : IsPrimitiveRoot ζ (p ^ (m + 1))) : ‖ζ - 1‖ ^ (p ^ (m + 1)).totient = ‖↑p‖ -- L6
theorem pow_le_norm_aeval.{u_1, u_2} {K : Type u_1} {L : Type u_2} [Field K] [IsAlgClosed K] [NormedField L] [Algebra K L] (f : Polynomial K) (x : L) {r : ℝ} (hr : 0 ≤ r) (h : ∀ w ∈ f.roots, r ≤ ‖x - (algebraMap K L) w‖) : ‖(algebraMap K L) f.leadingCoeff‖ * r ^ f.natDegree ≤ ‖(Polynomial.aeval x) f‖ -- L7
theorem ax_exists_near_fixed {p : ℕ} [Fact (Nat.Prime p)] (J : Subgroup (Gp p)) {x : ℂ_[p]} (hx : ∀ g ∈ J, g • x = x) : x ∈ closure (UniformSpace.Completion.coe' '' ↑(IntermediateField.fixedField J)) -- L8
theorem exists_algebraic_of_fixed_near_one {p : ℕ} [Fact (Nat.Prime p)] {x : ℂ_[p]} (hx : ∀ᶠ (g : Gp p) in nhds 1, g • x = x) : ∃ y, x = ↑y -- L21
theorem valuation_comap_intQpBar_lt_one {p : ℕ} [Fact (Nat.Prime p)] (ι : Ω →+* PadicAlgCl p) : ((intQpBar p).comap ι).valuation ↑p < 1 -- L24
theorem residueCard_padic {p : ℕ} [Fact (Nat.Prime p)] : residueCard ℚ_[p] (intQpBar p) = p -- L25
-- ... (+5 additional declarations in src/Lib/ClassField/Places/PadicDecomposition.lean)
```

### `Lib.ClassField.Places.ProfiniteGalois` (`src/Lib/ClassField/Places/ProfiniteGalois.lean`)
- **Imports (1):** `Lib.ClassField.Places.LocalDefs`
- **Declarations:** `13` theorems/lemmas, `1` definitions/inductives (`23` reachable kernel constants)
```lean
def Ω.fieldEmb.{u_1} (K : Type u_1) [Field K] [NumberField K] : K →+* Ω -- L4
theorem isLocallyConstant_smul.{u_1, u_2, u_3} {Γ : Type u_1} {K : Type u_2} {Ω : Type u_3} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [G : IsProGalois Γ K Ω] (x : Ω) : IsLocallyConstant fun x_1 ↦ x_1 • x -- L16
theorem isClosed_setOf_smul.{u_1, u_2, u_3} {Γ : Type u_1} {K : Type u_2} {Ω : Type u_3} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [G : IsProGalois Γ K Ω] (x : Ω) (P : Ω → Prop) : IsClosed {g | P (g • x)} -- L17
theorem continuous_of_equivariant_emb.{u_1, u_2, u_3, u_4, u_5, u_6} {Γ : Type u_1} {K : Type u_2} {Ω : Type u_3} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [G : IsProGalois Γ K Ω] {Γ' : Type u_4} {L : Type u_5} {Ω' : Type u_6} [Group Γ'] [TopologicalSpace Γ'] [Field L] [Field Ω'] [Algebra L Ω'] [MulSemiringAction Γ' Ω'] (j : Ω →+* Ω') [IsProGalois Γ' L Ω'] {φ : Γ' → Γ} (e : ∀ (g : Γ') (x : Ω), j (φ g • x) = g • j x... -- L19
theorem toAlgAut_surjective.{u_1, u_2, u_3} (Γ : Type u_1) {K : Type u_2} {Ω : Type u_3} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [G : IsProGalois Γ K Ω] : Function.Surjective ⇑(MulSemiringAction.toAlgAut Γ K Ω) -- L22
theorem DiscreteUnits.ofBase_bijective.{u_1, u_2, u_3} (Γ : Type u_1) {K : Type u_2} {Ω : Type u_3} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [G : IsProGalois Γ K Ω] : Function.Bijective ⇑(DiscreteUnits.ofBase Γ Ω) -- L23
theorem exists_smul_emb_eq.{u_1, u_2, u_3, u_4} (Γ : Type u_1) {K : Type u_2} {Ω : Type u_3} [Group Γ] [TopologicalSpace Γ] [Field K] [Field Ω] [Algebra K Ω] [MulSemiringAction Γ Ω] [G : IsProGalois Γ K Ω] {Ω' : Type u_4} [Field Ω'] (j j' : Ω →+* Ω') (h : j.comp (algebraMap K Ω) = j'.comp (algebraMap K Ω)) : ∃ g, ∀ (x : Ω), j (g • x) = j' x -- L25
-- ... (+7 additional declarations in src/Lib/ClassField/Places/ProfiniteGalois.lean)
```

### `Lib.ClassField.Places.SelmerDefs` (`src/Lib/ClassField/Places/SelmerDefs.lean`)
- **Imports (4):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.ClassField.HeckeCharacter.CharacterLevels`, `Lib.ClassField.Local.ArtinMapAtPlace`, `Lib.General.Algebra.FittingDuality`
- **Declarations:** `14` theorems/lemmas, `16` definitions/inductives (`43` reachable kernel constants)
```lean
def CoeffRing (ℓ : ℕ) [ThePrime ℓ] : Type -- L14
def IsLatticeIn {ℓ : ℕ} [ThePrime ℓ] {n : Type} [Fintype n] {G : Type} [Group G] {O : CoeffRing ℓ} (r : G →* GL n (PadicAlgCl ℓ)) (u : G →* Matrix n n ↥↑O) : Prop -- L35
inductive UnramCMField.{u_1} (E : Type u_1) [Field E] : Type u_1 -- L59
def UnramCMField.toEmbeddedNumberField.{u_1} {E : Type u_1} {inst✝ : Field E} [self : UnramCMField E] : EmbeddedNumberField E -- L59
theorem length_le_of_card_dvd_or_le.{u_1} {R : Type u_1} (ℓ : ℕ) [ThePrime ℓ] {X Y : Type} [CommRing R] [f : PadicIntegerRing R ℓ] [AddCommGroup X] [_root_.Module R X] [AddCommGroup Y] [_root_.Module R Y] (d : Nat.card X ∣ Nat.card Y ∨ Nat.card X ≤ Nat.card Y ∧ Finite X) : Module.length R X ≤ Module.length R Y -- L9
theorem CoeffRing.norm_le_one {ℓ : ℕ} [ThePrime ℓ] {O : CoeffRing ℓ} (x : ↥↑O) : ‖↑x‖ ≤ 1 -- L17
theorem CoeffRing.dvd_iff_norm_le {ℓ : ℕ} [ThePrime ℓ] {O : CoeffRing ℓ} (x y : ↥↑O) : x ∣ y ↔ ‖↑y‖ ≤ ‖↑x‖ -- L21
theorem CoeffRing.exists_mem_of_mem_adjoin {ℓ : ℕ} [ThePrime ℓ] (s : Finset (PadicAlgCl ℓ)) : ∃ O, ∀ x ∈ IntermediateField.adjoin ℚ_[ℓ] ↑s, ‖x‖ ≤ 1 → x ∈ ↑O -- L27
-- ... (+22 additional declarations in src/Lib/ClassField/Places/SelmerDefs.lean)
```

### `Lib.ClassField.Places.TameInertia` (`src/Lib/ClassField/Places/TameInertia.lean`)
- **Imports (1):** `Lib.ClassField.GaloisCohomology.SylowReduction`
- **Declarations:** `9` theorems/lemmas, `0` definitions/inductives (`13` reachable kernel constants)
```lean
theorem valuation_smul_div_sub_one_lt_one.{u_1, u_2} {Γ : Type u_2} {Ω : Type u_1} [Group Γ] [Field Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} {s : Γ} (hs : s ∈ inertiaGroup Γ A) {w : Ω} (v : A.valuation w = 1) : A.valuation (s • w / w - 1) < 1 -- L6
theorem inertia_fixes_root_of_unit.{u_1, u_2} {Γ : Type u_2} {Ω : Type u_1} [Group Γ] [Field Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} {s : Γ} (hs : s ∈ inertiaGroup Γ A) {n : ℕ} (hn : A.valuation ↑n = 1) {w u : Ω} (r : w ^ n = u) (v : A.valuation u = 1) (e : s • u = u) : s • w = w -- L8
theorem ne_zero_of_tame_root.{u_1, u_2} {k : Type u_2} {Ω : Type u_1} [Field k] [Field Ω] [Algebra k Ω] {A : ValuationSubring Ω} {π : kˣ} {n : ℕ} (hn : A.valuation ↑n = 1) {y : Ω} (hy : y ^ n = (algebraMap k Ω) ↑π) : y ≠ 0 ∧ NeZero n -- L11
theorem smul_root_eq_ratio_mul.{u_1, u_2, u_3} {Γ : Type u_3} {k : Type u_2} {Ω : Type u_1} [Group Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} {π : kˣ} {s : Γ} (hs : s ∈ inertiaGroup Γ A) {n : ℕ} (hn : A.valuation ↑n = 1) {y : Ω} (hy : y ^ n = (algebraMap k Ω) ↑π) {b : Ω} (hb : b ^ n = (algebraMap k Ω) ↑π) : s • b = s • y / y * b -- L12
theorem inertia_pow_smul_div.{u_1, u_2, u_3} {Γ : Type u_1} {k : Type u_2} {Ω : Type u_3} [Group Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} {π : kˣ} {s : Γ} (hs : s ∈ inertiaGroup Γ A) {n : ℕ} (hn : A.valuation ↑n = 1) {y : Ω} (hy : y ^ n = (algebraMap k Ω) ↑π) [SMulCommClass Γ k Ω] (i : ℕ) : s ^ i • y / y = (s • y / y) ^ i -- L13
theorem IsLocalGalois.vPowI.{u_1, u_2, u_3} {Γ : Type u_2} {k : Type u_3} {Ω : Type u_1} [Group Γ] [Field k] [Field Ω] [Algebra k Ω] [MulSemiringAction Γ Ω] {A : ValuationSubring Ω} {π : kˣ} (hπ : IsUniformiser A ↑π) {y : Ω} [TopologicalSpace Γ] [G : IsLocalGalois Γ k A] : y ≠ 0 → ∃ d, A.valuation y ^ (MulAction.stabilizer (↥(inertiaGroup Γ A)) y).index = valuationVia k A ↑π ^ d -- L17
-- ... (+3 additional declarations in src/Lib/ClassField/Places/TameInertia.lean)
```

### `Lib.ClassField.Places.UnramifiedCharacters` (`src/Lib/ClassField/Places/UnramifiedCharacters.lean`)
- **Imports (3):** `Lib.ClassField.Places.CyclotomicCharacter`, `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.Groups.ArtinDefs`
- **Declarations:** `48` theorems/lemmas, `6` definitions/inductives (`72` reachable kernel constants)
```lean
def centrePrime.{u_1, u_2} {Ω : Type u_1} [Field Ω] (K : Type u_2) [Field K] [Algebra K Ω] (A : ValuationSubring Ω) : Ideal (NumberField.RingOfIntegers K) -- L9
def placeOfEmb.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {p : ℕ} [Fact (Nat.Prime p)] {F : Type u_2} [NormedField F] [IsUltrametricDist F] [PadicField F p] (σ : E →+* F) : FinPlace E -- L126
def complexToCp {p : ℕ} [Fact (Nat.Prime p)] (ι : ℂ ≃+* PadicAlgCl p) : ℂ →+* ℂ_[p] -- L131
def inducedPrime.{u_1} {E : Type u_1} [Field E] [NumberField E] {p : ℕ} [Fact (Nat.Prime p)] [PadicIso p] (σ : E →+* ℂ) : FinPlace E -- L132
theorem algebraMap_ringOfIntegers_mem.{u_1, u_2} {K : Type u_1} {Ω : Type u_2} [Field K] [Field Ω] [Algebra K Ω] (A : ValuationSubring Ω) (x : NumberField.RingOfIntegers K) : (algebraMap K Ω) ↑x ∈ A -- L8
theorem mem_centrePrime.{u_1, u_2} {K : Type u_1} {Ω : Type u_2} [Field K] [Field Ω] [Algebra K Ω] {A : ValuationSubring Ω} {x : NumberField.RingOfIntegers K} : x ∈ centrePrime K A ↔ valuationVia K A ↑x < 1 -- L10
theorem uEqv.{u_1, u_2} {K : Type u_1} {Ω : Type u_2} [Field K] [Field Ω] [Algebra K Ω] {A : ValuationSubring Ω} {w : Valuation K (WithZero (Multiplicative ℤ))} (h : (Valuation.comap (algebraMap K Ω) A.valuation).IsEquiv w) (hp : ∃ p, w p = WithZero.exp (-1)) {π : K} : IsUniformiser A π ↔ w π = WithZero.exp (-1) -- L12
theorem IsPlaceOver.ofLe.{u_1, u_2} {K : Type u_1} {Ω : Type u_2} [Field K] [Field Ω] [Algebra K Ω] {A : ValuationSubring Ω} [NumberField K] {v : FinPlace K} (h : v.asIdeal ≤ centrePrime K A) : IsPlaceOver A v -- L16
-- ... (+46 additional declarations in src/Lib/ClassField/Places/UnramifiedCharacters.lean)
```

## Lib.Cohomology

### `Lib.Cohomology.Duality.Contraction` (`src/Lib/Cohomology/Duality/Contraction.lean`)
- **Imports (2):** `Lib.Cohomology.Etale.ConnectedComponents`, `Lib.Cohomology.Hodge.HodgeSite`
- **Declarations:** `35` theorems/lemmas, `34` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev pointFunctor C [Category C] -- L9
def tensorPoint (ρ : freeAb (pointFunctor C) ⟶ K) : 𝟭 _ ⟶ abTensor.flip K where app _ -- L10
def lerayHirsch S:(I→₀ TotalH S G)→ₗ[ℤ] TotalH (Φ S) F -- L21
abbrev IsLerayHirschBasis S -- L22
lemma exists_tensor_class [HasFlatValues N] [HasFlatValues K] ξ : ∃ h:∀ D [Category D] φ S,H _ (abTensor.flip (φ ⋙ K) S) 2,∀ D [Category D] φ S,(∀ S' y,TotalH.comp (TotalH.map (abTensor.flip (φ ⋙ N)) y) (h D φ S').toTotalH = .comp (h D φ S).toTotalH (TotalH.map _ y))∧(∀ [HasFlatValues S],(h D φ S).toTotalH=TotalH.map (abTensor S) (.map (restrictAlong φ) (.of _ 2 ξ)))∧∀ E [Category E] (ψ : E ⥤ D),TotalH.map (restri... -- L11
lemma lerayHirsch_single i x:lerayHirsch θ S (.single i x) = .comp (.map Φ x) (θ i).toTotalH -- L23
lemma lerayHirsch_naturality {A' C'} [Category A'] [Category C'] {Φ'} [@IsExactFunctor A' C' _ _ Φ'] {G' T F' θ'} (r:TotalH S G→+ TotalH T G') {r':_→+ TotalH _ F'} (h:∀ i x,mapThenComp Φ' (DirectSum.of _ (d i) (θ' i)) (r x)=r' (mapThenComp Φ (θ i).toTotalH x)) w:lerayHirsch θ' T (w.mapRange r r.map_zero)=r' (lerayHirsch θ S w) -- L24
lemma lerayHirsch_mapRange_comp {ξ ζ} (k:TotalH.map Φ ξ = ζ) w:lerayHirsch θ S' (w.mapRange _ (TotalH.comp ξ).map_zero) = .comp ζ (lerayHirsch θ S w) -- L25
-- ... (+61 additional declarations in src/Lib/Cohomology/Duality/Contraction.lean)
```

### `Lib.Cohomology.Etale.BijectiveComparisons` (`src/Lib/Cohomology/Etale/BijectiveComparisons.lean`)
- **Imports (2):** `Lib.Cohomology.Hodge.WitnessCocycles`, `Lib.General.Algebra.TangentNakayama`
- **Declarations:** `51` theorems/lemmas, `15` definitions/inductives (`0` reachable kernel constants)
```lean
structure LongExactSeq.{u} -- L4
structure LongExactSeq.Hom (L L':LongExactSeq) (a:∀ n,L.A n→+ L'.A n) (b:∀ n,L.B n→+ L'.B n) (c:∀ n,L.C n→+ L'.C n) -- L12
abbrev LongExactSeq.rotate (L:LongExactSeq) -- L16
def BijectiveUpTo -- L22
lemma LongExactSeq.Hom.rotate {L L' a b c} (h:Hom L L' a b c):L.rotate.Hom L'.rotate (·.casesOn 0 c) a b -- L18
lemma forall_bijective_iff_bijectiveUpTo:AllBijective f↔∀ r,BijectiveUpTo f r -- L23
lemma BijectiveUpTo.congr {g a b} (ha:AllBijective a) (hb:AllBijective b) (w:∀ n x,b n (f n x)=g n (a n x)):BijectiveUpTo f r↔@BijectiveUpTo A' B' g r -- L25
lemma Comparison.bijective_iff_of_comm_sq {A B A' B' f f' g g'} (w:∀ x,f' (g x)=g' (f x)) (h:Bijective g) (h':Bijective g') : @Bijective A B f↔@Bijective A' B' f' -- L27
-- ... (+58 additional declarations in src/Lib/Cohomology/Etale/BijectiveComparisons.lean)
```

### `Lib.Cohomology.Etale.ClosedClasses` (`src/Lib/Cohomology/Etale/ClosedClasses.lean`)
- **Imports (2):** `Lib.Cohomology.Etale.BijectiveComparisons`, `Lib.General.Geometry.LocalTerms`
- **Declarations:** `21` theorems/lemmas, `1` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev eKM:Subfunctor (reprBy A) -- L34
lemma mono_of_app_injective:(∀ A,Function.Injective (g A))→ Mono g -- L6
lemma mvSE:∃ w,ShortExact ⟨lift (freeAb.map ((U ⊓ V).homOfLe inf_le_left)) (-freeAb.map (homOfLe inf_le_right)),desc (freeAb.map (homOfLe le_sup_left)) (freeAb.map (homOfLe le_sup_right)),w⟩ -- L7
lemma isCohomEquiv_iff_range [hg:Mono g]:range g=U→ (IsCohomEquiv F (freeAb.map g)↔IsCohomEquiv F (freeAb.map U.ι)) -- L10
lemma isCohomEquiv (h:IsCohomDense F U):IsCohomEquiv F (freeAb.map U.ι) -- L13
lemma preimage (h:IsCohomDense F U) p : @IsCohomDense C _ E F (U.preimage p) -- L14
lemma of_top_le (h : ⊤≤ U:=by tauto):IsCohomDense F U -- L15
-- ... (+15 additional declarations in src/Lib/Cohomology/Etale/ClosedClasses.lean)
```

### `Lib.Cohomology.Etale.ConnectedComponents` (`src/Lib/Cohomology/Etale/ConnectedComponents.lean`)
- **Imports (3):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Etale.TestRings`, `Lib.PadicHodge.PeriodRings.ThetaKernel`
- **Declarations:** `59` theorems/lemmas, `56` definitions/inductives (`1` reachable kernel constants)
```lean
def pdIdeal : Ideal S -- L18
abbrev pdQuotientMk -- L20
abbrev pdQuotientMap -- L21
structure IsCompleteTorsionFree [ThePrime p] -- L22
lemma IsAICLocal.multivariate_hensel {A} [CommRing A] [IsAICLocal A] {ι} [Fintype.{0} ι] {p : ι→ _} (hp:∀ i m,(p i).coeff m∈maximalIdeal A):∃ x : ι→ A,∀ i,x i=aeval x (p i) -- L7
lemma pdIdeal_le_comap : pdIdeal B ≤ comap f (pdIdeal k) -- L19
lemma isCompleteTorsionFree_completion (h : IsSMulRegular B p) : IsCompleteTorsionFree (PadicCompletion B p) -- L32
lemma exists_compatible_roots [h : IsAIC S] x : ∃ χ : ℚ →+ Additive Sˣ, χ 1 = x -- L89
-- ... (+107 additional declarations in src/Lib/Cohomology/Etale/ConnectedComponents.lean)
```

### `Lib.Cohomology.Etale.Functoriality` (`src/Lib/Cohomology/Etale/Functoriality.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `19` theorems/lemmas, `45` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev AbFunctor -- L8
def cech m -- L10
def cech.proj m (j:Fin (m+1)):cech p m ⟶ E where app _ -- L11
def sigma -- L12
lemma IsLocallyEverything.whisker {ι U} (h : @IsLocallyEverything C _ Y ι U):IsLocallyEverything (φ ⋙ ι) (U.whisker φ) -- L47
lemma Cancels.mono {m v v'} (h : @Cancels I V _ m v) (H : FactorsThrough v' v) : @Cancels I V' _ m v' -- L53
lemma H.smul_eq_push [CoeffAction R F] (r:R) x:r•x=push N (CoeffAction.act r:End F).asHom n x -- L63
lemma H.dimInd {P:∀ {F n},H N F n→ Prop} (h₀:∀ F f, @P F 0 (mk₀ f)) (h:∀ S (hS:ShortExact S) n x, @P _ n x→ P (x.comp hS.extClass rfl)):P x -- L66
-- ... (+56 additional declarations in src/Lib/Cohomology/Etale/Functoriality.lean)
```

### `Lib.Cohomology.Etale.RelativeChains` (`src/Lib/Cohomology/Etale/RelativeChains.lean`)
- **Imports (2):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Hodge.CupProduct`
- **Declarations:** `14` theorems/lemmas, `5` definitions/inductives (`0` reachable kernel constants)
```lean
def relationLocus -- L6
def freeAb.prod X Y:freeAb (X⊗Y:C ⥤ _) ⟶ abTensor (freeAb X) (freeAb Y) -- L20
def zSec N : @Subfunctor C _ (N ⋙ forget Ab) -- L23
def locallyZero (F N:AbFunctor C) A:AddSubgroup (N A) -- L24
lemma relationLocus_sum_eq_zero:freeAb.map (relationLocus c f).ι ≫ ∑ i,c i•freeAb.map (f i)=0 -- L7
lemma H.sum_map_eq_zero_of_relationLocus (h : IsCohomEquiv F (freeAb.map (relationLocus c f).ι)) x : ∑ i,c i•map F (freeAb.map (f i)) n x=0 -- L8
lemma relFreeAb.shortExact:∃ w,ShortExact ⟨freeAb.map U.ι, π U,w⟩ -- L13
lemma relFreeAb.isCohomEquiv_iff_subsingleton:IsCohomEquiv F (freeAb.map U.ι)↔∀ n,Subsingleton (H (relFreeAb U) F n) -- L14
-- ... (+11 additional declarations in src/Lib/Cohomology/Etale/RelativeChains.lean)
```

### `Lib.Cohomology.Etale.TestRings` (`src/Lib/Cohomology/Etale/TestRings.lean`)
- **Imports (2):** `Lib.Cohomology.Etale.Functoriality`, `Lib.General.Algebra.AdicRingHomExt`
- **Declarations:** `4` theorems/lemmas, `1` definitions/inductives (`7` reachable kernel constants)
```lean
inductive IsAICLocal.{u_1} (A : Type u_1) [CommRing A] : Prop -- L6
theorem IsAICLocal.toIsAIC.{u_1} {A : Type u_1} {inst✝ : CommRing A} [self : IsAICLocal A] : IsAIC A -- L6
theorem IsAICLocal.toIsLocalRing.{u_1} {A : Type u_1} [CommRing A] [self : IsAICLocal A] : IsLocalRing A -- L6
theorem IsAICLocal.toIsDomain.{u_1} {A : Type u_1} {inst✝ : CommRing A} [self : IsAICLocal A] : IsDomain A -- L6
theorem IsAICLocal.isUnit_or_isUnit_of_add_one.{u_1} {A : Type u_1} {inst✝ : CommRing A} [self : IsAICLocal A] {a b : A} (h : a + b = 1) : IsUnit a ∨ IsUnit b -- L6
```

### `Lib.Cohomology.Hodge.CupProduct` (`src/Lib/Cohomology/Hodge/CupProduct.lean`)
- **Imports (1):** `Lib.Cohomology.Etale.BijectiveComparisons`
- **Declarations:** `35` theorems/lemmas, `14` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev abTensorMap {A B A' B':Ab} (f:A ⟶ A') (g:B ⟶ B') -- L7
def abTensor:AbFunctor C ⥤ AbFunctor C ⥤ AbFunctor C -- L8
class HasFlatValues (F:AbFunctor C) -- L10
def H.add (x y:H N F a) -- L17
lemma addCommGrp_tensor_hom_ext {A B X:Ab} {f g : .of (A⊗[ℤ] B) ⟶ X} (h:∀ a b,f (a⊗ₜ b)=g (a⊗ₜ b)):f=g -- L6
lemma abTensor_hom_ext {f g:abTensor F G ⟶ G'} (h:∀ c a b,f c (a⊗ₜ b)=g c (a⊗ₜ b):=by tauto):f=g -- L9
lemma TotalH.comp_of x y h:comp (of (H M N) a x) (of (H N F) b y) = .of _ n (x.comp y h) -- L21
lemma map_map Θ [@IsExactFunctor _ A _ _ Θ] (x:TotalH N F):map Θ (map Φ x)=map (Φ ⋙ Θ) x -- L25
-- ... (+41 additional declarations in src/Lib/Cohomology/Hodge/CupProduct.lean)
```

### `Lib.Cohomology.Hodge.HodgeSite` (`src/Lib/Cohomology/Hodge/HodgeSite.lean`)
- **Imports (2):** `Lib.Cohomology.Etale.RelativeChains`, `Lib.General.Geometry.OpenSubfunctors`
- **Declarations:** `29` theorems/lemmas, `30` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev relFreeAb.restrict:relFreeAb (U.preimage A.ι) ⟶ relFreeAb (U.preimage B.ι) -- L7
def relFreeAb.prod W:relFreeAb (U.preimage (fst _ X) ⊔ preimage W (snd ..)) ⟶ abTensor (relFreeAb U) (relFreeAb W) -- L11
abbrev CommAlg.toAway (g:A) -- L18
abbrev polyEval -- L21
lemma relFreeAb.exists_glued_class {r F d} S (hS:InfClosed S) (h:∀ A∈S,∀ n < d,Subsingleton (H (relFreeAb (U.preimage A.ι)) F n)) (W:Fin r→ _) (hW:∀ i,W i∈S) (hd:IsCohomDense F (iSup W ⊔ U)) (x:∀ _,_) (hx:∀ i j, .map F (restrict U inf_le_left) d (x i)=H.map F (restrict U inf_le_right) d (x j)):∃ y,∀ i, .map F (map (W i).ι le_rfl) d y=x i -- L10
lemma CommAlg.exists_toAway_comp_iff g (φ : A ⟶ B):(∃ χ,toAway g ≫ χ = φ)↔IsUnit (φ g) -- L19
lemma EtaleChart.point_mem_locus:a.point∈a.locus _ -- L20
lemma etale_polyEval_iff [FiniteType k R]:(polyEval x).Etale↔∀ ⦃A B⦄ (π : B ⟶ A),IsSquareZero π→ ∀ ζ (b:_→ B),(∀ i, π (b i) = ζ (x i))→ ∃! s,s ≫ π = ζ∧∀ i,s (x i)=b i -- L25
-- ... (+51 additional declarations in src/Lib/Cohomology/Hodge/HodgeSite.lean)
```

### `Lib.Cohomology.Hodge.WitnessCocycles` (`src/Lib/Cohomology/Hodge/WitnessCocycles.lean`)
- **Imports (1):** `Lib.Cohomology.Etale.Functoriality`
- **Declarations:** `12` theorems/lemmas, `16` definitions/inductives (`0` reachable kernel constants)
```lean
def freeAb.desc (s:∀ A,_→ F A) (h:∀ A B f y,s B (Y.map f y)=F.map f (s A y)) : freeAb Y ⟶ F -- L6
abbrev freeAb.homEquiv -- L12
def homReprEquiv F:(freeAb (reprBy A) ⟶ F)≃+ F A -- L13
def abCoker:C ⥤ Ab -- L18
lemma freeAb.desc_of s h A y : @desc C _ F Y s h A (of y)=s A y -- L8
lemma freeAb.hom_ext {z z':freeAb Y ⟶ F} (h:∀ A y,z A (of y)=z' A (of y):=by tauto) : z=z' -- L9
lemma freeAb.map_of {E} (u:E ⟶ Y) A y:freeAb.map u A (of y)=of (u A y) -- L11
lemma sum_app_apply {ι A x} [Fintype ι] {g : ι→ (N ⟶ F)}:(∑ i,g i) A x=∑ i,g i A x -- L16
-- ... (+20 additional declarations in src/Lib/Cohomology/Hodge/WitnessCocycles.lean)
```

### `Lib.Cohomology.PointClass.GaloisRep` (`src/Lib/Cohomology/PointClass/GaloisRep.lean`)
- **Imports (3):** `Lib.General.Geometry.Lefschetz`, `Lib.PadicComparison.HodgeTate.HodgeTateVectors`, `Lib.Shimura.Eigenspace.EigenQuotient`
- **Declarations:** `38` theorems/lemmas, `18` definitions/inductives (`0` reachable kernel constants)
```lean
def someUnitLocus (f : ι→ c.baseAlg):Subfunctor (reprBy c) -- L8
def jouanolouRel:Subfunctor (V⊗.mk (·.baseAlg) (·.1) ⋙ affineSpace k d) -- L109
def detCochain -- L114
def detCocycle -- L118
lemma depth_vanishing (H:ℕ→ _→ ModuleCat k) {I l} (hI:∀ n M x,I≤ (torsionOf k (H n M) x).radical) (hδ : ∀ n (M:ModuleCat k) (r:k),IsSMulRegular M r→ (∀ m < n,Subsingleton (H m (.of k (QuotSMulTop r M))))→ IsSMulRegular (H n M) r) (hl:ofList l≤ I) (hn:n < l.length) (M:ModuleCat k) (h:IsWeaklyRegular M l):Subsingleton (H n M) -- L9
lemma DepthVanishing.subsingleton_of_isWeaklyRegular l (hl:ofList l≤ span (.range f)) (hn:n < l.length) (h:IsWeaklyRegular c.baseAlg l) : Subsingleton (H (relFreeAb (someUnitLocus f)) hodgeCoeff n) -- L15
lemma isCohomEquiv_someUnitLocus (h:span (.range f) = ⊤):IsCohomEquiv hodgeCoeff (freeAb.map (someUnitLocus f).ι) -- L42
lemma hodge_vanishing_along_diagonal {x:_→ c.baseAlg} (hx:(polyEval x).Etale) (hn:n < d):Subsingleton (H (relFreeAb (someUnitLocus (x∘castAdd d - x∘natAdd d))) hodgeCoeff n) -- L44
-- ... (+48 additional declarations in src/Lib/Cohomology/PointClass/GaloisRep.lean)
```

### `Lib.Cohomology.ProjectiveLine.LineChernClass` (`src/Lib/Cohomology/ProjectiveLine/LineChernClass.lean`)
- **Imports (1):** `Lib.Cohomology.Duality.Contraction`
- **Declarations:** `24` theorems/lemmas, `25` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev kummerSeq -- L8
abbrev tateModule -- L9
def cyclotomicRootSystem:{χ : Multiplicative ℚ→* Aˣ // χ (.ofAdd 1)=1∧(cyclotomic ℓ A).IsRoot (χ (.ofAdd (1 / ℓ)))} -- L19
def tateGen:freeAb (pointFunctor C) ⟶ tateModule g -- L24
lemma shortExact_kummerSeq (g:C ⥤ TestOver A):(kummerSeq g).ShortExact -- L17
lemma isCohomEquiv_tateGen (hS:∀ c (x:S' c), ℓ•x=0) (hF:HasZariskiDescent (ringOf g) F) : IsCohomEquiv F (tensorPoint (tateGen g) S') -- L28
lemma TorsionCoeff.tateGen_comp_tateAction y:pullbackAlong (tensorPoint (tateGen g) S') (.comp (.map _ y) K.tateAction.toTotalH)=y -- L54
lemma TorsionCoeff.tateAction_comm:mapThenComp (restrictAlong φ) T K.tateAction.toTotalH = .comp (.map _ T) M'.tateAction.toTotalH -- L57
-- ... (+41 additional declarations in src/Lib/Cohomology/ProjectiveLine/LineChernClass.lean)
```

### `Lib.Cohomology.ProjectiveLine.NormalizationPullback` (`src/Lib/Cohomology/ProjectiveLine/NormalizationPullback.lean`)
- **Imports (3):** `Lib.General.Geometry.ProperAtlas`, `Lib.PadicComparison.Duality.IntegrationOverLine`, `Lib.PadicComparison.Primitive.TiltedTheory`
- **Declarations:** `69` theorems/lemmas, `36` definitions/inductives (`0` reachable kernel constants)
```lean
def residueTest (c:TestOver A) (P:PrimeSpectrum c.1):Under c -- L76
def IsDetectedAtPoints F -- L79
def IdealFamily.pullToTests : IdealFamily (ringOf (testOfPoint A X)) -- L82
noncomputable def IdealFamily.ofMaximalIdeal {A} [CommRing A] [IsLocalRing A]:IdealFamily (ringOf (𝟭 (TestOver A))) -- L110
lemma HV.map_eq_zero_of_factors {Λ X Z v v' x w} (e:w ≫ v=v') : @map Λ W X v n x=0→ @map _ Z _ v' n x=0 -- L9
lemma IsProperOver.injective_map_residue {A} [CommRing A] [IsAICLocal A] [PreValuationRing A] {a}:(⇑(map ⟨ZMod ℓ⟩ (baseChangeTransition s (ofHom (residue A)) (a:=a) rfl) n)).Injective -- L12
lemma IsProperOver.isCohomEquiv_field_extension {a b} {φ : S ⟶ T} (e:a ≫ φ = b) (hS:IsField S) (hT:IsField T) (iS:IsAIC S) (iT:IsAIC T) : Components ⟨ZMod ℓ⟩ (baseChangeTransition s _ e) -- L16
lemma IsProperOver.isOpen_zero_set_and_eq_zero (T : TestRing) {a x}:let z -- L32
-- ... (+97 additional declarations in src/Lib/Cohomology/ProjectiveLine/NormalizationPullback.lean)
```

### `Lib.Cohomology.ProperBaseChange.ProperBaseChange` (`src/Lib/Cohomology/ProperBaseChange/ProperBaseChange.lean`)
- **Imports (1):** `Lib.Cohomology.ProperBaseChange.ValuativeDensity`
- **Declarations:** `13` theorems/lemmas, `3` definitions/inductives (`0` reachable kernel constants)
```lean
def aicSubrings -- L169
abbrev aicSubrings.extendedIdeal (B:aicSubrings γ) -- L170
def aicSubrings.quotientFunctor:aicSubrings γ ⥤ CommRingCat -- L171
lemma raP y : @IsRelAffine (reprBy T) Z (pointMap y) -- L7
lemma of_isPullback {V W b v q p u} (hb : @IsProperOver W T b) (H : @IsPullback _ _ V Z Y W q v u p) (ht:IsProperOver (p ≫ b)) ψ (w:u ≫ b=s ≫ reprMap ψ):IsProperOver (q ≫ s) -- L9
lemma baseChange φ : IsProperOver (fibreProd.snd s (@reprMap _ _ D T φ)) -- L17
lemma hasCohomDenseImage_of_surjective (h' : @IsProperOver Y D (c ≫ s)) (H : ∀ k [Field k] [IsAlgClosed k],(⇑(c ⟨k⟩)).Surjective) : HasCohomDenseImage Λ c -- L18
lemma exists_placeSpace_cover:∃ P ξ z,HasCohomDenseImage Λ (@placeSpaceMap Z D P s ξ z) -- L20
-- ... (+8 additional declarations in src/Lib/Cohomology/ProperBaseChange/ProperBaseChange.lean)
```

### `Lib.Cohomology.ProperBaseChange.ValuativeDensity` (`src/Lib/Cohomology/ProperBaseChange/ValuativeDensity.lean`)
- **Imports (1):** `Lib.Cohomology.Etale.ConnectedComponents`
- **Declarations:** `33` theorems/lemmas, `30` definitions/inductives (`0` reachable kernel constants)
```lean
structure IsProperOver (s:Z ⟶ reprBy D) -- L7
structure ResiduePlace -- L15
abbrev prodValRing -- L20
abbrev projRing:prodValRing α ⟶ of j.valSubring -- L22
lemma IsProperOver.ext_of_jointly_injective (h:IsProperOver s) {J} {K:J→ _} (π : ∀ j,C ⟶ K j) (hπ : ∀ c,(∀ j, π j c=0)→ c=0) {x y} (e:∀ j,Z.map (π j) x=Z.map (π j) y):x=y -- L11
lemma IsProperOver.injective_map_valuationSubring (h:IsProperOver s) (U:ValuationSubring F):(Z.map (ofHom U.subtype) ·).Injective -- L13
lemma isCoprime_denominator_numerator:IsCoprime (f (denominator t)) (f (numerator t)) -- L28
lemma mem_fractionGraph {c}:(t,c)∈fractionGraph f↔f (numerator t)=f (denominator t)*c -- L39
-- ... (+55 additional declarations in src/Lib/Cohomology/ProperBaseChange/ValuativeDensity.lean)
```

### `Lib.Cohomology.SmoothBaseChange.SmoothBaseChange` (`src/Lib/Cohomology/SmoothBaseChange/SmoothBaseChange.lean`)
- **Imports (2):** `Lib.ClassField.Places.DecompositionLocal`, `Lib.Cohomology.ProjectiveLine.NormalizationPullback`
- **Declarations:** `11` theorems/lemmas, `8` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev ellAdicCoeff -- L8
def ellAdicPull n {M N} -- L9
def geomPoints : Over (Spec R) ⥤ PointFunctor -- L12
def ellAdicCohom n -- L13
lemma ellAdicPull.comp {M N K} α β x : @ellAdicPull ℓ _ n M N α (@ellAdicPull ℓ _ n N K β x)=ellAdicPull n (α ≫ β) x -- L11
lemma ellAdicCohom.map_galoisAction {X Y} (f:X ⟶ Y) (g : Γ) x:(ellAdicCohom R Ω n).map f.op ((galoisAction ..) g x)=(galoisAction ..) g ((ellAdicCohom ..).map f.op x) -- L15
lemma exists_ellAdicCoeff_modShortExact_pow k:∃ q:ellAdicCoeff ⟶ locConstCoeff ⟨TruncatedWittVector ℓ k (ZMod ℓ)⟩,ModShortExact ↑(ℓ ^ k) q -- L16
lemma ellMod:∃ q:ellAdicCoeff ⟶ locConstCoeff ⟨ZMod ℓ⟩,ModShortExact ↑ℓ q∧∀ N n,IsDerivedComplete (ℓ : ℤ_[ℓ]) (H N ellAdicCoeff n) -- L18
-- ... (+11 additional declarations in src/Lib/Cohomology/SmoothBaseChange/SmoothBaseChange.lean)
```

## Lib.Cyclotomic

### `Lib.Cyclotomic.OddSha.OddShaBound` (`src/Lib/Cyclotomic/OddSha/OddShaBound.lean`)
- **Imports (2):** `Lib.ClassField.GaloisCohomology.TameCocycles`, `Lib.PadicHodge.Crystalline.RegularityFrobenius`
- **Declarations:** `17` theorems/lemmas, `1` definitions/inductives (`40` reachable kernel constants)
```lean
def zeroSubgroup {O M : Type} [CommRing O] [AddCommGroup M] [_root_.Module O M] {χ : Gal(Ω/ℚ) →* Oˣ} {s : Set Gal(Ω/ℚ)} {z : Gal(Ω/ℚ) → M} (hz : z ∈ vanishingCocycles χ M s) : OpenSubgroup Gal(Ω/ℚ) -- L132
theorem IsFrob.sub_nsmul_mem_principalUnits {B : ClosurePlace} {g : Gal(Ω/ℚ)} {u : DiscreteUnits Ω} {m a : ℕ} [NeZero m] (hg : IsFrob B a g) (hu : (ValuationSubring.valuation B) ↑(Additive.toMul (m • u)) = 1) : (galUnitsRep g) u - a • u ∈ principalUnits B -- L8
theorem mem_cycloGalGroup_of_inertia {B : ClosurePlace} {g : Gal(Ω/ℚ)} {m a N : ℕ} [NeZero m] [NeZero N] (i : g ∈ inertiaGroup Gal(Ω/ℚ) B) (h : (ValuationSubring.valuation B) ↑a = 1) (d : m * a = N) (e : g ∈ cycloGalGroup m) : g ∈ cycloGalGroup N -- L12
theorem exists_inertia_cycChar_eq {B : ClosurePlace} {a l : ℕ} [Fact (Nat.Prime l)] (h : (ValuationSubring.valuation B) ↑l < 1) (c : l.Coprime a) : ∃ γ ∈ inertiaGroup Gal(Ω/ℚ) B, ↑((cycChar Ω l) γ) = ↑a -- L15
theorem cycPowDirichlet_smul.{u_1} {O : Type} [CommRing O] {g : Gal(Ω/ℚ)} {m a N l e : ℕ} [NeZero m] [NeZero N] [Fact (Nat.Prime l)] [Algebra ℤ_[l] O] {ψ : DirichletCharacter O N} (H : ↑((cycCharMod Ω (N * m)) g) = ↑a) {M : Type u_1} [AddCommGroup M] [_root_.Module O M] {x : M} (hx : m • x = 0) : ↑((cycPowDirichlet l e ψ) g) • x = (↑a ^ e * ψ ↑a) • x -- L16
theorem exists_kolyvagin_cocycles {O : Type} [CommRing O] {B : ClosurePlace} {N l n : ℕ} [NeZero N] [Fact (Nat.Prime l)] [Algebra ℤ_[l] O] {ψ : DirichletCharacter O N} (e c : ℕ) (γ : Gal(Ω/ℚ)) {P : Finset Nat.Primes} (hP : ∀ q ∈ P, ↑q ≡ 1 [MOD c * (N * l ^ n)]) {p : Nat.Primes} (h2 : ↑p ≡ 1 [MOD N * l ^ n * ∏ q ∈ P, ↑q]) (h3 : (ValuationSubring.valuation B) ↑↑p < 1) : ∃ κ, ((∀ τ ∈ inertiaGroup Gal(Ω/ℚ) B, κ ∅ τ = 0) → (↑((cycPowDirichlet l (e + 1) ψ) γ) - 1) • ... -- L21
theorem cycPowDirichlet_smul_eq_self {O M : Type} [CommRing O] {N l m e : ℕ} [NeZero N] [NeZero m] [Fact (Nat.Prime l)] [PadicIntegerRing O l] {ψ : DirichletCharacter O N} {g : Gal(Ω/ℚ)} [AddCommGroup M] [_root_.Module O M] (hg : g ∈ cycloGalGroup (N * m)) {y : M} (h : m • y = 0) : ↑((cycPowDirichlet l e ψ) g) • y = y ∧ ↑((cycPowDirichlet l e ψ) g)⁻¹ • y = y -- L130
-- ... (+11 additional declarations in src/Lib/Cyclotomic/OddSha/OddShaBound.lean)
```

### `Lib.Cyclotomic.Stickelberger.GaussSums` (`src/Lib/Cyclotomic/Stickelberger/GaussSums.lean`)
- **Imports (2):** `Lib.ClassField.Places.Conjugation`, `Lib.General.NumberTheory.ZeroSymmetry`
- **Declarations:** `13` theorems/lemmas, `8` definitions/inductives (`23` reachable kernel constants)
```lean
def IsStickelbergerBound (N e X : ℕ) : Prop -- L14
def cycPowDirichlet.{u_1} {O : Type u_1} [CommRing O] {N : ℕ} (l e : ℕ) [NeZero N] [Fact (Nat.Prime l)] [Algebra ℤ_[l] O] (ψ : DirichletCharacter O N) : Gal(Ω/ℚ) →* Oˣ -- L79
def vanishingCocycles.{u_1, u_2} {O : Type u_1} [CommRing O] (χ : Gal(Ω/ℚ) →* Oˣ) (B : Type u_2) [AddCommGroup B] [_root_.Module O B] (s : Set Gal(Ω/ℚ)) : Submodule O (Gal(Ω/ℚ) → B) -- L80
def inertiaOff (N l : ℕ) [NeZero N] (T : Finset Nat.Primes) : Set Gal(Ω/ℚ) -- L82
theorem Nat.ModEq.coprime_of_modEq_one {a b : ℕ} (h : a ≡ 1 [MOD b]) : a.Coprime b -- L5
theorem smul_bernoulli_mem_lifts (N : ℕ) [NeZero N] (n : ℕ) : ((n + 1).factorial * N ^ n) • Polynomial.bernoulli n ∈ Subring.comap (Polynomial.C (↑N)⁻¹ * Polynomial.X).compRingHom (Polynomial.liftsRing (algebraMap ℤ ℚ)) -- L8
theorem LFunction_neg_nat_eq_zero_iff (N e : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (he : e ≠ 0) : DirichletCharacter.LFunction χ (-↑e) = 0 ↔ χ (-1) = (-1) ^ e -- L16
theorem voronoi_congruence.{u_1} (N e : ℕ) {O : Type u_1} [CommRing O] (χ : DirichletCharacter O N) {f m c : ℕ} [NeZero f] (h : f = N * m) (hc : m.Coprime c) (h₁ : c ≡ 1 [MOD N]) : ↑f ^ 2 ∣ (↑c ^ (e + 1) - 1) * ∑ t, χ ↑t.val * ↑t.val ^ (e + 1) - (↑e + 1) * ↑c ^ e * ↑f * ∑ t, ↑(c * t.val / f) * (χ ↑t.val * ↑t.val ^ e) -- L23
-- ... (+13 additional declarations in src/Lib/Cyclotomic/Stickelberger/GaussSums.lean)
```

## Lib.DiscreteSeries

### `Lib.DiscreteSeries.Bessel.BesselNormInvariance` (`src/Lib/DiscreteSeries/Bessel/BesselNormInvariance.lean`)
- **Imports (1):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`
- **Declarations:** `2` theorems/lemmas, `0` definitions/inductives (`2` reachable kernel constants)
```lean
theorem IsBesselFunction.enorm_integral_besselS_mul.{u_1} {𝔰 : Shape} {I : Type u_1} [Fintype I] {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {W : ↥𝔰.G₁ → EuclideanSpace ℂ I} (hW : IsBesselFunction rep W) {s : ↥𝔰.G₁} (hs : s ∈ besselS) (β : ↥𝔰.G₁ → ℂ) (g : ↥𝔰.G₁) {μ : MeasureTheory.Measure ↥𝔰.G₁} : ‖∫ (y : ↥𝔰.G₁), β y • W (s * g * y) ∂μ‖ₑ = ‖∫ (y : ↥𝔰.G₁), β y • W (g * y) ∂μ‖ₑ -- L7
theorem IsBesselFunction.enorm_besselS_mul.{u_1} {𝔰 : Shape} {I : Type u_1} [Fintype I] {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {W : ↥𝔰.G₁ → EuclideanSpace ℂ I} (hW : IsBesselFunction rep W) {s : ↥𝔰.G₁} (hs : s ∈ besselS) (y : ↥𝔰.G₁) : ‖W (s * y)‖ₑ = ‖W y‖ₑ -- L12
```

### `Lib.DiscreteSeries.Bessel.RealMeasures` (`src/Lib/DiscreteSeries/Bessel/RealMeasures.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Bessel.UnipotentCoords`, `Lib.DiscreteSeries.Haar.RegularRepL2`
- **Declarations:** `19` theorems/lemmas, `1` definitions/inductives (`33` reachable kernel constants)
```lean
inductive IsUnimodularHaar {𝔰 : Shape} {S : Subgroup ↥𝔰.G₁} (ν : MeasureTheory.Measure ↥S) : Prop -- L13
theorem mem_besselU0_iff_apply {𝔰 : Shape} {u : ↥𝔰.G₁} : u ∈ besselU0 ↔ ∀ (i j : SplitIndex 𝔰.ϱ 𝔰.MiddleIndex), FI.level j ≤ FI.level i ∨ j ∈ Set.range 𝔰.besselFrame → ↑↑u i j = 1 i j -- L9
theorem continuous_embedH {𝔰 : Shape} : Continuous embedH -- L11
theorem IsUnimodularHaar.toFact {𝔰 : Shape} {S : Subgroup ↥𝔰.G₁} {ν : MeasureTheory.Measure ↥S} [self : IsUnimodularHaar ν] : Fact (∃ β, IsCutoff ν β) -- L13
theorem IsUnimodularHaar.toIsHaarMeasure {𝔰 : Shape} {S : Subgroup ↥𝔰.G₁} {ν : MeasureTheory.Measure ↥S} [self : IsUnimodularHaar ν] : ν.IsHaarMeasure -- L13
theorem IsUnimodularHaar.toIsInvInvariant {𝔰 : Shape} {S : Subgroup ↥𝔰.G₁} {ν : MeasureTheory.Measure ↥S} [self : IsUnimodularHaar ν] : ν.IsInvInvariant -- L13
theorem IsUnimodularHaar.toIsMulRightInvariant {𝔰 : Shape} {S : Subgroup ↥𝔰.G₁} {ν : MeasureTheory.Measure ↥S} [self : IsUnimodularHaar ν] : ν.IsMulRightInvariant -- L13
-- ... (+13 additional declarations in src/Lib/DiscreteSeries/Bessel/RealMeasures.lean)
```

### `Lib.DiscreteSeries.Bessel.UnipotentCoords` (`src/Lib/DiscreteSeries/Bessel/UnipotentCoords.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.DiscreteSeries.Haar.HaarMass`
- **Declarations:** `26` theorems/lemmas, `25` definitions/inductives (`58` reachable kernel constants)
```lean
def toBesselH.{u_1} {A : Type u_1} [CommRing A] [StarRing A] (𝔰 : Shape) (N : A) : ↥(U 1) →* ↥(𝔰.middleGram N).G -- L6
def Shape.G₁ (𝔰 : Shape) : Subgroup (GL 𝔰.BesselIndex ℂ) -- L22
def Shape.FrameMat (𝔰 : Shape) : Type -- L23
def Shape.J₁ (𝔰 : Shape) : Matrix 𝔰.BesselIndex 𝔰.BesselIndex ℂ -- L24
theorem val_toBesselH_apply_coe.{u_1} {A : Type u_1} [CommRing A] [StarRing A] (𝔰 : Shape) (N : A) (n : ↥(U 1)) : ↑↑((toBesselH 𝔰 N) n) = Matrix.fromBlocks 1 0 0 (Matrix.fromBlocks (Matrix.fromBlocks (↑↑n) 0 0 1) 0 0 1) -- L6
theorem toBesselH_mem {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {N : A} (u : ↥(U 1)) : (toBesselH 𝔰 N) u ∈ besselH -- L9
theorem exists_toBesselH_eq {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {N : A} {h : ↥(𝔰.middleGram N).G} (hh : h ∈ besselH) (hN : IsUnit N := by simp) : ∃ u, h = (toBesselH 𝔰 N) u -- L10
theorem exists_besselU_mul_toBesselH {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {N : A} [TraceOne A] [IsHermUnit (𝔰.middleGram N).splitGram] {s : ↥(𝔰.middleGram N).G} (h : s ∈ besselS) (hN : IsUnit N := by simp) : ∃ u ∈ besselU, ∃ g, s = u * (toBesselH 𝔰 N) g -- L15
-- ... (+43 additional declarations in src/Lib/DiscreteSeries/Bessel/UnipotentCoords.lean)
```

### `Lib.DiscreteSeries.Bruhat.BigCell` (`src/Lib/DiscreteSeries/Bruhat/BigCell.lean`)
- **Imports (4):** `Lib.DiscreteSeries.Bruhat.EichlerMaps`, `Lib.DiscreteSeries.Bruhat.FloorGroups`, `Lib.General.Measure.HaarModulus`, `Lib.General.Measure.SubgroupIntegral`
- **Declarations:** `118` theorems/lemmas, `33` definitions/inductives (`194` reachable kernel constants)
```lean
inductive TraceOne.{u_1} (A : Type u_1) [CommRing A] [StarRing A] : Type u_1 -- L6
def TraceOne.τ.{u_1} {A : Type u_1} {inst✝ : CommRing A} {inst✝¹ : StarRing A} [self : TraceOne A] : A -- L6
def Place.toTraceOne {A : Type} {inst✝ : CommRing A} {inst✝¹ : StarRing A} {inst✝² : TopologicalSpace A} {inst✝³ : MeasureTheory.MeasureSpace A} [self : Place A] : TraceOne A -- L10
inductive Place (A : Type) [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] : Type -- L10
theorem ascConv.induct_unfolding {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} [MeasureTheory.MeasureSpace A] {T : 𝔰.Form A} (σ : ℕ → MeasureTheory.Measure ↥T.G) (motive : ℕ → MeasureTheory.Measure ↥T.G → Prop) (case1 : motive 0 (MeasureTheory.Measure.dirac 1)) (case2 : ∀ (j : ℕ), motive j (ascConv σ j) → motive j.succ ((ascConv σ j).mconv (σ j))) (x✝ : ℕ) : motive x✝ (ascConv σ x✝)
theorem Place.heisenbergMeasure.fun_cases_unfolding {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {T : 𝔰.Form A} [H : IsHermUnit T.splitGram] (l : ℕ) (motive : MeasureTheory.Measure ↥(U T.splitGram) → Prop) (case1 : ∀ (h : l < 𝔰.ϱ), motive (MeasureTheory.Measure.map (TraceOne.heisenbergElem ⟨l, h⟩) (MeasureTheory.volume.prod Place.skewMeasure))) (case2 : ¬l < 𝔰.ϱ → motive (MeasureTheory.Measur...
theorem descConv.induct_unfolding {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} [MeasureTheory.MeasureSpace A] {T : 𝔰.Form A} (σ : ℕ → MeasureTheory.Measure ↥T.G) (motive : ℕ → ℕ → MeasureTheory.Measure ↥T.G → Prop) (case1 : ∀ (x : ℕ), motive x 0 (MeasureTheory.Measure.dirac 1)) (case2 : ∀ (a i : ℕ), motive (a + 1) i (descConv σ (a + 1) i) → motive a i.succ ((descConv σ (a + 1) i).mconv (σ a))) (x✝ x✝¹ : ℕ) : motive x✝ x✝¹ (descConv σ x✝ x✝¹)
theorem TraceOne.tau_add_star.{u_1} {A : Type u_1} {inst✝ : CommRing A} {inst✝¹ : StarRing A} [self : TraceOne A] : TraceOne.τ + star TraceOne.τ = 1 -- L6
-- ... (+143 additional declarations in src/Lib/DiscreteSeries/Bruhat/BigCell.lean)
```

### `Lib.DiscreteSeries.Bruhat.ComplexFloorMeasure` (`src/Lib/DiscreteSeries/Bruhat/ComplexFloorMeasure.lean`)
- **Imports (1):** `Lib.DiscreteSeries.Bessel.RealMeasures`
- **Declarations:** `9` theorems/lemmas, `6` definitions/inductives (`18` reachable kernel constants)
```lean
def complexPlace : Place ℂ -- L8
def complexBasis (𝔰 : Shape) : HyperbolicBasis { i // i ≠ 𝔰.k₀ } (𝔰.middleGram 1) 0 -- L16
def cellChart (𝔰 : Shape) (l : ℕ) (c : ℂ) : ↥𝔰.G₁ -- L25
def cellDensity (𝔰 : Shape) (l : ℕ) (c : ℂ) : ENNReal -- L27
theorem eum {κ : Type} [Fintype κ] (ω : κ → ℂ) {v : κ → ℂ} (h : star ω ⬝ᵥ ω = star v ⬝ᵥ v) : ∃ u, (↑↑u).mulVec ω = v -- L6
theorem cellChart_mem {𝔰 : Shape} {l : ℕ} {c : ℂ} : cellChart 𝔰 l c ∈ GT l -- L30
theorem embedH_mem_floorGroup {𝔰 : Shape} (k : ↥(U 1)) : embedH k ∈ GT 𝔰.ϱ -- L31
theorem measurable_cellChart {𝔰 : Shape} {l : ℕ} : Measurable (cellChart 𝔰 l) -- L32
-- ... (+7 additional declarations in src/Lib/DiscreteSeries/Bruhat/ComplexFloorMeasure.lean)
```

### `Lib.DiscreteSeries.Bruhat.EichlerMaps` (`src/Lib/DiscreteSeries/Bruhat/EichlerMaps.lean`)
- **Imports (1):** `Lib.Adelic.Witt.FrameAction`
- **Declarations:** `5` theorems/lemmas, `1` definitions/inductives (`7` reachable kernel constants)
```lean
def eichlerMap.{u_1, u_2} {A : Type u_1} [CommRing A] [StarRing A] {n : Type u_2} [Fintype n] (J : Matrix n n A) (x u : n → A) (ς : A) : Matrix n n A -- L4
theorem exists_unitary_eq_eichlerMap.{u_1, u_2} {A : Type u_1} [CommRing A] [StarRing A] {n : Type u_2} [Fintype n] {J : Matrix n n A} {x u : n → A} {ς : A} : J.conjTranspose = J → star x ⬝ᵥ J.mulVec x = 0 → star u ⬝ᵥ J.mulVec x = 0 → ς + star ς = star u ⬝ᵥ J.mulVec u → ∃ e, ↑↑e = eichlerMap J x u ς -- L8
theorem Filling.leadingMinor_frameGram_besselU_mul.{u_1} {A : Type u_1} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} {γ : ↥T.G} {u u' : ↥T.G} (hu : u ∈ besselU) (hu' : u' ∈ besselU) (l : Fin (𝔰.ϱ + 1 + 1)) : leadingMinor (T.frameGram ↑↑(u⁻¹ * γ * u')) l = leadingMinor (T.frameGram ↑↑γ) l -- L10
theorem Filling.frameGram_eq_frameImage.{u_1} {A : Type u_1} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} (γ : Matrix 𝔰.BesselIndex 𝔰.BesselIndex A) : T.frameGram γ = (frameImage 1).conjTranspose * (T.splitGram * frameImage γ) -- L15
theorem Filling.frameGram_inv.{u_1} {A : Type u_1} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} {γ : ↥T.G} [h : IsHermUnit T.splitGram] : T.frameGram ↑↑γ⁻¹ = (T.frameGram ↑↑γ).conjTranspose -- L16
theorem exists_mulVec_eq_single_det.{u_1} {A : Type u_1} [CommRing A] {𝔰 : Shape} (Z : Matrix (Fin (𝔰.ϱ + 1)) (Fin (𝔰.ϱ + 1)) A) : ∃ y, Z.mulVec y = Pi.single 𝔰.top Z.det ∧ y 𝔰.top = leadingMinor Z 𝔰.top.castSucc -- L18
```

### `Lib.DiscreteSeries.Bruhat.FloorGroups` (`src/Lib/DiscreteSeries/Bruhat/FloorGroups.lean`)
- **Imports (1):** `Lib.Adelic.Witt.FrameAction`
- **Declarations:** `42` theorems/lemmas, `10` definitions/inductives (`63` reachable kernel constants)
```lean
def floorOf {𝔰 : Shape} : 𝔰.BesselIndex → ℕ -- L5
def oppositeIndex {𝔰 : Shape} : 𝔰.BesselIndex → 𝔰.BesselIndex -- L6
def orbitPoint {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} (b : Fin (𝔰.ϱ + 1)) (g : ↥T.G) : 𝔰.BesselIndex → A -- L8
def weylOn {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} (P : ℕ → Prop) (p : ℕ → A) : ↥T.G -- L14
theorem splitGram_eq_ite_oppositeIndex {A : Type} [CommRing A] {𝔰 : Shape} {T : 𝔰.Form A} (i j : 𝔰.BesselIndex) : floorOf i < 𝔰.ϱ ∨ floorOf j < 𝔰.ϱ → T.splitGram i j = if oppositeIndex i = j then 1 else 0 -- L13
theorem inverse_star_unit {A : Type} [CommRing A] [StarRing A] (u : Aˣ) : Ring.inverse (star ↑u) = star ↑u⁻¹ -- L17
theorem mem_floorGroup {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} {l : ℕ} {g : ↥T.G} : g ∈ GT l ↔ ∀ (i j : 𝔰.BesselIndex), floorOf j < l → ↑↑g i j = 1 i j -- L25
theorem floorGroup_apply {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} {l : ℕ} {g : ↥T.G} (h : g ∈ GT l) (i j : 𝔰.BesselIndex) (e : floorOf i < l ∧ floorOf i < 𝔰.ϱ ∨ floorOf j < l) : ↑↑g i j = 1 i j -- L26
-- ... (+44 additional declarations in src/Lib/DiscreteSeries/Bruhat/FloorGroups.lean)
```

### `Lib.DiscreteSeries.Character.FormalDegree` (`src/Lib/DiscreteSeries/Character/FormalDegree.lean`)
- **Imports (1):** `Lib.GLn.SchurModule.SchurOrthogonality`
- **Declarations:** `32` theorems/lemmas, `12` definitions/inductives (`75` reachable kernel constants)
```lean
def Orbital.tE {n : Type} [Fintype n] (x : n → Circle) : AddMonoidAlgebra ℂ (n → ℤ) →ₐ[ℂ] ℂ -- L7
def Orbital.oppositePairs {n : Type} [Fintype n] (ε : n → ℤˣ) : Finset (n × n) -- L8
def Orbital.alternant {n : Type} [Fintype n] (ε : n → ℤˣ) (l : n → ℤ) : AddMonoidAlgebra ℂ (n → ℤ) -- L9
def Orbital.WA {n : Type} [Fintype n] (ε : n → ℤˣ) (t : (n → ℤ) → ℂ) : Prop -- L10
theorem Orbital.rLM {n : Type} [Fintype n] {ε : n → ℤˣ} (l : HCParam ε) (r : ℤˣ → ℤˣ → Prop) [DecidableRel r] (o : n → ℤ) (h : ∀ (a b : n), l b < l a → o b < o a := by simp_all) : (Multiplicative.ofAdd (l.lC r), l.rP r) ∈ Orbital.lM o -- L17
theorem Orbital.tRN {n : Type} [Fintype n] {ε : n → ℤˣ} (l : HCParam ε) (r : ℤˣ → ℤˣ → Prop) [DecidableRel r] {x : n → Circle} : Function.Injective x → (Orbital.tE x) (l.rP r) ≠ 0 -- L19
theorem Orbital.aAp {n : Type} [Fintype n] {ε : n → ℤˣ} {ν : n → ℤ} (γ : n → ℤ) : (Orbital.alternant ε ν).coeff γ = ∑ w, if ε ∘ ⇑w = ε ∧ ν ∘ ⇑w = γ then ↑↑(Equiv.Perm.sign w) else 0 -- L20
theorem Orbital.tAl {n : Type} [Fintype n] {ε : n → ℤˣ} {ν : n → ℤ} (x : n → Circle) : (Orbital.tE x) (Orbital.alternant ε ν) = (Matrix.of fun a b ↦ if ε a = ε b then ↑(x a) ^ ν b else 0).det -- L21
-- ... (+36 additional declarations in src/Lib/DiscreteSeries/Character/FormalDegree.lean)
```

### `Lib.DiscreteSeries.CuspKernel.BesselSchurBound` (`src/Lib/DiscreteSeries/CuspKernel/BesselSchurBound.lean`)
- **Imports (1):** `Lib.DiscreteSeries.Bessel.UnipotentCoords`
- **Declarations:** `13` theorems/lemmas, `3` definitions/inductives (`19` reachable kernel constants)
```lean
def convolve.{u_1, u_2} {G : Type u_1} {E : Type u_2} [Group G] [MeasureTheory.MeasureSpace G] [NormedAddCommGroup E] [NormedSpace ℂ E] (F : G → E) (x : G → ℂ) (y : G) : E -- L3
inductive IsBesselFunction.{u_1} {𝔰 : Shape} {I : Type u_1} [Fintype I] (rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)) (F : ↥𝔰.G₁ → EuclideanSpace ℂ I) : Prop -- L5
def besselValueRep.{u_1} {𝔰 : Shape} {I : Type u_1} [Fintype I] (rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)) : ↥(U 1) →* ↥(unitary (EuclideanSpace ℂ I →L[ℂ] EuclideanSpace ℂ I)) -- L8
theorem IsBesselFunction.toIsBoundedMeasurable.{u_1} {𝔰 : Shape} {I : Type u_1} [Fintype I] {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {F : ↥𝔰.G₁ → EuclideanSpace ℂ I} (self : IsBesselFunction rep F) : IsBoundedMeasurable F -- L5
theorem IsBesselFunction.map_U.{u_1} {𝔰 : Shape} {I : Type u_1} [Fintype I] {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {F : ↥𝔰.G₁ → EuclideanSpace ℂ I} (self : IsBesselFunction rep F) (n : ↥(𝔰.middleGram 1).G) : n ∈ besselU → ∀ (y : ↥𝔰.G₁), F (n * y) = wave (simpleRootSum n) • F y -- L6
theorem IsBesselFunction.map_H.{u_1} {𝔰 : Shape} {I : Type u_1} [Fintype I] {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {F : ↥𝔰.G₁ → EuclideanSpace ℂ I} (self : IsBesselFunction rep F) (h : ↥(U 1)) (y : ↥𝔰.G₁) : F (embedH h * y) = (Matrix.toEuclideanCLM ↑(rep h)) (F y) -- L7
theorem lintegral_enorm_sq.{u_1, u_2} {G : Type u_1} {E : Type u_2} [MeasureTheory.MeasureSpace G] {F : G → E} [NormedAddCommGroup E] {ν : MeasureTheory.Measure G} (h2 : MeasureTheory.Integrable F ν) (t : MeasureTheory.MemLp F ⊤ ν) : ∫⁻ (y : G), ‖F y‖ₑ ^ 2 ∂ν = ENNReal.ofReal (∫ (y : G), ‖F y‖ ^ 2 ∂ν) -- L13
theorem IsIdempotentKernel.integral_inv_mul_translate.{u_1} {G : Type u_1} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [MeasureTheory.MeasureSpace G] [BorelSpace G] [MeasureTheory.volume.IsHaarMeasure] {ψ : G → ℂ} [MeasureTheory.volume.IsMulRightInvariant] [LocallyCompactSpace G] [PolishSpace G] (K : IsIdempotentKernel ψ) (g y : G) : ∫ (a : G), ψ a⁻¹ * ψ (g * (a * y)) = ψ g / ψ 1 * ψ y -- L14
-- ... (+8 additional declarations in src/Lib/DiscreteSeries/CuspKernel/BesselSchurBound.lean)
```

### `Lib.DiscreteSeries.CuspKernel.CircleMean` (`src/Lib/DiscreteSeries/CuspKernel/CircleMean.lean`)
- **Imports (1):** `Lib.General.Analysis.ZpowSum`
- **Declarations:** `20` theorems/lemmas, `2` definitions/inductives (`30` reachable kernel constants)
```lean
inductive IsBoundedMeasurable.{u_1, u_2} {Z : Type u_1} {X : Type u_2} [MeasurableSpace Z] [NormedAddCommGroup X] (F : Z → X) : Prop -- L4
inductive IsIdempotentKernel.{u_1} {G : Type u_1} [Group G] [TopologicalSpace G] [MeasureTheory.MeasureSpace G] (e : G → ℂ) : Prop -- L21
theorem IsBoundedMeasurable.stronglyMeasurable.{u_1, u_2} {Z : Type u_1} {X : Type u_2} [MeasurableSpace Z] [NormedAddCommGroup X] {F : Z → X} (self : IsBoundedMeasurable F) : MeasureTheory.StronglyMeasurable F -- L5
theorem IsBoundedMeasurable.bounded.{u_1, u_2} {Z : Type u_1} {X : Type u_2} [MeasurableSpace Z] [NormedAddCommGroup X] {F : Z → X} (self : IsBoundedMeasurable F) : ∃ C, ∀ (y : Z), ‖F y‖ ≤ C -- L6
theorem IsBoundedMeasurable.of.{u_1, u_2} {Z : Type u_1} {X : Type u_2} [MeasurableSpace Z] [NormedAddCommGroup X] {F : Z → X} [TopologicalSpace Z] [BorelSpace Z] [SecondCountableTopology Z] (h : ∃ C, ∀ (y : Z), ‖F y‖ ≤ C) (c : Continuous F := by fun_prop) : IsBoundedMeasurable F -- L9
theorem IsBoundedMeasurable.comp.{u_1, u_2, u_3} {Z : Type u_1} {W : Type u_3} {X : Type u_2} [MeasurableSpace Z] [MeasurableSpace W] [NormedAddCommGroup X] {F : Z → X} (h : IsBoundedMeasurable F) (j : W → Z) (m : Measurable j := by fun_prop) : IsBoundedMeasurable fun x ↦ F (j x) -- L10
theorem IsBoundedMeasurable.memLp_top.{u_1, u_2} {Z : Type u_1} {X : Type u_2} [MeasurableSpace Z] {μ : MeasureTheory.Measure Z} [NormedAddCommGroup X] {F : Z → X} (h : IsBoundedMeasurable F) : MeasureTheory.MemLp F ⊤ μ -- L11
theorem IsBoundedMeasurable.integrable_mul_comp.{u_1, u_2} {Z : Type u_1} {W : Type u_2} [MeasurableSpace Z] [MeasurableSpace W] {ν : MeasureTheory.Measure W} {F : Z → ℂ} (h : IsBoundedMeasurable F) {c : W → ℂ} (i : MeasureTheory.Integrable c ν) (j : W → Z) (m : Measurable j := by fun_prop) : MeasureTheory.Integrable (fun a ↦ c a * F (j a)) ν -- L12
-- ... (+14 additional declarations in src/Lib/DiscreteSeries/CuspKernel/CircleMean.lean)
```

### `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality` (`src/Lib/DiscreteSeries/CuspKernel/SchurOrthogonality.lean`)
- **Imports (4):** `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance`, `Lib.DiscreteSeries.Haar.RegularRepL2`, `Lib.DiscreteSeries.Rigidity.AnalyticVectors`, `Lib.General.LinearAlgebra.SmoothMatrices`
- **Declarations:** `47` theorems/lemmas, `10` definitions/inductives (`91` reachable kernel constants)
```lean
def lowerMask {n : Type} [Fintype n] (ε : n → ℤˣ) (o : n → ℤ) : Matrix n n ℂ →L[ℂ] Matrix n n ℂ -- L11
def lowerLiePart {n : Type} [Fintype n] (ε ε' : n → ℤˣ) (o : n → ℤ) (c : ℂ := 2⁻¹) : Matrix n n ℂ →L[ℝ] Matrix n n ℂ -- L12
def HCParam.dsCoeffSmooth {n : Type} [Fintype n] {ε : n → ℤˣ} (l : HCParam ε) : SubmoduleElem (SmoothU ε ℂ) -- L101
def Bumps {n : Type} [Fintype n] (ε : n → ℤˣ) : Submodule ℂ (SubmoduleElem (SmoothU ε ℂ)) -- L153
theorem lowerLiePart_mem_unitaryLie {n : Type} [Fintype n] (ε ε' : n → ℤˣ) (o : n → ℤ) (c : ℂ) (Z : Matrix n n ℂ) : (lowerLiePart ε ε' o c) Z ∈ unitaryLie (signMatrix ε) -- L13
theorem exists_borel_chart {n : Type} [Fintype n] (ε : n → ℤˣ) (o : n → ℤ) (L : Matrix n n ℂ →L[ℝ] Matrix n n ℂ) {E : Matrix n n ℂ → Matrix n n ℂ} (hE : HasStrictFDerivAt E (ContinuousLinearMap.id ℝ (Matrix n n ℂ)) 0) (m : ∀ (Z : Matrix n n ℂ), E (L Z) ∈ blockDiagAlg ε ∧ (lowerMask ε o) (L Z) = (lowerMask ε o) Z) (z : E 0 = 1 := by simp) : ∃ ψ, (HasFDerivAt ψ (ContinuousLinearMap.id ℝ (Matrix n n ℂ)) 1 ∧ ψ 1 = 0) ∧ ∀ᶠ (y : Matrix n n ℂ) in nhds 1, y ∈ blockDiag... -- L15
theorem hFR.{u_1, u_2} {X : Type u_2} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] {E : Type u_1} [NormedAddCommGroup E] [NormedSpace ℂ E] (f : E → X) (D : E → E →L[ℂ] X) (hD : Continuous D) (h : ∀ (Y : E) (t : ℝ), HasDerivAt (fun t ↦ f (t • Y)) ((D (t • Y)) Y) t) : HasFDerivAt f (D 0) 0 -- L22
theorem continuous_weightMinors.{u_1} {n : Type} [Fintype n] {X : Type u_1} {w : n → ℤ} [TopologicalSpace X] {f : X → Matrix n n ℂ} (hf : Continuous f) (h : ∀ (a : X), (f a).det ≠ 0) : Continuous fun x ↦ weightMinors w (f x) -- L23
-- ... (+49 additional declarations in src/Lib/DiscreteSeries/CuspKernel/SchurOrthogonality.lean)
```

### `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance` (`src/Lib/DiscreteSeries/FlenstedJensen/FlenstedJensenInvariance.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Holomorphic.MinorEquivariance`, `Lib.DiscreteSeries.Rigidity.CasimirBound`
- **Declarations:** `9` theorems/lemmas, `0` definitions/inductives (`18` reachable kernel constants)
```lean
theorem aMI {n : Type} [Fintype n] {s : Matrix n n ℂ} (h : s.det ≠ 0) : AnalyticAt ℂ (fun x ↦ x⁻¹) s -- L7
theorem fBE {n : Type} [Fintype n] (ε : n → ℤˣ) {s v : Matrix n n ℂ} {f : Matrix n n ℂ → ℂ} {o w : n → ℤ} {D : Matrix n n ℂ →L[ℂ] ℂ} {i j : n} (hf : HasFDerivAt f D s) (hY : o j ≤ o i) (m : ε i = ε j) (c : Matrix n n ℂ → Matrix n n ℂ) (h : ∀ᶠ (x : Matrix n n ℂ) in nhds s, ∀ b ∈ blockDiagAlg ε, IsBorelMatrix (-o) b → x = c b → f x = diagChar w b * f s) (e : ∀ (t : ℂ), s + t • v = c (1 + t • Matrix.single i j 1) := by simp [mul_add, add_mul, -smul_single]) : D v ... -- L8
theorem iAF {n : Type} [Fintype n] {ε : n → ℤˣ} (g : ↥(USign ε)) (l : HCParam ε) {a : Matrix n n ℂ → Matrix n n ℂ} (h : AnalyticAt ℂ a ↑↑g) (e : a ↑↑g = (blockDiagPart ε) ↑↑g) : IsAnalyticFamily (fun x k ↦ weightMinors l.lowestKType (a x * ↑↑↑k) * (starRingEnd ℂ) (weightMinors l.lowestKType ↑↑↑k) / weightMinors (-paramAddRho l) ((↑↑↑k).conjTranspose * ((a x)⁻¹ * x) * ↑↑↑k)) ↑↑g -- L12
theorem HCParam.aDC {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} (g : ↥(USign ε)) : AnalyticAt ℂ l.dsCoeff ↑↑g -- L14
theorem HCParam.HasGap.paramAddRho_lt_iff {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} {h : ℝ} (hg : l.HasGap h) {i j : n} : paramAddRho l i < paramAddRho l j ↔ l i < l j -- L17
theorem HCParam.HasGap.iKN {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} {h : ℝ} (hg : l.HasGap h) : IsKDominant 1 l (-paramAddRho l) -- L18
-- ... (+3 additional declarations in src/Lib/DiscreteSeries/FlenstedJensen/FlenstedJensenInvariance.lean)
```

### `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs` (`src/Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Haar.UnitaryNorm`, `Lib.General.LinearAlgebra.PartialDerivComm`
- **Declarations:** `42` theorems/lemmas, `57` definitions/inductives (`113` reachable kernel constants)
```lean
def DifferentiableAtU.{u_1} {n : Type} [Fintype n] {J : Matrix n n ℂ} {V : Type u_1} [NormedAddCommGroup V] [NormedSpace ℝ V] (Φ : V → ↥(U J)) (p : V) : Prop -- L22
def logDerivU.{u_1} {n : Type} [Fintype n] {J : Matrix n n ℂ} {V : Type u_1} [NormedAddCommGroup V] [NormedSpace ℝ V] (Φ : V → ↥(U J)) (p : V) : V →ₗ[ℝ] Matrix n n ℂ -- L23
def circleScalar {n : Type} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] (t : ℝ) : ↥(U J) -- L34
def cayleyDenom {n : Type} [Fintype n] (J : Matrix n n ℂ) (y : Matrix n n ℝ) : Matrix n n ℂ -- L46
theorem det_mulLeft_mulRight_real.{u_1, u_2} {n : Type u_2} [Fintype n] {m : Type u_1} [Fintype m] (P : Matrix m m ℂ) (Q : Matrix n n ℂ) : LinearMap.det (mulRightLinearMap m ℝ Q ∘ₗ mulLeftLinearMap n ℝ P) = ‖P.det‖ ^ (2 * Fintype.card n) * ‖Q.det‖ ^ (2 * Fintype.card m) -- L6
theorem exists_U_coe_eq.{u_1} {n : Type u_1} [Fintype n] {J x : Matrix n n ℂ} [IsHermInvolution J] : x.conjTranspose * J * x = J → ∃ g, ↑↑g = x -- L7
theorem isClosedEmbedding_U.{u_1} {n : Type u_1} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] : Topology.IsClosedEmbedding fun x ↦ ↑↑x -- L8
theorem continuous_U_iff_matrix.{u_1, u_2} {n : Type u_2} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] {X : Type u_1} [TopologicalSpace X] {f : X → ↥(U J)} : Continuous f ↔ Continuous fun x ↦ ↑↑(f x) -- L9
-- ... (+91 additional declarations in src/Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean)
```

### `Lib.DiscreteSeries.FlenstedJensen.TailBounds` (`src/Lib/DiscreteSeries/FlenstedJensen/TailBounds.lean`)
- **Imports (1):** `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality`
- **Declarations:** `4` theorems/lemmas, `0` definitions/inductives (`6` reachable kernel constants)
```lean
theorem norm_dsCoeff_sub_le {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} [Nonempty n] {B : ℕ} [hg : l.HasLargeGap B] {L : ℕ} (hL : ∀ (a : n), |l a| ≤ ↑L) (x g : ↥(USign ε)) : ‖l.dsCoeff ↑↑(x * g) - l.dsCoeff ↑↑x‖ ≤ 100 * (↑(Fintype.card n) + ↑L + 1) ^ 5 * ‖↑↑g - 1‖ -- L5
theorem half_le_norm_dsCoeff {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} [Nonempty n] {B : ℕ} [hg : l.HasLargeGap B] {L : ℕ} (hL : ∀ (a : n), |l a| ≤ ↑L) {β : ℝ} (b : ↑(Fintype.card n) + ↑L + 1 ≤ β) {g : ↥(USign ε)} (h : ‖↑↑g - 1‖ ≤ (200 * β ^ 5)⁻¹) : 2⁻¹ ≤ ‖l.dsCoeff ↑↑g‖ -- L18
theorem measure_ball_le_integral_dsCoeff {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} [Nonempty n] {B : ℕ} [hg : l.HasLargeGap B] {L : ℕ} (hL : ∀ (a : n), |l a| ≤ ↑L) {S : Type} [Group S] [MeasurableSpace S] [MeasurableMul S] (ν : MeasureTheory.Measure S) [ν.IsMulRightInvariant] (j : S →* ↥(USign ε)) (i : MeasureTheory.Integrable (fun x ↦ ‖l.dsCoeff ↑↑(j x)‖ ^ 2) ν) (r : ℝ) (hr : r ≥ 1) : ν {s | ‖↑↑(j s)‖ ≤ r} ≤ ENNReal.ofReal ((2000 * (↑(Fintype.card n)... -- L19
theorem integral_tail_le {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} [Nonempty n] {B : ℕ} [hg : l.HasLargeGap B] {L : ℕ} (hL : ∀ (a : n), |l a| ≤ ↑L) (c : ℕ) (hc : 8 * Fintype.card n ^ 2 < c) : have f := fun g ↦ l.formalDegree * (2 / ‖↑↑g‖) ^ c; MeasureTheory.Integrable f MeasureTheory.volume ∧ ∫ (g : ↥(USign ε)), f g ≤ 8 * (2000 * (↑(Fintype.card n) + ↑L + 1) ^ 6) ^ (2 * Fintype.card n ^ 2) * 2 ^ c -- L20
```

### `Lib.DiscreteSeries.Haar.HaarMass` (`src/Lib/DiscreteSeries/Haar/HaarMass.lean`)
- **Imports (2):** `Lib.Adelic.QuotientMeasure.Unimodular`, `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Declarations:** `26` theorems/lemmas, `7` definitions/inductives (`54` reachable kernel constants)
```lean
def SmoothMat.{u_1} (n : Type) [Fintype n] (E : Type u_1) [NormedAddCommGroup E] [NormedSpace ℂ E] : Submodule ℂ (Matrix n n ℂ → E) -- L137
def SmoothU.{u_1} {n : Type} [Fintype n] (ε : n → ℤˣ) (E : Type u_1) [NormedAddCommGroup E] [NormedSpace ℂ E] : Submodule ℂ (↥(USign ε) → E) -- L145
def GlModule.onRange.{u_2, u_3} {n : Type} [Fintype n] {M : Type u_2} [AddCommGroup M] [_root_.Module ℂ M] (ρ : GlModule n M) {N : Type u_3} [AddCommGroup N] [_root_.Module ℂ N] (ι : M →ₗ[ℂ] N) (h : ∀ (X : Matrix n n ℂ) (x : M), ι x = 0 → ι ((ρ.ρ X) x) = 0) : { σ // ∀ (X : Matrix n n ℂ) (x : M), (σ.ρ X) (ι.rangeRestrict x) = ι.rangeRestrict ((ρ.ρ X) x) } -- L148
def unitaryLiePart {n : Type} [Fintype n] (ε : n → ℤˣ) (X : Matrix n n ℂ) : SubmoduleElem (unitaryLie (signMatrix ε)) -- L149
theorem integral_orbitMeasure_iwasawa.{u_1, u_2, u_3} {G : Type u_1} {M : Type u_2} [Group G] [Group M] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G] (w : M → ℝ) [LocallyCompactSpace G] [MeasurableSpace G] [BorelSpace G] [TopologicalSpace M] [PolishSpace M] [IsTopologicalGroup M] [LocallyCompactSpace M] [MeasurableSpace M] [BorelSpace M] (μ : MeasureTheory.Measure G) [μ.IsHaarMeasure] [μ.IsMulRightInvariant] (ν : MeasureTheory.Measure M) [ν.IsHaar... -- L8
theorem exists_integral_quotMeasure_push.{u_1, u_2, u_3} {G : Type u_1} {H : Type u_2} {V : Type u_3} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [LocallyCompactSpace G] [SecondCountableTopology G] [T2Space G] [MeasurableSpace G] [BorelSpace G] [Group H] [TopologicalSpace H] [IsTopologicalGroup H] [LocallyCompactSpace H] [SecondCountableTopology H] [T2Space H] [MeasurableSpace H] [BorelSpace H] [NormedAddCommGroup V] [NormedSpace ℝ V] [MeasurableSpace... -- L57
theorem integral_quotMeasure_stages.{u_1, u_2, u_3, u_4} {G : Type u_2} {H : Type u_3} {V : Type u_4} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [LocallyCompactSpace G] [SecondCountableTopology G] [T2Space G] [MeasurableSpace G] [BorelSpace G] [Group H] [TopologicalSpace H] [IsTopologicalGroup H] [LocallyCompactSpace H] [SecondCountableTopology H] [T2Space H] [MeasurableSpace H] [BorelSpace H] [NormedAddCommGroup V] [NormedSpace ℝ V] [MeasurableSpace... -- L63
theorem exists_integral_stages_eq_mul.{u_1, u_2, u_3} {G : Type u_3} {H : Type u_2} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [LocallyCompactSpace G] [SecondCountableTopology G] [T2Space G] [MeasurableSpace G] [BorelSpace G] [Group H] [TopologicalSpace H] [IsTopologicalGroup H] [LocallyCompactSpace H] [SecondCountableTopology H] [T2Space H] [MeasurableSpace H] [BorelSpace H] (Λ : Subgroup H) [DiscreteTopology ↥Λ] (μ : MeasureTheory.Measure G) [μ.IsH... -- L65
-- ... (+25 additional declarations in src/Lib/DiscreteSeries/Haar/HaarMass.lean)
```

### `Lib.DiscreteSeries.Haar.RegularRepL2` (`src/Lib/DiscreteSeries/Haar/RegularRepL2.lean`)
- **Imports (1):** `Lib.DiscreteSeries.Haar.HaarMass`
- **Declarations:** `8` theorems/lemmas, `1` definitions/inductives (`12` reachable kernel constants)
```lean
def rightRegularL2 {n : Type} [Fintype n] {ε : n → ℤˣ} : ↥(USign ε) →* ↥(MeasureTheory.Lp ℂ 2 MeasureTheory.volume) →L[ℂ] ↥(MeasureTheory.Lp ℂ 2 MeasureTheory.volume) -- L28
theorem IsProperMap.monoidHom_id {n : Type} [Fintype n] {J : Matrix n n ℂ} : IsProperMap ⇑(MonoidHom.id ↥(U J)) -- L5
theorem isCompact_U_norm_le {n : Type} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] (T : ℝ) : IsCompact {y | ‖↑↑y‖ ≤ T} -- L8
theorem measure_sublevel_ne_zero {S : Type} [Group S] [MeasurableSpace S] (ν : MeasureTheory.Measure S) [TopologicalSpace S] [ν.IsOpenPosMeasure] {f : S → ℝ} {r : ℝ} (h : f 1 < r := by simp) (c : Continuous f := by fun_prop) : ν {s | f s ≤ r} ≠ 0 -- L9
theorem measure_ball_le_covering {n : Type} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] {S : Type} [Group S] [MeasurableSpace S] (ν : MeasureTheory.Measure S) [MeasurableMul S] [ν.IsMulRightInvariant] (j : S →* ↥(U J)) (y : ↥(U J)) {D R K : ℝ} (h : 1 ≤ D) (hR : 1 ≤ R) (hK : 3 * D * R ^ 2 ≤ K) : ν {s | ‖↑↑(j s * y)‖ ≤ R} ≤ ENNReal.ofReal (K ^ (2 * Fintype.card n ^ 2)) * ν {s | ‖↑↑(j s) - 1‖ ≤ D⁻¹} -- L11
theorem measure_ball_ne_top_of_isProperMap {n : Type} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] {S : Type} [Group S] [MeasurableSpace S] (ν : MeasureTheory.Measure S) {j : S →* ↥(U J)} [TopologicalSpace S] [MeasureTheory.IsFiniteMeasureOnCompacts ν] (hj : IsProperMap ⇑j) (R : ℝ) : ν {s | ‖↑↑(j s) - 1‖ ≤ R} ≠ ⊤ -- L23
theorem integral_decay_le {n : Type} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] {S : Type} [Group S] [MeasurableSpace S] (ν : MeasureTheory.Measure S) [MeasurableMul S] [ν.IsMulRightInvariant] {j : S →* ↥(U J)} [TopologicalSpace S] [MeasureTheory.IsFiniteMeasureOnCompacts ν] (hj : IsProperMap ⇑j) [BorelSpace S] [Nonempty n] {c : ℕ} (hc : 8 * Fintype.card n ^ 2 < c) (y : ↥(U J)) : MeasureTheory.Integrable (fun s ↦ (2 / ‖↑↑(j s * y)‖) ^ c) ν ∧ ∫ (s : S),... -- L25
-- ... (+2 additional declarations in src/Lib/DiscreteSeries/Haar/RegularRepL2.lean)
```

### `Lib.DiscreteSeries.Haar.UnitaryNorm` (`src/Lib/DiscreteSeries/Haar/UnitaryNorm.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.HuaIntegral`
- **Declarations:** `8` theorems/lemmas, `3` definitions/inductives (`14` reachable kernel constants)
```lean
inductive IsHermInvolution.{u_1} {n : Type u_1} [Fintype n] (J : Matrix n n ℂ) : Prop -- L3
def skewOfReal.{u_1} {n : Type u_1} : Matrix n n ℝ →ₗ[ℝ] Matrix n n ℂ -- L8
def skewCoords.{u_1} {n : Type u_1} : Matrix n n ℂ →ₗ[ℝ] Matrix n n ℝ -- L9
theorem IsHermInvolution.isHermitian.{u_1} {n : Type u_1} {inst✝ : Fintype n} {J : Matrix n n ℂ} [self : IsHermInvolution J] : J.IsHermitian -- L3
theorem IsHermInvolution.mul_self.{u_1} {n : Type u_1} {inst✝ : Fintype n} {J : Matrix n n ℂ} [self : IsHermInvolution J] : J * J = 1 -- L3
theorem IsHermInvolution.det_ne_zero.{u_1} {n : Type u_1} [Fintype n] (J : Matrix n n ℂ) [IsHermInvolution J] : J.det ≠ 0 -- L7
theorem IsHermInvolution.isUnit.{u_1} {n : Type u_1} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] : IsUnit J -- L10
theorem IsHermInvolution.mem_unitary.{u_1} {n : Type u_1} [Fintype n] {J : Matrix n n ℂ} [IsHermInvolution J] : J ∈ unitary (Matrix n n ℂ) -- L11
-- ... (+3 additional declarations in src/Lib/DiscreteSeries/Haar/UnitaryNorm.lean)
```

### `Lib.DiscreteSeries.Holomorphic.MinorEquivariance` (`src/Lib/DiscreteSeries/Holomorphic/MinorEquivariance.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.ExpSurjective`
- **Declarations:** `4` theorems/lemmas, `0` definitions/inductives (`5` reachable kernel constants)
```lean
theorem IsHolOfWeight.sum.{u_1} {n : Type} [Fintype n] {ε : n → ℤˣ} {o : n → ℤ} {Φ : Type} [Fintype Φ] {u : Φ → n → ℤ} {ι : Type u_1} {T : Finset ι} {f : ι → (Φ → ↥(USign ε)) → ℂ} (c : ι → ℂ) (h : ∀ (i : ι), IsHolOfWeight ε o u (f i)) : IsHolOfWeight ε o u fun x ↦ ∑ i ∈ T, c i * f i x -- L4
theorem IsHolOfWeight.mul {n : Type} [Fintype n] {ε : n → ℤˣ} {o : n → ℤ} {Φ : Type} [Fintype Φ] {u v : Φ → n → ℤ} {F G : (Φ → ↥(USign ε)) → ℂ} (ho : Function.Injective o) : IsHolOfWeight ε o u F → IsHolOfWeight ε o v G → IsHolOfWeight ε o (u + v) (F * G) -- L6
theorem IsKDominant.weightMinors_mul_borel {n : Type} [Fintype n] {ε : n → ℤˣ} {o w : n → ℤ} (ho : Function.Injective o) (hw : IsKDominant ε o w) {x b : Matrix n n ℂ} (hx : x.det ≠ 0) (hb : b ∈ blockDiagAlg ε) (h : IsBorelMatrix o b) : weightMinors w (x * b) = weightMinors w x * diagChar w b -- L10
theorem IsKDominant.weightMinors_oppBorel_mul {n : Type} [Fintype n] {ε : n → ℤˣ} {o w : n → ℤ} (ho : Function.Injective o) (hw : IsKDominant ε o w) {x b : Matrix n n ℂ} (hx : x.det ≠ 0) (hb : b ∈ blockDiagAlg ε) (h : IsBorelMatrix (-o) b) : weightMinors w (b * x) = diagChar w b * weightMinors w x -- L11
```

### `Lib.DiscreteSeries.Holomorphic.NearMaximum` (`src/Lib/DiscreteSeries/Holomorphic/NearMaximum.lean`)
- **Imports (1):** `Lib.Weil.Lift.Staircase`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem exists_near_max {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} [Nonempty n] {V : Space E n s} {o : n → ℤ} {u : NumberField.InfinitePlace E → n → ℤ} {F : G E s → ℂ} (B c : ℝ) {ς : NumberField.RingOfIntegers E} (ho : IsPosFirstOrder s o) (hu : ∀ (w : NumberField.InfinitePlace E), HasHolGap s (u w) 1) (hu' : ∀ (w : NumberField.InfinitePlace E) (i : n), |↑(u w i)| ≤ B) (h2 : 2 ≤ B) (c1 : 1 ≤ c) (hς : star ς = -ς) (hc : ∀ (w : NumberField.Infinit... -- L10
```

### `Lib.DiscreteSeries.Rigidity.AnalyticVectors` (`src/Lib/DiscreteSeries/Rigidity/AnalyticVectors.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Rigidity.CasimirBound`, `Lib.General.LinearAlgebra.ExpSurjective`
- **Declarations:** `11` theorems/lemmas, `1` definitions/inductives (`22` reachable kernel constants)
```lean
def KInv.{u_1, u_2} {n : Type} [Fintype n] {H : Type u_1} {I : Type u_2} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Fintype I] (ε : n → ℤˣ) (ρ : GlModule n H) (J : I → Module.End ℂ H) : Prop -- L7
theorem KInv.mul_E.{u_1, u_2} {n : Type} [Fintype n] {H : Type u_1} {I : Type u_2} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Fintype I] {ε : n → ℤˣ} {l : HCParam ε} {ρ : GlModule n H} {J : I → Module.End ℂ H} (h : IsUnitaryCasimirGe l ρ) : KInv ε ρ J → KInv ε ρ fun x ↦ match x with | (p, q, i) => J i * ρ.E q p -- L9
theorem KInv.sICK.{u_1, u_2} {n : Type} [Fintype n] {H : Type u_1} {I : Type u_2} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Fintype I] {ε : n → ℤˣ} {l : HCParam ε} {ρ : GlModule n H} {J : I → Module.End ℂ H} (h : IsUnitaryCasimirGe l ρ) : KInv ε ρ J → ∀ (u v : H), ∑ i, inner ℂ ((J i) u) ((J i) ((GlModule.casimirK ε ρ) v)) = ∑ i, ∑ c, ∑ d with ε c = ε d, inner ℂ ((J i) ((ρ.E d c) u)) ((J i) ((ρ.E d c) v)) -- L10
theorem HCParam.IsKHighest.cKBH.{u_1, u_2} {n : Type} [Fintype n] {H : Type u_1} {I : Type u_2} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Fintype I] {ε : n → ℤˣ} {ν : n → ℤ} {l : HCParam ε} {ρ : GlModule n H} {x y : H} {s : ℕ} {A : ℝ} {J : I → Module.End ℂ H} (hx : l.IsKHighest ρ ν x) (h : IsUnitaryCasimirGe l ρ) [hg : l.HasGap A] (α β : ℝ) {U : Submodule ℂ H} (hs : U ≤ ρ.filtration ε x s) [Module.Finite ℂ (SubmoduleElem U)] (hU : ∀ (a b : n), ε a = ε b →... -- L11
theorem HCParam.IsKHighest.norm_apply_le_of_mem_filtration.{u_1} {n : Type} [Fintype n] {H : Type u_1} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {ε : n → ℤˣ} {ν : n → ℤ} {l : HCParam ε} {ρ : GlModule n H} {x y : H} {s : ℕ} {A : ℝ} {L : ℕ} (hx : l.IsKHighest ρ ν x) (h : IsUnitaryCasimirGe l ρ) [hg : l.HasGap A] (hR : ∀ (a : n), |ν a| ≤ ↑L) (hy : y ∈ ρ.filtration ε x s) (X : Matrix n n ℂ) : (ρ.ρ X) y ∈ ρ.filtration ε x (s + 1) ∧ ‖(ρ.ρ X) y‖ ≤ (↑(Fintype.card... -- L24
theorem mem_orthogonal_filtration_of_casimirK.{u_1} {n : Type} [Fintype n] {H : Type u_1} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {ε : n → ℤˣ} {A : ℕ} {l : HCParam ε} {ρ : GlModule n H} {x : H} {θ : ℝ} (s : ℕ) [hg : l.HasLargeGap A] (h : IsUnitaryCasimirGe l ρ) (hx : l.IsKHighest ρ l.lowestKType x) (a : H) (ha : (GlModule.casimirK ε ρ) a = ↑θ • a) (hs : θ - ↑(l.casimirKValue l.lowestKType) ≤ ↑s) (h0 : a ∈ (ρ.filtration ε x s)ᗮ) (t : ℕ) : a ∈ (ρ.filtratio... -- L34
theorem HCParam.IsKHighest.coeffMap_eq_zero.{u_1} {n : Type} [Fintype n] {H : Type u_1} {ε : n → ℤˣ} {l : HCParam ε} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {ρ : GlModule n H} {ν : n → ℤ} {x : H} {D h : ℝ} [l.HasGap h] (hx : l.IsKHighest ρ ν x) (i : IsUnitaryCasimirGe l ρ) {c : ↥(USign ε) → H →ₗ[ℂ] ℂ} (hd : ρ.IsCoeffMap c) (hb : ∀ (g : ↥(USign ε)) (v : H), ‖(c g) v‖ ≤ D * ‖v‖) (hy : ∀ (s : ℕ), ∀ v ∈ ρ.filtration ε x s, (c 1) v = 0) (g : ↥(USign ε)) : (c ... -- L60
-- ... (+5 additional declarations in src/Lib/DiscreteSeries/Rigidity/AnalyticVectors.lean)
```

### `Lib.DiscreteSeries.Rigidity.CasimirBound` (`src/Lib/DiscreteSeries/Rigidity/CasimirBound.lean`)
- **Imports (2):** `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`, `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Declarations:** `31` theorems/lemmas, `7` definitions/inductives (`47` reachable kernel constants)
```lean
def IsUnitaryCasimirGe.{u_1} {n : Type} [Fintype n] {H : Type u_1} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {ε : n → ℤˣ} (l : HCParam ε) (ρ : GlModule n H) : Prop -- L7
def HCParam.casimirKValue {n : Type} [Fintype n] {ε : n → ℤˣ} (l ν : HCParam ε) : ℤ -- L8
def GlModule.adTwist.{u_1, u_2} {n : Type u_1} [Fintype n] {M : Type u_2} [AddCommGroup M] [_root_.Module ℂ M] (ρ : GlModule n M) (g : GL n ℂ) : GlModule n M -- L11
def GlModule.word.{u_1} {n : Type} [Fintype n] {M : Type u_1} [AddCommGroup M] [_root_.Module ℂ M] (ρ : GlModule n M) (w : List (n × n)) : Module.End ℂ M -- L12
theorem GlModule.mSMS.{u_1} {n : Type} [Fintype n] {M : Type u_1} [AddCommGroup M] [_root_.Module ℂ M] {ρ : GlModule n M} {a b : n} (c d : n) : ρ.ρ (Matrix.single a b 1 * Matrix.single c d 1) = if b = c then ρ.E a d else 0 -- L19
theorem GlModule.apply_eq_sum.{u_1} {n : Type} [Fintype n] {M : Type u_1} [AddCommGroup M] [_root_.Module ℂ M] {ρ : GlModule n M} (X : Matrix n n ℂ) : ρ.ρ X = ∑ a, ∑ b, X a b • ρ.E a b -- L20
theorem GlModule.aaB.{u_1} {n : Type} [Fintype n] {M : Type u_1} [AddCommGroup M] [_root_.Module ℂ M] {ρ : GlModule n M} {x : M} (X Y : Matrix n n ℂ) : (ρ.ρ X) ((ρ.ρ Y) x) = (ρ.ρ Y) ((ρ.ρ X) x) + (ρ.ρ (X * Y - Y * X)) x -- L21
theorem GlModule.cES.{u_1} {n : Type} [Fintype n] {M : Type u_1} [AddCommGroup M] [_root_.Module ℂ M] {ε : n → ℤˣ} {ρ : GlModule n M} {a b : n} (f : ℤˣ → ℤˣ → ℂ) {D : Module.End ℂ M} : ε a = ε b → Commute (ρ.E a b) D → Commute (ρ.E a b) (∑ c, ∑ d, f (ε c) (ε d) • (ρ.E c d * D * ρ.E d c)) -- L22
-- ... (+30 additional declarations in src/Lib/DiscreteSeries/Rigidity/CasimirBound.lean)
```

### `Lib.DiscreteSeries.Rigidity.KernelFixes` (`src/Lib/DiscreteSeries/Rigidity/KernelFixes.lean`)
- **Imports (1):** `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality`
- **Declarations:** `15` theorems/lemmas, `1` definitions/inductives (`20` reachable kernel constants)
```lean
def integratedRep.{u_1} {n : Type} [Fintype n] {ε : n → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] (π : ↥(USign ε) →* X →L[ℂ] X) (f : ↥(USign ε) → ℂ) : X →L[ℂ] X -- L8
theorem continuous_dsKernel {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} : Continuous l.dsKernel -- L6
theorem conj_dsKernel_neg {n : Type} [Fintype n] {ε : n → ℤˣ} {l : HCParam ε} {h : ℝ} (hg : l.HasGap h) (x : ↥(USign ε)) : (starRingEnd ℂ) ((-l).dsKernel x) = l.dsKernel x -- L7
theorem rIP.{u_1} {W : Type u_1} [MeasurableSpace W] {ν : MeasureTheory.Measure W} [NeZero ν] {f : W → ℂ} (i : MeasureTheory.Integrable f ν) (h : ∀ (w : W), 0 < (f w).re) : 0 < (MeasureTheory.integral ν f).re -- L11
theorem HCParam.IsKHighest.integral_conj_weightMinors_smul.{u_1, u_2} {n : Type} [Fintype n] {ε : n → ℤˣ} {A : ℕ} {X : Type u_2} {l : HCParam ε} [NormedAddCommGroup X] [NormedSpace ℂ X] {π : ↥(USign ε) →* X →L[ℂ] X} {M : Type u_1} [AddCommGroup M] [_root_.Module ℂ M] {B : X →L⋆[ℂ] X →L[ℂ] ℂ} {ι : M →ₗ[ℂ] X} {v : M} {ρ : GlModule n M} (hu : IsUnitaryRep A π B) (hd : IsDerivedAction π ι ρ) {h : ℝ} {ν : HCParam ε} (hx : l.IsKHighest ρ ν v) [hg : l.HasGap h] (hν : ... -- L14
theorem integrable_smul_rep.{u_1} {n : Type} [Fintype n] {ε : n → ℤˣ} {A : ℕ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] {π : ↥(USign ε) →* X →L[ℂ] X} {f : ↥(USign ε) → ℂ} [Nonempty n] {B : X →L⋆[ℂ] X →L[ℂ] ℂ} (hu : IsUnitaryRep A π B) (hf : MeasureTheory.Integrable (fun g ↦ f g * ↑‖↑↑g‖ ^ A) MeasureTheory.volume) (x : X) : MeasureTheory.Integrable (fun g ↦ f g • (π g) x) MeasureTheory.volume -- L16
theorem map_integratedRep.{u_1, u_2} {n : Type} [Fintype n] {ε : n → ℤˣ} {A : ℕ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] {π : ↥(USign ε) →* X →L[ℂ] X} {f : ↥(USign ε) → ℂ} [Nonempty n] {Y : Type u_2} {B : X →L⋆[ℂ] X →L[ℂ] ℂ} (hu : IsUnitaryRep A π B) [NormedAddCommGroup Y] [NormedSpace ℂ Y] [CompleteSpace Y] (hf : MeasureTheory.Integrable (fun g ↦ f g * ↑‖↑↑g‖ ^ A) MeasureTheory.volume) [CompleteSpace X] (T : X →L[ℂ] Y) (x : X) : T ((integratedR... -- L20
-- ... (+9 additional declarations in src/Lib/DiscreteSeries/Rigidity/KernelFixes.lean)
```

### `Lib.DiscreteSeries.Theta.JointHarmonicExists` (`src/Lib/DiscreteSeries/Theta/JointHarmonicExists.lean`)
- **Imports (3):** `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance`, `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.GLn.SchurModule.Nabla`
- **Declarations:** `20` theorems/lemmas, `3` definitions/inductives (`32` reachable kernel constants)
```lean
def Fischer.pDeg.{u_1} {ι : Type u_1} (j : ℤ) : Submodule ℂ (MvPolynomial ι ℂ) -- L18
def Fischer.pInD {ι : Type} (j : ℤ) (G : Submodule ℂ (MvPolynomial ι ℂ)) : Submodule ℂ (MvPolynomial ι ℂ) -- L22
inductive IsLayering.{u_1} {L : Type u_1} [Fintype L] {I : L → Type} [(t : L) → Fintype (I t)] {R C : Type} [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} {ι : Type} (T : FockDualPair ε ε' ι) (l ν : HCParam ε) (ρ : (t : L) → I t → R) (κ : (t : L) → I t → C) : Prop -- L106
theorem IsMatch.swap {R C ι : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} {T : FockDualPair ε ε' ι} {l' : HCParam ε'} {l : HCParam ε} : IsMatch T l l' → IsMatch T.swap l' l -- L10
theorem IsJointHarmonic.swap {R C ι : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} {T : FockDualPair ε ε' ι} {l' : HCParam ε'} {l : HCParam ε} {P : MvPolynomial ι ℂ} (h : IsJointHarmonic T l l' P) : IsJointHarmonic T.swap l' l P -- L11
theorem Fischer.oEpS {R C ι : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} {T : FockDualPair ε ε' ι} {a b : R} {P : MvPolynomial ι ℂ} (q : ε a = ε b) : (T.oscRows.E a b) P = T.polR P a b 1 - T.polR P b a (-1) + (if a = b then ↑(T.vacuumWeight (ε a)) else 0) • P -- L14
theorem Fischer.gMP.{u_1} {ι : Type u_1} {a : ι} {η : ι → ℤˣ} {i j : ℤ} {b : ι} {P : MvPolynomial ι ℂ} : P ∈ Fischer.pDeg j → j + ↑(η a) ≤ i + ↑(η b) → (glOp η a b) P ∈ Fischer.pDeg i -- L20
theorem Fischer.ezP {ι : Type} {N : Submodule ℂ (MvPolynomial ι ℂ)} {j : ℤ} {P : MvPolynomial ι ℂ} (h : P ∈ Fischer.pInD j N) : P ∈ N → P = 0 -- L23
-- ... (+15 additional declarations in src/Lib/DiscreteSeries/Theta/JointHarmonicExists.lean)
```

### `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence` (`src/Lib/DiscreteSeries/Theta/LocalThetaCorrespondence.lean`)
- **Imports (3):** `Lib.DiscreteSeries.Rigidity.KernelFixes`, `Lib.DiscreteSeries.Theta.JointHarmonicExists`, `Lib.Weil.Fock.OscillatorPair`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`6` reachable kernel constants)
```lean
theorem OscillatorPair.swap {R C I : Type} [Fintype R] [Fintype C] [Fintype I] {η : I → ℤˣ} {ε : R → ℤˣ} {ε' : C → ℤˣ} {T : FockDualPair ε ε' I} {π : ↥(USign ε) →* fockSpace η →L[ℂ] fockSpace η} {π' : ↥(USign ε') →* fockSpace η →L[ℂ] fockSpace η} (hp : OscillatorPair T π π') : OscillatorPair T.swap π' π -- L9
theorem OscillatorPair.re_inner_integratedRep_pos {R C I : Type} [Fintype R] [Fintype C] [Fintype I] {η : I → ℤˣ} {ε : R → ℤˣ} {ε' : C → ℤˣ} {l : HCParam ε} {l' : HCParam ε'} {Φ : MvPolynomial I ℂ} {T : FockDualPair ε ε' I} {π : ↥(USign ε) →* fockSpace η →L[ℂ] fockSpace η} {π' : ↥(USign ε') →* fockSpace η →L[ℂ] fockSpace η} (hp : OscillatorPair T π π') [Nonempty R] (hΦ : IsJointHarmonic T l l' Φ) : 0 < ((realInner ((polyVector η) Φ)) ((integratedRep π l.dsKerne... -- L11
theorem OscillatorPair.iDA {R C I : Type} [Fintype R] [Fintype C] [Fintype I] {η : I → ℤˣ} {ε : R → ℤˣ} {ε' : C → ℤˣ} {l : HCParam ε} {l' : HCParam ε'} {Φ : MvPolynomial I ℂ} {T : FockDualPair ε ε' I} {π : ↥(USign ε) →* fockSpace η →L[ℂ] fockSpace η} {π' : ↥(USign ε') →* fockSpace η →L[ℂ] fockSpace η} (hp : OscillatorPair T π π') [Nonempty R] (hΦ : IsJointHarmonic T l l' Φ) : IsDerivedAction π' (↑(integratedRep π l.dsKernel) ∘ₗ polyVector η) T.swap.oscRows -- L12
theorem OscillatorPair.integratedRep_fix {R C I : Type} [Fintype R] [Fintype C] [Fintype I] {η : I → ℤˣ} {ε : R → ℤˣ} {ε' : C → ℤˣ} {l : HCParam ε} {l' : HCParam ε'} {Φ : MvPolynomial I ℂ} {T : FockDualPair ε ε' I} {π : ↥(USign ε) →* fockSpace η →L[ℂ] fockSpace η} {π' : ↥(USign ε') →* fockSpace η →L[ℂ] fockSpace η} (hp : OscillatorPair T π π') [Nonempty R] (hΦ : IsJointHarmonic T l l' Φ) [Nonempty C] {f : ↥(USign ε') → ℂ} (hf : MeasureTheory.Integrable (fun g ↦... -- L18
theorem OscillatorPair.exists_bump_integratedRep_eq {R C I : Type} [Fintype R] [Fintype C] [Fintype I] {η : I → ℤˣ} {ε : R → ℤˣ} {ε' : C → ℤˣ} {l : HCParam ε} {l' : HCParam ε'} {Φ : MvPolynomial I ℂ} {T : FockDualPair ε ε' I} {π : ↥(USign ε) →* fockSpace η →L[ℂ] fockSpace η} {π' : ↥(USign ε') →* fockSpace η →L[ℂ] fockSpace η} (hp : OscillatorPair T π π') [Nonempty R] (hΦ : IsJointHarmonic T l l' Φ) [Nonempty C] (P : MvPolynomial I ℂ) : ∃ α, (integratedRep π l.d... -- L25
```

### `Lib.DiscreteSeries.Theta.OscillatorDefs` (`src/Lib/DiscreteSeries/Theta/OscillatorDefs.lean`)
- **Imports (1):** `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Declarations:** `8` theorems/lemmas, `23` definitions/inductives (`35` reachable kernel constants)
```lean
def pairSign {R C : Type} (σ : ℤˣ) (ε : R → ℤˣ) (ε' : C → ℤˣ) (i : R × C) : ℤˣ -- L7
inductive FockDualPair.{u_1} {R C : Type} (ε : R → ℤˣ) (ε' : C → ℤˣ) (ι : Sort u_1) : Sort (max 1 u_1) -- L8
def FockDualPair.varEquiv.{u_1} {R C : Type} {ε : R → ℤˣ} {ε' : C → ℤˣ} {ι : Sort u_1} (self : FockDualPair ε ε' ι) : R × C ≃ ι -- L8
def FockDualPair.σ.{u_1} {R C : Type} {ε : R → ℤˣ} {ε' : C → ℤˣ} {ι : Sort u_1} (self : FockDualPair ε ε' ι) : ℤˣ -- L8
theorem canonical_commutation {R : Type} (η : R → ℤˣ) (a b : R) (P : MvPolynomial R ℂ) : (raiseOp η a) ((raiseOp η b) P) = (raiseOp η b) ((raiseOp η a) P) ∧ (lowerOp η a) ((lowerOp η b) P) = (lowerOp η b) ((lowerOp η a) P) ∧ (lowerOp η a) ((raiseOp η b) P) = (raiseOp η b) ((lowerOp η a) P) + if a = b then P else 0 -- L6
theorem FockDualPair.sw2 {R C ι : Type} {ε : R → ℤˣ} {ε' : C → ℤˣ} (T : FockDualPair ε ε' ι) : T.swap.swap = T -- L14
theorem FockDualPair.swap_oscRows_E {R C ι : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} (T : FockDualPair ε ε' ι) (a b : C) : T.swap.oscRows.E a b = (if ε' a = ε' b then 1 else ↑↑T.σ) • -∑ r, lowerOp T.η (T.varEquiv (r, a)) * raiseOp T.η (T.varEquiv (r, b)) + if a = b then ↑T.γ' else 0 -- L36
theorem IsMatch.gap {R C ι : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} {T : FockDualPair ε ε' ι} {l : HCParam ε} {l' : HCParam ε'} (self : IsMatch T l l') : l.HasGap (500 * (↑(Fintype.card R) + ↑(Fintype.card C)) ^ 3) -- L40
-- ... (+23 additional declarations in src/Lib/DiscreteSeries/Theta/OscillatorDefs.lean)
```

## Lib.GLn

### `Lib.GLn.Branching.BranchingVector` (`src/Lib/GLn/Branching/BranchingVector.lean`)
- **Imports (4):** `Lib.Adelic.Witt.FrameAction`, `Lib.GLn.SchurModule.RationalRep`, `Lib.General.LinearAlgebra.ExpSurjective`, `Lib.General.LinearAlgebra.SubmersionZero`
- **Declarations:** `45` theorems/lemmas, `4` definitions/inductives (`54` reachable kernel constants)
```lean
def PolyRep.squarePart.{u_1} {Φ : Type} {R : Type u_1} {n : Φ → Type} [(τ : Φ) → Fintype (n τ)] (e : (τ : Φ) → n τ ≃ Fin (rankAt n τ)) (y : ((τ : Φ) × n τ) × ℕ → R) (τ : Φ) : Matrix (n τ) (n τ) R -- L57
def PolyRep.blockScalar.{u_1} {Φ : Type} {R : Type u_1} [CommRing R] {n n' : Φ → Type} (ι : (τ : Φ) → n τ ⊕ Unit ≃ n' τ) (g : (τ : Φ) → Matrix (n τ) (n τ) R) (s : Φ → R) (τ : Φ) : Matrix (n' τ) (n' τ) R -- L66
def weylNormSq {Φ : Type} [Fintype Φ] {n : Φ → Type} [(τ : Φ) → Fintype (n τ)] {κ : Φ → ℕ → ℕ} (ξ : WeylIndexFam n κ → ℂ) : ℝ -- L108
def SpansBranchingMaps {Φ : Type} [Fintype Φ] {n N : Φ → Type} [(τ : Φ) → Fintype (n τ)] [(τ : Φ) → Fintype (N τ)] (ι : (τ : Φ) → n τ ⊕ Unit ≃ N τ) {κ κ₀ : Φ → ℕ → ℕ} (e₀ e : Φ → ℤ) (A : Matrix (WeylIndexFam n κ₀) (WeylIndexFam N κ) ℂ) : Prop -- L197
theorem tableau_col_injective {Φ : Type} [Fintype Φ] {n : Φ → Type} {κ : Φ → ℕ → ℕ} [(τ : Φ) → Fintype (n τ)] (i : WeylIndexFam n κ) (τ : Φ) (h : Fin (rankAt n τ)) (j : Fin (κ τ ↑h)) : Function.Injective (↑(i τ) h j) -- L10
theorem sum_tableauWeight {Φ : Type} {n : Φ → Type} {κ : Φ → ℕ → ℕ} [(τ : Φ) → Fintype (n τ)] (i : WeylIndexFam n κ) (τ : Φ) : ∑ a, tableauWeight i τ a = ∑ h ∈ Finset.range (rankAt n τ), h * κ τ h -- L13
theorem sum_tableauWeight_le {Φ : Type} [Fintype Φ] {n : Φ → Type} {κ : Φ → ℕ → ℕ} [(τ : Φ) → Fintype (n τ)] (i : WeylIndexFam n κ) (τ : Φ) (A : Finset (n τ)) : ∑ x ∈ A, tableauWeight i τ x ≤ ∑ x ∈ Finset.range A.card, (diagramWeight (rankAt n) κ) (τ, x) ∧ (∑ x ∈ Finset.range A.card, (diagramWeight (rankAt n) κ) (τ, x) ≤ ∑ x ∈ A, tableauWeight i τ x → ∀ (h : Fin (rankAt n τ)) (j : Fin (κ τ ↑h)) (s : Fin ↑h), ↑h ≤ A.card → ↑(i τ) h j s ∈ A) -- L14
theorem PolyRep.eRS {Φ R : Type} [CommRing R] {n n' : Φ → Type} [(τ : Φ) → Fintype (n τ)] (z : (x : Φ) → Matrix (n' x) (n x) R) (y : ((τ : Φ) × n τ) × ℕ → R) (f : MatrixPoly ((τ : Φ) × n' τ) R) : (MvPolynomial.eval y) ((rowSubst z) f) = (MvPolynomial.eval fun x ↦ ∑ a, z x.1.fst x.1.snd a * y (⟨x.1.fst, a⟩, x.2)) f -- L19
-- ... (+41 additional declarations in src/Lib/GLn/Branching/BranchingVector.lean)
```

### `Lib.GLn.Dual.DualWeights` (`src/Lib/GLn/Dual/DualWeights.lean`)
- **Imports (2):** `Lib.Cohomology.Etale.TestRings`, `Lib.Weil.CompactLift.RallisFormula`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem exists_dual_pairing_of_isHCParam {E n : Type} [Field E] [CMType E] [Fintype n] {κ κ' : NumberField.InfinitePlace E → ℕ → ℕ} {e e' : NumberField.InfinitePlace E → ℤ} {l : NumberField.InfinitePlace E → n → ℤ} [Nonempty n] (h : IsHCParam κ e l) (h' : IsHCParam κ' e' (-l)) : ∃ A, (∀ (R : Type) [inst : Field R] [CharZero R] (g : NumberField.InfinitePlace E → GL n R) (v' : WeylIndexFam (fun x ↦ n) κ' → R) (v : WeylIndexFam (fun x ↦ n) κ → R), ((weylRep κ' e')... -- L4
```

### `Lib.GLn.SchurModule.Nabla` (`src/Lib/GLn/SchurModule/Nabla.lean`)
- **Imports (1):** `Lib.General.Algebra.ZerosCostDegree`
- **Declarations:** `14` theorems/lemmas, `0` definitions/inductives (`19` reachable kernel constants)
```lean
theorem mem_nabla {Φ m R : Type} {l : Φ × ℕ →₀ ℕ} [CommRing R] {c : m → Φ} {f : MatrixPoly m R} : f ∈ nabla R c l ↔ ∀ (S : Type) [inst : CommRing S] [inst_1 : Algebra R S] (b : Φ × ℕ × ℕ → S) (y : m × ℕ → S), (MvPolynomial.aeval (borelMul c b y)) f = (l.prod fun p k ↦ b (p.1, p.2, p.2) ^ k) * (MvPolynomial.aeval y) f -- L5
theorem minor_mem_nabla {Φ m R : Type} [CommRing R] {c : m → Φ} {h : ℕ} {τ : Φ} {I : Fin h → m} (hI : ∀ (s : Fin h), c (I s) = τ) : minor R I ∈ nabla R c (∑ i ∈ Finset.range h, fun₀ | (τ, i) => 1) -- L7
theorem rowSubst_mem_nabla {Φ R : Type} {l : Φ × ℕ →₀ ℕ} [CommRing R] {n n' : Φ → Type} [(τ : Φ) → Fintype (n τ)] (z : (τ : Φ) → Matrix (n' τ) (n τ) R) {f : MatrixPoly ((τ : Φ) × n' τ) R} (h : f ∈ nabla R Sigma.fst l) : (rowSubst z) f ∈ nabla R Sigma.fst l -- L9
theorem rowSubst_rowSubst {Φ R : Type} [CommRing R] {n n' n'' : Φ → Type} [(τ : Φ) → Fintype (n τ)] [(τ : Φ) → Fintype (n' τ)] (z : (τ : Φ) → Matrix (n' τ) (n τ) R) (z' : (x : Φ) → Matrix (n'' x) (n' x) R) (f : MatrixPoly ((τ : Φ) × n'' τ) R) : (rowSubst z) ((rowSubst z') f) = (rowSubst fun τ ↦ z' τ * z τ) f -- L10
theorem rowSubst_one {Φ R : Type} [CommRing R] {n : Φ → Type} [(τ : Φ) → Fintype (n τ)] (f : MatrixPoly (Sigma n) R) : (rowSubst fun x ↦ 1) f = f -- L11
theorem fPC {σ R : Type} [CommRing R] (p q : MvPolynomial σ R) : ((fockPairing R) p) q = ((fockPairing R) q) p -- L12
-- ... (+8 additional declarations in src/Lib/GLn/SchurModule/Nabla.lean)
```

### `Lib.GLn.SchurModule.RationalRep` (`src/Lib/GLn/SchurModule/RationalRep.lean`)
- **Imports (1):** `Lib.GLn.SchurModule.Nabla`
- **Declarations:** `30` theorems/lemmas, `4` definitions/inductives (`38` reachable kernel constants)
```lean
def PolyRep.cWt {Φ J : Type} [Fintype J] (τ : J → Φ) (h : J → ℕ) : Φ × ℕ →₀ ℕ -- L18
def PolyRep.CTab {Φ J m : Type} (c : m → Φ) (τ : J → Φ) (h : J → ℕ) : Type -- L19
def PolyRep.mPrd {Φ J m : Type} [Fintype J] {c : m → Φ} {τ : J → Φ} {h : J → ℕ} (S : Type) [CommRing S] (I : PolyRep.CTab c τ h) : MatrixPoly m S -- L21
def weylRep {Φ R : Type} [CommRing R] [Fintype Φ] {n : Φ → Type} [(τ : Φ) → Fintype (n τ)] (κ : Φ → ℕ → ℕ) (e : Φ → ℤ) : ((τ : Φ) → GL (n τ) R) →* Matrix (WeylIndexFam n κ) (WeylIndexFam n κ) R -- L147
theorem PolyRep.dWcW {Φ : Type} [Fintype Φ] (N : Φ → ℕ) (κ : Φ → ℕ → ℕ) : diagramWeight N κ = PolyRep.cWt (fun x ↦ x.fst) fun x ↦ ↑x.snd.fst -- L23
theorem PolyRep.mPN {Φ J m R : Type} [CommRing R] [Fintype J] {c : m → Φ} {τ : J → Φ} {h : J → ℕ} (I : PolyRep.CTab c τ h) : PolyRep.mPrd R I ∈ nabla R c (PolyRep.cWt τ h) -- L24
theorem PolyRep.exMB {Φ J m : Type} [Fintype m] [Fintype J] (c : m → Φ) (τ : J → Φ) (h : J → ℕ) : ∃ ι x I, (∀ (R : Type) [inst : CommRing R], (LinearIndependent R fun i ↦ PolyRep.mPrd R (I i)) ∧ nabla R c (PolyRep.cWt τ h) ≤ Submodule.span R (Set.range fun i ↦ PolyRep.mPrd R (I i))) ∧ ∀ [Subsingleton Φ] (t : Φ) (N : ℕ) (e : Fin N ≃ m) (x_1 : m → ℂ), (∑ i, ∏ j, ∏ s, x_1 ↑(I i j s)) * PolyRep.alternant (x_1 ∘ ⇑e) 0 = PolyRep.alternant (x_1 ∘ ⇑e) fun x ↦ (PolyRep.... -- L70
theorem prod_tableauPoly_mem_nabla {Φ R : Type} [CommRing R] [Fintype Φ] {n' : Φ → Type} {κ : Φ → ℕ → ℕ} {M : Φ → ℕ} {T : (τ : Φ) → Tableau (n' τ) (M τ) (κ τ)} : ∏ τ, tableauPoly R (Sigma.mk τ) (T τ) ∈ nabla R Sigma.fst (diagramWeight M κ) -- L95
-- ... (+26 additional declarations in src/Lib/GLn/SchurModule/RationalRep.lean)
```

### `Lib.GLn.SchurModule.SchurOrthogonality` (`src/Lib/GLn/SchurModule/SchurOrthogonality.lean`)
- **Imports (3):** `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence`, `Lib.GLn.SchurModule.WeightRepBasic`, `Lib.Weil.Construction.DataProduct`
- **Declarations:** `11` theorems/lemmas, `2` definitions/inductives (`17` reachable kernel constants)
```lean
def algFormCoeff {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} (s : n → ℤˣ) (L : (WeylIndex n κ → ℂ) →ₗ[ℂ] ℂ) : SubmoduleElem (AlgForm n κ e) →ₗ[ℂ] G E s → ℂ -- L6
def ofAlgForm {E n : Type} [Field E] [CMType E] [Fintype n] (l : NumberField.InfinitePlace E → n → ℤ) {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} (s : n → ℤˣ) : SubmoduleElem (AlgForm n κ e) →ₗ[ℂ] G E s → ℂ -- L7
theorem continuous_schur {Φ : Type} {n : Φ → Type} {κ : Φ → ℕ → ℕ} {R : Type} [Fintype Φ] [(τ : Φ) → Fintype (n τ)] [CommRing R] [TopologicalSpace R] [IsTopologicalRing R] : Continuous (schur κ) -- L4
theorem algFormCoeff_apply {E n : Type} [Field E] [CMType E] [Fintype n] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} (s : n → ℤˣ) (L : (WeylIndex n κ → ℂ) →ₗ[ℂ] ℂ) (c : SubmoduleElem (AlgForm n κ e)) (i : G E s) : (algFormCoeff s L) c i = L (((conjWeylRep κ e) i.1⁻¹) (↑c i.2)) -- L6
theorem Space.IsStd.std_induction {E n : Type} [Field E] [CMType E] [Fintype n] {p : (x : n → ℤˣ) → (V : Space E n x) → V.IsStd → Prop} (h : p 1 (stdSpace E n) ⋯) {s : n → ℤˣ} {V : Space E n s} (i : V.IsStd) : p s V i -- L9
theorem star_highestVector {Φ n : Type} [Fintype Φ] [Fintype n] {κ : Φ → ℕ → ℕ} {l : Φ → n → ℤ} : star (highestVector κ l) = highestVector κ l -- L13
theorem conj_gramForm {Φ n : Type} [Fintype Φ] [Fintype n] {κ : Φ → ℕ → ℕ} (ξ η : WeylIndex n κ → ℂ) : (starRingEnd ℂ) ((gramForm ξ) η) = (gramForm η) ξ -- L15
theorem exists_equiv_decrPosition {n : Type} [Fintype n] {l : n → ℤ} (h : Function.Injective l) : ∃ e, ∀ (a : n), decrPosition l a = ↑(e a) ∧ decrPosition (-l) a = ↑(e a).rev -- L16
-- ... (+5 additional declarations in src/Lib/GLn/SchurModule/SchurOrthogonality.lean)
```

### `Lib.GLn.SchurModule.WeightRepBasic` (`src/Lib/GLn/SchurModule/WeightRepBasic.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.Adelic.CuspForms.DeltaForms`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Declarations:** `10` theorems/lemmas, `12` definitions/inductives (`22` reachable kernel constants)
```lean
def conjWeylMatrix {Φ n : Type} [Fintype Φ] [Fintype n] (κ : Φ → ℕ → ℕ) (e : Φ → ℤ) {s : n → ℤˣ} : (Φ → ↥(USign s)) →* Matrix (WeylIndexFam (fun x ↦ n) κ) (WeylIndexFam (fun x ↦ n) κ) ℂ -- L7
def conjWeylRep {Φ n : Type} [Fintype Φ] [Fintype n] (κ : Φ → ℕ → ℕ) (e : Φ → ℤ) {s : n → ℤˣ} : Representation ℂ (Φ → ↥(USign s)) (WeylIndex n κ → ℂ) -- L8
def decrPosition {n : Type} [Fintype n] (l : n → ℤ) (i : n) : ℕ -- L9
def highestVector {Φ n : Type} [Fintype Φ] [Fintype n] (κ : Φ → ℕ → ℕ) (l : Φ → n → ℤ) : WeylIndex n κ → ℂ -- L10
theorem gramForm_apply {Φ n : Type} [Fintype Φ] [Fintype n] {κ : Φ → ℕ → ℕ} (ξ η : WeylIndex n κ → ℂ) : (gramForm ξ) η = star ξ ⬝ᵥ weylGramOver.mulVec η -- L15
theorem nablaBasis_eq_one {Φ n : Type} [Fintype Φ] [Fintype n] {R : Type} [CommRing R] {κ : Φ → ℕ → ℕ} (hκ : ∀ (τ : Φ) (k : ℕ), k ≠ Fintype.card n → κ τ k = 0) (j : WeylIndexFam (fun x ↦ n) κ) : nablaBasis R (fun x ↦ n) κ j = 1 -- L17
theorem schur_eq_one {Φ n : Type} [Fintype Φ] [Fintype n] {R : Type} [CommRing R] {κ : Φ → ℕ → ℕ} (hκ : ∀ (τ : Φ) (k : ℕ), k ≠ Fintype.card n → κ τ k = 0) (z : Φ → Matrix n n R) : schur κ z = 1 -- L18
theorem Space.weightRep_apply {E n : Type} [Field E] [CMType E] [Fintype n] (κ : NumberField.InfinitePlace E → ℕ → ℕ) (e : NumberField.InfinitePlace E → ℤ) {s : n → ℤˣ} (V : Space E n s) (x : ↥(U V.J)) : (Space.weightRep κ e V) x = (conjWeylRep κ e) (V.ratEmbed x).1 -- L21
-- ... (+14 additional declarations in src/Lib/GLn/SchurModule/WeightRepBasic.lean)
```

## Lib.GaloisRep

### `Lib.GaloisRep.BaseChange.BaseChangeEigenchar` (`src/Lib/GaloisRep/BaseChange/BaseChangeEigenchar.lean`)
- **Imports (3):** `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.BaseChange.ParahoricColumns`, `Lib.GaloisRep.BaseChange.WeilDataExtension`
- **Declarations:** `5` theorems/lemmas, `2` definitions/inductives (`22` reachable kernel constants)
```lean
def IsWeakBaseChange {E E' n : Type} [Field E] [CMType E] [Field E'] [Algebra E E'] [CMOver E E'] [Fintype n] (μ : (𝔸f E)ˣ →* ℂˣ) {M M' : Type} (Z : Set (FinPlace E)) (f : Gf E n → M → ℂ) (f' : Gf E' n → M' → ℂ) : Prop -- L44
def IsLocalMatching.{u_1, u_2, u_3, u_4} {E₁ E'' : Type} {n' : Type u_1} [Field E₁] [CMType E₁] [Field E''] [Algebra E₁ E''] [CMOver E₁ E''] [Fintype n'] (μ : (𝔸f E₁)ˣ →* ℂˣ) (Z : Set (FinPlace E₁)) {G : Type u_2} {G' : Type u_3} {J : Type u_4} [Group G] [Group G'] (a : G →* Gf E₁ n') (a' : G' →* Gf E'' n') (L : Subgroup G) (L' : Subgroup G') (P : Set J) (F : J → G → ℂ) (F' : J → G' → ℂ) : Prop -- L45
theorem tTI {E E' n : Type} [Field E] [CMType E] [Field E'] [Algebra E E'] {μ : (𝔸f E)ˣ →* ℂˣ} [CMOver E E'] [Fintype n] {σ : Gal(E'/E)} (hσ : σ ≠ 1) [IsStep E' μ] (κ : Weight E) {K L : Subgroup (Gf E' n)} (hK : K ≤ Kf E' n) (hL : L ≤ K) (oL : L.IsOpen) (σL : Subgroup.comap (galoisGf σ) L = L) (coh : ∀ s ∈ K, twistedNorm (⇑(galoisGf σ)) (Module.finrank E E') s = 1 → ∃ t ∈ K, (galoisGf σ) t = s⁻¹ * t) : ∃ c, c ≠ 0 ∧ ∃ t, (∀ (g : Gf E' n) (ψ : ↥((stdSpace E' n).f... -- L9
theorem isLocalMatching_empty.{u_1} {E E' : Type} [Field E] [CMType E] [Field E'] [Algebra E E'] {μ : (𝔸f E)ˣ →* ℂˣ} [CMOver E E'] {n' : Type u_1} [Fintype n'] [hμ : IsStep E' μ] : IsLocalMatching μ ∅ 1 1 ⊤ ⊤ {()} 1 1 -- L47
theorem exists_isWeakBaseChange_of_matching.{u_1, u_2} {E E' n : Type} [Field E] [CMType E] [Field E'] [Algebra E E'] [CMOver E E'] [Fintype n] {μ : (𝔸f E)ˣ →* ℂˣ} [hμ : IsStep E' μ] [StablyUnram E'] {κ : Weight E} (f : ↥((stdSpace E n).forms κ)) {Z : Set (FinPlace E)} {G : Type u_1} {G' : Type u_2} [Group G] [Group G'] {a : G →* Gf E n} {a' : G' →* Gf E' n} {L : Subgroup G} {L' : Subgroup G'} {ι J : Type} {P : Set J} {F : J → G → ℂ} {F' : J → G' → ℂ} (hM : IsL... -- L48
theorem iLMp.{u_1} {E E' : Type} [Field E] [CMType E] [Field E'] [Algebra E E'] {μ : (𝔸f E)ˣ →* ℂˣ} [CMOver E E'] {n' : Type u_1} [Fintype n'] [hμ : IsStep E' μ] {u : FinPlace E'} {hw : (FinPlace.below E u).IsSplit} (hu : u.IsSplit) (h : ∀ (u' : FinPlace E'), FinPlace.below E u' = FinPlace.below E u ↔ u' = u) (hD : ∀ (x : (LocField (FinPlace.below E u))ˣ), μ ((locIdele (FinPlace.below E u)) x) = 1) : IsLocalMatching μ {FinPlace.below E u} (embedAtSplit hw) (emb... -- L86
theorem exists_baseChange_isIwahoriEigen {E E' : Type} [Field E] [CMType E] [Field E'] [Algebra E E'] {μ : (𝔸f E)ˣ →* ℂˣ} [CMOver E E'] [hμ : IsStep E' μ] {u : FinPlace E'} {hw : (FinPlace.below E u).IsSplit} (hu : u.IsSplit) (h : ∀ (u' : FinPlace E'), FinPlace.below E u' = FinPlace.below E u ↔ u' = u) (hD : ∀ (x : (LocField (FinPlace.below E u))ˣ), μ ((locIdele (FinPlace.below E u)) x) = 1) {m : Type} [Fintype m] [StablyUnram E'] {κ : Weight E} {f : ↑(localFor... -- L112
```

### `Lib.GaloisRep.BaseChange.BaseChangeLevel` (`src/Lib/GaloisRep/BaseChange/BaseChangeLevel.lean`)
- **Imports (4):** `Lib.Adelic.CuspForms.SmoothFormPairing`, `Lib.GLn.SchurModule.SchurOrthogonality`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`, `Lib.LocalGL.Iwahori.SortedExponents`
- **Declarations:** `20` theorems/lemmas, `7` definitions/inductives (`42` reachable kernel constants)
```lean
def s08_v8 {E n : Type} [Field E] [CMType E] [Fintype n] {w : FinPlace E} (hw : star w ≠ w) (H : OpenSubgroup (Gf E n)) : OpenSubgroup (Gf E n) -- L23
def embedAtSplit.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {w : FinPlace E} (hw : star w ≠ w) : GL (Fin (Fintype.card n)) (LocField w) →* Gf E n -- L30
def localFormRep {E n : Type} [Field E] [CMType E] [Fintype n] (V : Space E n 1) (κ : Weight E) {w : FinPlace E} (hw : star w ≠ w) : Rep.{0, 0, 0} ℂ (GL (Fin (Fintype.card n)) (LocField w)) -- L31
def IsLocalRetraction.{u_1, u_2, u_3} {E : Type u_1} {n : Type u_2} {A : Type u_3} [Field E] [CMType E] [Fintype n] [Group A] (a : A →* Gf E n) (r : Gf E n →* A) (S : Set (FinPlace E)) : Prop -- L51
theorem Space.exists_isUnitary_formTranslation {E n : Type} [Field E] [Fintype n] [CMType E] (V : Space E n 1) (κ : Weight E) : ∃ B, IsUnitary (V.formTranslation κ) B -- L9
theorem Space.finite_formTranslation_levelSpace {E n : Type} [Field E] [Fintype n] [CMType E] (V : Space E n 1) (κ : Weight E) {K : Subgroup (Gf E n)} (hK : K.IsOpen) (χ : ↥K →* ℂ := 1) : Module.Finite ℂ (SubmoduleElem (levelSpace (V.formTranslation κ) K χ)) -- L10
theorem exists_inf_trivialOn_le {E n : Type} [Field E] [CMType E] [Fintype n] {H : Subgroup (Gf E n)} (hH : H.IsOpen) : ∃ S, (∀ (w : FinPlace E), maxCompactAt n w ≤ H → w ∉ S ∧ star w ∉ S) ∧ Kf E n ⊓ Gf.trivialOn n ↑S ≤ H -- L15
theorem hasHeckePolyAt_iff {E n : Type} [Field E] [CMType E] [Fintype n] {V : Space E n 1} {κ : Weight E} {f : ↥(V.forms κ)} {w : FinPlace E} (hw : star w ≠ w) {P : Polynomial ℂ} : HasHeckePolyAt (↑f) w hw P ↔ f ∈ sphericalAt (V.formTranslation κ) w ∧ ∃ t, P = heckePoly w.q (Fintype.card n) t ∧ ∀ (j : ℕ), (heckeSplit (V.formTranslation κ) hw j) f = t j • f -- L20
-- ... (+19 additional declarations in src/Lib/GaloisRep/BaseChange/BaseChangeLevel.lean)
```

### `Lib.GaloisRep.BaseChange.BaseChangePlaces` (`src/Lib/GaloisRep/BaseChange/BaseChangePlaces.lean`)
- **Imports (2):** `Lib.ClassField.Places.AdeleNorm`, `Lib.GaloisRep.BaseChange.OrbitClassSum`
- **Declarations:** `25` theorems/lemmas, `9` definitions/inductives (`38` reachable kernel constants)
```lean
inductive IsStep {E : Type} (E' : Type) [Field E] [NumberField E] [NumberField.IsCMField E] [Field E'] [Algebra E E'] (μ : outParam ((𝔸f E)ˣ →* ℂˣ)) : Prop -- L22
def CMOver.toCMType.{u_2, u_3} (K : Type u_2) {L : Type u_3} {inst✝ : Field K} {inst✝¹ : Field L} {inst✝² : Algebra K L} {inst✝³ : PlaceEmbedding K} [self : CMOver K L] : CMType L -- L27
inductive CMOver.{u_2, u_3} (K : Type u_2) (L : Type u_3) [Field K] [Field L] [Algebra K L] [PlaceEmbedding K] : Type u_3 -- L27
def normKer {E : Type} (E' : Type) [Field E] [NumberField E] [Field E'] [NumberField E'] [Algebra E E'] (μ : outParam ((𝔸f E)ˣ →* ℂˣ)) : Subgroup (𝔸f E')ˣ -- L29
theorem s08_z7.{u_1, u_2} (E : Type u_1) {L : Type u_2} [Field E] [NumberField.IsTotallyComplex E] [Field L] [Algebra E L] [NumberField L] (H : ∀ (x : L), ∃ y, ∀ (φ : L →+* ℂ), φ y = star (φ x)) : NumberField.IsCMField L -- L4
theorem adjoinRoot_cm_presentation.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {P : Polynomial E} [h : Fact (Irreducible P)] (hm : P.Monic) (ν : ℚ) (hν : ∀ (σ : E →+* ℂ), ∀ r ∈ (Polynomial.map σ P).roots, r * star r = ↑ν) {ε : Polynomial (𝔸f E) →ₐ[𝔸f E] 𝔸f (AdjoinRoot P)} (hε : ε = Polynomial.aeval ((algebraMap (AdjoinRoot P) (𝔸f (AdjoinRoot P))) (AdjoinRoot.root P))) {j : E →+* 𝔸f E} (hj : j = algebraMap E (𝔸f E)) : ∃ (x : NumberFi... -- L11
theorem IsStep.toNumberField (E : Type) {E' : Type} {inst✝ : Field E} {inst✝¹ : NumberField E} {inst✝² : NumberField.IsCMField E} {inst✝³ : Field E'} {inst✝⁴ : Algebra E E'} {μ : outParam ((𝔸f E)ˣ →* ℂˣ)} [self : IsStep E' μ] : NumberField E' -- L22
theorem IsStep.toIsCMField {E E' : Type} {inst✝ : Field E} {inst✝¹ : NumberField E} {inst✝² : NumberField.IsCMField E} {inst✝³ : Field E'} {inst✝⁴ : Algebra E E'} {μ : outParam ((𝔸f E)ˣ →* ℂˣ)} [self : IsStep E' μ] : NumberField.IsCMField E' -- L22
-- ... (+26 additional declarations in src/Lib/GaloisRep/BaseChange/BaseChangePlaces.lean)
```

### `Lib.GaloisRep.BaseChange.OrbitClassSum` (`src/Lib/GaloisRep/BaseChange/OrbitClassSum.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.Adelic.Hecke.ClassMean`, `Lib.GaloisRep.Hilbert90.UnitaryHilbert90`
- **Declarations:** `3` theorems/lemmas, `4` definitions/inductives (`8` reachable kernel constants)
```lean
def IsRootQuotient.{u_1, u_2} {R : Type u_1} {n : Type u_2} [CommRing R] [Fintype n] [StarRing R] (γ : ↥(U 1)) (z : Polynomial R) (a : Matrix n n R) : Prop -- L8
def IsNormRoot.{u_1, u_2} {R : Type u_1} (n : Type u_2) [CommRing R] [Fintype n] (σ : R →+* R) [StarRing R] (q : ℕ) (u : R) (D : Subgroup Rˣ) (P z : Polynomial R) : Prop -- L10
def IsMatchingPair.{u_1, u_2, u_3} {R : Type u_1} {n : Type u_2} {A : Type u_3} [CommRing R] [Fintype n] {σ : R →+* R} [StarRing R] (h : ∀ (x : R), σ (star x) = star (σ x)) (q : ℕ) (u : R) (D : Subgroup Rˣ) (j : A → ↥(U 1)) (K : Subgroup ↥(U 1)) (f : A → ℂ) (φ : ↥(U 1) → ℂ) : Prop -- L12
def CocyclesSplit.{u_1, u_2} {R : Type u_1} {n : Type u_2} [CommRing R] [Fintype n] [StarRing R] (q : ℕ) (u : R) (K : Subgroup ↥(U 1)) (τ : ↥(U 1) → ↥(U 1)) : Prop -- L13
theorem s08_y6.{u_1} {O R n : Type} [CommRing O] [CommRing R] [Algebra O R] [StarRing O] {τ : O →+* O} {p : ℕ} {m c : O} (u : O) (hO : IsProfiniteRing O) (he : IsTameAtLevel τ p 0) (hc : τ c = c) (uc : IsUnit (c - star c)) (sM : star m = m) (t : IsTameAtLevel τ p m) (hτ : ∀ (x : O), τ (star x) = star (τ x)) [Fintype n] [StarRing R] : StarModule O R → ∀ (ic : IsIntegrallyClosedIn O R) {σ : R →+* R} (hσ : ∀ (x : R), σ (star x) = star (σ x)) {v : R} {M : O} {L : S... -- L16
theorem exists_isUnit_sub_star.{u_1} {E : Type u_1} [Field E] [NumberField E] [h : NumberField.IsCMField E] : ∃ z, IsUnit (z - star z) -- L51
theorem classSum_card_orbit.{u_1, u_2, u_3} (G : Type u_1) (H : Type u_2) {X : Type u_3} [Group G] [Group H] [MulAction G X] [TopologicalSpace G] [TopologicalSpace H] {Γ K : Subgroup G} {Δ L : Subgroup H} [HasFiniteType Γ K] [HasFiniteType Δ L] (e : X) (ι : H →* G) {f : G → ℝ} (S : G → Set X) (hι : Function.Injective ⇑ι) (he : MulAction.stabilizer G e = ι.range) (hΔ : Δ = Subgroup.comap ι Γ) (hL : L = Subgroup.comap ι K) (hf : ∀ (g : G), ↑(S g).ncard = f g) (hS... -- L55
```

### `Lib.GaloisRep.BaseChange.ParahoricColumns` (`src/Lib/GaloisRep/BaseChange/ParahoricColumns.lean`)
- **Imports (1):** `Lib.LocalGL.Iwahori.HeckeCounts`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`6` reachable kernel constants)
```lean
theorem exists_coboundary_proIwahori.{u_1} {F : Type u_1} [Field F] [Valued F (WithZero (Multiplicative ℤ))] {σ : F →+* F} (hv : ∀ (x : F), Valued.v (σ x) = Valued.v x) {N p : ℕ} (hσ : σ ^ p = 1) {c : F} (vc : Valued.v c ≤ 1) (hc : ∑ i ∈ Finset.range p, (σ ^ i) c = 1) {s : GL (Fin N) F} (hs : s ∈ proIwahori) (e : twistedNorm (⇑(Matrix.GeneralLinearGroup.map σ)) p s = 1) : ∃ t ∈ proIwahori, s * (Matrix.GeneralLinearGroup.map σ) t = t -- L11
theorem proIwahori_doubleCoset_match.{u_1, u_2} {F : Type u_1} [Field F] [Valued F (WithZero (Multiplicative ℤ))] {σ : F →+* F} (hv : ∀ (x : F), Valued.v (σ x) = Valued.v x) {N p : ℕ} {F' : Type u_2} [Field F'] [Valued F' (WithZero (Multiplicative ℤ))] [CompactSpace ↥(Valued.integer F')] [CompactSpace ↥(Valued.integer F)] (hσ : σ ^ p = 1) (hp : 0 < p) (cont : Continuous ⇑σ) {ι : F' →+* F} (fix : ∀ (x : F), σ x = x → x ∈ ι.range) (he : (Valuation.comap ι Valued.... -- L14
theorem exists_line_orbit_sums.{u_1, u_2} {F : Type u_2} [Field F] [Valued F (WithZero (Multiplicative ℤ))] {N : ℕ} {m : Fin N} [CompactSpace ↥(Valued.integer F)] {ρ : Rep.{u_1, 0, u_2} ℂ (GL (Fin N) F)} [IsSmoothRep ρ.ρ] {x : ↑ρ} {φ : ↑ρ →ₗ[ℂ] ℂ} (hx : ∀ p ∈ blockParahoric (min ↑m), (∀ (r : Fin N), r ≠ m → Valued.v (↑p r m) < 1) → (ρ.ρ p) x = x) (hφ : ∀ k ∈ blockParahoric (min N), ∀ (z : ↑ρ), φ ((ρ.ρ k) z) = φ z) : have q := ↑(Nat.card (Valued.ResidueField F))... -- L48
```

### `Lib.GaloisRep.BaseChange.WeilDataExtension` (`src/Lib/GaloisRep/BaseChange/WeilDataExtension.lean`)
- **Imports (3):** `Lib.Adelic.Landherr.Landherr`, `Lib.ClassField.Global.Avatars`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`
- **Declarations:** `12` theorems/lemmas, `0` definitions/inductives (`21` reachable kernel constants)
```lean
theorem IsStep.q3 {E E' L : Type} [Field L] [NumberField L] [NumberField.IsCMField L] [Field E] [Field E'] [Algebra E L] [NumberField E] [NumberField.IsCMField E] [Algebra E E'] [Algebra E' L] [IsScalarTower E E' L] {μ : (𝔸f E)ˣ →* ℂˣ} (hμ : IsStep E' μ) {g : Gal(L/E)} {x : L} (hx : g x = x) (hL : E'[x] = ⊤) (u : (𝔸f L)ˣ) (hu : u ∈ normKer L μ) (hN : have N := (fun x ↦ ↑u * (adeleMap ↑g) x)^[orderOf g] 1; N = x • star N) : ∃ z c, IsUnit c ∧ IsSelfAdjoint (star ... -- L8
theorem galois_descent_prime {E E' : Type} [Field E] [NumberField E] [Field E'] [NumberField E'] [Algebra E E'] [IsGalois E E'] {σ : Gal(E'/E)} (hσ : σ ≠ 1) [Fact (Nat.Prime (Module.finrank E E'))] ⦃x : E'⦄ (h : σ x = x) : x ∈ (algebraMap E E').range -- L35
theorem adeleMap_galois_descent {E E' : Type} [Field E] [NumberField E] [Field E'] [NumberField E'] [Algebra E E'] [IsGalois E E'] {σ : Gal(E'/E)} (hσ : σ ≠ 1) [Fact (Nat.Prime (Module.finrank E E'))] ⦃x : 𝔸f E'⦄ (h : (adeleMap ↑σ) x = x) : x ∈ (finAdeleIncl E E').range -- L36
theorem U.hasse_principle_coboundary {E' n : Type} [Field E'] [NumberField E'] [Fintype n] [NumberField.IsCMField E'] {E : Type} [Field E] [CMType E] [Algebra E E'] [IsGalois E E'] {σ : Gal(E'/E)} (hσ : σ ≠ 1) [Fact (Nat.Prime (Module.finrank E E'))] [StablyUnram E] {s : ↥(U 1)} (u : Gf E' n) (hs : (U.map (algebraMap E' (𝔸f E')) ⋯ ⋯) s = u * ((galoisGf σ) u)⁻¹) (hN : twistedNorm (⇑(U.mapEnd ⋯)) (Module.finrank E E') s = 1) : ∃ g, (U.mapEnd ⋯) g = s⁻¹ * g -- L39
theorem U.isRootQuotient_conj.{u_1, u_2} {R : Type u_1} {n : Type u_2} [CommRing R] [StarRing R] [Fintype n] {γ γ' a c : ↥(U 1)} {z : Polynomial R} (h : γ * c = c * γ') : IsRootQuotient γ' z ↑↑a → IsRootQuotient γ z ↑↑(c * a * c⁻¹) -- L52
theorem U.isRootQuotient_map.{u_1, u_2, u_3} {R : Type u_1} {S : Type u_2} {n : Type u_3} [CommRing R] [StarRing R] [Fintype n] {γ a : ↥(U 1)} {z : Polynomial R} [CommRing S] [StarRing S] {f : R →+* S} (hf : ∀ (x : R), f (star x) = star (f x)) (h : IsRootQuotient γ z ↑↑a) : IsRootQuotient ((U.map f hf ⋯) γ) (Polynomial.map f z) ↑↑((U.map f hf ⋯) a) -- L53
-- ... (+6 additional declarations in src/Lib/GaloisRep/BaseChange/WeilDataExtension.lean)
```

### `Lib.GaloisRep.EvenRank.ThetaLift` (`src/Lib/GaloisRep/EvenRank/ThetaLift.lean`)
- **Imports (3):** `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.BaseChange.ParahoricColumns`, `Lib.Weil.CompactLift.RallisFormula`
- **Declarations:** `4` theorems/lemmas, `2` definitions/inductives (`16` reachable kernel constants)
```lean
def parahoricEigenspace.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {w : FinPlace E} {N : ℕ} (ρ : Rep.{u_2, 0, u_1} ℂ (GL (Fin N) (LocField w))) (f : ℕ → ℕ) (c : GL (Fin N) (LocField w) → ℂ) : Submodule ℂ ↑ρ -- L10
def HasRootString (P e : Polynomial ℂ) (q d : ℂ) (t : ℕ) : Prop -- L55
theorem heckeCoset_mem_parahoricEigenspace.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {w : FinPlace E} {N : ℕ} [NeZero N] (ρ : Rep.{u_2, 0, u_1} ℂ (GL (Fin N) (LocField w))) [IsSmoothRep ρ.ρ] {ϖ : (LocField w)ˣ} (hϖ : Valued.v ↑ϖ = WithZero.exp (-1)) {χ : LocField w → ℂ} : have t := diagGL (Pi.mulSingle 0 ϖ); parahoricEigenspace ρ (min 1) (χ ∘ fun x ↦ ↑x 0 0) ∈ (heckeCoset ρ.ρ proIwahori t).invtSubmodule -- L11
theorem chain_lemma.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {w : FinPlace E} {N : ℕ} [NeZero N] {ρ : Rep.{u_2, 0, u_1} ℂ (GL (Fin N) (LocField w))} [IsSmoothRep ρ.ρ] {B : ↑ρ →ₗ⋆[ℂ] ↑ρ →ₗ[ℂ] ℂ} {x : ↑ρ} {P : Polynomial ℂ} {t : ℕ → ℂ} (hB : IsUnitary ρ.ρ B) (hx : x ∈ levelSpace ρ.ρ (Kw (Fin N) w)) (h0 : x ≠ 0) (e : P = heckePoly w.q N t) (ht : ∀ (j : ℕ), (heckeGL ρ.ρ j) x = t j • x) {ϖ : (LocField w)ˣ} (hϖ : Valued.v ↑ϖ = WithZero.exp (-1)) : (∀ (c : ... -- L58
theorem isRoot_string_of_norm.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {w : FinPlace E} {N : ℕ} [NeZero N] {ρ : Rep.{u_2, 0, u_1} ℂ (GL (Fin N) (LocField w))} [IsSmoothRep ρ.ρ] {B : ↑ρ →ₗ⋆[ℂ] ↑ρ →ₗ[ℂ] ℂ} {x : ↑ρ} {P : Polynomial ℂ} {t : ℕ → ℂ} (hB : IsUnitary ρ.ρ B) (hx : x ∈ levelSpace ρ.ρ (Kw (Fin N) w)) (h0 : x ≠ 0) (e : P = heckePoly w.q N t) (ht : ∀ (j : ℕ), (heckeGL ρ.ρ j) x = t j • x) {c : ℂ} {k : ℕ} (hc : P.IsRoot c) (h : ‖c‖ ^ 2 * ↑w.q ^ k =... -- L114
theorem j2 {E n : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Nonempty n] {κ κ' : NumberField.InfinitePlace E → ℕ → ℕ} {e : NumberField.InfinitePlace E → ℤ} {s : ℕ} {c : NumberField.InfinitePlace E → ℤ} {b : AutChar E} (hb : b.HasWeight c 1) (hc : c ≤ e) (hκ : κ' = fun v h ↦ if h < Fintype.card n then κ v h else if h = Fintype.card n then (e v - c v).toNat else 0) (f : SubmoduleElem (AlgForm n κ e)) (h₀ : ↑f ≠ 0) (hs : Fintype.card n < s) : ∃ F ∈ (stdS... -- L132
```

### `Lib.GaloisRep.Hilbert90.TameDescent` (`src/Lib/GaloisRep/Hilbert90/TameDescent.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Declarations:** `17` theorems/lemmas, `0` definitions/inductives (`25` reachable kernel constants)
```lean
theorem fixed_sum.{u_1} {p : ℕ} {M : Type u_1} [AddCommMonoid M] (τ : M →+ M) (a : ℕ → M) (hp : a p = a 0) (ha : ∀ (i : ℕ), a (i + 1) = τ (a i) := by simp [↓iterate_succ']) : τ ((Finset.range p).sum a) = (Finset.range p).sum a -- L6
theorem s08_j3.{u_1} {p : ℕ} {M : Type u_1} [CommMonoid M] (τ : M →* M) (a : ℕ → M) (hp : a p = a 0) (ha : ∀ (i : ℕ), a (i + 1) = τ (a i) := by simp [↓iterate_succ']) : τ ((Finset.range p).prod a) = (Finset.range p).prod a -- L6
theorem iterate_mul_apply.{u_1} {R : Type u_1} [CommRing R] {σ : R →+* R} {p : ℕ} {m : R} (x : R) : (fun x ↦ m * σ x)^[p] x = (∏ x ∈ Finset.range p, (σ ^ x) m) * (σ ^ p) x -- L7
theorem isTameAtLevel_gal.{u_1, u_2} {K : Type u_1} {L : Type u_2} [Field K] [Field L] [Algebra K L] (σ : Gal(L/K)) [Finite Gal(L/K)] : IsTameAtLevel (↑σ) (orderOf σ) 1 -- L9
theorem isTameAtLevel_one.{u_1} {R : Type u_1} [CommRing R] {m : R} : IsTameAtLevel 1 1 m -- L12
theorem IsTameAtLevel.of_skew.{u_1} {R : Type u_1} [CommRing R] {σ : R →+* R} {m x : R} (h : σ ^ 2 = 1) (u : IsUnit (x - σ x)) : σ m = m → IsTameAtLevel σ 2 m -- L13
-- ... (+11 additional declarations in src/Lib/GaloisRep/Hilbert90/TameDescent.lean)
```

### `Lib.GaloisRep.Hilbert90.UnitaryHilbert90` (`src/Lib/GaloisRep/Hilbert90/UnitaryHilbert90.lean`)
- **Imports (1):** `Lib.GaloisRep.Hilbert90.TameDescent`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`5` reachable kernel constants)
```lean
theorem j9.{u_1, u_2} {O : Type u_1} {n : Type u_2} [CommRing O] [Fintype n] [StarRing O] {τ : O →+* O} {p : ℕ} (hO : IsProfiniteRing O) {m c : O} (he : IsTameAtLevel τ p 0) (hc : τ c = c) (uc : IsUnit (c - star c)) (hτ : ∀ (x : O), τ (star x) = star (τ x)) {Y : Matrix n n O} (sM : star m = m) (t : τ m = m) {Q : Polynomial O} (hQ : Y.charpoly = Q) (h : Polynomial.map τ Q = Q) {k : ℕ} (hk : k ≤ 1) (hr : Y.conjTranspose * (1 + m • Y) ^ k = (-1) ^ k * Y) (hY : IsU... -- L8
theorem exists_fixed_orthonormal_frame.{u_1, u_2} {O : Type u_1} {n : Type u_2} [CommRing O] [Fintype n] [StarRing O] {τ : O →+* O} {p : ℕ} (hO : IsProfiniteRing O) {c : O} (he : IsTameAtLevel τ p 0) (hc : τ c = c) (uc : IsUnit (c - star c)) (hτ : ∀ (x : O), τ (star x) = star (τ x)) {Y : Matrix n n O} (u : IsUnit Y) (h₁ : Y.conjTranspose = Y) (h₂ : Y.map ⇑τ = Y) : ∃ g W, g = 1 + W * (Y - 1) ∧ g.map ⇑τ = g ∧ g.conjTranspose * Y * g = 1 -- L41
theorem uh_v2.{u_1, u_2} {O : Type u_1} {n : Type u_2} [CommRing O] [Fintype n] [StarRing O] {τ : O →+* O} {p : ℕ} (hO : IsProfiniteRing O) {m c : O} (he : IsTameAtLevel τ p 0) (hc : τ c = c) (uc : IsUnit (c - star c)) (hτ : ∀ (x : O), τ (star x) = star (τ x)) {Y : Matrix n n O} (s : ↥(U 1)) (sM : star m = m) (t : IsTameAtLevel τ p m) (hs : ↑↑s = 1 + m • Y) (hN : ↑↑(twistedNorm (⇑(U.mapEnd hτ)) p s) = 1) : ∃ g W, s * (U.mapEnd hτ) g = g ∧ ↑↑g = 1 + m • W -- L45
```

### `Lib.GaloisRep.LocalGlobal.LabelCompatibility` (`src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean`)
- **Imports (1):** `Lib.GaloisRep.Main.SphericalAllRanks`
- **Declarations:** `2` theorems/lemmas, `2` definitions/inductives (`10` reachable kernel constants)
```lean
def HasParahoricType {E n M ρ : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {w : FinPlace E} [Fintype ρ] {s : ℕ} (f : Gf E n → M → ℂ) (hw : w.IsSplit) (e : ρ ↪ n) (b : n → Fin (s + 1)) (ψ : MulChar (ResField w) ℂ) (χ : Fin s → MulChar (ResField w) ℂ) (F : GL ρ (ResField w) → Gf E n → M → ℂ) : Prop -- L5
def HasProductLabel {E n M K : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {w : FinPlace E} [Field K] [Algebra (ResField w) K] {s : ℕ} (f : Gf E n → M → ℂ) (hw : star w ≠ w) (T : MulChar K ℂ) [IsFaithfulMulChar K T] (d : ℕ) (c : Polynomial (ResField w)) (χ : Fin s → MulChar (ResField w) ℂ) (t : Fin s → ℕ) : Prop -- L6
theorem HasParahoricType.hasProductLabel.{u_1} {E n M ρ : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {w : FinPlace E} [Fintype ρ] {s : ℕ} {V : Type u_1} [AddCommGroup V] [_root_.Module ℂ V] {σ : Representation ℂ (GL ρ (ResField w)) V} {f : Gf E n → M → ℂ} {hw : w.IsSplit} {e : ρ ↪ n} {y : V} {b : n → Fin (s + 1)} {c : Polynomial (ResField w)} {ψ : MulChar (ResField w) ℂ} {χ : Fin s → MulChar (ResField w) ℂ} (L : V →ₗ[ℂ] Gf E n → M → ℂ... -- L7
theorem Attached.isLabelledAt {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E n : Type} [Nonempty n] [Field E] [CMType E] [EmbeddedNumberField E] [Fintype n] {κ : Weight E} {f : Gf E n → WeylIndex n κ.1 → ℂ} {P : FinPlace E → Polynomial ℂ} {r : GalRep ℓ E n} {w : FinPlace E} {A : ValuationSubring Ω} {hw : star w ≠ w} {K : Type} [Field K] [Algebra (ResField w) K] {T : MulChar K ℂ} [IsFaithfulMulChar K T] {s d : ℕ} {c : Polynomial (ResField w)} {χ : Fin s → MulChar (ResFiel... -- L72
```

### `Lib.GaloisRep.LocalGlobal.TypeFrobenius` (`src/Lib/GaloisRep/LocalGlobal/TypeFrobenius.lean`)
- **Imports (1):** `Lib.Adelic.CuspForms.BaseLevel`
- **Declarations:** `2` theorems/lemmas, `0` definitions/inductives (`3` reachable kernel constants)
```lean
theorem galRep_of_parahoric_type {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E n : Type} [Field E] [CMType E] [Algebra E Ω] [Fintype n] [Nonempty n] {V : Space E n 1} {κ : Weight E} [V.IsStd] [WeilData E] {w : FinPlace E} {hw : star w ≠ w} {A : ClosurePlace} (hA : IsPlaceOver A w) {ϖ u : (IsDedekindDomain.HeightOneSpectrum.adicCompletion E w)ˣ} {s τ : ↥(decompGroup Gal(Ω/E) A)} (hϖ : Valued.v ↑ϖ = WithZero.exp (-1)) (eϖ : (localArtin Gal(Ω/E) A w) ϖ = ↑s) (hφ : IsFrob A... -- L6
theorem hecke_eq_frob_on_parahoricEigenspace {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E n : Type} [Field E] [CMType E] [Algebra E Ω] [Fintype n] [Nonempty n] {V : Space E n 1} {κ : Weight E} [V.IsStd] [WeilData E] {w : FinPlace E} {hw : star w ≠ w} {A : ClosurePlace} (hA : IsPlaceOver A w) {ϖ u : (IsDedekindDomain.HeightOneSpectrum.adicCompletion E w)ˣ} {s τ : ↥(decompGroup Gal(Ω/E) A)} (hϖ : Valued.v ↑ϖ = WithZero.exp (-1)) (eϖ : (localArtin Gal(Ω/E) A w) ϖ = ↑s) (h... -- L18
```

### `Lib.GaloisRep.Main.AvatarCompatibility` (`src/Lib/GaloisRep/Main/AvatarCompatibility.lean`)
- **Imports (7):** `Lib.ClassField.Grunwald.Grunwald`, `Lib.Cohomology.PointClass.GaloisRep`, `Lib.GaloisRep.BaseChange.BaseChangeEigenchar`, `Lib.PadicHodge.Characters.LocalCharacters`, `Lib.Shimura.IntegralModel.ModelExistence`, `Lib.Shimura.Transfer.PELDataExistence`, `Lib.Weil.DualPair.PairSumNegation`
- **Declarations:** `11` theorems/lemmas, `4` definitions/inductives (`31` reachable kernel constants)
```lean
def AlgHeckeChar.baseChange {E K₀ : Type} [Field E] [EmbeddedNumberField E] [Field K₀] [NumberField K₀] [Algebra K₀ E] (ω : AlgHeckeChar K₀) : AlgHeckeChar E -- L67
def IsTameExponent {E : Type} [Field E] [EmbeddedNumberField E] (w : FinPlace E) (A : ClosurePlace) {K : Type} [Field K] [Algebra (ResField w) K] (T : MulChar K ℂ) (f : ℕ) (s : Gal(Ω/E)) (a : ℕ) : Prop -- L218
def IsLabelledAt {E : Type} [Field E] [EmbeddedNumberField E] {w : FinPlace E} {K : Type} [Field K] [Algebra (ResField w) K] {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] (A : ClosurePlace) (T : MulChar K ℂ) (f : ℕ) (P : Gal(Ω/E) → Polynomial (PadicAlgCl ℓ) → Prop) (c : Polynomial (ResField w)) : Prop -- L221
def QZChar.w1 {E : Type} [Field E] [EmbeddedNumberField E] [NumberField.IsCMField E] (χ : SubmoduleElem (QZChar Gal(Ω/E))) : IntermediateField E Ω -- L249
theorem continuous_cycCharIn.{u_1} {E : Type u_1} {ℓ : ℕ} [Field E] [EmbeddedNumberField E] [ThePrime ℓ] : Continuous ⇑(cycCharIn (PadicAlgCl ℓ) Ω ℓ) -- L73
theorem w0.{u_1} {E : Type} [Field E] [EmbeddedNumberField E] (w : FinPlace E) {R : Type u_1} [Field R] (g : NumberField.RingOfIntegers E →+* R) (h : w.asIdeal ≤ RingHom.ker g) : ∃ j, ∀ (x : NumberField.RingOfIntegers E), j ((algebraMap (NumberField.RingOfIntegers E) (ResField w)) x) = g x -- L217
theorem IsTameExponent.pow_apply_charName {E : Type} [Field E] [EmbeddedNumberField E] {w : FinPlace E} {A : ClosurePlace} {K : Type} [Field K] [Algebra (ResField w) K] (T : MulChar K ℂ) {f : ℕ} {s : Gal(Ω/E)} {a : ℕ} [IsFaithfulMulChar K T] {d : s ∈ decompGroup Gal(Ω/E) A} (h : IsTameExponent w A T f s a) {u : (IsDedekindDomain.HeightOneSpectrum.adicCompletion E w)ˣ} (hu : Valued.v ↑u = 1) (b : (localArtin Gal(Ω/E) A w) u = ⟦⟨s, d⟩⟧) (χ : MulChar (ResField w) ... -- L223
theorem IsLabel.root_pow_eq_one {E : Type} [Field E] [EmbeddedNumberField E] {w : FinPlace E} {K : Type} [Field K] [Algebra (ResField w) K] {c : Polynomial (ResField w)} {r : ℕ} (h : IsLabel r c) {x : K} (hx : (Polynomial.aeval x) c = 0) : x ^ (w.q ^ r.factorial - 1) = 1 ∧ ∃ d ∈ Set.Icc 1 r, x ^ (w.q ^ d - 1) = 1 -- L228
-- ... (+7 additional declarations in src/Lib/GaloisRep/Main/AvatarCompatibility.lean)
```

### `Lib.GaloisRep.Main.LocalEmbedding` (`src/Lib/GaloisRep/Main/LocalEmbedding.lean`)
- **Imports (3):** `Lib.ClassField.Places.PadicDecomposition`, `Lib.PadicHodge.Crystalline.Defs`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `4` theorems/lemmas, `11` definitions/inductives (`18` reachable kernel constants)
```lean
def GalRep (ℓ : ℕ) [ThePrime ℓ] (E m : Type) [Fintype m] [Field E] [Algebra E Ω] : Type -- L5
def PadicPlaceEmbedding.toOverGp {E : Type} {inst✝ : Field E} {inst✝¹ : Algebra E Ω} {A : ClosurePlace} {ℓ : outParam ℕ} {inst✝² : ThePrime ℓ} [self : PadicPlaceEmbedding E A ℓ] : OverGp (↥(decompGroup Gal(Ω/E) A)) ℓ -- L6
inductive PadicPlaceEmbedding (E : Type) [Field E] [Algebra E Ω] (A : ClosurePlace) (ℓ : outParam ℕ) [ThePrime ℓ] : Type -- L6
def PadicPlaceEmbedding.e (E : Type) {inst✝ : Field E} {inst✝¹ : Algebra E Ω} (A : ClosurePlace) {ℓ : outParam ℕ} {inst✝² : ThePrime ℓ} [self : PadicPlaceEmbedding E A ℓ] : Ω →+* PadicAlgCl ℓ -- L7
theorem PadicPlaceEmbedding.inducesPlace {E : Type} {inst✝ : Field E} {inst✝¹ : Algebra E Ω} {A : ClosurePlace} {ℓ : outParam ℕ} {inst✝² : ThePrime ℓ} [self : PadicPlaceEmbedding E A ℓ] : InducesPlace E A (PadicPlaceEmbedding.e E A) toGp -- L7
theorem PadicPlaceEmbedding.isFrob_iff {ℓ : ℕ} [ThePrime ℓ] {E : Type} [Field E] [Algebra E Ω] {A : ClosurePlace} [h : PadicPlaceEmbedding E A ℓ] {q : ℕ} {s : ↥(decompGroup Gal(Ω/E) A)} : IsFrob (intQpBar ℓ) q (toGp s) ↔ IsFrob A q ↑s -- L18
theorem PadicPlaceEmbedding.isWeilPair_zero_iff {ℓ : ℕ} [ThePrime ℓ] {E : Type} [Field E] [Algebra E Ω] {A : ClosurePlace} [h : PadicPlaceEmbedding E A ℓ] {s : ↥(decompGroup Gal(Ω/E) A)} : IsWeilPair (toGp s) 0 ↔ s ∈ inertiaGroup (↥(decompGroup Gal(Ω/E) A)) A -- L21
theorem PadicPlaceEmbedding.cyclotomicGp_eq_cycChar {ℓ : ℕ} [ThePrime ℓ] {E : Type} [Field E] [Algebra E Ω] {A : ClosurePlace} [h : PadicPlaceEmbedding E A ℓ] (g : ↥(decompGroup Gal(Ω/E) A)) : cyclotomicGp (toGp g) = (cycChar Ω ℓ) ↑g -- L22
-- ... (+7 additional declarations in src/Lib/GaloisRep/Main/LocalEmbedding.lean)
```

### `Lib.GaloisRep.Main.SphericalAllRanks` (`src/Lib/GaloisRep/Main/SphericalAllRanks.lean`)
- **Imports (2):** `Lib.GaloisRep.EvenRank.ThetaLift`, `Lib.GaloisRep.Main.AvatarCompatibility`
- **Declarations:** `4` theorems/lemmas, `0` definitions/inductives (`11` reachable kernel constants)
```lean
theorem sphericalCompat_std {ℓ : ℕ} {E n : Type} [ThePrime ℓ] [PadicIso ℓ] [Field E] [EmbeddedNumberField E] [CMType E] [Fintype n] [Nonempty n] [WeilData E] (w : FinPlace E) : SphericalCompat E n (Fintype.card n) w -- L5
theorem IsIwahoriEigen.v5 {E n : Type} [Field E] [CMType E] {w : FinPlace E} [Fintype n] {κ : Weight E} {ξ : Fin (Fintype.card n) → (LocField w)ˣ →* ℂˣ} {hw : star w ≠ w} {f : SubmoduleElem ((stdSpace E n).forms κ)} (H : IsIwahoriEigen (localFormRep (stdSpace E n) κ hw) (torusChar ξ) f) {y : (LocField w)ˣ} (h : Valued.v (↑y - 1) < 1) : (normAbsChar.prod (MonoidHom.pi ξ)) y = 1 -- L63
theorem IsIwahoriEigen.v6 {E n : Type} [Field E] [CMType E] {w : FinPlace E} [Fintype n] {κ : Weight E} {ξ : Fin (Fintype.card n) → (LocField w)ˣ →* ℂˣ} {hw : star w ≠ w} {f : SubmoduleElem ((stdSpace E n).forms κ)} (H : IsIwahoriEigen (localFormRep (stdSpace E n) κ hw) (torusChar ξ) f) (y : (LocField w)ˣ) (h : Valued.v ↑y = 1) : (normAbsChar.prod (MonoidHom.pi ξ)) (y ^ (w.q - 1)) = 1 -- L66
theorem Attached.v7 {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E n : Type} [Field E] [CMType E] {w : FinPlace E} [Fintype n] {κ : Weight E} {P : FinPlace E → Polynomial ℂ} {ξ : Fin (Fintype.card n) → (LocField w)ˣ →* ℂˣ} {hw : star w ≠ w} {f : SubmoduleElem ((stdSpace E n).forms κ)} (H : IsIwahoriEigen (localFormRep (stdSpace E n) κ hw) (torusChar ξ) f) [Nonempty n] [WeilData E] [EmbeddedNumberField E] {r : GalRep ℓ E n} {A : ClosurePlace} (he : IsEigenform (↑f) P) (hr... -- L67
```

### `Lib.GaloisRep.Main.SplitPlaceCount` (`src/Lib/GaloisRep/Main/SplitPlaceCount.lean`)
- **Imports (4):** `Lib.ClassField.Chebotarev.FrobeniusFilter`, `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.Main.LocalEmbedding`, `Lib.Shimura.HeckeTower.WildType`
- **Declarations:** `3` theorems/lemmas, `2` definitions/inductives (`5` reachable kernel constants)
```lean
def Attached {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E n : Type} [Field E] [NumberField E] [Algebra E Ω] [Fintype n] (P : FinPlace E → Polynomial ℂ) {H : Type} [Group H] [TopologicalSpace H] (ρ : H →* GL n (PadicAlgCl ℓ)) (j : H → Gal(Ω/E) := by exact id) : Prop -- L7
def SphericalCompat {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] (E n : Type) [Field E] [CMType E] [Algebra E Ω] [Fintype n] (N : ℕ) (w : FinPlace E) : Prop -- L10
theorem isRoot_of_isRoot_charpoly.{u_1, u_2} {n : Type u_2} [Fintype n] {K : Type u_1} [Field K] {M : Matrix n n K} {P : Polynomial K} {x : K} (h : (Polynomial.aeval M) P = 0) : M.charpoly.IsRoot x → P.IsRoot x -- L11
theorem IsSplitPrimeToDisc.star_ne {E : Type} [Field E] [NumberField E] [NumberField.IsCMField E] {d : ℕ} [HasQuadSubfield d E] {w : FinPlace E} (h : IsSplitPrimeToDisc (FinPlace.below (↥(QuadField d)) w)) : w.IsSplit -- L16
theorem eventually_notMem_star_notMem {E : Type} [Field E] [NumberField E] [NumberField.IsCMField E] (ℓ : ℕ) [NeZero ℓ] (S : Finset (FinPlace E)) : ∀ᶠ (w : FinPlace E) in Filter.cofinite, w ∉ S ∧ star w ∉ S ∧ ↑ℓ ∉ w.asIdeal -- L17
```

### `Lib.GaloisRep.Pseudocharacter.FibreSum` (`src/Lib/GaloisRep/Pseudocharacter/FibreSum.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Declarations:** `17` theorems/lemmas, `5` definitions/inductives (`29` reachable kernel constants)
```lean
def blockDiagonalAlgHom.{u_1, u_2} {R : Type u_1} {o : Type u_2} {m : o → Type} [CommRing R] [DecidableEq o] [Fintype o] [(i : o) → Fintype (m i)] : ((i : o) → Matrix (m i) (m i) R) →ₐ[R] Matrix ((i : o) × m i) ((i : o) × m i) R -- L8
def n1 {k : Type} [Field k] {m : ℕ} {d : Fin m → ℕ} [∀ (i : Fin m), NeZero (d i)] (i : Fin m) (a b : Fin (d i) := 0) : m9✝ k d -- L9
def intertwiner {k n N : Type} [Field k] [Fintype n] [Fintype N] {m : ℕ} {d : Fin m → ℕ} [∀ (i : Fin m), NeZero (d i)] (f : m9✝ k d →ₐ[k] Matrix N N k) (f' : m9✝ k d →ₐ[k] Matrix n n k) (U : Fin m → Matrix N n k) : Matrix N n k -- L27
def HasSemiprimeSpan (k : Type) {G B : Type} [Field k] [Group G] [Ring B] [Algebra k B] (ρ : G →* B) : Prop -- L43
theorem blockDiagonalAlgHom_apply.{u_1, u_2} {R : Type u_1} {o : Type u_2} {m : o → Type} [CommRing R] [DecidableEq o] [Fintype o] [(i : o) → Fintype (m i)] (a : (i : o) → Matrix (m i) (m i) R) : blockDiagonalAlgHom a = Matrix.blockDiagonal' a -- L8
theorem n3 {k : Type} [Field k] {m : ℕ} {d : Fin m → ℕ} [∀ (i : Fin m), NeZero (d i)] : ∑ i, ∑ a, n1 i a a = 1 -- L10
theorem n4 {k n : Type} [Field k] [Fintype n] {p : Matrix n n k} [CharZero k] [IsAlgClosed k] (e : IsIdempotentElem p) : p.trace = ↑p.rank ∧ (p = 0 ↔ p.trace = 0) -- L12
theorem n5 {k B : Type} [Field k] {m : ℕ} {d : Fin m → ℕ} [∀ (i : Fin m), NeZero (d i)] [Ring B] [Algebra k B] (f : m9✝ k d →ₐ[k] B) (i : Fin m) : IsIdempotentElem (f (n1 i)) -- L16
-- ... (+14 additional declarations in src/Lib/GaloisRep/Pseudocharacter/FibreSum.lean)
```

### `Lib.GaloisRep.WeightCongruence.WeightCongruence` (`src/Lib/GaloisRep/WeightCongruence/WeightCongruence.lean`)
- **Imports (2):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.GaloisRep.Main.SplitPlaceCount`
- **Declarations:** `4` theorems/lemmas, `0` definitions/inductives (`6` reachable kernel constants)
```lean
theorem norm_eq_one_of_continuous.{u_1} {ℓ : ℕ} [ThePrime ℓ] {H : Type u_1} [Group H] [TopologicalSpace H] [CompactSpace H] {ψ : H →* (PadicAlgCl ℓ)ˣ} (h : Continuous ⇑ψ) (g : H) : ‖↑(ψ g)‖ = 1 -- L69
theorem norm_coeff_le_of_mul_monic {ℓ : ℕ} [ThePrime ℓ] {D R : Polynomial (PadicAlgCl ℓ)} {η : ℝ} (hR : R.Monic) (h : ∀ (i : ℕ), ‖(D * R).coeff i‖ ≤ η) (i : ℕ) : ‖D.coeff i‖ ≤ η -- L71
theorem Attached.tendsto_charpoly_coeff {ℓ : ℕ} [ThePrime ℓ] {E n H : Type} [Field E] [EmbeddedNumberField E] [Fintype n] [Group H] [TopologicalSpace H] {P : FinPlace E → Polynomial ℂ} {j : H → Gal(Ω/E)} {ρ : H →* GL n (PadicAlgCl ℓ)} [PadicIso ℓ] (h : Attached P ρ j) (x : H) (i : ℕ) : Filter.Tendsto (fun x ↦ ιℓ ((P x.w).coeff i)) (mostFrobeniiAt E (j x)) (nhds ((↑(ρ x)).charpoly.coeff i)) -- L72
theorem Attached.trace_eq {ℓ : ℕ} [ThePrime ℓ] {E n H : Type} [Field E] [EmbeddedNumberField E] [Fintype n] [Group H] [TopologicalSpace H] {P : FinPlace E → Polynomial ℂ} {j : H → Gal(Ω/E)} {ρ : H →* GL n (PadicAlgCl ℓ)} [PadicIso ℓ] {G : Type} [Group G] [TopologicalSpace G] {j' : G → Gal(Ω/E)} {σ : G →* GL n (PadicAlgCl ℓ)} (h : Attached P ρ j) (h' : Attached P σ j') (x : H) {y : G} (e : j x = j' y) : (↑(ρ x)).trace = (↑(σ y)).trace -- L75
```

## Lib.General

### `Lib.General.Algebra.AdicRingHomExt` (`src/Lib/General/Algebra/AdicRingHomExt.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `20` theorems/lemmas, `9` definitions/inductives (`39` reachable kernel constants)
```lean
inductive IsAIC.{u_1} (A : Type u_1) [CommRing A] : Prop -- L4
inductive ThePrime (p : outParam ℕ) : Prop -- L26
inductive PadicField.{u_1} (F : Type u_1) (p : outParam ℕ) [Fact (Nat.Prime p)] [NormedField F] : Type u_1 -- L27
def PadicField.toNormedAlgebra.{u_1} {F : Type u_1} {p : outParam ℕ} {inst✝ : Fact (Nat.Prime p)} {inst✝¹ : NormedField F} [self : PadicField F p] : NormedAlgebra ℚ_[p] F -- L27
theorem IsAIC.exists_root.{u_1} {A : Type u_1} {inst✝ : CommRing A} [self : IsAIC A] (P : Polynomial A) : P.Monic → 0 < P.natDegree → ∃ x, P.IsRoot x -- L4
theorem IsAIC.isAlgClosed.{u_1} {K : Type u_1} [Field K] (h : IsAIC K) : IsAlgClosed K -- L8
theorem IsAIC.exists_eval₂_eq_zero.{u_1, u_2} {A : Type u_2} {B : Type u_1} [CommRing A] [CommRing B] [h : IsAIC A] {P : Polynomial B} (f : B →+* A) (hP : P.Monic) : 0 < P.natDegree → ∃ x, Polynomial.eval₂ f x P = 0 -- L9
theorem IsAIC.of_isIntegrallyClosedIn.{u_1, u_2} {B : Type u_2} [CommRing B] (A : Type u_1) [CommRing A] [h : IsAIC A] [Algebra B A] [i : IsIntegrallyClosedIn B A] : IsAIC B -- L10
-- ... (+21 additional declarations in src/Lib/General/Algebra/AdicRingHomExt.lean)
```

### `Lib.General.Algebra.BlockFittingBound` (`src/Lib/General/Algebra/BlockFittingBound.lean`)
- **Imports (3):** `Lib.CM.LocalHeight.IsogenyIntegrality`, `Lib.General.Algebra.FittingDuality`, `Lib.General.Algebra.GeneralisedIndex`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`2` reachable kernel constants)
```lean
theorem exists_rows_addVal_det_le {O ι A d : Type} [CommRing O] [DVR O] [Fintype ι] [Ring A] [Algebra O A] [Fintype d] (ψ : A →ₐ[O] Matrix d d O) (hψ : Function.Surjective ⇑ψ) (N : Submodule A (ι → A)) {p : O} (hp : p ≠ 0) {b : ℕ∞} (hb : b < (IsDiscreteValuationRing.addVal O) p) {Z : Submodule O (ι → d → QuotSpan p)} (hZ : Module.length O (SubmoduleElem Z) ≤ b) (h : ∀ (w : ι → d → QuotSpan p), (∀ t ∈ N, ∑ j, ψ (t j) • w j = 0) → w ∈ Z) : ∃ B, (∀ (i : ι), B i ∈ ... -- L5
```

### `Lib.General.Algebra.DepthBounds` (`src/Lib/General/Algebra/DepthBounds.lean`)
- **Imports (1):** `Lib.General.Algebra.JetChainRule`
- **Declarations:** `6` theorems/lemmas, `2` definitions/inductives (`10` reachable kernel constants)
```lean
def IsCarriedBy {p : ℕ} [Fact (Nat.Prime p)] {X : Type} (N : (X →₀ ℕ) → NNReal) (k : ℕ) (H : MvPowerSeries X ℂ_[p]) : Prop -- L7
def IsLowestTerm {X R : Type} [CommRing R] (w : X → ℕ) (f : MvPowerSeries X R) (m : X →₀ ℕ) (c : R) : Prop -- L16
theorem HasLargeSplit.mono {X : Type} {D : X →₀ ℕ} {N : (X →₀ ℕ) → NNReal} {k : ℕ} {r r' : ℝ} : HasLargeSplit N k D r → r' ≤ r → HasLargeSplit N k D r' -- L4
theorem HasLargeSplit.mul {X : Type} {D D' : X →₀ ℕ} {N : (X →₀ ℕ) → NNReal} {k k' : ℕ} {r r' : ℝ} : HasLargeSplit N k D r → HasLargeSplit N k' D' r' → autoParam (0 ≤ r') HasLargeSplit.mul._auto_1 → HasLargeSplit N (k + k') (D + D') (r * r') -- L5
theorem IsCarriedBy.mul {p : ℕ} [Fact (Nat.Prime p)] {X : Type} {H H' : MvPowerSeries X ℂ_[p]} {N : (X →₀ ℕ) → NNReal} {k k' : ℕ} (h : IsCarriedBy N k H) (h' : IsCarriedBy N k' H') : IsCarriedBy N (k + k') (H * H') -- L8
theorem exists_monomial_max_norm_coeff {p : ℕ} [Fact (Nat.Prime p)] {I X : Type} [Fintype X] [Fintype I] {f : I → MvPowerSeries X ℂ_[p]} {h : MvPowerSeries.HasSubst f} (S : Subring (MvPowerSeries X ℂ_[p])) (e : S = ((MvPowerSeries.substAlgHom h).comp seriesToCp).range) (s : MvPowerSeries X ℂ_[p]) (α : X →₀ ℕ) : ∃ e, Finsupp.degree e ≤ Finsupp.degree α ∧ ∀ g ∈ S, ‖(MvPowerSeries.coeff α) (g * s)‖ ≤ ‖(MvPowerSeries.coeff α) ((e.prod fun x1 x2 ↦ f x1 ^ x2) * s)‖ -- L11
theorem IsLowestTerm.mul {X R : Type} [CommRing R] {D D' : X →₀ ℕ} {w : X → ℕ} {f g : MvPowerSeries X R} {c d : R} : IsLowestTerm w f D c → IsLowestTerm w g D' d → IsLowestTerm w (f * g) (D + D') (c * d) -- L17
theorem g5 {p : ℕ} [Fact (Nat.Prime p)] {X : Type} {a : ℂ_[p]} (c : X → ℂ_[p]) (g : PowerSeries ℂ_[p]) [Fintype X] : (MvPowerSeries.rescale fun x ↦ a) (PowerSeries.subst (linearSeries c) g) = PowerSeries.subst (linearSeries c) ((PowerSeries.rescale a) g) -- L24
```

### `Lib.General.Algebra.FittingDuality` (`src/Lib/General/Algebra/FittingDuality.lean`)
- **Imports (1):** `Lib.Adelic.Witt.FrameAction`
- **Declarations:** `31` theorems/lemmas, `12` definitions/inductives (`49` reachable kernel constants)
```lean
inductive DVR.{u_11} (O : Type u_11) [CommRing O] : Prop -- L8
def QuotSpan.{u_1} {O : Type u_1} [CommRing O] (a : O) : Type u_1 -- L9
def PadicIntegerRing.toAlgebra.{u_11} {O : Type u_11} {ℓ : outParam ℕ} {inst✝ : Fact (Nat.Prime ℓ)} {inst✝¹ : CommRing O} [self : PadicIntegerRing O ℓ] : Algebra ℤ_[ℓ] O -- L10
inductive PadicIntegerRing.{u_11} (O : Type u_11) (ℓ : outParam ℕ) [Fact (Nat.Prime ℓ)] [CommRing O] : Type u_11 -- L10
theorem DVR.toIsDomain.{u_11} {O : Type u_11} {inst✝ : CommRing O} [self : DVR O] : IsDomain O -- L8
theorem DVR.not_a_field'.{u_11} {O : Type u_11} {inst✝ : CommRing O} [self : DVR O] : IsLocalRing.maximalIdeal O ≠ ⊥ -- L8
theorem DVR.toIsDiscreteValuationRing.{u_11} {O : Type u_11} [CommRing O] [self : DVR O] : IsDiscreteValuationRing O -- L8
theorem DVR.toIsPrincipalIdealRing.{u_11} {O : Type u_11} {inst✝ : CommRing O} [self : DVR O] : IsPrincipalIdealRing O -- L8
-- ... (+35 additional declarations in src/Lib/General/Algebra/FittingDuality.lean)
```

### `Lib.General.Algebra.GeneralisedIndex` (`src/Lib/General/Algebra/GeneralisedIndex.lean`)
- **Imports (1):** `Lib.General.Measure.HaarModulus`
- **Declarations:** `6` theorems/lemmas, `0` definitions/inductives (`7` reachable kernel constants)
```lean
theorem IsIntMatrix.det_mem.{u_1, u_2} {A : Type u_1} [CommRing A] {R : Subring A} {n : Type u_2} [Fintype n] {M : Matrix n n A} (h : IsIntMatrix R M) : M.det ∈ R -- L3
theorem IsIntMatrix.adjugate.{u_1, u_2} {A : Type u_1} [CommRing A] {R : Subring A} {n : Type u_2} [Fintype n] {M : Matrix n n A} (h : IsIntMatrix R M) : IsIntMatrix R M.adjugate -- L4
theorem one_le_genIndex.{u_1} {A : Type u_1} [CommRing A] {R : Subring A} [StarRing A] [TopologicalSpace A] [IsTopologicalRing A] [LocallyCompactSpace A] [PolishSpace A] [H : IsAdelic R] {u : A} (h : u ∈ R) (i : IsUnit u) : 1 ≤ genIndex u -- L6
theorem genIndex_star.{u_1} {A : Type u_1} [CommRing A] {R : Subring A} [StarRing A] [TopologicalSpace A] [IsTopologicalRing A] [LocallyCompactSpace A] [PolishSpace A] [H : IsAdelic R] (a : A) : genIndex (star a) = genIndex a -- L8
theorem submoduleIndex_colLattice_div.{u_1, u_2} {A : Type u_2} [CommRing A] {R : Subring A} {n : Type u_1} [Fintype n] [StarRing A] [TopologicalSpace A] [IsTopologicalRing A] [LocallyCompactSpace A] [PolishSpace A] [H : IsAdelic R] {M : GL n A} : ↑(submoduleIndex (colLattice R ↑M) (intVectors R n)) / ↑(submoduleIndex (intVectors R n) (colLattice R ↑M)) = genIndex (↑M).det -- L13
theorem submoduleIndex_colLattice_intVectors.{u_1, u_2} {A : Type u_1} [CommRing A] {R : Subring A} {n : Type u_2} [Fintype n] [StarRing A] [TopologicalSpace A] [IsTopologicalRing A] [LocallyCompactSpace A] [PolishSpace A] [H : IsAdelic R] {M : GL n A} (h : IsIntMatrix R ↑M) : ↑(submoduleIndex (colLattice R ↑M) (intVectors R n)) = genIndex (↑M).det -- L14
```

### `Lib.General.Algebra.JetChainRule` (`src/Lib/General/Algebra/JetChainRule.lean`)
- **Imports (2):** `Lib.CM.Sigma.PadicSeriesDefs`, `Lib.General.Algebra.ZerosCostDegree`
- **Declarations:** `6` theorems/lemmas, `0` definitions/inductives (`7` reachable kernel constants)
```lean
theorem mem_range_seriesToCp {p : ℕ} [Fact (Nat.Prime p)] {f : PowerSeries ℂ_[p]} : f ∈ seriesToCp.range ↔ ∀ (n : ℕ), ‖(PowerSeries.coeff n) f‖ ≤ 1 -- L6
theorem map_pderiv.{u_1, u_2, u_3} {σ : Type u_3} {R : Type u_1} {S : Type u_2} [CommRing R] [CommRing S] (Ψ : R →+* S) (i : σ) (f : MvPowerSeries σ R) : (MvPowerSeries.map Ψ) ((MvPowerSeries.pderiv i) f) = (MvPowerSeries.pderiv i) ((MvPowerSeries.map Ψ) f) -- L7
theorem isUnit_integer_iff_norm_eq_one {p : ℕ} [Fact (Nat.Prime p)] {c : ↥(valRingCp p)} : IsUnit c ↔ ‖↑c‖ = 1 -- L8
theorem constantCoeff_linearSeries.{u_1, u_2} {σ : Type u_1} {R : Type u_2} [CommRing R] [Fintype σ] (c : σ → R) : MvPowerSeries.constantCoeff (linearSeries c) = 0 -- L9
theorem pderiv_subst.{u_1, u_2, u_3} {σ : Type u_1} {R : Type u_2} [CommRing R] {ι : Type u_3} [Fintype ι] {a : ι → MvPowerSeries σ R} (ha : MvPowerSeries.HasSubst a) (k : σ) (F : MvPowerSeries ι R) : (MvPowerSeries.pderiv k) (MvPowerSeries.subst a F) = ∑ i, MvPowerSeries.subst a ((MvPowerSeries.pderiv i) F) * (MvPowerSeries.pderiv k) (a i) -- L11
theorem jet_subst_linearSeries {ι κ R : Type} [CommRing R] [Fintype ι] [Fintype κ] (M : Matrix ι κ R) (P : MvPolynomial κ R) (F : MvPowerSeries ι R) : ((jet R) P) (MvPowerSeries.subst (fun x ↦ linearSeries (M x)) F) = ((jet R) ((linSubst M) P)) F -- L14
```

### `Lib.General.Algebra.LatticeComplement` (`src/Lib/General/Algebra/LatticeComplement.lean`)
- **Imports (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.General.LinearAlgebra.ExpSurjective`
- **Declarations:** `11` theorems/lemmas, `2` definitions/inductives (`16` reachable kernel constants)
```lean
def U.inl.{u_1, u_2} {n : Type u_1} {m : Type u_2} [Fintype n] [Fintype m] (ε : n → ℤˣ) (η : m → ℤˣ) : ↥(U (signMatrix ε)) →* ↥(U (signMatrix (Sum.elim ε η))) -- L4
def maxCompact.{u_1} (E : Type u_1) {n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] (s : n → ℤˣ) : Subgroup (G E s) -- L6
theorem U.val_inl_apply_coe.{u_1, u_2} {n : Type u_1} {m : Type u_2} [Fintype n] [Fintype m] (ε : n → ℤˣ) (η : m → ℤˣ) (x : ↥(U (signMatrix ε))) : ↑↑((U.inl ε η) x) = Matrix.fromBlocks (↑↑x) 0 0 1 -- L4
theorem isCompact_maxCompact.{u_1} {E : Type u_1} {n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {s : n → ℤˣ} : IsCompact ↑(maxCompact E s) -- L8
theorem isAdelic_Ô.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] [StablyUnram E] : IsAdelic (Ô E) -- L11
theorem genIndex_algebraMap.{u_1} {E : Type u_1} [Field E] [NumberField E] (x : E) : genIndex ((algebraMap E (𝔸f E)) x) = |↑((Algebra.norm ℚ) x)| -- L13
theorem genIndex_natCast.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (k : ℕ) : genIndex ↑k = (↑k ^ numInfPlaces E) ^ 2 -- L16
theorem Filling.submoduleIndex_dvd_of_le.{u_1} {A : Type u_1} [CommRing A] {R : Subring A} {σ τ : Type} {M D : Submodule (↥R) (τ → A)} {K K' : Submodule (↥R) (σ → A)} (P : (τ → A) →ₗ[↥R] σ → A) (h : D ≤ Submodule.comap P K) (h' : K' ≤ Submodule.map P M ⊔ K) : submoduleIndex K K' ∣ submoduleIndex D M -- L17
-- ... (+5 additional declarations in src/Lib/General/Algebra/LatticeComplement.lean)
```

### `Lib.General.Algebra.TangentNakayama` (`src/Lib/General/Algebra/TangentNakayama.lean`)
- **Imports (1):** `Lib.General.Analysis.ZpowSum`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma exists_mem_colon_of_tangent {V S k} [CommRing V] [CommRing S] [Algebra V S] [FiniteType V S] [Field k] [Algebra V k] {x:S→ₐ[V] V} {o} (e:(ofId V k).comp x=o) {I} (hI:I≤ ker x) (h:∀ w:S→ₐ[V] k[ε],(∀ s,(w s).fst=o s)→ I≤ ker w→ ∀ s,(w s).snd=0):∃ b∈I.colon (ker x),o b≠0 -- L3
```

### `Lib.General.Algebra.ZerosCostDegree` (`src/Lib/General/Algebra/ZerosCostDegree.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Declarations:** `17` theorems/lemmas, `40` definitions/inductives (`60` reachable kernel constants)
```lean
def borelMul {Φ m R : Type} [CommRing R] (c : m → Φ) (b : Φ × ℕ × ℕ → R) (y : m × ℕ → R) (x : m × ℕ) : R -- L5
def diagramWeight {Φ : Type} [Fintype Φ] (N : Φ → ℕ) (κ : Φ → ℕ → ℕ) : Φ × ℕ →₀ ℕ -- L6
def MatrixPoly (m R : Type) [CommRing R] : Type -- L8
def Tableau (m : Type) (N : ℕ) (k : ℕ → ℕ) : Type -- L9
theorem PolyRep.genericMatrixAt_map_evalMat {Φ R : Type} [CommRing R] {n : Φ → Type} (z : (x : Φ) → Matrix (n x) (n x) R) (τ : Φ) : (PolyRep.genericMatrixAt R n τ).map ⇑(PolyRep.evalMat z) = z τ -- L38
theorem jet_eq_sum {σ R : Type} [CommRing R] (f : MvPolynomial σ R) (F : MvPowerSeries σ R) : ((jet R) f) F = ∑ m ∈ f.support, (f.coeff m * m.prod fun x x_1 ↦ ↑x_1.factorial) * (MvPowerSeries.coeff m) F -- L39
theorem jet_monomial {σ R : Type} [CommRing R] (α : σ →₀ ℕ) (a : R) (F : MvPowerSeries σ R) : ((jet R) ((MvPolynomial.monomial α) a)) F = (a * α.prod fun x x_1 ↦ ↑x_1.factorial) * (MvPowerSeries.coeff α) F -- L40
theorem jet_mul_X {σ R : Type} [CommRing R] (f : MvPolynomial σ R) (i : σ) (F : MvPowerSeries σ R) : ((jet R) (f * MvPolynomial.X i)) F = ((jet R) f) ((MvPowerSeries.pderiv i) F) -- L41
-- ... (+49 additional declarations in src/Lib/General/Algebra/ZerosCostDegree.lean)
```

### `Lib.General.Analysis.FundamentalDomain` (`src/Lib/General/Analysis/FundamentalDomain.lean`)
- **Imports (2):** `Lib.Adelic.QuotientMeasure.PeriodicMean`, `Lib.Adelic.QuotientMeasure.Unimodular`
- **Declarations:** `16` theorems/lemmas, `1` definitions/inductives (`22` reachable kernel constants)
```lean
inductive IsDualFamily.{u_1, u_2} {B : Type u_1} {I : outParam (Type u_2)} [AddCommGroup B] [TopologicalSpace B] [AddCommGroup I] (B₀ : AddSubgroup B) (χ : outParam (I → B → ℂ)) : Prop -- L5
theorem IsDualFamily.periodic.{u_1, u_2} {B : Type u_1} {I : outParam (Type u_2)} {inst✝ : AddCommGroup B} {inst✝¹ : TopologicalSpace B} {inst✝² : AddCommGroup I} {B₀ : AddSubgroup B} {χ : outParam (I → B → ℂ)} [self : IsDualFamily B₀ χ] (i : I) : IsContPeriodic B₀ (χ i) -- L6
theorem IsDualFamily.add_left.{u_1, u_2} {B : Type u_1} {I : outParam (Type u_2)} {inst✝ : AddCommGroup B} {inst✝¹ : TopologicalSpace B} {inst✝² : AddCommGroup I} (B₀ : AddSubgroup B) {χ : outParam (I → B → ℂ)} [self : IsDualFamily B₀ χ] (i j : I) (x : B) : χ (i + j) x = χ i x * χ j x -- L7
theorem IsDualFamily.add_right.{u_1, u_2} {B : Type u_1} {I : outParam (Type u_2)} {inst✝ : AddCommGroup B} {inst✝¹ : TopologicalSpace B} {inst✝² : AddCommGroup I} (B₀ : AddSubgroup B) {χ : outParam (I → B → ℂ)} [self : IsDualFamily B₀ χ] (i : I) (x y : B) : χ i (x + y) = χ i x * χ i y -- L8
theorem IsDualFamily.norm_eq_one.{u_1, u_2} {B : Type u_1} {I : outParam (Type u_2)} {inst✝ : AddCommGroup B} {inst✝¹ : TopologicalSpace B} {inst✝² : AddCommGroup I} (B₀ : AddSubgroup B) {χ : outParam (I → B → ℂ)} [self : IsDualFamily B₀ χ] (i : I) (x : B) : ‖χ i x‖ = 1 -- L9
theorem IsDualFamily.mem_of_forall_eq_one.{u_1, u_2} {B : Type u_1} {I : outParam (Type u_2)} {inst✝ : AddCommGroup B} {inst✝¹ : TopologicalSpace B} {inst✝² : AddCommGroup I} {B₀ : AddSubgroup B} {χ : outParam (I → B → ℂ)} [self : IsDualFamily B₀ χ] (x : B) : (∀ (i : I), χ i x = 1) → x ∈ B₀ -- L10
theorem stone_weierstrass_span.{u_1} {K : Type u_1} [TopologicalSpace K] [CompactSpace K] (M : Submonoid C(K, ℂ)) (hs : ∀ f ∈ M, star f ∈ M) (h : ∀ (x y : K), (∀ f ∈ M, f x = f y) → x = y) : Dense ↑(Submodule.span ℂ ↑M) -- L12
-- ... (+10 additional declarations in src/Lib/General/Analysis/FundamentalDomain.lean)
```

### `Lib.General.Analysis.HolomorphicIntegral` (`src/Lib/General/Analysis/HolomorphicIntegral.lean`)
- **Imports (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `9` theorems/lemmas, `1` definitions/inductives (`15` reachable kernel constants)
```lean
def IsAnalyticFamily.{u_1, u_2} {E : Type u_1} {K : Type u_2} [NormedAddCommGroup E] [NormedSpace ℂ E] [TopologicalSpace K] [CompactSpace K] (f : E → K → ℂ) (a : E) : Prop -- L5
theorem strongIntegral_eval.{u_1} {K : Type u_1} [TopologicalSpace K] [CompactSpace K] {x✝ : MeasurableSpace K} [BorelSpace K] (μ : MeasureTheory.Measure K) [MeasureTheory.IsFiniteMeasure μ] (f : C(K, ℂ)) : (strongIntegral μ (ContinuousMap.evalCLM ℂ)) f = ∫ (k : K), f k ∂μ -- L4
theorem IsAnalyticFamily.analyticAt_integral.{u_1, u_2} {E : Type u_1} {K : Type u_2} [NormedAddCommGroup E] [NormedSpace ℂ E] {p : E} [TopologicalSpace K] [CompactSpace K] {f : E → K → ℂ} {x✝ : MeasurableSpace K} [BorelSpace K] (μ : MeasureTheory.Measure K) [MeasureTheory.IsFiniteMeasure μ] : IsAnalyticFamily f p → AnalyticAt ℂ (fun x ↦ ∫ (k : K), f x k ∂μ) p -- L6
theorem isAnalyticFamily_of_differentiable.{u_1, u_2} {E : Type u_1} {K : Type u_2} [NormedAddCommGroup E] [NormedSpace ℂ E] [FiniteDimensional ℂ E] {p : E} [TopologicalSpace K] [CompactSpace K] {f : E → K → ℂ} [R1Space K] (hf : ∀ᶠ (x : E) in nhds p, ∀ (k : K), ContinuousAt (Function.uncurry f) (x, k) ∧ DifferentiableAt ℂ (fun x ↦ f x k) x) : IsAnalyticFamily f p -- L8
theorem IsAnalyticFamily.of_analyticAt.{u_1, u_2, u_3} {E : Type u_3} {F : Type u_2} {K : Type u_1} [NormedAddCommGroup E] [NormedSpace ℂ E] [FiniteDimensional ℂ E] {p : E} [NormedAddCommGroup F] [NormedSpace ℂ F] [TopologicalSpace K] [CompactSpace K] [R1Space K] {ι : K → F} (c : Continuous ι) (Θ : E × F → ℂ) (h : ∀ (k : K), AnalyticAt ℂ Θ (p, ι k)) : IsAnalyticFamily (fun x1 x2 ↦ Θ (x1, ι x2)) p -- L19
theorem analyticAt_of_eventually_differentiable.{u_1, u_2} {E : Type u_2} {F : Type u_1} [NormedAddCommGroup E] [NormedSpace ℂ E] [FiniteDimensional ℂ E] {p : E} [NormedAddCommGroup F] [NormedSpace ℂ F] [FiniteDimensional ℂ F] {f : E → F} (h : ∀ᶠ (z : E) in nhds p, DifferentiableAt ℂ f z) : AnalyticAt ℂ f p -- L20
theorem hasFDerivAt_mvPolynomial_eval.{u_1} {ι : Type u_1} [Fintype ι] (P : MvPolynomial ι ℂ) (x : ι → ℂ) : HasFDerivAt (fun x ↦ (MvPolynomial.eval x) P) (∑ i, (MvPolynomial.eval x) ((MvPolynomial.pderiv i) P) • ContinuousLinearMap.proj i) x -- L21
-- ... (+3 additional declarations in src/Lib/General/Analysis/HolomorphicIntegral.lean)
```

### `Lib.General.Analysis.OstrowskiTaussky` (`src/Lib/General/Analysis/OstrowskiTaussky.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `10` theorems/lemmas, `3` definitions/inductives (`14` reachable kernel constants)
```lean
def AddSubgroup.IsOpen.{u_1} {G : Type u_1} [AddGroup G] [TopologicalSpace G] (U : AddSubgroup G) : Prop -- L17
def Subgroup.IsOpen.{u_1} {G : Type u_1} [Group G] [TopologicalSpace G] (U : Subgroup G) : Prop -- L17
def strongIntegral.{u_1, u_2, u_3} {Y : Type u_1} {X : Type u_2} {Z : Type u_3} [MeasurableSpace Y] [NormedAddCommGroup X] [NormedSpace ℂ X] [NormedAddCommGroup Z] [NormedSpace ℂ Z] (μ : MeasureTheory.Measure Y) (F : Y → X →L[ℂ] Z) : X →L[ℂ] Z -- L21
theorem le_totient_mul_log {n : ℕ} (h : 0 < n) : ↑n ≤ ↑n.totient * (2 * Real.log ↑n + 1) -- L3
theorem IsCompact.eventually_forall_mem.{u_1, u_2, u_3} {X : Type u_1} {Y : Type u_2} {Z : Type u_3} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z] {K : Set Y} {x₀ : X} (hK : IsCompact K) (f : X → Y → Z) (W : Set Z) (h : ∀ y ∈ K, W ∈ nhds (f x₀ y)) (hf : Continuous (Function.uncurry f) := by fun_prop) : ∀ᶠ (x : X) in nhds x₀, ∀ y ∈ K, f x y ∈ W -- L18
theorem Ideal.mk_span_eq_iff_dvd_sub.{u_1} {R : Type u_1} [CommRing R] {a x y : R} : (Ideal.Quotient.mk (Ideal.span {a})) x = (Ideal.Quotient.mk (Ideal.span {a})) y ↔ a ∣ x - y -- L19
theorem rep_apply_apply.{u_2, u_4} {X : Type u_2} [NormedAddCommGroup X] [NormedSpace ℂ X] {G : Type u_4} [Monoid G] (ρ : G →* X →L[ℂ] X) (g h : G) (v : X) : (ρ g) ((ρ h) v) = (ρ (g * h)) v -- L22
theorem HasDerivAt.map_clm.{u_2, u_3} {X : Type u_2} {Z : Type u_3} [NormedAddCommGroup X] [NormedSpace ℂ X] [NormedAddCommGroup Z] [NormedSpace ℂ Z] {f : ℝ → X} {f' : X} {t : ℝ} (h : HasDerivAt f f' t) (L : X →L[ℂ] Z) : HasDerivAt (fun x ↦ L (f x)) (L f') t -- L23
-- ... (+5 additional declarations in src/Lib/General/Analysis/OstrowskiTaussky.lean)
```

### `Lib.General.Analysis.ZpowSum` (`src/Lib/General/Analysis/ZpowSum.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `8` theorems/lemmas, `1` definitions/inductives (`10` reachable kernel constants)
```lean
def numInfPlaces.{u_1} (K : Type u_1) [Field K] [NumberField K] : ℕ -- L11
theorem differentIdeal_eq_span_of_dvd.{u_1, u_2, u_3} {L : Type u_3} [Field L] [NumberField L] (K : Type u_1) {A : Type u_2} [Field K] [NumberField K] [Algebra K L] [CommRing A] [IsDedekindDomain A] [Algebra A K] [IsFractionRing A K] [Algebra A (NumberField.RingOfIntegers L)] [Module.IsTorsionFree A (NumberField.RingOfIntegers L)] [Module.Finite A (NumberField.RingOfIntegers L)] [CharZero A] [Algebra A L] [IsScalarTower A K L] [IsScalarTower A (NumberField.Ring... -- L5
theorem ne_zero_of_differentIdeal_eq_span.{u_1} {L : Type u_1} [Field L] [NumberField L] {x : NumberField.RingOfIntegers L} : differentIdeal ℤ (NumberField.RingOfIntegers L) = Ideal.span {x} → x ≠ 0 -- L10
theorem finrank_eq_two_mul_card_infinitePlace.{u_1} (K : Type u_1) [Field K] [NumberField K] [NumberField.IsTotallyComplex K] : Module.finrank ℚ K = 2 * numInfPlaces K -- L12
theorem rootDiscr_pos.{u_1} (K : Type u_1) [Field K] [NumberField K] : 0 < NumberField.rootDiscr K -- L13
theorem abs_discr_eq_rootDiscr_pow.{u_1} (K : Type u_1) [Field K] [NumberField K] [NumberField.IsTotallyComplex K] : |↑(NumberField.discr K)| = (NumberField.rootDiscr K ^ numInfPlaces K) ^ 2 -- L14
theorem dvd_differentIdeal_of_mem_sq.{u_1} {L : Type u_1} [Field L] [NumberField L] {P : Ideal (NumberField.RingOfIntegers L)} {p : ℕ} [Fact (Nat.Prime p)] (h : ↑p ∈ P ^ 2) : P ∣ differentIdeal ℤ (NumberField.RingOfIntegers L) -- L15
-- ... (+2 additional declarations in src/Lib/General/Analysis/ZpowSum.lean)
```

### `Lib.General.Combinatorics.Average` (`src/Lib/General/Combinatorics/Average.lean`)
- **Imports (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `8` theorems/lemmas, `6` definitions/inductives (`15` reachable kernel constants)
```lean
def finMean.{u_1} {G : Type u_1} (f : G → ℂ) : ℂ -- L24
def classInner.{u_1} {G : Type u_1} (f h : G → ℂ) : ℂ -- L25
def groupAlgElem.{u_1} {G : Type u_1} [Finite G] (f : G → ℂ) : MonoidAlgebra ℂ G -- L26
def IsChar.{u_1} {G : Type u_1} [Group G] (f : G → ℂ) : Prop -- L27
theorem coeff_groupAlgElem.{u_1} {G : Type u_1} [Finite G] (f : G → ℂ) : (groupAlgElem f).coeff = Finsupp.equivFunOnFinite.symm f -- L26
theorem finMean_eq.{u_1} {α : Type u_1} {f : α → ℂ} [Fintype α] : finMean f = (∑ x, f x) / ↑(Fintype.card α) -- L32
theorem finMean_const_mul.{u_1} {α : Type u_1} [Finite α] {f : α → ℂ} (c : ℂ) : (finMean fun x ↦ c * f x) = c * finMean f -- L33
theorem finMean_sum.{u_1, u_2} {α : Type u_2} {ι : Type u_1} [Finite α] (s : Finset ι) (f : ι → α → ℂ) : (finMean fun x ↦ ∑ i ∈ s, f i x) = ∑ i ∈ s, finMean (f i) -- L34
-- ... (+6 additional declarations in src/Lib/General/Combinatorics/Average.lean)
```

### `Lib.General.Geometry.ConstantFunctions` (`src/Lib/General/Geometry/ConstantFunctions.lean`)
- **Imports (2):** `Lib.General.Algebra.TangentNakayama`, `Lib.Shimura.AbelianScheme.KernelRing`
- **Declarations:** `4` theorems/lemmas, `1` definitions/inductives (`0` reachable kernel constants)
```lean
def HasConstFunctions {X S:Scheme} (s:X ⟶ S) -- L14
lemma le_ker_iff_factors {S B} [CommRing S] [CommRing B] {I} {γ : S→+* B} : I≤ ker γ↔∃ l,l ≫ specMap (mk I)=specMap γ -- L4
lemma exists_ideal_le_ker_iff_factors {S} [CommRing S] {X Z} i [@IsClosedImmersion.{0} Z X i] a:∃ I,(LocallyOfFinitePresentation i→ I.FG)∧∀ ⦃B⦄ [CommRing B] (γ : S→+* B),I≤ ker γ↔∃ l,l ≫ i=map (ofHom γ) ≫ a -- L5
lemma exists_hom_of_rel {S} {A B W:Over S} [AddObj A] [AddObj B] [AddObj W] (f:W ⟶ B) [IsAdditive f] (R:∀ {T},(T ⟶ W)→ (T ⟶ A)→ _) (nat:∀ {T' T x y} a, @R T x y→ @R T' (a ≫ x) (a ≫ y)) (sub:∀ {T x y x' y'}, @R T x y→ R x' y'→ R (x - x') (y - y')) (ker:∀ {T} x, @R T x 0→ x ≫ f=0) P (hP:P∈AlgebraicGeometry.Scheme.fpqcPrecoverage A.left) (h:∀ Z g, @P Z g→ ∃ x,R x ((Over.mk (g ≫ _)).homMk g)):∃ F,IsAdditive F∧∀ T x y,... -- L9
lemma hasConstFunctions_of_isPullback {k} [Field k] {A} [@IsAbelianScheme (Spec ⟨k⟩) A] [IsIntegral A.1] {X C p s q} (H:IsPullback p s A.hom (Y:=Spec C) q) : @HasConstFunctions X _ s -- L15
```

### `Lib.General.Geometry.Lefschetz` (`src/Lib/General/Geometry/Lefschetz.lean`)
- **Imports (2):** `Lib.Shimura.Deformation.DrinfeldLifting`, `Lib.Shimura.TraceFormula.MarkedEqDefinite`
- **Declarations:** `8` theorems/lemmas, `4` definitions/inductives (`0` reachable kernel constants)
```lean
structure ReducedClosure -- L81
def ReducedClosure.proj j -- L91
def IsNullHecke ν h (b:heckeAlgebra n ℂ 𝔑) -- L187
def OccursInWeight a ν (θ : SafePlace 𝔑→ ℕ→ ℂ) h -- L188
lemma smooth_of_immersion {d X R b u k} {φ : (Fin d→ ℂ)→ _} {V:ValuationSubring ℂ} {a} [Field k] {ϑ : V→+* k} [IsLocalHom ϑ] (s:X ⟶ Spec R) [LocallyOfFiniteType s] [IsDomain R] [IsIntegrallyClosed R] (h:IsHolImmersionAt φ b) (ha:specMap V.subtype ≫ a = φ b) (hs:∀ w, φ w ≫ s=Spec.map u) (hi:(⇑u).Injective) (hg:∀ᶠ w in nhds b, φ b (closedPoint ℂ) ⤳ φ w (closedPoint ℂ)) (H:∀ (M:ModuleCat k) τ,let t:=specMap ϑ ≫ a;sqZ... -- L8
lemma ReducedClosure.point_comp_proj a j:C.point a ≫ C.proj j = F j a -- L92
lemma ReducedClosure.hom_ext {T} {f g:T ⟶ _} (h:∀ j,f ≫ C.proj j=g ≫ C.proj j):f=g -- L96
lemma ReducedClosure.exists_lift (σ : A→ _) (f:∀ _,_ ⟶ _) (h:∀ a j,C'.point a ≫ f j=F j (σ a)):∃ g,(∀ j,g ≫ C.proj j=f j)∧∀ a,C'.point a ≫ g=C.point (σ a) -- L97
-- ... (+4 additional declarations in src/Lib/General/Geometry/Lefschetz.lean)
```

### `Lib.General.Geometry.LocalTerms` (`src/Lib/General/Geometry/LocalTerms.lean`)
- **Imports (1):** `Lib.Cohomology.Etale.Functoriality`
- **Declarations:** `2` theorems/lemmas, `14` definitions/inductives (`0` reachable kernel constants)
```lean
def moduleCoeff -- L4
abbrev CommAlg k [CommRing k] -- L6
abbrev CommAlg.homOfRingHom {A T:CommAlg k} f e -- L7
def restrictAlg:CommAlg k' ⥤ CommAlg k -- L9
lemma eq_C_of_toLaurent_eq {k : Type} [CommRing k] (P Q : k[X]) (h : toLaurent P=invert Q.toLaurent) : ∃ c,(P,Q)=(.C c, .C c) -- L13
lemma fst_surjective_and_kerIdeal_sq:(@fst k M).Surjective∧kerIdeal k M^2 = ⊥ -- L15
-- ... (+10 additional declarations in src/Lib/General/Geometry/LocalTerms.lean)
```

### `Lib.General.Geometry.OpenSubfunctors` (`src/Lib/General/Geometry/OpenSubfunctors.lean`)
- **Imports (2):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Hodge.CupProduct`
- **Declarations:** `15` theorems/lemmas, `17` definitions/inductives (`0` reachable kernel constants)
```lean
structure HodgeTest -- L7
def affineSpace:CommAlg k ⥤ Type 1 -- L9
def unimodular {d}:Subfunctor (affineSpace k d) -- L11
abbrev structureMap:of k k ⟶ A -- L12
lemma EtaleChart.eq_comp_of_map_point_eq {ψ χ} (e:X.map χ a.point=X.map φ (X.map ψ a.point)) : χ = ψ ≫ φ -- L34
lemma projSpace.span_eq_top_of_isUnit i:IsUnit (v i)→ span (range v) = ⊤ -- L35
lemma map_eq_top_iff_fields:I.map φ.hom = ⊤↔∀ K (ψ : B ⟶ K),IsField K→ ¬I≤ ker (φ ≫ ψ).hom -- L36
lemma IsOpenSub.fieldLocus_le:IsOpenSub V→ fieldLocus V≤ V -- L37
-- ... (+24 additional declarations in src/Lib/General/Geometry/OpenSubfunctors.lean)
```

### `Lib.General.Geometry.ProperAtlas` (`src/Lib/General/Geometry/ProperAtlas.lean`)
- **Imports (3):** `Lib.Cohomology.Hodge.HodgeSite`, `Lib.Cohomology.ProperBaseChange.ProperBaseChange`, `Lib.General.Geometry.ConstantFunctions`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma exists_finiteType_atlas [IsProper s]:∃ T a, @LocallyOfFiniteType _ X a∧∀ O,IsComparableRing (@id (carrier O))→ ∀ z,∃ u, @map T O u ≫ a=z -- L7
lemma isProperOver_pointsToBase [IsProper s]:IsProperOver (pointsToBase s) -- L17
lemma isOpenSub_of_landsIn {Z} (t:∀ {A}, @PointsIn k _ R _ W A→ (Spec ⟨A⟩ ⟶ Z)) (ht:∀ A B φ x, @t B (.map φ x)=specMap φ.hom ≫ @t A x) {V} U (h:∀ A x,x∈U A↔LandsIn (t x) V):IsOpenSub U -- L22
lemma hasAtlas_algPoints d [IsProper W.hom] [h:SmoothOfRelativeDimension d (snd W.hom (specMap (algebraMap R k)))]:HasAtlas d (algPointsOf k R W) -- L26
lemma isAffinelyCovered_algPoints {C} [Category C] {ι : C ⥤ CommAlg k} (h : ∀ c,IsComparableRing (@id (ι c))) W [IsProper W.hom] : IsAffinelyCovered ι (algPointsOf k R W) -- L40
```

### `Lib.General.Geometry.ReducedClosure` (`src/Lib/General/Geometry/ReducedClosure.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `0` theorems/lemmas, `1` definitions/inductives (`1` reachable kernel constants)
```lean
def specMap {ι κ : Type} [CommRing ι] [CommRing κ] (φ : ι →+* κ) : AlgebraicGeometry.Spec ↧κ ⟶ AlgebraicGeometry.Spec ↧ι -- L4
```

### `Lib.General.Geometry.SerreSaturation` (`src/Lib/General/Geometry/SerreSaturation.lean`)
- **Imports (2):** `Lib.Shimura.ThetaGroup.ThetaStructure`, `Lib.Shimura.ThetaNormality.NormalGeneration`
- **Declarations:** `2` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma eventually_mem_formSpan_of_mul_pow [CommRing F] [Algebra k F] (x : ι→ F) {r} (hr:x r=1):∀ᶠ D in atTop,∀ f,(∀ i,∃ N,f*x i^N∈formSpan k x (D+N))→ f∈formSpan k x D -- L7
lemma eventually_span_coordSection [Field F] {A:Over (Spec ⟨F⟩)} [IsIntegral A.1] {N:LineBundle _ ι} (A':Over (Spec ⟨k⟩)) (hN:N.IsProjEmbedding A.hom) {p b} (Q:IsPullback p A'.hom A.hom b) : ∀ᶠ m in atTop,∀ h:((N.pull p).pow m).IsLinearSystem,span k (range (coordSection h)) = ⊤ -- L26
```

### `Lib.General.Geometry.TensorPowers` (`src/Lib/General/Geometry/TensorPowers.lean`)
- **Imports (1):** `Lib.General.Geometry.ReducedClosure`
- **Declarations:** `78` theorems/lemmas, `12` definitions/inductives (`0` reachable kernel constants)
```lean
def Pic X -- L73
def LineBundle.picClass:Pic X -- L74
noncomputable def Pic.pull:Pic X→+ Pic Y -- L82
noncomputable abbrev ProjSpace ι -- L92
lemma LandsIn.mono {t V} : @LandsIn X Y t U→ U≤ V→ LandsIn t V -- L5
lemma landsIn_iff_mem:LandsIn z U↔z (closedPoint B)∈U -- L6
lemma LineBundle.exists_landsIn t:∃ i, @LandsIn Y (Spec B) t (M.opens i) -- L7
lemma landsIn_fromSpec t : @LandsIn X Y (t ≫ hU.fromSpec) U -- L8
-- ... (+82 additional declarations in src/Lib/General/Geometry/TensorPowers.lean)
```

### `Lib.General.Groups.ArtinDefs` (`src/Lib/General/Groups/ArtinDefs.lean`)
- **Imports (2):** `Lib.ClassField.HeckeL.EulerProduct`, `Lib.General.Groups.RatModInt`
- **Declarations:** `8` theorems/lemmas, `5` definitions/inductives (`15` reachable kernel constants)
```lean
def QZChar.ofZModCocycle.{u_1} {G : Type u_1} [Group G] [TopologicalSpace G] (n : ℕ) [NeZero n] : SubmoduleElem (Z1 (Representation.trivial ℤ G (ZMod n))) →+ SubmoduleElem (QZChar G) -- L7
def algHeckeChars (K : Type) [Field K] [NumberField K] : Subgroup (((𝔸f K)ˣ →* ℂˣ) × Multiplicative ((K →+* ℂ) → ℤ)) -- L30
def AlgHeckeChar (K : Type) [Field K] [NumberField K] : Type -- L33
def artinAt (Γ : Type) {K : Type} [Group Γ] [TopologicalSpace Γ] [Field K] [NumberField K] [Algebra K Ω] [MulSemiringAction Γ Ω] [IsProGalois Γ K Ω] (v : FinPlace K) : (IsDedekindDomain.HeightOneSpectrum.adicCompletion K v)ˣ →* Γ ⧸ (commutator Γ).topologicalClosure -- L35
theorem QZChar.continuous_abelianLift.{u_1} {G : Type u_1} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] (χ : SubmoduleElem (QZChar G)) : Continuous ⇑(QZChar.abelianLift χ) -- L11
theorem QZChar.isOpen_ker.{u_1} {G : Type u_1} [Group G] [TopologicalSpace G] (χ : SubmoduleElem (QZChar G)) : (QZChar.ker χ).IsOpen -- L12
theorem QZChar.exists_apply_ne_zero_of_notMem_ker.{u_1, u_2} {C : Type u_2} [CommGroup C] {G : Type u_1} [Group G] [TopologicalSpace G] [N : NonarchimedeanGroup G] (f : G →* C) (σ : G) (h : IsClosed ↑f.ker) (n : σ ∉ f.ker) : ∃ χ, (∀ g ∈ f.ker, ↑χ g = 0) ∧ ↑χ σ ≠ 0 -- L13
theorem QZChar.mem_of_forall_abelianLift.{u_1} {G : Type u_1} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G] [TotallyDisconnectedSpace G] {H : Subgroup (TopologicalAbelianization G)} (c : IsClosed H.carrier) (σ : TopologicalAbelianization G) : (∀ (χ : SubmoduleElem (QZChar G)), (∀ g ∈ H, (QZChar.abelianLift χ) g = 1) → (QZChar.abelianLift χ) σ = 1) → σ ∈ H -- L17
-- ... (+5 additional declarations in src/Lib/General/Groups/ArtinDefs.lean)
```

### `Lib.General.Groups.CentralConvolution` (`src/Lib/General/Groups/CentralConvolution.lean`)
- **Imports (1):** `Lib.LocalGL.Green.LabelIdempotents`
- **Declarations:** `2` theorems/lemmas, `0` definitions/inductives (`2` reachable kernel constants)
```lean
theorem IsCentralProj.self_adjoint.{u_1, u_2} {G : Type u_1} {V : Type u_2} [Group G] [Fintype G] [NormedAddCommGroup V] [InnerProductSpace ℂ V] {e : MonoidAlgebra ℂ G} (ρ : Representation ℂ G V) (he : IsCentralProj e) (σ : ℂ ≃+* ℂ) (B : V →ₛₗ[(↑σ⁻¹).comp ((starRingEnd ℂ).comp ↑σ)] V →ₗ[ℂ] ℂ) (hρ : ∀ (s : G) (x y : V), (B ((ρ s) x)) ((ρ s) y) = (B x) y) (x y : V) : (B ((ρ.asAlgebraHom e) x)) y = (B x) ((ρ.asAlgebraHom e) y) -- L3
theorem IsCentralProj.sum_norm_conv_le.{u_1, u_2, u_3} {G : Type u_1} {V : Type u_3} [Group G] [Fintype G] [NormedAddCommGroup V] [InnerProductSpace ℂ V] {e : MonoidAlgebra ℂ G} (he : IsCentralProj e) {H : Type u_2} [Group H] [Fintype H] (φ : G →* H) (f : H → V) : ∑ s, ‖∑ t, e.coeff t • f ((φ t)⁻¹ * s)‖ ^ 2 ≤ ∑ s, ‖f s‖ ^ 2 -- L4
```

### `Lib.General.Groups.RatModInt` (`src/Lib/General/Groups/RatModInt.lean`)
- **Imports (1):** `Lib.ClassField.Places.LocalDefs`
- **Declarations:** `10` theorems/lemmas, `2` definitions/inductives (`14` reachable kernel constants)
```lean
def QZ.expUnit : Multiplicative QZ →* ℂˣ -- L7
def QZ.ofZMod (n : ℕ) [NeZero n] : ZMod n →+ QZ -- L12
theorem Continuous.of_isOpen_ker.{u_1, u_2} {G : Type u_1} {H : Type u_2} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [Monoid H] [TopologicalSpace H] [ContinuousMul H] (f : G →* H) (h : f.ker.IsOpen) : Continuous ⇑f -- L4
theorem QZ.isAddTorsion : IsAddTorsion QZ -- L5
theorem QZ.addOrderOf_mk_inv {n : ℕ} : 0 < n → addOrderOf (QZ.mk (↑n)⁻¹) = n -- L6
theorem QZ.expUnit_eq_one_iff {a : Multiplicative QZ} : QZ.expUnit a = 1 ↔ a = 1 -- L8
theorem QZ.exists_extend.{u_1, u_2, u_3} {A : Type u_1} {B : Type u_2} {W : Type u_3} [AddCommGroup A] [AddCommGroup B] [AddCommGroup W] [DivisibleBy W ℤ] (f : A →+ B) (u : A →+ W) (h : f.ker ≤ u.ker) : ∃ v, ∀ (a : A), v (f a) = u a -- L10
theorem QZ.ofZMod_apply {n : ℕ} [NeZero n] (b : ZMod n) : (QZ.ofZMod n) b = QZ.mk (↑b.val / ↑n) -- L13
-- ... (+4 additional declarations in src/Lib/General/Groups/RatModInt.lean)
```

### `Lib.General.Groups.ResidualIrreducibility` (`src/Lib/General/Groups/ResidualIrreducibility.lean`)
- **Imports (2):** `Lib.ClassField.Places.SelmerDefs`, `Lib.General.NumberTheory.QuadFieldSplitting`
- **Declarations:** `13` theorems/lemmas, `1` definitions/inductives (`16` reachable kernel constants)
```lean
def CoeffRing.normLength {ℓ : ℕ} [ThePrime ℓ] {O : CoeffRing ℓ} : ℕ∞ →+ ENNReal -- L22
theorem not_dvd_pow_sub_one {p : ℕ} [ThePrime p] {f : ℕ} [NeZero f] : ¬p ∣ p ^ f - 1 -- L8
theorem ellVal_le_add_iff {ℓ : ℕ} [ThePrime ℓ] {x y : PadicAlgCl ℓ} {c : NNReal} (hy : ‖y‖ ≤ 1) : ellVal x ≤ ↑c + ellVal y ↔ ↑ℓ ^ (-↑c) * ‖y‖ ≤ ‖x‖ -- L10
theorem ellVal_le_iff {ℓ : ℕ} [ThePrime ℓ] {x : PadicAlgCl ℓ} {c : NNReal} : ellVal x ≤ ↑c ↔ ↑ℓ ^ (-↑c) ≤ ‖x‖ -- L11
theorem dvd_iff_ellVal_le {ℓ : ℕ} [ThePrime ℓ] {x y : ↥(intQpBar ℓ)} : x ∣ y ↔ ellVal ↑x ≤ ellVal ↑y -- L12
theorem ellVal_le_ellVal {ℓ : ℕ} [ThePrime ℓ] {x y : PadicAlgCl ℓ} (h : ‖y‖ ≤ ‖x‖) : ellVal x ≤ ellVal y -- L13
theorem ellVal_mul_le {ℓ : ℕ} [ThePrime ℓ] {x y : PadicAlgCl ℓ} : ellVal (x * y) ≤ ellVal x + ellVal y -- L14
-- ... (+7 additional declarations in src/Lib/General/Groups/ResidualIrreducibility.lean)
```

### `Lib.General.Groups.ValuationPair` (`src/Lib/General/Groups/ValuationPair.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `63` theorems/lemmas, `28` definitions/inductives (`112` reachable kernel constants)
```lean
def inclMatrix.{u_1, u_2, u_5} {m : Type u_1} {n : Type u_2} (R : Type u_5) [Zero R] [One R] (u : m → n) : Matrix n m R -- L32
def signMatrix.{u_2} {n : Type u_2} (s : n → ℤˣ) : Matrix n n ℂ -- L33
def diagGL.{u_2, u_3} {n : Type u_2} {R : Type u_3} [Fintype n] [CommRing R] : (n → Rˣ) →* GL n R -- L38
def transposeGL.{u_2, u_3} {n : Type u_2} {R : Type u_3} [Fintype n] [CommRing R] (g : GL n R) : GL n R -- L40
theorem Finite.int_weight_induction.{u_1} {ι : Type u_1} [Finite ι] (w : ι → ℤ) {P : ι → Prop} : (∀ (a : ι), (∀ (b : ι), w b < w a → P b) → P a) → ∀ (a : ι), P a -- L7
theorem reindex_equiv.{u_1, u_2, u_3} {F : Sort u_1} {α : Type u_2} {β : Type u_3} [EquivLike F α β] (e : F) : (∀ {p : β → Prop}, (∀ (y : β), p y) ↔ ∀ (x : α), p (e x)) ∧ (∀ {p : β → Prop}, (∃ y, p y) ↔ ∃ x, p (e x)) ∧ ∀ [inst : Fintype α] [inst_1 : Fintype β] {M : Type} (f : β → M), (∀ [inst_2 : AddCommMonoid M], ∑ i, f i = ∑ i, f (e i)) ∧ ∀ [inst_2 : CommMonoid M], ∏ i, f i = ∏ i, f (e i) -- L8
theorem IsCompact.preimage_val.{u_1} {X : Type u_1} [TopologicalSpace X] {s K : Set X} (k : IsCompact K) (h : IsClosed s := by infer_instance) : IsCompact (Subtype.val ⁻¹' K) -- L11
theorem IsCompact.image_auto.{u_1, u_2} {X : Type u_1} {Y : Type u_2} [TopologicalSpace X] [TopologicalSpace Y] {s : Set X} (h : IsCompact s) (f : X → Y) (c : Continuous f := by fun_prop) : IsCompact (f '' s) -- L12
-- ... (+83 additional declarations in src/Lib/General/Groups/ValuationPair.lean)
```

### `Lib.General.LinearAlgebra.AdelicRingDefs` (`src/Lib/General/LinearAlgebra/AdelicRingDefs.lean`)
- **Imports (2):** `Lib.General.Analysis.ZpowSum`, `Lib.General.LinearAlgebra.ExtendColumns`
- **Declarations:** `20` theorems/lemmas, `11` definitions/inductives (`38` reachable kernel constants)
```lean
def intVectors.{u_3, u_4} {A : Type u_3} [CommRing A] (R' : Subring A) (n : Type u_4) : Submodule (↥R') (n → A) -- L11
def IsIntMatrix.{u_3, u_4, u_5} {A : Type u_3} [CommRing A] (R : Subring A) {m : Type u_4} {n : Type u_5} (M : Matrix m n A) : Prop -- L12
def submoduleIndex.{u_1, u_3} {A : Type u_3} [CommRing A] {R : Subring A} {m : Type u_1} (M M' : Submodule (↥R) (m → A)) : ℕ -- L13
inductive IsStarStable.{u_3} {A : Type u_3} [CommRing A] (R : Subring A) [StarRing A] : Prop -- L23
theorem exists_generalized_inverse.{u_1, u_2, u_3} {k : Type u_3} [Field k] {M : Type u_1} {N : Type u_2} [AddCommGroup M] [AddCommGroup N] [_root_.Module k M] [_root_.Module k N] (f : M →ₗ[k] N) : ∃ s, ∀ (x : M), f (s (f x)) = f x -- L5
theorem Filling.exists_mul_eq_of_col_mem_range.{u_1, u_2, u_3, u_4} {k : Type u_3} {l : Type u_2} {m : Type u_1} {n : Type u_4} [Field k] [Fintype n] {x : Matrix m n k} {y : Matrix m l k} (h : ∀ (b : l), y.col b ∈ x.mulVecLin.range) : ∃ s, x * s = y -- L7
theorem exists_mul_add_mul_eq.{u_1, u_2, u_3, u_4} {k : Type u_3} {l : Type u_2} {m : Type u_4} {n : Type u_1} [Field k] [Fintype l] [Fintype m] [Fintype n] {x : Matrix m n k} {y : Matrix n l k} (h : x.mulVecLin.ker ≤ y.mulVecLin.range) : ∃ e b, y * e + b * x = 1 -- L8
theorem exists_mulVec_eq_of_annihilator.{u_1, u_2, u_3} {F : Type u_1} {ι : Type u_2} {α : Type u_3} [Field F] [Fintype ι] [Fintype α] (P P' : Matrix ι α F) (s s' : Set α) (X Y : α → F) (H : ∀ (l : ι → F), (∀ b ∈ s, Matrix.vecMul l P b = 0) → (∀ b ∈ s', Matrix.vecMul l P' b = 0) → Matrix.vecMul l P ⬝ᵥ X = Matrix.vecMul l P' ⬝ᵥ Y) : ∃ x y, P.mulVec x = P'.mulVec y ∧ (∀ b ∉ s, x b = X b) ∧ ∀ b ∉ s', y b = Y b -- L9
-- ... (+23 additional declarations in src/Lib/General/LinearAlgebra/AdelicRingDefs.lean)
```

### `Lib.General.LinearAlgebra.Base` (`src/Lib/General/LinearAlgebra/Base.lean`)
- **Imports (0):** _Mathlib only (leaf)_
- **Declarations:** `24` theorems/lemmas, `2` definitions/inductives (`34` reachable kernel constants)
```lean
def IsVoid.{u_1} (α : Sort u_1) : Prop -- L2
def SubmoduleElem.{u_1, u_2} {A : Type u_1} {M : Type u_2} [Semiring A] [AddCommMonoid M] [_root_.Module A M] (S : Submodule A M) : Type u_2 -- L13
theorem Function.Injective.of_ker.{u_7, u_8, u_9} {F : Type u_7} {G : Type u_8} {H : Type u_9} [AddGroup G] [AddZeroClass H] [FunLike F G H] [AddMonoidHomClass F G H] (f : F) : (∀ (a : G), f a = 0 → a = 0) → Function.Injective ⇑f -- L26
theorem Function.Bijective.of_existsUnique.{u_1, u_2} {α : Sort u_1} {β : Sort u_2} (f : α → β) : (∀ (b : β), ∃! a, f a = b) → Function.Bijective f -- L27
theorem IsCompact.compactSpace.{u} {X : Type u} [TopologicalSpace X] {s : Set X} : IsCompact s → CompactSpace ↑s -- L28
theorem Continuous.of_at.{u_1, u_2} {X : Type u_1} {Y : Type u_2} [TopologicalSpace X] [TopologicalSpace Y] {f : X → Y} : (∀ (x : X), ContinuousAt f x) → Continuous f -- L29
theorem Filter.Eventually.all.{u, u_1} {α : Type u} {ι : Sort u_1} [Finite ι] {l : Filter α} {p : ι → α → Prop} : (∀ (i : ι), ∀ᶠ (x : α) in l, p i x) → ∀ᶠ (x : α) in l, ∀ (i : ι), p i x -- L30
theorem CharP.of_eq_zero.{u_1} {R : Type u_1} [NonAssocSemiring R] [Nontrivial R] {p : ℕ} (hp : Nat.Prime p) : ↑p = 0 → CharP R p -- L31
-- ... (+18 additional declarations in src/Lib/General/LinearAlgebra/Base.lean)
```

### `Lib.General.LinearAlgebra.BlockMatrices` (`src/Lib/General/LinearAlgebra/BlockMatrices.lean`)
- **Imports (2):** `Lib.Weil.Construction.PairDefs`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `8` theorems/lemmas, `3` definitions/inductives (`12` reachable kernel constants)
```lean
def residueDatum.{u_2, u_3, u_5, u_7} {n : Type u_2} {n' : Type u_3} {ι : Type u_5} {E : Type u_7} [Field E] [NumberField E] (w : ι → FinPlace E) (f : ((i : ι) → Matrix n' n (ResField (w i))) → ℂ) (x : n' × n → 𝔸f E) : ℂ -- L11
def extendGL.{u_1, u_2, u_4} {r : Type u_1} {n : Type u_2} {R : Type u_4} [CommRing R] [Fintype r] [Fintype n] (u : r ↪ n) : GL r R →* GL n R -- L12
def rangeParabolic.{u_1, u_2, u_4} {r : Type u_1} {n : Type u_2} {R : Type u_4} [CommRing R] [Fintype n] (u : r ↪ n) : Subgroup (GL n R) -- L19
theorem map_inclMatrix.{u_3, u_4, u_5, u_6} {n' : Type u_3} {R : Type u_4} {ι : Type u_5} [CommRing R] {r' : Type u_6} [CommRing ι] (f : R →+* ι) (u : r' → n') : (inclMatrix R u).map ⇑f = inclMatrix ι u -- L6
theorem inclMatrix_transpose_mul_self.{u_1, u_2, u_4} {r : Type u_1} {n : Type u_2} {R : Type u_4} [CommRing R] [Fintype n] (u : r ↪ n) : (inclMatrix R ⇑u).transpose * inclMatrix R ⇑u = 1 -- L10
theorem extendGL_mul_inclMatrix.{u_1, u_2, u_4} {r : Type u_1} {n : Type u_2} {R : Type u_4} [CommRing R] [Fintype r] [Fintype n] (u : r ↪ n) (g : GL r R) : ↑((extendGL u) g) * inclMatrix R ⇑u = inclMatrix R ⇑u * ↑g -- L13
theorem extendGL_spec.{u_1, u_2, u_4} {r : Type u_1} {n : Type u_2} {R : Type u_4} [CommRing R] [Fintype r] [Fintype n] (u : r ↪ n) (g : GL r R) : (↑((extendGL u) g)).submatrix ⇑u ⇑u = ↑g ∧ ∀ i ∉ Set.range ⇑u, ∀ (j : n), ↑((extendGL u) g) i j = 1 i j -- L14
theorem mem_stabilizer_col_iff.{u_2, u_3, u_4} {n : Type u_2} {n' : Type u_3} {R : Type u_4} [CommRing R] {T : Matrix n n' R} [Fintype n] {x : GL n R} : x ∈ MulAction.stabilizer (GL n R) T.col ↔ ↑x * T = T -- L15
-- ... (+3 additional declarations in src/Lib/General/LinearAlgebra/BlockMatrices.lean)
```

### `Lib.General.LinearAlgebra.ColumnLattices` (`src/Lib/General/LinearAlgebra/ColumnLattices.lean`)
- **Imports (2):** `Lib.General.LinearAlgebra.AdelicRingDefs`, `Lib.General.LinearAlgebra.PartialDerivComm`
- **Declarations:** `34` theorems/lemmas, `4` definitions/inductives (`44` reachable kernel constants)
```lean
def HasFiniteCosets.{u_1, u_2} {A : Type u_1} {G : Type u_2} [Group G] [CommSemiring A] (K : Subgroup G) (f : G → A) : Prop -- L6
def IsBiInvariant.{u_1, u_2} {A : Type u_1} {G : Type u_2} [Group G] [CommSemiring A] (K : Subgroup G) (f : G → A) : Prop -- L7
def invTransposeGL.{u_1, u_2} {n : Type u_1} [Fintype n] {R : Type u_2} [CommRing R] : GL n R ≃* GL n R -- L73
def liftIntegralFn.{u_1, u_2, u_3, u_4} {A : Type u_1} [CommRing A] {R : Subring A} {m : Type u_2} {n : Type u_3} [Fintype n] {B : Type u_4} (π : ↥R → B) [Fintype m] : (Matrix m n B → ℂ) →ₗ[ℂ] Matrix m n A → ℂ -- L88
theorem heckeFun_sum.{u_1, u_2, u_3} {A : Type u_2} {G : Type u_3} {W : Type u_1} [Group G] [CommSemiring A] [AddCommMonoid W] [_root_.Module A W] {π : Representation A G W} {K : Subgroup G} {f : G → A} (h : HasFiniteCosets K f) (v : W) : (heckeFun π K f) v = ∑ q ∈ Set.Finite.toFinset h, f (Quotient.out q) • (π (Quotient.out q)) v -- L9
theorem map_heckeFun.{u_1, u_2, u_3, u_4} {A : Type u_3} {G : Type u_4} {W : Type u_2} {W' : Type u_1} [Group G] [CommSemiring A] [AddCommMonoid W] [_root_.Module A W] [AddCommMonoid W'] [_root_.Module A W'] {π : Representation A G W} {K : Subgroup G} {f : G → A} {v : W} (L : W →ₗ[A] W') (h : HasFiniteCosets K f) {π' : Representation A G W'} : (∀ (g : G), L ((π g) v) = (π' g) (L v)) → L ((heckeFun π K f) v) = (heckeFun π' K f) (L v) -- L12
theorem levelSpace_anti.{u_1, u_2, u_3} {A : Type u_3} {G : Type u_1} {W : Type u_2} [Group G] [CommSemiring A] [AddCommMonoid W] [_root_.Module A W] {π : Representation A G W} {K K' : Subgroup G} : K ≤ K' → levelSpace π K' ≤ levelSpace π K -- L13
theorem isBiInvariant_doubleCoset.{u_1, u_2} {A : Type u_2} {G : Type u_1} [Group G] [CommSemiring A] {K : Subgroup G} [TopologicalSpace G] [IsTopologicalGroup G] (hK : IsOpen ↑K) [CompactSpace ↥K] (g : G) : IsBiInvariant K ((DoubleCoset.doubleCoset g ↑K ↑K).indicator 1) -- L15
-- ... (+30 additional declarations in src/Lib/General/LinearAlgebra/ColumnLattices.lean)
```

### `Lib.General.LinearAlgebra.CommonEigenvectors` (`src/Lib/General/LinearAlgebra/CommonEigenvectors.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.SubmersionZero`
- **Declarations:** `7` theorems/lemmas, `1` definitions/inductives (`12` reachable kernel constants)
```lean
def IsTraceNondeg {k G n : Type} [Field k] [Group G] [Fintype n] (r : G →* GL n k) : Prop -- L7
theorem exists_auerbach.{u_1, u_2, u_3, u_4, u_5} {K : Type u_1} {U : Type u_2} {A : Type u_3} {L : Type u_4} {ι : Type u_5} [Field K] [AddCommGroup U] [_root_.Module K U] [Module.Finite K U] [Fintype ι] {x✝ : TopologicalSpace A} [CompactSpace A] [NormedField L] (b : Module.Basis ι K U) (ℓ : A → Module.Dual K U) (h : ∀ (v : U), (∀ (a : A), (ℓ a) v = 0) → v = 0) (φ : K →+* L) (hc : ∀ (v : U), Continuous fun a ↦ φ ((ℓ a) v)) : ∃ S z, (∀ (k : ι), z.coord k = ℓ (S ... -- L3
theorem exists_ringEquiv_extend.{u_1} {L : Type} {K : Type u_1} [Field L] [IsAlgClosed L] [CommRing K] [Countable K] (e : Cardinal.mk ℂ = Cardinal.mk L) (f : K →+* ℂ) (g : K →+* L) (hf : Function.Injective ⇑f := by apply RingHom.injective) (hg : Function.Injective ⇑g := by apply RingHom.injective) : ∃ σ, ∀ (a : K), σ (f a) = g a -- L4
theorem minors_eq_zero_iff.{u_1} {k n : Type} [Field k] [Fintype n] {X : Type u_1} {v : n → X → k} : (∀ (x : n → X), (Matrix.of (flip v ∘ x)).det = 0) ↔ ¬LinearIndependent k v -- L9
theorem exists_antitone_of_swap.{u_2} {α : Type u_2} {N : ℕ} [LinearOrder α] (f : Fin N → α) (P : Equiv.Perm (Fin N) → Prop) (h0 : ∃ σ, P σ) (h : ∀ (σ : Equiv.Perm (Fin N)) (i j : Fin N), i ⋖ j → f (σ i) < f (σ j) → P σ → P (σ * Equiv.swap i j)) : ∃ σ, P σ ∧ Antitone (f ∘ ⇑σ) -- L12
theorem exists_eigenvector_of_commute.{u_1, u_2, u_3} {k : Type u_1} {W : Type u_2} {ι : Sort u_3} [Field k] [IsAlgClosed k] [AddCommGroup W] [_root_.Module k W] (φ : ι → Module.End k W) {S : Submodule k W} [Module.Finite k (SubmoduleElem S)] (hS : ∀ (m : ι), ∀ x ∈ S, (φ m) x ∈ S) (c : ∀ (m n : ι), ∀ x ∈ S, (φ m) ((φ n) x) = (φ n) ((φ m) x)) {U : Submodule k ↥S} (hU : U ≠ ⊤) : ∃ χ, ¬⨅ m, Module.End.maxGenEigenspace (LinearMap.restrict (φ m) ⋯) (χ m) ≤ U ∧ ∃ x ∈... -- L13
theorem exists_eigenvector_of_functional'.{u_1, u_2, u_3} {k : Type u_1} {W : Type u_2} {ι : Sort u_3} [Field k] [IsAlgClosed k] [AddCommGroup W] [_root_.Module k W] (φ : ι → Module.End k W) {S : Submodule k W} [Module.Finite k (SubmoduleElem S)] (hS : ∀ (m : ι), ∀ x ∈ S, (φ m) x ∈ S) (c : ∀ (m n : ι), ∀ x ∈ S, (φ m) ((φ n) x) = (φ n) ((φ m) x)) {η : ι → k} (l : W →ₗ[k] k) (h0 : ¬S ≤ l.ker) (h : ∀ (m : ι) (x : W), l ((φ m) x) = η m * l x) : ∃ x ∈ S, x ≠ 0 ∧ ∀ (... -- L14
-- ... (+1 additional declarations in src/Lib/General/LinearAlgebra/CommonEigenvectors.lean)
```

### `Lib.General.LinearAlgebra.ExpSurjective` (`src/Lib/General/LinearAlgebra/ExpSurjective.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Haar.HaarMass`, `Lib.General.Analysis.HolomorphicIntegral`
- **Declarations:** `39` theorems/lemmas, `1` definitions/inductives (`45` reachable kernel constants)
```lean
def diagTorusK {n : Type} [Fintype n] {ε : n → ℤˣ} (t : n → Circle) : ↥(maxCompactU ε) -- L50
theorem neg_sum_abs_le_and_le_sum_abs {n : Type} [Fintype n] (w : n → ℤ) (i : n) : -∑ j, |w j| ≤ w i ∧ w i ≤ ∑ j, |w j| -- L7
theorem weightMinors_transpose {n : Type} [Fintype n] {w : n → ℤ} {x : Matrix n n ℂ} : weightMinors w x.transpose = weightMinors w x -- L8
theorem conj_weightMinors {n : Type} [Fintype n] {w : n → ℤ} {x : Matrix n n ℂ} : (starRingEnd ℂ) (weightMinors w x) = weightMinors w x.conjTranspose -- L9
theorem weightMinors_neg {n : Type} [Fintype n] {x : Matrix n n ℂ} (hx : x.det ≠ 0) (w : n → ℤ) : weightMinors (-w) x = weightMinors w x⁻¹ -- L11
theorem weightMinors_eq_det_zpow_mul_prod {n : Type} [Fintype n] {w : n → ℤ} {x : Matrix n n ℂ} (hx : x.det ≠ 0) (a b : ℤ) (h : ∀ (i : n), a ≤ w i ∧ w i ≤ b) : weightMinors w x = x.det ^ a * ∏ t ∈ Finset.Ioc a b, principalMinor x fun x ↦ t ≤ w x -- L12
theorem analyticAt_weightMinors {n : Type} [Fintype n] {w : n → ℤ} {x : Matrix n n ℂ} (hx : x.det ≠ 0) : AnalyticAt ℂ (weightMinors w) x -- L13
-- ... (+33 additional declarations in src/Lib/General/LinearAlgebra/ExpSurjective.lean)
```

### `Lib.General.LinearAlgebra.ExtendColumns` (`src/Lib/General/LinearAlgebra/ExtendColumns.lean`)
- **Imports (1):** `Lib.General.Groups.ValuationPair`
- **Declarations:** `8` theorems/lemmas, `37` definitions/inductives (`48` reachable kernel constants)
```lean
def Shape.fintypeIndex (self : Shape) : Fintype self.κ -- L4
def Shape.κ (self : Shape) : Type -- L4
def Shape.k₀ (self : Shape) : self.κ -- L4
def Shape.ϱ (self : Shape) : ℕ -- L4
theorem kroneckerPi_mul.{u_1, u_2} {R : Type u_1} [CommRing R] {S : Type u_2} [Fintype S] {a b c : S → Type} (A : (s : S) → Matrix (a s) (b s) R) [(s : S) → Fintype (b s)] (B : (s : S) → Matrix (b s) (c s) R) : (kroneckerPi fun s ↦ A s * B s) = kroneckerPi A * kroneckerPi B -- L8
theorem kroneckerPi_one.{u_1, u_2} {R : Type u_1} [CommRing R] {S : Type u_2} [Fintype S] {a : S → Type} : (kroneckerPi fun x ↦ 1) = 1 -- L9
theorem norm_wave (c : ℂ) : ‖wave c‖ = 1 -- L12
theorem mem_agreeWithOneOn.{u_1, u_2} {R : Type u_1} [CommRing R] {n : Type u_2} [Fintype n] {r : n → n → Prop} {h : ∀ (i k j : n), r i j → r i k ∨ r k j} {x : GL n R} : x ∈ agreeWithOneOn r R h ↔ ∀ (a b : n), r a b → ↑x a b = 1 a b -- L35
-- ... (+37 additional declarations in src/Lib/General/LinearAlgebra/ExtendColumns.lean)
```

### `Lib.General.LinearAlgebra.FramedCoefficient` (`src/Lib/General/LinearAlgebra/FramedCoefficient.lean`)
- **Imports (1):** `Lib.DiscreteSeries.Rigidity.KernelFixes`
- **Declarations:** `20` theorems/lemmas, `7` definitions/inductives (`30` reachable kernel constants)
```lean
def intDiagonal.{u_1} {n : Type u_1} (w : n → ℤ) : Matrix n n ℂ -- L5
def logOneAdd.{u_1} {n : Type u_1} [Fintype n] (X : Matrix n n ℂ) : Matrix n n ℂ -- L12
def coordProj {n : Type} (p : n → Prop) [DecidablePred p] : Matrix n n ℂ -- L24
inductive SignFrame.{u_1} {n : Type u_1} [Fintype n] (J : outParam (Matrix n n ℂ)) (ε : outParam (n → ℤˣ)) : Type u_1 -- L32
theorem frobenius_norm_sq_eq_sum.{u_1} {n : Type u_1} [Fintype n] {X : Matrix n n ℂ} : ‖X‖ ^ 2 = ∑ i, ∑ j, ‖X i j‖ ^ 2 -- L6
theorem norm_trace_mul_le.{u_1} {n : Type u_1} [Fintype n] {X Y : Matrix n n ℂ} {ρ σ : ℝ} (a : ‖X‖ ≤ ρ := by rfl) (b : ‖Y‖ ≤ σ := by rfl) : ‖(X * Y).trace‖ ≤ ρ * σ -- L7
theorem trace_star_mul_self_eq_norm_sq.{u_1} {n : Type u_1} [Fintype n] {X : Matrix n n ℂ} : (X.conjTranspose * X).trace = ↑(‖X‖ ^ 2) -- L8
theorem frobenius_norm_mul_of_unitary.{u_1} {n : Type u_1} [Fintype n] {X : Matrix n n ℂ} (h : X.conjTranspose * X = 1) (Y : Matrix n n ℂ) : ‖X * Y‖ = ‖Y‖ -- L9
-- ... (+19 additional declarations in src/Lib/General/LinearAlgebra/FramedCoefficient.lean)
```

### `Lib.General.LinearAlgebra.HaarUnique` (`src/Lib/General/LinearAlgebra/HaarUnique.lean`)
- **Imports (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `15` theorems/lemmas, `2` definitions/inductives (`19` reachable kernel constants)
```lean
def Matrix.IsAccretive.{u_1} {ι : Type u_1} (A : Matrix ι ι ℂ) : Prop -- L4
def realMeasure.{u_1} (ι : Type u_1) [Fintype ι] : MeasureTheory.Measure (ι → ℂ) -- L8
theorem Matrix.PosDef.isAccretive.{u_1} {ι : Type u_1} {A : Matrix ι ι ℂ} (h : A.PosDef) : A.IsAccretive -- L6
theorem Matrix.IsAccretive.det_ne_zero.{u_1} {ι : Type u_1} [Fintype ι] {A : Matrix ι ι ℂ} (h : A.IsAccretive) : A.det ≠ 0 -- L7
theorem map_mulVec_haar.{u_1} {ι : Type u_1} [Fintype ι] {μ : MeasureTheory.Measure (ι → ℂ)} [μ.IsAddHaarMeasure] {u : Matrix ι ι ℂ} (h : u.det ≠ 0) : MeasureTheory.Measure.map (fun x ↦ u.mulVec x) μ = (ENNReal.ofReal (‖u.det‖ ^ 2))⁻¹ • μ -- L10
theorem lintegral_eq_det_mul.{u_1} {ι : Type u_1} [Fintype ι] (u : Matrix ι ι ℂ) (h : u.det ≠ 0) (g : (ι → ℂ) → ENNReal) : ∫⁻ (y : ι → ℂ), g y = ENNReal.ofReal (‖u.det‖ ^ 2) * ∫⁻ (y : ι → ℂ), g (u.mulVec y) -- L11
theorem star_dot_self_eq_sum.{u_1} {ι : Type u_1} [Fintype ι] (x : ι → ℂ) : star x ⬝ᵥ x = ↑(∑ i, ‖x i‖ ^ 2) -- L12
theorem star_dot_self_eq_norm_sq.{u_1} {ι : Type u_1} [Fintype ι] (x : ι → ℂ) : star x ⬝ᵥ x = ↑‖WithLp.toLp 2 x‖ ^ 2 -- L13
-- ... (+9 additional declarations in src/Lib/General/LinearAlgebra/HaarUnique.lean)
```

### `Lib.General.LinearAlgebra.HuaIntegral` (`src/Lib/General/LinearAlgebra/HuaIntegral.lean`)
- **Imports (2):** `Lib.General.Groups.ValuationPair`, `Lib.General.LinearAlgebra.HaarUnique`
- **Declarations:** `23` theorems/lemmas, `11` definitions/inductives (`40` reachable kernel constants)
```lean
def realHeis.{u_1} {ι : Type u_1} [Fintype ι] (ε : ι → ℤˣ) : Heisenberg (ι → ℂ) -- L6
def realVac.{u_1} {ι : Type u_1} [Fintype ι] (x : ι → ℂ) : ℂ -- L10
def posProj.{u_1} {ι : Type u_1} (ε : ι → ℤˣ) : Matrix ι ι ℂ -- L11
def holCoord.{u_1} {ι : Type u_1} [Fintype ι] (ε : ι → ℤˣ) : (ι → ℂ) →L[ℝ] ι → ℂ -- L12
theorem holCoord_eq.{u_1} {ι : Type u_1} [Fintype ι] (ε : ι → ℤˣ) (x : ι → ℂ) : (holCoord ε) x = fun i ↦ if ε i = 1 then star x i else x i -- L13
theorem HasGaussianIntegral.integral_exp_eq {V : Type} {inst✝ : MeasureTheory.MeasureSpace V} {a : outParam ℝ} {q : outParam (V → ℝ)} [self : HasGaussianIntegral a q] {t : ℝ} : 0 < t → ∫ (x : V), Real.exp (-t * q x) = (Real.pi / t) ^ a -- L20
theorem lintegral_inv_add_rpow {V : Type} [MeasureTheory.MeasureSpace V] {q : V → ℝ} {a : ℝ} [MeasureTheory.SigmaFinite MeasureTheory.volume] [h : HasGaussianIntegral a q] {s c : ℝ} (hc : 0 < c) (ha : a < s) (h0 : ∀ (x : V), 0 ≤ q x) (hs : 0 < s) (hq : Measurable q := by fun_prop) : ∫⁻ (x : V), ENNReal.ofReal ((c + q x)⁻¹ ^ s) = ENNReal.ofReal (Real.pi ^ a / Real.Gamma s * ((1 / c) ^ (s - a) * Real.Gamma (s - a))) -- L22
theorem HasGaussianIntegral.pi {V : Type} [MeasureTheory.MeasureSpace V] {q : V → ℝ} {a : ℝ} {ι : Type} [Fintype ι] [MeasureTheory.SigmaFinite MeasureTheory.volume] [h : HasGaussianIntegral a q] : HasGaussianIntegral (a * ↑(Fintype.card ι)) fun x ↦ ∑ i, q (x i) -- L31
-- ... (+26 additional declarations in src/Lib/General/LinearAlgebra/HuaIntegral.lean)
```

### `Lib.General.LinearAlgebra.PartialDerivComm` (`src/Lib/General/LinearAlgebra/PartialDerivComm.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `19` theorems/lemmas, `8` definitions/inductives (`31` reachable kernel constants)
```lean
def HasLargeSplit {X : Type} (N : (X →₀ ℕ) → NNReal) (k : ℕ) (D : X →₀ ℕ) (r : ℝ) : Prop -- L12
def rightRegular.{u_1, u_2, u_3} (A : Type u_1) (G : Type u_2) (W : Type u_3) [Group G] [CommSemiring A] [AddCommMonoid W] [_root_.Module A W] : Representation A G (G → W) -- L15
def levelSpace.{u_1, u_2, u_3} {A : Type u_1} {G : Type u_2} {W : Type u_3} [Group G] [CommSemiring A] [AddCommMonoid W] [_root_.Module A W] (π : Representation A G W) (K : Subgroup G) (χ : ↥K →* A := 1) : Submodule A W -- L17
def heckeFun.{u_1, u_2, u_3} {A : Type u_1} {G : Type u_2} {W : Type u_3} [Group G] [CommSemiring A] [AddCommMonoid W] [_root_.Module A W] (π : Representation A G W) (K : Subgroup G) (f : G → A) : Module.End A W -- L18
theorem exists_adjugate_of_charpoly_mem.{u_1, u_2, u_3, u_4} {B : Type u_1} {A : Type u_3} {n : Type u_4} {Λ : Type u_2} [CommRing B] [CommRing A] [Fintype n] [Algebra B A] [Ring Λ] [Algebra B Λ] (ρ : Λ →ₐ[B] Matrix n n A) (c : ∀ (w : Λ) (k : ℕ), (ρ w).charpoly.coeff k ∈ (algebraMap B A).range) (w : Λ) : ∃ v F, (ρ w).det = (algebraMap B A) F ∧ ρ (v * w) = ρ (F • 1) ∧ ρ w * ρ v = F • 1 -- L4
theorem amitsur_charpoly_mem_of_span.{u_1, u_2, u_3, u_4} {B : Type u_1} {A : Type u_3} {n : Type u_4} {Λ : Type u_2} [CommRing B] [CommRing A] [Fintype n] [Algebra B A] [Ring Λ] [Algebra B Λ] (ρ : Λ →ₐ[B] Matrix n n A) (hρ : Submodule.span B {s | ∀ (k : ℕ), (ρ s).charpoly.coeff k ∈ (algebraMap B A).range} = ⊤) (w : Λ) (k : ℕ) : (ρ w).charpoly.coeff k ∈ (algebraMap B A).range -- L5
theorem charpoly_smul_coeff.{u_1, u_2} {A : Type u_2} {n : Type u_1} [CommRing A] [Fintype n] (a : A) (M : Matrix n n A) (k : ℕ) : (a • M).charpoly.coeff k = a ^ (Fintype.card n - k) * M.charpoly.coeff k -- L6
theorem herm_represents_one.{u_4} {m : Type u_4} [Fintype m] {β : Matrix m m ℂ} (h : β.IsHermitian) (S : Submodule ℂ (m → ℂ)) (n : ¬∀ v ∈ S, star v ⬝ᵥ β.mulVec v ≤ 0) : ∃ v ∈ S, star v ⬝ᵥ β.mulVec v = 1 -- L11
-- ... (+19 additional declarations in src/Lib/General/LinearAlgebra/PartialDerivComm.lean)
```

### `Lib.General.LinearAlgebra.PartnerAlgebra` (`src/Lib/General/LinearAlgebra/PartnerAlgebra.lean`)
- **Imports (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.General.Topology.LocalDefs`
- **Declarations:** `16` theorems/lemmas, `4` definitions/inductives (`25` reachable kernel constants)
```lean
def invLastRows {R a b n : Type} [CommRing R] [Fintype n] (e : b ⊕ a ≃ n) (k : GL n R) : Matrix a n R -- L6
def firstCols {R a b n : Type} [CommRing R] [Fintype n] (e : b ⊕ a ≃ n) (k : GL n R) : Matrix n b R -- L7
inductive IsPartner {R a b n : Type} [CommRing R] [Fintype n] (O : Subring R) (e : b ⊕ a ≃ n) (χ : MulChar R ℂ) (Φ : Matrix a n R → ℂ) (Ψ : Matrix n b R → ℂ) : Prop -- L8
def invFirstRows {R a b n : Type} [CommRing R] [Fintype n] (e : b ⊕ a ≃ n) (k : GL n R) : Matrix b n R -- L12
theorem IsPartner.supp_left {R a b n : Type} [CommRing R] [Fintype n] {O : Subring R} {e : b ⊕ a ≃ n} {χ : MulChar R ℂ} {Φ : Matrix a n R → ℂ} {Ψ : Matrix n b R → ℂ} (self : IsPartner O e χ Φ Ψ) (x : Matrix a n R) : Φ x ≠ 0 → ∃ k ∈ intGL n O, x = invLastRows e k -- L8
theorem IsPartner.apply_eq {R a b n : Type} [CommRing R] [Fintype n] {O : Subring R} {e : b ⊕ a ≃ n} {χ : MulChar R ℂ} {Φ : Matrix a n R → ℂ} {Ψ : Matrix n b R → ℂ} (self : IsPartner O e χ Φ Ψ) (k : GL n R) : k ∈ intGL n O → Φ (invLastRows e k) = χ (↑k).det * Ψ (firstCols e k) -- L8
theorem IsPartner.supp_right {R a b n : Type} [CommRing R] [Fintype n] {O : Subring R} {e : b ⊕ a ≃ n} {χ : MulChar R ℂ} {Φ : Matrix a n R → ℂ} {Ψ : Matrix n b R → ℂ} (self : IsPartner O e χ Φ Ψ) (y : Matrix n b R) : Ψ y ≠ 0 → ∃ k ∈ intGL n O, y = firstCols e k -- L8
theorem invFirstRows_mul_firstCols {R a b n : Type} [CommRing R] [Fintype n] (e : b ⊕ a ≃ n) (k : GL n R) : invFirstRows e k * firstCols e k = 1 -- L14
-- ... (+12 additional declarations in src/Lib/General/LinearAlgebra/PartnerAlgebra.lean)
```

### `Lib.General.LinearAlgebra.SmoothMatrices` (`src/Lib/General/LinearAlgebra/SmoothMatrices.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Declarations:** `10` theorems/lemmas, `1` definitions/inductives (`15` reachable kernel constants)
```lean
def IsSampleTotal.{u_5, u_6} {P : Type u_5} {A : Type u_6} (M : P → P → Set A) (F : P → ℂ) (c a : ℂ) : Prop -- L7
theorem trace_restrict_ne_zero.{u_1} {V : Type u_1} [AddCommGroup V] [_root_.Module ℂ V] {p : Submodule ℂ V} [FiniteDimensional ℂ (SubmoduleElem p)] {b : Module.End ℂ V} {c : ℂ} (hc : c ≠ 0) (h0 : p ≠ ⊥) (hW : p ≤ b.maxGenEigenspace c) (h : ∀ x ∈ p, b x ∈ p) : (LinearMap.trace ℂ (SubmoduleElem p)) (LinearMap.restrict b h) ≠ 0 -- L4
theorem exists_eigenvector_of_trace_identity.{u_1, u_2, u_3, u_4, u_5} {V : Type u_1} {V' : Type u_2} {I : Type u_3} {I' : Type u_4} [AddCommGroup V] [_root_.Module ℂ V] [AddCommGroup V'] [_root_.Module ℂ V'] [FiniteDimensional ℂ V'] {p : Submodule ℂ V} [FiniteDimensional ℂ (SubmoduleElem p)] {J : Sort u_5} {B : J → Module.End ℂ V} (st : ∀ (a : J), ∀ v ∈ p, (B a) v ∈ p) {A : J → ↥p →ₗ[ℂ] ↥p} (eA : (fun a ↦ LinearMap.restrict (B a) ⋯) = A) {A' : I' → Module.End ... -- L5
theorem IsSampleTotal.mul_eq_of_double_count.{u_5, u_6, u_7, u_8} {P : Type u_5} {Q : Type u_6} {A : Type u_7} {B : Type u_8} {c d a b : ℂ} {M : P → P → Set A} {N : Q → Q → Set B} {F : P → ℂ} (F' : Q → ℂ) (H : IsSampleTotal M F c a) (H' : IsSampleTotal N F' d b) (m : P → Q) (S : Set P) (o : ∀ (x : P), F x ≠ 0 → x ∈ S) (v : ∀ x ∈ S, ∀ (y : Q), ∀ g ∈ N y (m x), F' y = F x) (s : ∀ (y : Q), F' y ≠ 0 → ∃ z J, ∀ (x : P), Set.BijOn J (M x z) {g | g ∈ N y (m x) ∧ x ∈ S... -- L8
theorem mem_rename_range_mul.{u_5, u_6, u_7} {ι : Type u_5} {κ : Type u_6} {κ' : Type u_7} (p : κ → ι) (q : κ' → ι) (h : ∀ (i : ι), i ∈ Set.range p ∪ Set.range q) (P : MvPolynomial ι ℂ) : P ∈ Subalgebra.toSubmodule (MvPolynomial.rename p).range * Subalgebra.toSubmodule (MvPolynomial.rename q).range -- L9
theorem exists_pow_mul_norm_fourier_le {n T : Type} [Fintype n] [NormedAddCommGroup T] [NormedSpace ℝ T] [ProperSpace T] {K : Set (EuclideanSpace ℂ n)} (hK : IsCompact K) (M : ℕ) {c q : T × EuclideanSpace ℂ n → ℂ} (hc : ContDiff ℝ (↑⊤) c) (hq : ContDiff ℝ (↑⊤) q) (h : ∀ (p : T × EuclideanSpace ℂ n), p.2 ∉ K → c p = 0) : ∃ C, ∀ (b : EuclideanSpace ℂ n) (s : T) (a : ℂ) (D : ℝ), ‖(s, a)‖ ≤ 1 → a ≠ 0 → (∀ x ∈ K, ‖Complex.exp (q (s, x) / a)‖ ≤ D) → (‖a‖ * (1 + ‖b‖))... -- L11
theorem exists_contDiff_eventuallyEq.{u_5, u_6} {X : Type u_6} [NormedAddCommGroup X] [NormedSpace ℝ X] {Y : Type u_5} [FiniteDimensional ℝ X] [NormedAddCommGroup Y] [NormedSpace ℝ Y] {f : X → Y} {x : X} (hf : ContDiffAt ℝ ⊤ f x) : ∃ g, ContDiff ℝ (↑⊤) g ∧ g =ᶠ[nhds x] f -- L22
-- ... (+4 additional declarations in src/Lib/General/LinearAlgebra/SmoothMatrices.lean)
```

### `Lib.General.LinearAlgebra.SubmersionZero` (`src/Lib/General/LinearAlgebra/SubmersionZero.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `2` theorems/lemmas, `0` definitions/inductives (`3` reachable kernel constants)
```lean
theorem tensor_eq_zero_of_separating.{u_1, u_2, u_3, u_4} {U : Type u_1} {V : Type u_2} [AddCommGroup U] [AddCommGroup V] {R : Type u_3} {ι : Sort u_4} [CommRing R] [IsDomain R] [IsPrincipalIdealRing R] [_root_.Module R U] [_root_.Module R V] [Module.IsTorsionFree R V] {f : ι → Module.Dual R U} (hf : ∀ {a : U}, (∀ (i : ι), (f i) a = 0) → a = 0) (Z : TensorProduct R U V) (h : ∀ (i : ι), (TensorProduct.lift (LinearMap.lsmul R V ∘ₗ f i)) Z = 0) : Z = 0 -- L2
theorem norm_mulVec_le.{u_1, u_2, u_3} {K : Type u_1} {l : Type u_2} {m : Type u_3} [NormedField K] [IsUltrametricDist K] [Fintype l] [Fintype m] {M : Matrix l m K} {c : ℝ} (h : ∀ (i : l) (j : m), ‖M i j‖ ≤ c) (x : m → K) (o : 0 ≤ c := by simp) : ‖M.mulVec x‖ ≤ c * ‖x‖ -- L3
```

### `Lib.General.LinearAlgebra.ValuedMatrix` (`src/Lib/General/LinearAlgebra/ValuedMatrix.lean`)
- **Imports (1):** `Lib.General.Groups.ValuationPair`
- **Declarations:** `12` theorems/lemmas, `0` definitions/inductives (`16` reachable kernel constants)
```lean
theorem star_aeval.{u_1, u_2} {R : Type u_2} [CommRing R] {A : Type u_1} [StarRing R] [Ring A] [StarRing A] [Algebra R A] [StarModule R A] (x : A) (q : Polynomial R) : star ((Polynomial.aeval x) q) = (Polynomial.aeval (star x)) (Polynomial.map (starRingEnd R) q) -- L4
theorem map_aeval_matrix.{u_1, u_2, u_3} {R : Type u_2} {S : Type u_3} {n : Type u_1} [CommRing R] [CommRing S] [Fintype n] (ψ : R →+* S) (Y : Matrix n n R) (z : Polynomial R) : ((Polynomial.aeval Y) z).map ⇑ψ = (Polynomial.aeval (Y.map ⇑ψ)) (Polynomial.map ψ z) -- L5
theorem twistedNorm_map_eq_prod.{u_1} {S : Type u_1} [CommRing S] {σ : S →+* S} (p : ℕ) (z : Polynomial S) : twistedNorm (Polynomial.map σ) p z = ∏ i ∈ Finset.range p, Polynomial.map (σ ^ i) z -- L6
theorem aeval_semiconj.{u_1, u_2, u_3} {R : Type u_2} {n : Type u_3} {m : Type u_1} [CommRing R] [Fintype n] [Fintype m] {c : Matrix m n R} {x : Matrix n n R} {y : Matrix m m R} (h : c * x = y * c) (q : Polynomial R) : c * (Polynomial.aeval x) q = (Polynomial.aeval y) q * c -- L7
theorem charpoly_dvd_charpoly_aeval_comp.{u_1, u_2} {R : Type u_1} {n : Type u_2} [CommRing R] [Fintype n] {Y : Matrix n n R} (q : Polynomial R) : Y.charpoly ∣ ((Polynomial.aeval Y) q).charpoly.comp q -- L9
theorem isUnit_aeval_iff_isCoprime.{u_1, u_2} {R : Type u_1} {n : Type u_2} [CommRing R] [Fintype n] {Y : Matrix n n R} {z : Polynomial R} : IsUnit ((Polynomial.aeval Y) z) ↔ IsCoprime Y.charpoly z -- L10
-- ... (+6 additional declarations in src/Lib/General/LinearAlgebra/ValuedMatrix.lean)
```

### `Lib.General.Measure.HaarModulus` (`src/Lib/General/Measure/HaarModulus.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Declarations:** `12` theorems/lemmas, `1` definitions/inductives (`15` reachable kernel constants)
```lean
def genIndex.{u_1} {R : Type u_1} [CommRing R] [TopologicalSpace R] [IsTopologicalRing R] [LocallyCompactSpace R] : MulChar R ℝ -- L22
theorem measure_le_of_sub_mem.{u_1} {Z : Type u_1} [AddGroup Z] [MeasurableSpace Z] [MeasurableAdd Z] {ζ : MeasureTheory.Measure Z} [ζ.IsAddRightInvariant] {E K : Set Z} (h : ∀ y ∈ E, ∃ g, ∀ z ∈ E, z - g ∈ K) : ζ E ≤ ζ K -- L4
theorem measure_le_of_div_mem.{u_1} {Z : Type u_1} [Group Z] [MeasurableSpace Z] [MeasurableMul Z] {ζ : MeasureTheory.Measure Z} [ζ.IsMulRightInvariant] {E K : Set Z} (h : ∀ y ∈ E, ∃ g, ∀ z ∈ E, z / g ∈ K) : ζ E ≤ ζ K -- L4
theorem map_restrict_addHaar_eq.{u_1, u_2} {Z : Type u_2} {G : Type u_1} [AddGroup Z] [MeasurableSpace Z] [MeasurableAdd Z] [AddGroup G] [MeasurableSpace G] [MeasurableAdd₂ G] [MeasurableNeg G] (μ : MeasureTheory.Measure Z) [MeasureTheory.SFinite μ] [μ.IsAddLeftInvariant] [μ.IsAddRightInvariant] (η : MeasureTheory.Measure G) [MeasureTheory.SFinite η] (π : Z →+ G) {O : Set Z} {K : Set G} {C : Set Z} [η.IsAddLeftInvariant] (c : Measurable ⇑π) (o : MeasurableSet O... -- L6
theorem map_restrict_haar_eq.{u_1, u_2} {Z : Type u_2} {G : Type u_1} [Group Z] [MeasurableSpace Z] [MeasurableMul Z] [Group G] [MeasurableSpace G] [MeasurableMul₂ G] [MeasurableInv G] (μ : MeasureTheory.Measure Z) [MeasureTheory.SFinite μ] [μ.IsMulLeftInvariant] [μ.IsMulRightInvariant] (η : MeasureTheory.Measure G) [MeasureTheory.SFinite η] (π : Z →* G) {O : Set Z} {K : Set G} {C : Set Z} [η.IsMulLeftInvariant] (c : Measurable ⇑π) (o : MeasurableSet O) (s : ∀ ... -- L6
theorem inv_distribHaarChar_eq_relIndex_div.{u_1, u_2} {A : Type u_1} {G : Type u_2} [Group G] [AddCommGroup A] [TopologicalSpace A] [IsTopologicalAddGroup A] [LocallyCompactSpace A] [DistribMulAction G A] [ContinuousConstSMul G A] [PolishSpace A] (L : AddSubgroup A) (ho : IsOpen ↑L) (hc : IsCompact ↑L) (g : G) : (↑((MeasureTheory.distribHaarChar A) g))⁻¹ = ↑((g • L).relIndex L) / ↑(L.relIndex (g • L)) -- L12
theorem map_haar_eq_smul_of_semiconj.{u_1, u_2} {A : Type u_2} {B : Type u_1} [AddCommGroup A] [TopologicalSpace A] [IsTopologicalAddGroup A] [LocallyCompactSpace A] [AddGroup B] [TopologicalSpace B] [IsTopologicalAddGroup B] [PolishSpace A] [MeasurableSpace B] [BorelSpace B] (μ : MeasureTheory.Measure B) [μ.IsAddHaarMeasure] [MeasurableSpace A] [BorelSpace A] {ν : MeasureTheory.Measure A} [ν.IsAddHaarMeasure] (e : B ≃ₜ+ A) {ψ : A → A} {φ : B → B} (h : ∀ (x : B... -- L18
-- ... (+6 additional declarations in src/Lib/General/Measure/HaarModulus.lean)
```

### `Lib.General.Measure.SubgroupIntegral` (`src/Lib/General/Measure/SubgroupIntegral.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.PartialDerivComm`
- **Declarations:** `3` theorems/lemmas, `15` definitions/inductives (`18` reachable kernel constants)
```lean
def AddSubgroup.Cocpt.{u_1} {G : Type u_1} [AddGroup G] (N : AddSubgroup G) [TopologicalSpace G] : Prop -- L5
def Subgroup.Cocpt.{u_1} {G : Type u_1} [Group G] (N : Subgroup G) [TopologicalSpace G] : Prop -- L5
def Subgroup.FixesLeft.{u_1, u_2} {G : Type u_1} [Group G] (N : Subgroup G) {W : Sort u_2} (F : G → W) : Prop -- L6
def IsAddCutoff.{u_1, u_2} {H : Type u_1} {X : Type u_2} [MeasurableSpace H] [MeasurableSpace X] [VAdd H X] (ν : MeasureTheory.Measure H) (β : X → ENNReal) : Prop -- L7
theorem setIntegral_add_mem.{u_1, u_2} {V : Type u_2} {X : Type u_1} [AddCommGroup V] [MeasurableSpace V] {ν : MeasureTheory.Measure V} [ν.IsAddLeftInvariant] {M : AddSubgroup V} [NormedAddCommGroup X] [NormedSpace ℝ X] [TopologicalSpace V] [IsTopologicalAddGroup V] [BorelSpace V] (F : V → X) {m : V} : m ∈ M → ∫ (x : V) in ↑M, F (m + x) ∂ν = ∫ (x : V) in ↑M, F x ∂ν -- L14
theorem setIntegral_char.{u_2} {V : Type u_2} [AddCommGroup V] [MeasurableSpace V] {ν : MeasureTheory.Measure V} [ν.IsAddLeftInvariant] {M : AddSubgroup V} [TopologicalSpace V] [IsTopologicalAddGroup V] [BorelSpace V] (ho : IsOpen ↑M) {χ : V → ℂ} (h : ∀ (x y : V), χ (x + y) = χ x * χ y) : ∫ (x : V) in ↑M, χ x ∂ν = if ∀ x ∈ M, χ x = 1 then ↑(ν.real ↑M) else 0 -- L15
theorem setIntegral_eq_finsum.{u_1, u_2} {V : Type u_2} {X : Type u_1} [AddCommGroup V] [MeasurableSpace V] {ν : MeasureTheory.Measure V} [ν.IsAddLeftInvariant] {M L : AddSubgroup V} [NormedAddCommGroup X] [NormedSpace ℝ X] [TopologicalSpace V] [IsTopologicalAddGroup V] [BorelSpace V] [MeasureTheory.IsFiniteMeasureOnCompacts ν] [CompleteSpace X] [T2Space V] (hc : IsCompact ↑M) (hL : IsOpen ↑L) {F : V → X} (hF : ∀ (x y : ↥M), -↑x + ↑y ∈ L → F ↑y = F ↑x) : ∫ (x :... -- L18
-- ... (+11 additional declarations in src/Lib/General/Measure/SubgroupIntegral.lean)
```

### `Lib.General.NumberTheory.Embeddings` (`src/Lib/General/NumberTheory/Embeddings.lean`)
- **Imports (1):** `Lib.Adelic.Adeles.CoprimeValuation`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem sum_embeddings_eq_sum_pairs.{u_1, u_2} {E : Type u_1} [Field E] [NumberField.IsTotallyComplex E] [NumberField E] [PlaceEmbedding E] {M : Type u_2} [AddCommMonoid M] (F : (E →+* ℂ) → M) : ∑ σ, F σ = ∑ v, (F (Φ v) + F (NumberField.ComplexEmbedding.conjugate (Φ v))) -- L5
```

### `Lib.General.NumberTheory.FundamentalDomains` (`src/Lib/General/NumberTheory/FundamentalDomains.lean`)
- **Imports (1):** `Lib.Shimura.Uniformisation.PeriodLattice`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`5` reachable kernel constants)
```lean
theorem exists_fundamental_domain_classLattice {E n : Type} [Field E] [CMType E] [Fintype n] (t : RealVectors E n) (ht : IsUnit t) (m : GL n (𝔸f E)) : ∃ F, MeasurableSet F ∧ MeasureTheory.volume.real F = (∏ w, ‖∏ j, t j w‖ ^ 2) / genIndex (↑m).det / ↑(volÔ E) ^ Fintype.card n ∧ ∀ (x : RealVectors E n), ∃! l, ↑l + x ∈ F -- L4
theorem Filling.existsUnique_mul_mem_box.{u_1, u_2, u_3} {G : Type u_1} {ι : Type u_2} [Group G] [Fintype ι] {V : ι → AddGrpCat} (deg : ι → ℕ) (c : G → (i : ι) → ↑(V i)) (inj : Function.Injective c) (Γ : Subgroup G) (L : (x : ι) → AddSubmonoid ↑(V x)) (F : (i : ι) → Set ↑(V i)) (hF : ∀ (i : ι) (v : ↑(V i)), ∃! l, ↑l + v ∈ F i) (hL' : ∀ (i : ι), ∀ l ∈ L i, ∃ γ, c (↑γ) i = l ∧ ∀ (j : ι), j ≠ i → deg j ≤ deg i → c (↑γ) j = c 1 j) (hL : ∀ (γ : ↥Γ) (i : ι), (∀ (j : ... -- L18
theorem Filling.exists_fundamental_domain_im_skew.{u_1} {E : Type u_1} [Field E] [CMType E] [StablyUnram E] (t : NumberField.InfinitePlace E → ℝ) (ht : ∀ (v : NumberField.InfinitePlace E), t v ≠ 0) : ∃ F, MeasurableSet F ∧ MeasureTheory.volume.real F = (∏ v, |t v|) * √√|↑(NumberField.discr E)| ∧ ∀ (x : NumberField.InfinitePlace E → ℝ), ∃! l, ↑l + x ∈ F -- L24
```

### `Lib.General.NumberTheory.LocalProduct` (`src/Lib/General/NumberTheory/LocalProduct.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.Topology.LocalDefs`
- **Declarations:** `1` theorems/lemmas, `1` definitions/inductives (`3` reachable kernel constants)
```lean
def LocProd {E : Type} [Field E] [NumberField E] (P : Finset (FinPlace E)) : Type -- L5
theorem mem_O_locProd {E : Type} [Field E] [NumberField E] {P : Finset (FinPlace E)} {x : LocProd P} : x ∈ SemilocalField.O ↔ ∀ (i : ↥P), Valued.v (x i) ≤ 1 -- L13
```

### `Lib.General.NumberTheory.QuadFieldSplitting` (`src/Lib/General/NumberTheory/QuadFieldSplitting.lean`)
- **Imports (2):** `Lib.General.Analysis.ZpowSum`, `Lib.General.NumberTheory.Embeddings`
- **Declarations:** `28` theorems/lemmas, `13` definitions/inductives (`54` reachable kernel constants)
```lean
def chiK (d : ℕ) [Fact (Nat.Prime d)] : DirichletCharacter ℤ d -- L7
def quadTwist {N : ℕ} (χ : DirichletCharacter ℂ N) (d : ℕ) [Fact (Nat.Prime d)] : DirichletCharacter ℂ (N * d) -- L9
def entireL {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) : ℂ → ℂ -- L11
def chowlaSelbergConst (d : ℕ) [Fact (Nat.Prime d)] : ℝ -- L12
theorem chiK_eq_legendreSym (d : ℕ) [Fact (Nat.Prime d)] (n : ℕ) : (chiK d) ↑n = legendreSym d ↑n -- L8
theorem PrimeSevenModEight.mod_eight {d : ℕ} [self : PrimeSevenModEight d] : d % 8 = 7 -- L14
theorem PrimeSevenModEight.toFact {d : ℕ} [self : PrimeSevenModEight d] : Fact (Nat.Prime d) -- L14
theorem totient_mul_totient_le_finrank (d n : ℕ) [NeZero n] {M : Type} [Field M] [CharZero M] {x y : M} [NeZero d] [NumberField M] (c : n.Coprime d) (hx : IsPrimitiveRoot x n) (hy : IsPrimitiveRoot y d) : d.totient * n.totient ≤ Module.finrank ℚ M -- L17
-- ... (+33 additional declarations in src/Lib/General/NumberTheory/QuadFieldSplitting.lean)
```

### `Lib.General.NumberTheory.UpsilonValues` (`src/Lib/General/NumberTheory/UpsilonValues.lean`)
- **Imports (2):** `Lib.Adelic.Unitary.CongruenceLevel`, `Lib.ClassField.HeckeCharacter.CharacterDefs`
- **Declarations:** `14` theorems/lemmas, `8` definitions/inductives (`26` reachable kernel constants)
```lean
inductive SplittingChar.{u_1} (E : Type u_1) [Field E] [CMType E] : Type u_1 -- L5
def SplittingChar.υ.{u_1} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : CMType E} [self : SplittingChar E] : HeckeChar E -- L6
def WeilData.toSplittingChar.{u_1} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : CMType E} [self : WeilData E] : SplittingChar E -- L9
inductive WeilData.{u_1} (E : Type u_1) [Field E] [CMType E] : Type u_1 -- L9
theorem SplittingChar.υ_unit.{u_1} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : CMType E} [self : SplittingChar E] (x : (𝔸 E)ˣ) : (Units.map (MonoidHom.snd (NumberField.InfinitePlace E → ℂ) (𝔸f E))) x ∈ (Ô E).units → ↑(↑SplittingChar.υ x) = ∏ w, (↑x).1 w / ↑‖(↑x).1 w‖ -- L7
theorem SplittingChar.υ_star.{u_1} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : CMType E} [self : SplittingChar E] (x : (𝔸 E)ˣ) : ↑SplittingChar.υ (star x) = (↑SplittingChar.υ x)⁻¹ -- L8
theorem WeilData.toStablyUnram.{u_1} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : CMType E} [self : WeilData E] : StablyUnram E -- L9
theorem WeilData.star_j.{u_1} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : CMType E} [self : WeilData E] : star WeilData.j = -WeilData.j -- L11
-- ... (+14 additional declarations in src/Lib/General/NumberTheory/UpsilonValues.lean)
```

### `Lib.General.NumberTheory.ZeroSymmetry` (`src/Lib/General/NumberTheory/ZeroSymmetry.lean`)
- **Imports (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`5` reachable kernel constants)
```lean
theorem classNumber_le.{u_1} (F : Type u_1) [Field F] [NumberField F] : NumberField.classNumber F ≤ (2 ^ Module.finrank ℚ F * (NumberField.discr F).natAbs) ^ (Module.finrank ℚ F + 1) -- L21
theorem sum_eq_add_sum_units.{u_1} {N : ℕ} [Fact (Nat.Prime N)] {V : Type u_1} [AddCommMonoid V] (f : ZMod N → V) : ∑ c, f c = f 0 + ∑ c, f ↑c -- L30
theorem prod_euler_factor_ne_zero {N : ℕ} (χ : DirichletCharacter ℂ N) {M : ℕ} {s : ℂ} (h0 : s.re ≠ 0) : ∏ p ∈ M.primeFactors, (1 - χ ↑p * ↑p ^ (-s)) ≠ 0 -- L35
theorem exists_isPrimitive_changeLevel_eq {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) : ∃ M, ∃ (f : M ∣ N), ∃ ψ, NeZero M ∧ ψ.IsPrimitive ∧ (DirichletCharacter.changeLevel f) ψ = χ -- L38
theorem LFunction_one_sub_eq_zero {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ) (h0 : s.re ≠ 0) (h1 : s ≠ 1) (hs : DirichletCharacter.LFunction χ s = 0) : χ.gammaFactor s = 0 ∨ DirichletCharacter.LFunction χ⁻¹ (1 - s) = 0 -- L39
```

### `Lib.General.Topology.LocalDefs` (`src/Lib/General/Topology/LocalDefs.lean`)
- **Imports (2):** `Lib.Adelic.Witt.FrameAction`, `Lib.Weil.GaussSum.LocalHomUnit`
- **Declarations:** `18` theorems/lemmas, `15` definitions/inductives (`38` reachable kernel constants)
```lean
def schwartzBruhat.{u_1} {X : Type u_1} [TopologicalSpace X] (s : Set X) : Submodule ℂ (X → ℂ) -- L4
def SemilocalField.toTopologicalSpace.{u_1} {F : Type u_1} [self : SemilocalField F] : TopologicalSpace F -- L18
def SemilocalField.toCommRing.{u_1} {F : Type u_1} [self : SemilocalField F] : CommRing F -- L18
inductive SemilocalField.{u_1} (F : Type u_1) : Type u_1 -- L18
theorem schwartzBruhat.comp.{u_1, u_2} {X : Type u_1} [TopologicalSpace X] {s : Set X} {φ : X → ℂ} {Y : Type u_2} [TopologicalSpace Y] [T2Space X] {t : Set Y} (h : φ ∈ schwartzBruhat s) {f : Y → X} (g : X → Y) (hs : Set.MapsTo g s t) (hf : Continuous f := by fun_prop) (hg : Continuous g := by fun_prop) (hi : Function.LeftInverse g f := by intro; aesop) : φ ∘ f ∈ schwartzBruhat t -- L6
theorem schwartzBruhat.isLocallyConstant_curry.{u_1, u_2, u_3} {X : Type u_1} [TopologicalSpace X] {s : Set X} {φ : X → ℂ} {Γ : Type u_3} {Y : Type u_2} [TopologicalSpace Γ] [TopologicalSpace Y] (h : φ ∈ schwartzBruhat s) (f : Γ → Y → X) (g : Γ → X → Y) (hi : ∀ (γ : Γ) (y : Y), g γ (f γ y) = y := by simp) (hf : Continuous ↿f := by fun_prop) (hg : Continuous ↿g := by fun_prop) : IsLocallyConstant fun γ y ↦ φ (f γ y) -- L9
theorem integral_mem_of_isLocallyConstant.{u_1, u_2} {Y : Type u_1} {Z : Type u_2} [TopologicalSpace Y] [MeasurableSpace Y] [BorelSpace Y] [CompactSpace Y] (μ : MeasureTheory.Measure Y) [MeasureTheory.IsFiniteMeasure μ] {f : Y → Z → ℂ} (l : IsLocallyConstant f) {P : Submodule ℂ (Z → ℂ)} (h : ∀ (g : Y), f g ∈ P) : (fun x ↦ ∫ (g : Y), f g x ∂μ) ∈ P -- L15
theorem SemilocalField.toIsTopologicalRing.{u_1} {F : Type u_1} [self : SemilocalField F] : IsTopologicalRing F -- L18
-- ... (+25 additional declarations in src/Lib/General/Topology/LocalDefs.lean)
```

## Lib.LocalGL

### `Lib.LocalGL.Green.CuspidalAtScalars` (`src/Lib/LocalGL/Green/CuspidalAtScalars.lean`)
- **Imports (2):** `Lib.General.Combinatorics.Average`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Declarations:** `74` theorems/lemmas, `36` definitions/inductives (`151` reachable kernel constants)
```lean
def virtualChars.{u_1, u_2} (S : Type u_1) [CommSemiring S] [Algebra S ℂ] (G : Type u_2) [Group G] : Subalgebra S (G → ℂ) -- L9
def IsCentralProj.{u_1} {H : Type u_1} [Group H] (e : MonoidAlgebra ℂ H) : Prop -- L38
def piTensorElem.{u_1, u_2} {ι : Type u_1} [Fintype ι] {G : ι → Type u_2} [(i : ι) → Group (G i)] [∀ (i : ι), Finite (G i)] : ((i : ι) → MonoidAlgebra ℂ (G i)) →* MonoidAlgebra ℂ ((i : ι) → G i) -- L39
def SimClass.{u_1} (k : Type u_1) [Field k] : Type u_1 -- L60
theorem IsChar.mul.{u_1} {G : Type u_1} [Group G] {χ ψ : G → ℂ} : IsChar χ → IsChar ψ → IsChar (χ * ψ) -- L6
theorem isChar_monoidHom.{u_1} {G : Type u_1} [Group G] (l : G →* ℂ) : IsChar ⇑l -- L7
theorem isChar_of_mem_virtualChars.{u_1} {G : Type u_1} [Group G] {f : G → ℂ} (h : f ∈ virtualChars ℕ G) : IsChar f -- L10
theorem IsChar.comp.{u_1, u_2} {G : Type u_2} [Group G] {χ : G → ℂ} (h : IsChar χ) {H : Type u_1} [Group H] (p : H →* G) : IsChar (χ ∘ ⇑p) -- L15
-- ... (+102 additional declarations in src/Lib/LocalGL/Green/CuspidalAtScalars.lean)
```

### `Lib.LocalGL.Green.GreenTau` (`src/Lib/LocalGL/Green/GreenTau.lean`)
- **Imports (1):** `Lib.LocalGL.Green.CuspidalAtScalars`
- **Declarations:** `12` theorems/lemmas, `1` definitions/inductives (`16` reachable kernel constants)
```lean
def charName.{u_1, u_2} {k : Type u_1} {K : Type u_2} [Field k] [Finite k] [Field K] [Algebra k K] (T : MulChar K ℂ) [IsFaithfulMulChar K T] : MulChar k ℂ ≃* kˣ -- L16
theorem r4.{u_2} {K : Type u_2} [Field K] (T : MulChar K ℂ) {Q : ℕ} {x y z : K} (hQ : 2 ≤ Q) (hx : x ^ (Q - 1) = 1) : y ^ (Q - 1) = 1 → z ^ (Q - 1) = 1 → (thetaChar T Q (x * y)) z = (thetaChar T Q x) z * (thetaChar T Q y) z -- L13
theorem s11_j8.{u_2} {K : Type u_2} [Field K] (T : MulChar K ℂ) {Q : ℕ} {x y z : K} (hQ : 2 ≤ Q) (hx : x ^ (Q - 1) = 1) {m r a : ℕ} (h : 2 ≤ m) (e : m = Q ^ r) (o : x ^ a = y) : z ^ (m - 1) = 1 → (thetaChar T m y) z = (thetaChar T Q x) (z ^ ∑ i ∈ Finset.range r, Q ^ i) ^ a -- L14
theorem thetaChar_charName.{u_1, u_2} {k : Type u_1} {K : Type u_2} [Field k] [Finite k] [Field K] [Algebra k K] (T : MulChar K ℂ) [IsFaithfulMulChar K T] (χ : MulChar k ℂ) (y : k) : (thetaChar T (Nat.card k) ((algebraMap k K) ↑((charName T) χ))) ((algebraMap k K) y) = χ y -- L22
theorem charName_pow_eq_one.{u_1, u_2} {k : Type u_1} {K : Type u_2} [Field k] [Finite k] [Field K] [Algebra k K] {T : MulChar K ℂ} [IsFaithfulMulChar K T] {χ : MulChar k ℂ} {M : ℕ} (h : χ ^ M = 1) : ↑((charName T) χ) ^ M = 1 -- L23
theorem y0.{u_1, u_2, u_3} {k : Type u_1} {K : Type u_2} [Field k] [Finite k] [Field K] [Algebra k K] (η : K → ℂ) {L : Type u_3} [Field L] [Finite L] [Algebra k L] (φ : L →ₐ[k] K) (B : Hall k) : Hall.q0 (Module.finrank k L) (Hall.greenCuspidal k η) B.mulMu = finMean fun z ↦ (starRingEnd ℂ) (η (φ ↑z)) * B (simClassOf (LinearMap.mulLeft k ↑z)) -- L25
theorem gt_v2.{u_1, u_2} {k : Type u_2} {K : Type u_1} [Field k] [Finite k] [Field K] [Algebra k K] {P : Polynomial k} (T : MulChar K ℂ) (hP : Irreducible P) (hm : P.Monic) : (labelChar T) P = greenTau T P -- L50
-- ... (+6 additional declarations in src/Lib/LocalGL/Green/GreenTau.lean)
```

### `Lib.LocalGL.Green.LabelIdempotents` (`src/Lib/LocalGL/Green/LabelIdempotents.lean`)
- **Imports (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.LocalGL.Green.GreenTau`
- **Declarations:** `47` theorems/lemmas, `10` definitions/inductives (`75` reachable kernel constants)
```lean
def DescendsOnCoset.{u_1, u_2, u_3} {E : Type u_1} {Γ : Type u_2} {G : Type u_3} [Group E] [Group Γ] (π : E →* Γ) (σ : Γ) (j : G → E) (h : E → ℂ) (f : G → ℂ) : Prop -- L43
inductive Q0.{u_1, u_2, u_3} {E : Type u_1} {Γ : Type u_2} {G : Type u_3} [Group E] [Group Γ] [Group G] (π : E →* Γ) (σ : Γ) (j : G →* E) (r : G → E) : Prop -- L46
def galActionGL.{u_1, u_2, u_4} (k : Type u_1) (k' : Type u_2) [Field k] [Field k'] [Algebra k k'] (n : Type u_4) [Fintype n] : Gal(k'/k) →* MulAut (GL n k') -- L140
def GalSemidirect.{u_1, u_2, u_4} (k : Type u_1) (k' : Type u_2) [Field k] [Field k'] [Algebra k k'] (n : Type u_4) [Fintype n] : Type (max (max u_2 u_4) u_2) -- L142
theorem faithfulChar_injective.{u_1} {k : Type u_1} [Field k] [Finite k] : IsFaithfulMulChar (AlgebraicClosure k) (faithfulChar k) -- L5
theorem IsLabel.q9.{u_1, u_2} {k : Type u_2} {r : ℕ} (K : Type u_1) [Field k] [Field K] [Algebra k K] {c : Polynomial k} [IsAlgClosed K] {p : ℕ → Polynomial k → Prop} (hc : IsLabel r c) (h1 : p 0 1) (h : ∀ (P : Polynomial k) (r : ℕ) (c : Polynomial k) (ξ : K), P.Monic → Irreducible P → P.coeff 0 ≠ 0 → (Polynomial.aeval ξ) P = 0 → p r c → p (P.natDegree + r) (P * c)) : p r c -- L18
theorem IsLabel.map.{u_1, u_2} {k : Type u_1} {r : ℕ} (K : Type u_2) [Field k] [Finite k] [Field K] [Algebra k K] {c : Polynomial k} (hc : IsLabel r c) : IsLabel r (Polynomial.map (algebraMap k K) c) -- L23
theorem labelChar_degree_bounds.{u_1, u_2, u_3} {k : Type u_1} {n : Type u_2} (K : Type u_3) [Field k] [Finite k] [Field K] [Algebra k K] {T : MulChar K ℂ} [IsFaithfulMulChar K T] [Fintype n] {c : Polynomial k} (hc : IsLabel (Fintype.card n) c) : have d := ((labelChar T) c).evalGL 1; 0 ≤ d.re ∧ ↑((1 - ↑(Fintype.card n) / ↑(Nat.card k)) / ↑(Nat.card k) ^ Fintype.card n) ≤ d / ↑(Nat.card (GL n k)) * star d -- L25
-- ... (+49 additional declarations in src/Lib/LocalGL/Green/LabelIdempotents.lean)
```

### `Lib.LocalGL.Iwahori.ExponentOfLabel` (`src/Lib/LocalGL/Iwahori/ExponentOfLabel.lean`)
- **Imports (2):** `Lib.LocalGL.Green.LabelIdempotents`, `Lib.LocalGL.Iwahori.SortedExponents`
- **Declarations:** `7` theorems/lemmas, `0` definitions/inductives (`10` reachable kernel constants)
```lean
theorem sum_evalGL_prod_eq_zero_iff.{u_1, u_2, u_3, u_4} {k : Type u_2} {n : Type u_3} {V : Type u_4} {ι : Type u_1} [Field k] [Finite k] [Fintype n] [AddCommGroup V] [_root_.Module ℂ V] [LinearOrder ι] (b : n → ι) [Fintype ι] {F : ι → Hall k} (hF : ∀ (a : ι), Lift ℕ (F a) (F a)) (A : GL n k → Module.End ℂ V) {v : V} (h : ∀ (g x : GL n k), (A g) ((A x) v) = (A (g * x)) v) : ∑ᶠ (g : GL n k), star ((∏ a, Hall.rankPart (Fintype.card { i // b i = a }) (F a)).evalGL... -- L6
theorem evalGL_detChar.{u_1, u_2} {k : Type u_1} {n : Type u_2} [Field k] [Fintype n] (χ : MulChar k ℂ) (g : GL n k) : (detChar χ).evalGL g = χ (↑g).det -- L18
theorem b1.{u_1, u_2, u_3, u_4} {k : Type u_1} {k' : Type u_3} {n : Type u_2} {K : Type u_4} {r : ℕ} [Field k] [Field k'] [Algebra k k'] [Finite k] [Finite k'] [Fintype n] [Field K] [Algebra k K] [Algebra k' K] (T : MulChar K ℂ) [IsFaithfulMulChar K T] (σ : Gal(k'/k)) {c : Polynomial k'} (hc : IsLabel r c) (g : GL n k') : ((labelChar T) c).evalGL ((Matrix.GeneralLinearGroup.map ↑σ) g) = ((labelChar T) (Polynomial.map (↑σ) c)).evalGL g -- L61
theorem lift_detChar.{u_1, u_3, u_4} {k : Type u_1} {k' : Type u_3} {K : Type u_4} [Field k] [Field k'] [Algebra k k'] [Finite k] [Finite k'] [Field K] [Algebra k K] [Algebra k' K] [IsScalarTower k k' K] (T : MulChar K ℂ) [IsFaithfulMulChar K T] {χ : MulChar k ℂ} {χ' : MulChar k' ℂ} (h : ↑((charName T) χ') = (algebraMap k k') ↑((charName T) χ)) : Lift ℕ (detChar χ) (detChar χ') -- L73
theorem DescendsTo.r0.{u_1, u_2, u_3} {k : Type u_1} {k' : Type u_3} {n : Type u_2} [Field k] [Field k'] [Algebra k k'] [Finite k] [Finite k'] [Fintype n] (hp : Nat.Prime (Module.finrank k k')) {F G : Hall k} {Φ Ψ : GalSemidirect k k' n → ℂ} (v : IsClassFunction Φ) (w : IsClassFunction Ψ) (l : DescendsTo Φ F) (m : DescendsTo Ψ G) : have N := ↑(Nat.card Gal(k'/k)); N * classInner Φ Ψ = classInner (Φ ∘ ⇑SemidirectProduct.inl) (Ψ ∘ ⇑SemidirectProduct.inl) + (N - 1... -- L82
theorem shintani_lift_labelChar.{u_1, u_3, u_4} {k : Type u_1} {k' : Type u_3} {K : Type u_4} {r : ℕ} [Field k] [Field k'] [Algebra k k'] [Finite k] [Finite k'] [Field K] [Algebra k K] [Algebra k' K] [IsScalarTower k k' K] (hp : Nat.Prime (Module.finrank k k')) (T : MulChar K ℂ) [IsFaithfulMulChar K T] {c : Polynomial k} (hc : IsLabel r c) : Lift ℕ ((labelChar T) c) ((labelChar T) (Polynomial.map (algebraMap k k') c)) -- L88
-- ... (+1 additional declarations in src/Lib/LocalGL/Iwahori/ExponentOfLabel.lean)
```

### `Lib.LocalGL.Iwahori.HeckeCounts` (`src/Lib/LocalGL/Iwahori/HeckeCounts.lean`)
- **Imports (1):** `Lib.LocalGL.Iwahori.SortedExponents`
- **Declarations:** `10` theorems/lemmas, `2` definitions/inductives (`16` reachable kernel constants)
```lean
def iwahoriDegree.{u_1} {E : Type u_1} [Field E] [NumberField E] {w : FinPlace E} {N : ℕ} (t : Fin N → (LocField w)ˣ) : ℂ -- L6
def partialHecke.{u_1, u_2} {E : Type u_1} {V : Type u_2} [Field E] [NumberField E] {w : FinPlace E} [AddCommGroup V] [_root_.Module ℂ V] {N : ℕ} (ρ : Representation ℂ (GL (Fin N) (LocField w)) V) (r j : ℕ) : Module.End ℂ V -- L31
theorem hecke_dominant_eq_iwahoriDegree_smul.{u_1, u_2} {E : Type u_1} {V : Type u_2} [Field E] [NumberField E] {w : FinPlace E} [AddCommGroup V] [_root_.Module ℂ V] {N : ℕ} {ρ : Representation ℂ (GL (Fin N) (LocField w)) V} {x : V} [IsSmoothRep ρ] {t : Fin N → (LocField w)ˣ} (ht : t ∈ dominantTorus) (hx : x ∈ levelSpace ρ proIwahori) : (heckeFun ρ proIwahori ((iwahoriDoubleCoset t).indicator 1)) x = iwahoriDegree t • (compactMean ρ proIwahori) ((ρ (diagGL t)) x) -- L7
theorem coe_normAbsChar_locField.{u_1} {E : Type u_1} [Field E] [NumberField E] {w : FinPlace E} (x : (LocField w)ˣ) : ↑(normAbsChar x) = ↑‖↑x‖ -- L25
theorem heckeCoset_mulSingle_zero_eq.{u_1, u_2} {E : Type u_1} {V : Type u_2} [Field E] [NumberField E] {w : FinPlace E} [AddCommGroup V] [_root_.Module ℂ V] {N : ℕ} {ρ : Representation ℂ (GL (Fin N) (LocField w)) V} {ϖ : (LocField w)ˣ} {x : V} (hϖ : Valued.v ↑ϖ = WithZero.exp (-1)) [IsSmoothRep ρ] [NeZero N] (h : x ∈ levelSpace ρ proIwahori) : have t := Pi.mulSingle 0 ϖ; t ∈ dominantTorus ∧ (heckeCoset ρ proIwahori (diagGL t)) x = ↑w.q ^ (N - 1) • (compactMean... -- L26
theorem partialHecke_zero_eq_heckeGL.{u_1, u_2} {E : Type u_2} {V : Type u_1} [Field E] [NumberField E] {w : FinPlace E} [AddCommGroup V] [_root_.Module ℂ V] {N j : ℕ} {ρ : Representation ℂ (GL (Fin N) (LocField w)) V} : partialHecke ρ 0 j = heckeGL ρ j -- L39
theorem b3.{u_1, u_2} {E : Type u_2} {V : Type u_1} [Field E] [NumberField E] {w : FinPlace E} [AddCommGroup V] [_root_.Module ℂ V] {N j : ℕ} {ρ : Representation ℂ (GL (Fin N) (LocField w)) V} : partialHecke ρ N (j + 1) = 0 -- L40
theorem s11_k6.{u_1, u_2} {E : Type u_2} {V : Type u_1} [Field E] [NumberField E] {w : FinPlace E} [AddCommGroup V] [_root_.Module ℂ V] {N j : ℕ} {ρ : Representation ℂ (GL (Fin N) (LocField w)) V} {m : ℕ} {x : V} (hx : x ∈ levelSpace ρ (Kw (Fin N) w)) : (partialHecke ρ m j) x ∈ levelSpace ρ (blockParahoric fun x ↦ x + 1 - m) -- L44
-- ... (+4 additional declarations in src/Lib/LocalGL/Iwahori/HeckeCounts.lean)
```

### `Lib.LocalGL.Iwahori.SortedExponents` (`src/Lib/LocalGL/Iwahori/SortedExponents.lean`)
- **Imports (1):** `Lib.Shimura.IntegralModel.NeatLevel`
- **Declarations:** `20` theorems/lemmas, `4` definitions/inductives (`43` reachable kernel constants)
```lean
def s08_r8.{u_1} {G : Type u_1} [Group G] : Representation ℂ G (G → ℂ) -- L10
def IsOperatorOf.{u_1, u_2} {G : Type u_1} {W : Type u_2} [Group G] [AddCommGroup W] [_root_.Module ℂ W] (π : Representation ℂ G W) (K : Subgroup G) (T : Module.End ℂ (SubmoduleElem (levelSpace π K))) (f : G → ℂ) : Prop -- L11
def cyclicSpan.{u_1, u_2} {G : Type u_1} {V : Type u_2} [Group G] [AddCommGroup V] [_root_.Module ℂ V] (ρ : Representation ℂ G V) (y : V) : Submodule ℂ V -- L18
def iwahoriDoubleCoset.{u_1} {F : Type u_1} {N : ℕ} [Field F] [Valued F (WithZero (Multiplicative ℤ))] (t : Fin N → Fˣ) : Set (GL (Fin N) F) -- L31
theorem coeff_heckePoly {R : Type} [CommRing R] (q N : ℕ) (t : ℕ → R) (j : ℕ) : (heckePoly q N t).coeff j = ↑(if j ≤ N then (-1) ^ (N - j) * ↑q ^ (N - j).choose 2 else 0) * t (N - j) -- L5
theorem HasHeckePolyAt.isMonicOfDegree {E n M : Type} [Field E] [CMType E] [Fintype n] {f : Gf E n → M → ℂ} (hf : f ≠ 0) {w : FinPlace E} {hw : star w ≠ w} {P : Polynomial ℂ} : HasHeckePolyAt f w hw P → P.IsMonicOfDegree (Fintype.card n) -- L7
theorem r9.{u_1} {G : Type u_1} [Group G] {K : Subgroup G} {k g : G} : k ∈ K → (↑K).indicator 1 (k * g) = (↑K).indicator 1 g -- L13
theorem IsOperatorOf.t3.{u_1, u_2, u_3} {G : Type u_2} {G' : Type u_1} {W : Type u_3} [Group G] [Group G'] [AddCommGroup W] [_root_.Module ℂ W] {π : Representation ℂ G W} {K : Subgroup G} {J : Subgroup G'} {f : G → ℂ} {F : G' → ℂ} {T : Module.End ℂ (SubmoduleElem (levelSpace π K))} {φ : G → ℂ} {a : G' →* G} {s : ∀ x ∈ levelSpace π K, (heckeFun (MonoidHom.comp π a) J F) x ∈ levelSpace π K} (hF : HasFiniteCosets J F) (e : φ = (heckeFun (MonoidHom.comp s08_r8 a) J... -- L14
-- ... (+16 additional declarations in src/Lib/LocalGL/Iwahori/SortedExponents.lean)
```

### `Lib.LocalGL.TaylorWiles.AuxPlaceOperators` (`src/Lib/LocalGL/TaylorWiles/AuxPlaceOperators.lean`)
- **Imports (1):** `Lib.LocalGL.TaylorWiles.HeckeAlgebra`
- **Declarations:** `6` theorems/lemmas, `3` definitions/inductives (`12` reachable kernel constants)
```lean
def BaseLevel.s11_x4 {ℓ : ℕ} {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {J : Type} {ν : ℕ} [Algebra E Ω] (Q : TaylorWilesPlaces E J (ℓ ^ ν)) : ((j : J) → GL (Fin (Fintype.card n)) (ResField (Q.w j))) ≃* ((j : J) → GL n (ResField (Q.w j))) -- L7
def BaseLevel.localOps {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {J : Type} {ν c : ℕ} (D : BaseLevel V κ c) [Algebra E Ω] (Q : TaylorWilesPlaces E J (ℓ ^ ν)) (j : J) : Subalgebra EllAdicIntegers ↥(BaseLevel.integralEnd Q.w) -- L8
def BaseLevel.residueRep {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {ν c : ℕ} (D : BaseLevel V κ c) [Algebra E Ω] (Q : TaylorWilesPlaces E J (ℓ ^ ν)) : ((j : J) → GL (Fin (Fintype.card n)) (ResField (Q.w j))) →* ↥(BaseLevel.integralEnd Q.w) -- L10
theorem BaseLevel.mem_baseLevel_iff_residueRep_fixed {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {ν c : ℕ} {D : BaseLevel V κ c} [Algebra E Ω] {Q : TaylorWilesPlaces E J (ℓ ^ ν)} {y : SubmoduleElem (BaseLevel.formsOfLevel Q.w)} : ↑y ∈ BaseLevel.formsOfLevel ![] ↔ ∀ (g : (j : J) → GL (Fin (Fintype.card n)) (ResField (Q.w j))), ↑((D.residueRep Q) g) y = y -- L17
theorem BaseLevel.localOps.commute_heckeAction {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {ν c : ℕ} {D : BaseLevel V κ c} [Algebra E Ω] {Q : TaylorWilesPlaces E J (ℓ ^ ν)} {j : J} {a : ↥(BaseLevel.integralEnd Q.w)} (ha : a ∈ D.localOps Q j) (t : ↥(BaseLevel.heckeAlgebra Q.w)) : Commute (BaseLevel.heckeAction t) a -- L19
theorem BaseLevel.residueRep_mulSingle {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {ν c : ℕ} {D : BaseLevel V κ c} [Algebra E Ω] {Q : TaylorWilesPlaces E J (ℓ ^ ν)} {j : J} (hQ : ∀ (j : J), BaseLevel.IsOffLevel ![] (Q.w j)) (k : ↥(Kw (Fin (Fintype.card n)) (Q.w j))) (y : SubmoduleElem (BaseLevel.formsOfLevel Q.w)) : ↑(↑((D.residueRep Q) (Pi.mulSingle j (reduceGL... -- L22
theorem BaseLevel.residueRep_mem_localOps {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {ν c : ℕ} {D : BaseLevel V κ c} [Algebra E Ω] {Q : TaylorWilesPlaces E J (ℓ ^ ν)} {j : J} (hQ : ∀ (j : J), BaseLevel.IsOffLevel ![] (Q.w j)) (g : GL (Fin (Fintype.card n)) (ResField (Q.w j))) : (D.residueRep Q) (Pi.mulSingle j g) ∈ D.localOps Q j -- L24
theorem BaseLevel.exists_localOps_aeval_hecke {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {J : Type} {ν c : ℕ} {D : BaseLevel V κ c} [Algebra E Ω] {Q : TaylorWilesPlaces E J (ℓ ^ ν)} {j : J} (hQ : ∀ (j : J), BaseLevel.IsOffLevel ![] (Q.w j)) {a : ↥(BaseLevel.integralEnd Q.w)} (ha : a ∈ D.localOps Q j) (g : GL (Fin (Fintype.card n)) (LocField (Q.frobData j).w)) (G : Polynomial EllAdicI... -- L27
-- ... (+1 additional declarations in src/Lib/LocalGL/TaylorWiles/AuxPlaceOperators.lean)
```

### `Lib.LocalGL.TaylorWiles.HeckeAlgebra` (`src/Lib/LocalGL/TaylorWiles/HeckeAlgebra.lean`)
- **Imports (1):** `Lib.Adelic.CuspForms.BaseLevel`
- **Declarations:** `6` theorems/lemmas, `4` definitions/inductives (`18` reachable kernel constants)
```lean
def BaseLevel.diagOp {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {c : ℕ} {D : BaseLevel V κ c} {J : Type} {L : J → FinPlace E} (t : ↑(BaseLevel.Eigensystem L) → PadicAlgCl ℓ) : Module.End ℂ (SubmoduleElem (V.forms κ)) -- L15
def BaseLevel.systemAction {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {c : ℕ} {D : BaseLevel V κ c} {J : Type} [Finite J] {L : J → FinPlace E} : (↑(BaseLevel.Eigensystem L) → PadicAlgCl ℓ) →ₐ[EllAdicIntegers] BaseLevel.FormEnd L -- L23
def BaseLevel.heckeAlgebra {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {c : ℕ} {D : BaseLevel V κ c} {J : Type} [Finite J] (L : J → FinPlace E) : Subalgebra EllAdicIntegers (↑(BaseLevel.Eigensystem L) → PadicAlgCl ℓ) -- L24
def BaseLevel.heckeAction {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {c : ℕ} {D : BaseLevel V κ c} {J : Type} [Finite J] {L : J → FinPlace E} : ↥(BaseLevel.heckeAlgebra L) →ₐ[EllAdicIntegers] ↥(BaseLevel.integralEnd L) -- L25
theorem BaseLevel.eventually_isOffLevel {ℓ : ℕ} [ThePrime ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {c : ℕ} {D : BaseLevel V κ c} {J : Type} [Finite J] {L : J → FinPlace E} : ∀ᶠ (w : FinPlace E) in Filter.cofinite, BaseLevel.IsOffLevel L w -- L10
theorem BaseLevel.formsOfLevel_le_levelSpace {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {c : ℕ} {D : BaseLevel V κ c} {J : Type} [Finite J] {L : J → FinPlace E} : BaseLevel.formsOfLevel L ≤ levelSpace (V.formTranslation κ) (Kf E n ⊓ Gf.trivialOn n ↑(⋯.toFinset ∪ D.S)) -- L13
theorem BaseLevel.diagOp_apply {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {c : ℕ} {D : BaseLevel V κ c} {J : Type} {L : J → FinPlace E} (t : ↑(BaseLevel.Eigensystem L) → PadicAlgCl ℓ) (x : ↑(BaseLevel.Eigensystem L)) {f : SubmoduleElem (V.forms κ)} (m : f ∈ ↑↑x) : (BaseLevel.diagOp t) f = ιℓ.symm (t x) • f -- L17
theorem BaseLevel.formsOfLevel_le_of_eigensystem {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {c : ℕ} {D : BaseLevel V κ c} {J : Type} [Finite J] {L : J → FinPlace E} {N : Submodule ℂ ↥(V.forms κ)} (H : ∀ (x : ↑(BaseLevel.Eigensystem L)), ↑↑x ⊓ BaseLevel.formsOfLevel L ≤ N) : BaseLevel.formsOfLevel L ≤ N -- L19
-- ... (+2 additional declarations in src/Lib/LocalGL/TaylorWiles/HeckeAlgebra.lean)
```

### `Lib.LocalGL.TraceFormula.ChangingSigns` (`src/Lib/LocalGL/TraceFormula/ChangingSigns.lean`)
- **Imports (3):** `Lib.ClassField.Global.CMNorms`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`, `Lib.Shimura.IntegralModel.NeatLevel`
- **Declarations:** `5` theorems/lemmas, `2` definitions/inductives (`11` reachable kernel constants)
```lean
def IsEllipticSimilitude {E n : Type} [Field E] [Fintype n] [CMType E] (ν : ℚ) (y : GL n E) (β : Matrix n n E) : Prop -- L31
def HasSignType {E n : Type} [Field E] [Fintype n] [CMType E] (ε : NumberField.InfinitePlace E → n → ℤˣ) (ν : ℚ) (y : GL n E) (F : Set (Matrix n n (𝔸f E))) (x : GL n (𝔸f E)) : Prop -- L32
theorem roots_eq_map_numberedRoots {E n : Type} [Field E] [Fintype n] {y : GL n E} (h : (↑y).charpoly.Separable) (t : E →+* ℂ) : (Polynomial.map t (↑y).charpoly).roots = Multiset.map (⇑(numberedRoots t (↑y).charpoly)) Finset.univ.val -- L26
theorem isRoot_numberedRoots {E n : Type} [Field E] [Fintype n] {y : GL n E} (h : (↑y).charpoly.Separable) (t : E →+* ℂ) (i : n) : (↑((Matrix.GeneralLinearGroup.map t) y)).charpoly.IsRoot ((numberedRoots t (↑y).charpoly) i) -- L28
theorem eval_interpolate_univ_node {n : Type} [Fintype n] (r : n ↪ ℂ) (f : n → ℂ) (i : n) : Polynomial.eval (r i) ((Lagrange.interpolate Finset.univ ⇑r) f) = f i -- L30
theorem exists_eigenbasis_diag_form {E n : Type} [Field E] [Fintype n] {y : GL n E} [CMType E] {ν : ℚ} {β : Matrix n n E} (h : IsEllipticSimilitude ν y β) (w : NumberField.InfinitePlace E) (σ : Equiv.Perm n) : have x := fun i ↦ (numberedRoots (Φ w) (↑y).charpoly) (σ i); have g := (↑y).map ⇑(Φ w); have B := β.map ⇑(Φ w); ∃ k d, (↑k).conjTranspose * B * ↑k = Matrix.diagonal d ∧ (∀ (q : Polynomial ℂ), (B * (Polynomial.aeval g) q).PosDef ↔ ∀ (i : n), 0 < d i * Poly... -- L33
theorem exists_hasSignType_mul_iff {E n Z : Type} [Field E] [Fintype n] [CMType E] (η : Z → NumberField.InfinitePlace E → n → ℤˣ) (hη : ∀ (μ : Z), ∏ w, ∏ i, η μ w i = 1) (K : Subgroup (GL n (𝔸f E))) : ∃ e, ∀ (y : GL n E) (μ : Z), ∃ U, (∀ (ν : ℚ) (ε : NumberField.InfinitePlace E → n → ℤˣ) (F : Set (Matrix n n (𝔸f E))) (x : GL n (𝔸f E)), HasSignType (ε * η μ) ν y F x ↔ HasSignType ε ν y F (U * x)) ∧ (∀ (z : GL n E), Commute y z → Commute (toFinGL z) U) ∧ ∀ (q : G... -- L46
```

### `Lib.LocalGL.TraceFormula.TraceComparison` (`src/Lib/LocalGL/TraceFormula/TraceComparison.lean`)
- **Imports (4):** `Lib.Adelic.CuspForms.ReproducingKernel`, `Lib.DiscreteSeries.Character.FormalDegree`, `Lib.LocalGL.TraceFormula.ChangingSigns`, `Lib.Weil.Periods.FiniteBesselGroup`
- **Declarations:** `7` theorems/lemmas, `3` definitions/inductives (`19` reachable kernel constants)
```lean
def frameClass {E n : Type} [Field E] [CMType E] [Fintype n] (a : GL n (𝔸f E) × GL n E) : Quotient (MulAction.orbitRel (GL n E) (MarkedTriple (U 1))) -- L9
def Space.geometricTerm {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) (k : GInf E s → ℂ) (Ω : Set (Gf E n)) (γ : ↥(U V.J)) (x : G E s) : ℂ -- L13
def Space.orbitalIntegral {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) (k : GInf E s → ℂ) (Ω : Set (Gf E n)) (c : Quotient (MulAction.orbitRel (GL n E) (MarkedTriple (U 1)))) : ℂ -- L14
theorem frameClass_eq_iff {E n : Type} [Field E] [CMType E] [Fintype n] {x x' : GL n (𝔸f E)} {y y' : GL n E} : frameClass (x, y) = frameClass (x', y') ↔ ∃ z, x⁻¹ * toFinGL z * x' ∈ U 1 ∧ z * y' * z⁻¹ = y -- L10
theorem Space.mem_U_one_iff_gram_eq {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {y : GL n (𝔸f E)} {z : GL n E} {β : Matrix n n E} (k : (↑y).conjTranspose * β.map ⇑(algebraMap E (𝔸f E)) * ↑y = 1) : V.xFin⁻¹ * toFinGL z * y ∈ U 1 ↔ (↑z).conjTranspose * V.J * ↑z = β -- L15
theorem Space.measurable_geometricTerm {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {Ω : Set (Gf E n)} {k : GInf E s → ℂ} (hΩ : IsCompact Ω) (hm : Measurable k) (γ : ↥(U V.J)) : Measurable (V.geometricTerm k Ω γ) -- L16
theorem Space.irreducible_charpoly_of_local {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {Ω : Set (Gf E n)} (hi : ∀ g ∈ Ω, ∃ w, Irreducible (↑((Gf.atPlace w) g)).charpoly) {γ : ↥(U V.J)} {x : Gf E n} : x⁻¹ * V.embFin γ * x ∈ Ω → Irreducible (↑↑γ).charpoly -- L18
theorem Space.orbitalIntegral_unfold {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) {B : ℕ} (hB : 16 * Module.finrank ℚ E * (Fintype.card n + 1) ^ 3 ≤ B) {Ω : Set (Gf E n)} (hΩ : IsCompact Ω) (hi : ∀ g ∈ Ω, ∃ w, Irreducible (↑((Gf.atPlace w) g)).charpoly) {k : GInf E s → ℂ} [Nonempty n] (j : ∃ C, ∀ (g : GInf E s), ‖k g‖ * (∏ w, ‖↑↑(g w)‖) ^ B ≤ C) (hm : Measurable k := by fun_prop) : (∀ (γ : ↥(U V.J)), have S := Subgroup.map V.ratE... -- L20
-- ... (+2 additional declarations in src/Lib/LocalGL/TraceFormula/TraceComparison.lean)
```

## Lib.PadicComparison

### `Lib.PadicComparison.Crystalline.PeriodLifting` (`src/Lib/PadicComparison/Crystalline/PeriodLifting.lean`)
- **Imports (2):** `Lib.Cohomology.ProperBaseChange.ValuativeDensity`, `Lib.PadicHodge.PeriodRings.BdR`
- **Declarations:** `35` theorems/lemmas, `17` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev IsDerivedComplete -- L8
abbrev ModShortExact (a:S) (q:moduleCoeff Φ ⟶ G) -- L33
abbrev IsBijOnCompletion (p:ℕ) (j:X→ₗ[W] E) -- L44
def algCompletion.of : 𝟭 _ ⟶ algCompletion S p -- L66
lemma IsDerivedComplete.of_isAdicComplete (_:IsAdicComplete (span {π}) X):IsDerivedComplete π X -- L9
lemma IsDerivedComplete.exists_eq_of_approx (hD:IsDerivedComplete π X) (hF:IsDerivedComplete π E) (f:E→ₗ[W] X) (g:F→ X) (h:∀ x,∃ n y,g x=f n + π•g y) x:∃ n,f n=g x -- L10
lemma IsDerivedComplete.pi {ι} (h:IsDerivedComplete π X):IsDerivedComplete π (ι→ X) -- L11
lemma IsDerivedComplete.of_retract (hF:IsDerivedComplete π E) m (a:E→ₗ[W] X) (b:X→ₗ[W] E) (h:∀ x,a (b x) = π ^ m•x):IsDerivedComplete π X -- L13
-- ... (+44 additional declarations in src/Lib/PadicComparison/Crystalline/PeriodLifting.lean)
```

### `Lib.PadicComparison.Descent.AlmostAcyclic` (`src/Lib/PadicComparison/Descent/AlmostAcyclic.lean`)
- **Imports (3):** `Lib.Cohomology.Etale.RelativeChains`, `Lib.General.Geometry.OpenSubfunctors`, `Lib.PadicComparison.Crystalline.PeriodLifting`
- **Declarations:** `19` theorems/lemmas, `5` definitions/inductives (`0` reachable kernel constants)
```lean
def tensorPush -- L132
abbrev relFreeAbOfHom -- L149
def perfectAlmostCoeff : PerfectAlg S ⥤ ModuleCat S -- L163
def perfectAlgAlong : PerfectAlg b.1 -- L230
lemma exists_cell_over {B} [CommRing.{0} B] {m} (_ : IsPrime m) (h : IsSMulRegular B p) (hp : ↑p ∈ m) : ∃ W, ∃ (_ : CommRing W) (_ : IsCell p W) (y : B →+* W), ∀ z ∈ m, ¬IsUnit (y z) -- L10
lemma FP.isClosedClass : @IsClosedClass C _ FP -- L53
lemma isAffinelyCovered_reprBy B : IsAffinelyCovered ι (reprBy B) -- L56
lemma IsAffinelyCovered.devissage_bijective {M N f} (h : @Devissage C _ M N f) (rp : ∀ c, AllBijective (f (freeAb.obj (reprBy c)))) (k : IsAffinelyCovered ι Y) : AllBijective (f (freeAb.obj (ι ⋙ Y))) -- L60
-- ... (+16 additional declarations in src/Lib/PadicComparison/Descent/AlmostAcyclic.lean)
```

### `Lib.PadicComparison.Duality.IntegrationOverLine` (`src/Lib/PadicComparison/Duality/IntegrationOverLine.lean`)
- **Imports (1):** `Lib.Cohomology.ProjectiveLine.LineChernClass`
- **Declarations:** `13` theorems/lemmas, `12` definitions/inductives (`0` reachable kernel constants)
```lean
def projLinePow.component {ι} (q : (ringOf g ⋙ projLinePow ι).sections) (i : ι) : (projLineAlong g).sections -- L7
def topPoints:Subfunctor X -- L9
def atSection:relFreeAb (I.whisker (sectionLift g q)).topLocus ⟶ g ⋙ relFreeAb I.topPoints -- L10
def zerosEquiv -- L11
lemma exists_move_kernel (K:TorsionCoeff g) (hQ:∀ c m,m.IsMaximal→ ∃ d f,RingHom.ker ((ringOf g).map (f:c ⟶ d)).hom=m) (t:(_→ (projLineAlong g).sections)→ (g ⋙ X).sections) (h:∀ {r r'} c,(∀ j,(r j).1 c=(r' j).1 c)→ (t r).1 c=(t r').1 c):∀ q q' (δ : TotalH _ K.F),∃ δ',∀ C' [Category C'] (φ : C' ⥤ C) (Θ : Theory (φ ⋙ g)) T w,mapThenComp (restrictAlong φ) T δ = pullbackAlong (φ.whiskerLeft (I.atSection (t q))) w→ map... -- L14
lemma map_restrictAlong_restrictAlong:map (restrictAlong ψ) (map (restrictAlong φ) x)=map (restrictAlong (ψ ⋙ φ)) x -- L37
lemma lineBasis_naturality T i (x:TotalH S _):mapThenComp _ (M'.lineBasis i).toTotalH (mapThenComp (restrictAlong φ) T x)=mapThenComp (restrictAlong (precomp φ _)) (.map (restrictAlong (elementsProj _)) T) (mapThenComp _ (M.lineBasis i).toTotalH x) -- L39
lemma bijective_iff_of_hasUnivPoints {Y Y'} {u:Y' ⟶ φ ⋙ Y} (k:(Comparison.of φ β).HasUnivPoints u):IsLerayHirschBasis M.lineBasis (freeAb Y)↔IsLerayHirschBasis M'.lineBasis (freeAb Y') -- L44
-- ... (+17 additional declarations in src/Lib/PadicComparison/Duality/IntegrationOverLine.lean)
```

### `Lib.PadicComparison.HodgeTate.GaloisTwist` (`src/Lib/PadicComparison/HodgeTate/GaloisTwist.lean`)
- **Imports (1):** `Lib.PadicComparison.HodgeTate.HodgeTatePairs`
- **Declarations:** `13` theorems/lemmas, `9` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev PairH N -- L8
noncomputable def hodgeTateMap (h:ℕ):HodgeH N q→ₗ[k] PairH N -- L9
noncomputable def PairH.map:PairH N→ₗ[k] PairH N' -- L12
noncomputable def restrictToPairs:H (genericOver ⋙ N) genericCoeff n→ₗ[k] PairH N -- L13
lemma restrictToPairs_map x:restrictToPairs (.map _ (genericOver.whiskerLeft α) n x) = .map α (restrictToPairs x) -- L15
lemma hodgeTateMap_map:hodgeTateMap h (.map α x) = .map α (hodgeTateMap h x) -- L18
lemma hodgeTateMap_scale t (x:HodgeH N q):hodgeTateMap h (.scale t x) = t^h•hodgeTateMap h x -- L20
lemma HodgeTatePair.contractionPow_cup l (x:H M _ a) (y:TotalH L _):comp (.cup x.toTotalH y) (pullbackAlong wedgePairing (contractionPow l))=∑ h∈range (l+1),l.choose h•(-1:k)^((a+h)*(l - h))•cross (comp y (contractionPow (l - h))) (comp x.toTotalH (contractionPow h)) -- L31
-- ... (+14 additional declarations in src/Lib/PadicComparison/HodgeTate/GaloisTwist.lean)
```

### `Lib.PadicComparison.HodgeTate.HodgeTatePairs` (`src/Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean`)
- **Imports (2):** `Lib.Cohomology.Duality.Contraction`, `Lib.PadicComparison.Crystalline.PeriodLifting`
- **Declarations:** `16` theorems/lemmas, `31` definitions/inductives (`0` reachable kernel constants)
```lean
class EmbeddedInQpBar (p : outParam ℕ) (k : outParam Type) [Field k] extends ThePrime p, Algebra k (PadicAlgCl p), CharZero k -- L7
def structMap -- L13
def thetaGeneric : Localization.Away (p : WittVector p c.TiltRing) →+* c.GenericRing -- L16
abbrev Thickening -- L19
lemma structMap_coe x : c.structMap x.1 = algebraMap _ _ (c.structureMap x) -- L14
lemma thetaGeneric_algebraMap_ainf a : c.thetaGeneric (algebraMap _ _ a) = c.structMap (theta a) -- L17
lemma thetaGeneric_mu : c.thetaGeneric (algebraMap _ _ mu) = 0 -- L18
lemma thetaGeneric_spec : Surjective c.thickeningProj ∧ ker c.thetaGeneric = span {algebraMap _ _ xi} -- L22
-- ... (+39 additional declarations in src/Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean)
```

### `Lib.PadicComparison.HodgeTate.HodgeTateVectors` (`src/Lib/PadicComparison/HodgeTate/HodgeTateVectors.lean`)
- **Imports (4):** `Lib.Cohomology.SmoothBaseChange.SmoothBaseChange`, `Lib.PadicComparison.HodgeTate.GaloisTwist`, `Lib.PadicHodge.Crystalline.RegularityFrobenius`, `Lib.Shimura.AbelianScheme.Specialisation`
- **Declarations:** `30` theorems/lemmas, `14` definitions/inductives (`1` reachable kernel constants)
```lean
abbrev crysPeriodCoeff:AbFunctor (CrysTest Amax) -- L11
class CrysPeriodAlgebra extends Algebra Ainf Amax,IsPeriodRingPair p Amax Bcris -- L12
def ocToAmaxModPd [h:CrysPeriodAlgebra]:OC→+* _ ⧸ pdIdeal Amax -- L15
def crysThickening:PadicTest ⥤ CrysTest Amax -- L63
lemma ocToAmaxModPd_untilt [h:CrysPeriodAlgebra] t:ocToAmaxModPd t.untilt=h.algebraMap (teichmuller p t) -- L17
lemma exists_crysPeriodAlgebra {N} {y:OC} (hy : ↑p∣y^N):∃ h:CrysPeriodAlgebra,IsScalarTower ℤ_[p] Ainf Amax∧(∀ (m:FrobGal) a,m•h.algebraMap a=h.algebraMap (m•a))∧ocToAmaxModPd y=0 -- L18
lemma exists_etale_lift B [CommRing B] [Algebra D B] [e:Etale D B] (s:Surjective (algebraMap C D)):∃ T:CommAlg C,Etale C T∧Nonempty (D⊗[C] T≃ₐ[D] B) -- L35
lemma perfectRing_of_etale [Etale C D] [k:PerfectRing C p] (h:(p:C)=0):PerfectRing D p -- L49
-- ... (+36 additional declarations in src/Lib/PadicComparison/HodgeTate/HodgeTateVectors.lean)
```

### `Lib.PadicComparison.Primitive.TiltedTheory` (`src/Lib/PadicComparison/Primitive/TiltedTheory.lean`)
- **Imports (2):** `Lib.PadicComparison.Descent.AlmostAcyclic`, `Lib.PadicComparison.HodgeTate.HodgeTatePairs`
- **Declarations:** `0` theorems/lemmas, `4` definitions/inductives (`0` reachable kernel constants)
```lean
def locConstToTilt:genericTest ⋙ testIncl ⋙ locConstAlg ⟶ tilt ⋙ restrictAlg _ _ -- L7
abbrev oFlatLocConst -- L12
def primitiveMap:genericTest ⋙ oFlatLocConst ⟶ tilt -- L13
def tiltTheory (ac:IsAcyclicOnPerfect (moduleCoeff (tensorCoeff M))) : Theory (genericTestOver Ω) -- L16
```

## Lib.PadicHodge

### `Lib.PadicHodge.BlochKato.BlochKato` (`src/Lib/PadicHodge/BlochKato/BlochKato.lean`)
- **Imports (1):** `Lib.PadicHodge.WachGamma.KisinModuleDefs`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`14` reachable kernel constants)
```lean
theorem rank_comap_eq_add {R T T' : Type} [CommRing R] [AddCommGroup T] [_root_.Module R T] [AddCommGroup T'] [IsDomain R] [_root_.Module R T'] {e : T →ₗ[R] T'} {N : Submodule R T'} : Module.rank R (SubmoduleElem (Submodule.comap e N)) = Module.rank R (SubmoduleElem (N ⊓ e.range)) + Module.rank R (SubmoduleElem e.ker) -- L41
theorem crysCocycles.finrank_eq {p : ℕ} [ThePrime p] {Γ R T : Type} [Group Γ] [CommRing R] [Algebra ℤ_[p] R] [AddCommGroup T] [_root_.Module R T] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [𝒥 : OverGp Γ p] {ρ : Representation R Γ T} [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T] (h : IsPotCrys ρ) {J : Multiset ℤ} (hJ : HasJumps (overZp ρ) (Algebra.ofId ℤ_[p] ℂ_[p]) J) : Module.Finite ℤ_[p] (SubmoduleElem (crysCocycles ρ)) ∧ Module.finrank ℤ_[p] (Submodule... -- L44
theorem crysCocycles.fg {p : ℕ} [ThePrime p] {Γ R T : Type} [Group Γ] [CommRing R] [Algebra ℤ_[p] R] [AddCommGroup T] [_root_.Module R T] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [𝒥 : OverGp Γ p] {ρ : Representation R Γ T} [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T] (h : IsPotCrys ρ) : Module.Finite R (SubmoduleElem (crysCocycles ρ)) -- L78
theorem IsPotCrys.exists_coboundary_eq_smul {p : ℕ} [ThePrime p] {Γ R T : Type} [Group Γ] [CommRing R] [Algebra ℤ_[p] R] [AddCommGroup T] [_root_.Module R T] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [𝒥 : OverGp Γ p] {ρ : Representation R Γ T} [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T] (h : IsPotCrys ρ) (H : ∀ (u : ℤ), jump (overZp ρ) (Algebra.ofId ℤ_[p] ℂ_[p]) u ≠ 0 → 0 < u) {c : Γ → T} (hc : c ∈ crysCocycles ρ) : ∃ t, t ≠ 0 ∧ ∃ x, (fun x_1 ↦ (ρ x_1... -- L79
theorem crysCocycles.apply_eq_zero_of_cyclotomicGp {p : ℕ} [ThePrime p] {Γ R T : Type} [Group Γ] [CommRing R] [Algebra ℤ_[p] R] [AddCommGroup T] [_root_.Module R T] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [𝒥 : OverGp Γ p] {ρ : Representation R Γ T} [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T] {a : ℕ} (h : ∀ (g : Γ) (x : T), (ρ g) x = ↑(χ g ^ (-↑a)) • x) {c : Γ → T} (hc : c ∈ crysCocycles ρ) {s : Γ} (e : ρ s = 1) (hs : a = 0 → IsWeilPair (toGp s) 0) :... -- L87
```

### `Lib.PadicHodge.Characters.LocalCharacters` (`src/Lib/PadicHodge/Characters/LocalCharacters.lean`)
- **Imports (3):** `Lib.ClassField.Global.Avatars`, `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.PadicHodge.Crystalline.GoodCriterion`
- **Declarations:** `11` theorems/lemmas, `1` definitions/inductives (`34` reachable kernel constants)
```lean
def AvatarCompatAt {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [EmbeddedNumberField E] (w : FinPlace E) [NumberField.IsTotallyComplex E] (θ : AlgHeckeChar E) : Prop -- L162
theorem eval₂_eq_zero_of_pos_pow.{u_1, u_2} {K : Type u_1} {A : Type u_2} {n : ℕ} [Field K] [Ring A] {g : K →+* A} {α a : Fin n → K} (S T : ↥(Subring.centralizer (Set.range ⇑g))) (u : Polynomial.eval₂ g (↑T) (∏ i, (Polynomial.X - Polynomial.C (a i))) = 0) (o : ∀ (i : Fin n), a i ≠ 0) (h : ∀ k > 0, Polynomial.eval₂ g (↑S * ↑T ^ k) (∏ i, (Polynomial.X - Polynomial.C (α i * a i ^ k))) = 0) : Polynomial.eval₂ g (↑S) (∏ i, (Polynomial.X - Polynomial.C (α i))) = 0 -- L7
theorem local_clauses_of_retract {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E E' m m' : Type} [Fintype m] [Fintype m'] {P : Matrix m' m (PadicAlgCl ℓ)} {P' : Matrix m m' (PadicAlgCl ℓ)} [Field E] [Algebra E Ω] [Field E'] [EmbeddedNumberField E'] {r : GalRep ℓ E m} {r' : Gal(Ω/E') →* GL m' (PadicAlgCl ℓ)} {A : ClosurePlace} (c : Ω ≃+* Ω) (i : E →+* E') (hi : ∀ (x : E), c ((algebraMap E' Ω) (i x)) = (algebraMap E Ω) x) {φ : Gal(Ω/E') →* Gal(Ω/E)} (hφ : ∀ (g : Gal(Ω/E')) ... -- L23
theorem local_clauses_twist {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E m : Type} [Field E] [Algebra E Ω] [Fintype m] {r r' : GalRep ℓ E m} (A : ClosurePlace) {μ : Gal(Ω/E) →* (PadicAlgCl ℓ)ˣ} (h : ∀ (g : Gal(Ω/E)), ↑(r' g) = ↑(μ g) • ↑(r g)) : have ν := (Matrix.GeneralLinearGroup.scalar (Fin 1)).comp μ; (IsFiniteTypeAt r A → IsFiniteTypeAt ν A → IsFiniteTypeAt r' A) ∧ (IsGoodAt r A → IsGoodAt ν A → IsGoodAt r' A) ∧ (∀ {R : ℕ → ℕ → Prop} {J : (E →+* ℂ) → Multiset ℤ} {... -- L53
theorem exists_unramified_period.{u_1} {p : ℕ} [ThePrime p] {T : Type u_1} [CommRing T] [Algebra ℤ_[p] T] [Module.Free ℤ_[p] T] [Module.Finite ℤ_[p] T] (a : T) (h : ∃ e, ↑p ∣ (1 - a) ^ e) : ∃ y, IsUnit y ∧ (∀ (m : FrobGal), ∃ o, m • y = 1 ⊗ₜ[ℤ_[p]] o * y) ∧ ∀ (s : Gp p) (k : ℕ), IsWeilPair s k → (Multiplicative.ofAdd k, s) • y = y ∧ s • y = 1 ⊗ₜ[ℤ_[p]] a ^ k * y -- L80
theorem isPotCrys_of_unramified_char.{u_1, u_2} {p : ℕ} [ThePrime p] {Γ : Type u_2} {T : Type u_1} [Group Γ] [TopologicalSpace Γ] [CommRing T] [Algebra ℤ_[p] T] [𝒥 : OverGp Γ p] {ν : Γ →* (PadicAlgCl p)ˣ} [Algebra (PadicAlgCl p) T] [IsScalarTower ℤ_[p] (PadicAlgCl p) T] (hj : Topology.IsOpenEmbedding ⇑toGp) (c : Continuous ⇑ν) (hI : ∀ᶠ (g : Γ) in nhds 1, IsWeilPair (toGp g) 0 → ν g = 1) {ρ : Γ →* Module.End (PadicAlgCl p) T} (e : ∀ (g : Γ) (x : T), (ρ g) x = ↑(... -- L105
theorem JumpsRelAt.congr {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [EmbeddedNumberField E] {A : ClosurePlace} {w : FinPlace E} {m : Type} [Fintype m] {r : GalRep ℓ E m} {R : ℕ → ℕ → Prop} {J J' : (E →+* ℂ) → Multiset ℤ} (hA : IsPlaceOver A w) (h : JumpsRelAt r A R J) (h' : ∀ (τ : E →+* ℂ), inducedPrime τ = w → J τ = J' τ) : JumpsRelAt r A R J' -- L146
-- ... (+5 additional declarations in src/Lib/PadicHodge/Characters/LocalCharacters.lean)
```

### `Lib.PadicHodge.Comparison.CrystallineLimit` (`src/Lib/PadicHodge/Comparison/CrystallineLimit.lean`)
- **Imports (1):** `Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix`
- **Declarations:** `7` theorems/lemmas, `2` definitions/inductives (`24` reachable kernel constants)
```lean
def groupRingHom {p : ℕ} [ThePrime p] {G : Type} [Group G] (σ : PadicRep G p) : MonoidAlgebra ℤ_[p] G →ₐ[ℤ_[p]] Matrix σ.Index σ.Index (PadicAlgCl p) -- L129
def viaGroupRing {p : ℕ} [ThePrime p] {G Δ : Type} [Group G] [Group Δ] (w : Δ →* MonoidAlgebra ℤ_[p] G) (σ : PadicRep G p) : Representation (PadicAlgCl p) Δ (σ.Index → PadicAlgCl p) -- L130
theorem Lift.Chart.tau_mul_z_pow_dvd {p : ℕ} [ThePrime p] {c : Lift.Chart} {n h : ℕ} {a : Ainf} (H : Lift.Chart.ainfToBPlus (tau * ↑c.z ^ n) ∣ Lift.Chart.ainfToBPlus (↑c.E ^ h * a)) : tau * ↑c.z ^ n ∣ a -- L7
theorem Lift.Chart.frobEnd_pow_ainfToBPlus_z {p : ℕ} [ThePrime p] {c : Lift.Chart} (l : ℕ) : (frobEnd ^ l) (Lift.Chart.ainfToBPlus ↑c.z) = Lift.Chart.ainfToBPlus ↑c.z ^ p ^ l -- L14
theorem Lift.Chart.tau_mul_z_dvd_smul_sub {p : ℕ} [ThePrime p] {c : Lift.Chart} {t : Gp p} (hΛ : c.FixesThetaZ t) {y : BPlus} (hy : y ∈ c.bicommutant) : Lift.Chart.ainfToBPlus (tau * ↑c.z) ∣ t • y - y -- L16
theorem Lift.Chart.radius_lemma {p : ℕ} [ThePrime p] {c : Lift.Chart} {d : Type} [Fintype d] {t : Gp p} (hΛ : c.FixesThetaZ t) (ht : t • ↑c.z = (WittVector.teichmuller p) epsTilt * ↑c.z) {Z Z' : Matrix d d BPlus} {h : ℕ} (hZ : ∀ (i j : d), Z i j ∈ c.bicommutant) (e : Z' * Z = c.E ^ h • 1) {G : Matrix d d Ainf} (hG : t • Z = Z * G.map ⇑Lift.Chart.ainfToBPlus) {l : ℕ} (hl : 3 * c.e ≤ p ^ l) (b : ℕ) : ∃ V C, (∀ (g : Gp p), Lift.FixesLambda c.f g → g • C = C) ∧ Z.m... -- L18
theorem Lift.uniform_period_bound {p : ℕ} [ThePrime p] (Γ : Type) [Group Γ] [OverGp Γ p] (h : ℕ) : ∃ a, IsUnit ↑a ∧ ∀ {T ι : Type} [inst : AddCommGroup T] [inst_1 : _root_.Module ℤ_[p] T] [inst_2 : Fintype ι] (e : Module.Basis ι ℤ_[p] T) {ρ : Representation ℤ_[p] Γ T}, IsCrystallineUpTo h ρ → (∀ (t : T), a ⊗ₜ[ℤ_[p]] t ∈ Submodule.span Amax (fixedPeriods ρ Amax ⊤)) ∧ ∃ U U', U * U' = a • 1 ∧ ∀ (g : Γ), (((LinearMap.toMatrix e e) (ρ g)).map Algebra.cast * U.map f... -- L105
theorem exists_finite_groupRing_quotient {p : ℕ} [ThePrime p] {G : Type} (Δ : Type) {κ : Type} [Group G] [Group Δ] [OverGp Δ p] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G] [Finite κ] {τ : κ → PadicRep G p} (hτ : ∀ (s : κ), Continuous ⇑(τ s).rep) : ∃ T q u, Module.Free ℤ_[p] ↑T ∧ Module.Finite ℤ_[p] ↑T ∧ Function.Surjective ⇑q ∧ (∀ (s : κ) (y : MonoidAlgebra ℤ_[p] G), (u s) (q y) = (groupRingHom (τ s)) y) ∧ (∀ (y : MonoidAlgebra ℤ_[p] G), q y = ... -- L132
-- ... (+1 additional declarations in src/Lib/PadicHodge/Comparison/CrystallineLimit.lean)
```

### `Lib.PadicHodge.Crystalline.Defs` (`src/Lib/PadicHodge/Crystalline/Defs.lean`)
- **Imports (1):** `Lib.PadicHodge.PeriodRings.BdR`
- **Declarations:** `3` theorems/lemmas, `23` definitions/inductives (`29` reachable kernel constants)
```lean
inductive OverGp.{u_1} (Γ : Type u_1) (p : outParam ℕ) [Fact (Nat.Prime p)] [Group Γ] : Type u_1 -- L4
def OverGp.toGp.{u_1} {Γ : Type u_1} {p : outParam ℕ} {inst✝ : Fact (Nat.Prime p)} {inst✝¹ : Group Γ} [self : OverGp Γ p] : Γ →* Gp p -- L5
inductive GroupOverGp (p : outParam ℕ) [Fact (Nat.Prime p)] : Type 1 -- L6
def GroupOverGp.group {p : outParam ℕ} {inst✝ : Fact (Nat.Prime p)} [self : GroupOverGp p] : Group GroupOverGp.G -- L6
theorem OverGp.isOpen_range.{u_1} {Γ : Type u_1} {p : outParam ℕ} {inst✝ : Fact (Nat.Prime p)} {inst✝¹ : Group Γ} [self : OverGp Γ p] : Fact (IsOpen ↑toGp.range) -- L5
theorem isWeilPair_zero_iff {p : ℕ} [ThePrime p] {s : Gp p} : IsWeilPair s 0 ↔ s ∈ inertiaGroup (Gp p) (intQpBar p) -- L18
theorem eventually_nearOne_apply_eq.{u_1} {p : ℕ} [ThePrime p] (Γ : Type u_1) [Group Γ] [𝒥 : OverGp Γ p] (c : PadicAlgCl p) : ∀ᶠ (g : Γ) in nearOne Γ, (toGp g) c = c -- L21
-- ... (+19 additional declarations in src/Lib/PadicHodge/Crystalline/Defs.lean)
```

### `Lib.PadicHodge.Crystalline.GoodCriterion` (`src/Lib/PadicHodge/Crystalline/GoodCriterion.lean`)
- **Imports (1):** `Lib.PadicHodge.Limit.LocalLimit`
- **Declarations:** `4` theorems/lemmas, `0` definitions/inductives (`8` reachable kernel constants)
```lean
theorem IsPotCrys.isCrystalline_of_inertia_fixes.{u_1, u_2, u_3} {p : ℕ} [ThePrime p] {Γ : Type u_1} {R : Type u_2} {T : Type u_3} [Group Γ] [CommRing R] [AddCommGroup T] [_root_.Module R T] [Algebra ℤ_[p] R] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [𝒥 : OverGp Γ p] {ρ : Representation R Γ T} (h : IsPotCrys ρ) (hI : ∀ (s : Γ), IsWeilPair (toGp s) 0 → linearFrob ρ s 0 = 1) : IsCrystalline ρ -- L3
theorem IsFiniteTypeAt.aeval_eq_zero_of_roots {ℓ : ℕ} {E m : Type} {A : ClosurePlace} [ThePrime ℓ] [Field E] [EmbeddedNumberField E] [Fintype m] {r : GalRep ℓ E m} (h : IsFiniteTypeAt r A) (hA : (ValuationSubring.valuation A) ↑ℓ = 1) {s : Gal(Ω/E)} (hs : s ∈ inertiaGroup Gal(Ω/E) A) {P : Polynomial (PadicAlgCl ℓ)} (hP : PolyKillsAt r A s P) (p : Polynomial (PadicAlgCl ℓ)) : (∀ (x : PadicAlgCl ℓ), P.IsRoot x → p.IsRoot x) → (Polynomial.aeval ↑(r s)) p = 0 -- L14
theorem PolyKillsAt.of_dvd {ℓ : ℕ} {E m : Type} {A : ClosurePlace} [ThePrime ℓ] [Field E] [EmbeddedNumberField E] [Fintype m] {r : GalRep ℓ E m} {s : Gal(Ω/E)} {P Q : Polynomial (PadicAlgCl ℓ)} : PolyKillsAt r A s P → P ∣ Q → PolyKillsAt r A s Q -- L15
theorem isGoodAt_iff {ℓ : ℕ} {E m : Type} {A : ClosurePlace} [ThePrime ℓ] [Field E] [EmbeddedNumberField E] [Fintype m] {r : GalRep ℓ E m} : IsGoodAt r A ↔ IsFiniteTypeAt r A ∧ ∀ s ∈ inertiaGroup Gal(Ω/E) A, PolyKillsAt r A s (Polynomial.X - 1) -- L16
```

### `Lib.PadicHodge.Crystalline.HodgeTateFrame` (`src/Lib/PadicHodge/Crystalline/HodgeTateFrame.lean`)
- **Imports (1):** `Lib.PadicHodge.WachKisin.HodgeFrame`
- **Declarations:** `18` theorems/lemmas, `3` definitions/inductives (`28` reachable kernel constants)
```lean
def Lift.baseChangePairing {p : ℕ} [ThePrime p] {T T' T'' A : Type} [AddCommGroup T] [_root_.Module ℤ_[p] T] [AddCommGroup T'] [_root_.Module ℤ_[p] T'] [AddCommGroup T''] [_root_.Module ℤ_[p] T''] [CommRing A] [Algebra ℤ_[p] A] (b : T →ₗ[ℤ_[p]] T' →ₗ[ℤ_[p]] T'') : TensorProduct ℤ_[p] A T →ₗ[A] TensorProduct ℤ_[p] A T' →ₗ[A] TensorProduct ℤ_[p] A T'' -- L7
def overZp.{u_1, u_2, u_4} {p : ℕ} [ThePrime p] {Γ : Type u_1} {R : Type u_4} {T : Type u_2} [Group Γ] [CommRing R] [AddCommGroup T] [_root_.Module R T] [Algebra ℤ_[p] R] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] (ρ : Representation R Γ T) : Representation ℤ_[p] Γ T -- L21
def periodTensorMap.{u_2, u_3, u_4, u_5} {p : ℕ} [ThePrime p] {T : Type u_2} {T' : Type u_3} [AddCommGroup T] [_root_.Module ℤ_[p] T] [AddCommGroup T'] [_root_.Module ℤ_[p] T'] (B : Type u_4) (B' : Type u_5) [CommRing B] [Algebra ℤ_[p] B] [CommRing B'] [Algebra ℤ_[p] B'] [Algebra B B'] [IsScalarTower ℤ_[p] B B'] (f : T →ₗ[ℤ_[p]] T') : TensorProduct ℤ_[p] B T →ₗ[B] TensorProduct ℤ_[p] B' T' -- L24
theorem Lift.baseChangePairing_map {p : ℕ} [ThePrime p] {T T' T'' A A' : Type} [AddCommGroup T] [_root_.Module ℤ_[p] T] [AddCommGroup T'] [_root_.Module ℤ_[p] T'] [AddCommGroup T''] [_root_.Module ℤ_[p] T''] [CommRing A] [CommRing A'] [Algebra ℤ_[p] A] [Algebra ℤ_[p] A'] (b : T →ₗ[ℤ_[p]] T' →ₗ[ℤ_[p]] T'') {ψ : A →ₗ[ℤ_[p]] A'} {f : T →ₗ[ℤ_[p]] T} {f' : T' →ₗ[ℤ_[p]] T'} {f'' : T'' →ₗ[ℤ_[p]] T''} (h : ∀ (t : T) (t' : T'), (b (f t)) (f' t') = f'' ((b t) t')) (x : T... -- L8
theorem tensorAction_smul.{u_2, u_4, u_5, u_6} {p : ℕ} [ThePrime p] {R : Type u_5} {T : Type u_2} [CommRing R] [AddCommGroup T] [_root_.Module R T] [Algebra ℤ_[p] R] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] {B : Type u_4} {M : Type u_6} [CommRing B] [Algebra ℤ_[p] B] [Monoid M] [MulSemiringAction M B] [SMulCommClass M ℤ_[p] B] (m : M) (g : Module.End R T) (b : B) (x : TensorProduct ℤ_[p] B T) : (tensorAction B m g) (b • x) = (m • b) • (tensorAction B m... -- L28
theorem tensorAction_periodTensorMap.{u_2, u_3, u_4, u_5, u_6, u_7, u_8} {p : ℕ} [ThePrime p] {R : Type u_5} {T : Type u_2} {R' : Type u_4} {T' : Type u_3} [CommRing R] [AddCommGroup T] [_root_.Module R T] [Algebra ℤ_[p] R] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [CommRing R'] [AddCommGroup T'] [_root_.Module R' T'] [Algebra ℤ_[p] R'] [_root_.Module ℤ_[p] T'] [IsScalarTower ℤ_[p] R' T'] {B : Type u_6} {B' : Type u_7} {M : Type u_8} [CommRing B] [Algeb... -- L31
theorem tensorAction_tensorAction.{u_2, u_4, u_5, u_6} {p : ℕ} [ThePrime p] {R : Type u_5} {T : Type u_2} [CommRing R] [AddCommGroup T] [_root_.Module R T] [Algebra ℤ_[p] R] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] {B : Type u_4} {M : Type u_6} [CommRing B] [Algebra ℤ_[p] B] [Monoid M] [MulSemiringAction M B] [SMulCommClass M ℤ_[p] B] (m n : M) (g k : Module.End R T) (x : TensorProduct ℤ_[p] B T) : (tensorAction B m g) ((tensorAction B n k) x) = (tenso... -- L33
theorem isAdmissible_of_one_tmul_mem_span.{u_1, u_2, u_4} {p : ℕ} [ThePrime p] {Γ : Type u_1} {R : Type u_4} {T : Type u_2} [Group Γ] [CommRing R] [AddCommGroup T] [_root_.Module R T] [Algebra ℤ_[p] R] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [𝒥 : OverGp Γ p] {ρ : Representation R Γ T} {F : Filter Γ} (h : ∀ (x : T), 1 ⊗ₜ[ℤ_[p]] x ∈ Submodule.span Bcris (fixedPeriods ρ Bcris F)) : IsAdmissible ρ F -- L35
-- ... (+13 additional declarations in src/Lib/PadicHodge/Crystalline/HodgeTateFrame.lean)
```

### `Lib.PadicHodge.Crystalline.Jumps` (`src/Lib/PadicHodge/Crystalline/Jumps.lean`)
- **Imports (1):** `Lib.PadicHodge.Crystalline.HodgeTateFrame`
- **Declarations:** `15` theorems/lemmas, `10` definitions/inductives (`29` reachable kernel constants)
```lean
def IsCrystallineUpTo {p : ℕ} [ThePrime p] {Γ T R : Type} [Group Γ] [OverGp Γ p] [AddCommGroup T] [_root_.Module ℤ_[p] T] [CommRing R] [_root_.Module R T] [Algebra ℤ_[p] R] [IsScalarTower ℤ_[p] R T] (h : ℕ) (ρ : Representation R Γ T) : Prop -- L6
inductive PadicRep.{u_1} (Γ : Type u_1) [Group Γ] (p : ℕ) [ThePrime p] : Type (max 1 u_1) -- L7
def PadicRep.Index.{u_1} {Γ : Type u_1} [Group Γ] {p : ℕ} [ThePrime p] (self : PadicRep Γ p) : Type -- L8
def PadicRep.rep.{u_1} {Γ : Type u_1} [Group Γ] {p : ℕ} [ThePrime p] (self : PadicRep Γ p) : Γ →* GL self.Index (PadicAlgCl p) -- L8
theorem periodTensorMap_injective {p : ℕ} [ThePrime p] {T : Type} [AddCommGroup T] [_root_.Module ℤ_[p] T] [Module.Flat ℤ_[p] T] : Function.Injective ⇑(periodTensorMap Amax Bcris LinearMap.id) -- L5
theorem equivFun_tensorAction.{u_1, u_2, u_3, u_4, u_5} {p : ℕ} [ThePrime p] {Γ : Type u_5} {ι : Type u_3} {B : Type u_1} {R : Type u_4} {T : Type u_2} [Group Γ] [Fintype ι] [OverGp Γ p] [CommRing B] [Algebra ℤ_[p] B] [MulSemiringAction (Gp p) B] [SMulCommClass (Gp p) ℤ_[p] B] [CommRing R] [Algebra ℤ_[p] R] [AddCommGroup T] [_root_.Module R T] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] (ρ : Representation R Γ T) (e : Module.Basis ι ℤ_[p] T) (g : Γ) (y : ... -- L18
theorem crysCocycles.map.{u_1, u_2, u_3, u_4, u_5} {p : ℕ} {Γ : Type u_1} {R : Type u_3} {R' : Type u_5} {T : Type u_2} {T' : Type u_4} {c : Γ → T} [ThePrime p] [Group Γ] [CommRing R] [Algebra ℤ_[p] R] [CommRing R'] [Algebra ℤ_[p] R'] [AddCommGroup T] [_root_.Module R T] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [AddCommGroup T'] [_root_.Module R' T'] [_root_.Module ℤ_[p] T'] [IsScalarTower ℤ_[p] R' T'] [OverGp Γ p] {ρ : Representation R Γ T} {σ : Repre... -- L22
theorem crysCocycles.coboundary_mem.{u_1, u_2, u_3} {p : ℕ} {Γ : Type u_1} {R : Type u_3} {T : Type u_2} [ThePrime p] [Group Γ] [CommRing R] [Algebra ℤ_[p] R] [AddCommGroup T] [_root_.Module R T] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [OverGp Γ p] {ρ : Representation R Γ T} (x : T) : (fun x_1 ↦ (ρ x_1) x - x) ∈ crysCocycles ρ -- L24
-- ... (+17 additional declarations in src/Lib/PadicHodge/Crystalline/Jumps.lean)
```

### `Lib.PadicHodge.Crystalline.RegularityFrobenius` (`src/Lib/PadicHodge/Crystalline/RegularityFrobenius.lean`)
- **Imports (3):** `Lib.GaloisRep.Main.LocalEmbedding`, `Lib.General.Groups.ResidualIrreducibility`, `Lib.PadicHodge.Crystalline.Jumps`
- **Declarations:** `74` theorems/lemmas, `13` definitions/inductives (`128` reachable kernel constants)
```lean
def Lift.thetaPhiInv {p : ℕ} [ThePrime p] (n : ℕ) : Ainf →+* OC -- L9
def Lift.Chart.x7 {p : ℕ} [ThePrime p] (c : Lift.Chart) (n : ℕ) : ↥c.S →ₐ[ℤ_[p]] ℂ_[p] -- L17
def Lift.Chart.ainfToBPlus {p : ℕ} [ThePrime p] : Ainf →+* BPlus -- L33
def Lift.Chart.bicommutant {p : ℕ} [ThePrime p] (c : Lift.Chart) : Subalgebra (↥c.S) BPlus -- L36
theorem Lift.d1 {p : ℕ} [ThePrime p] (n : ℕ) (a : Ainf) : (Lift.thetaPhiInv (n + 1)) (frobEnd a) = (Lift.thetaPhiInv n) a -- L10
theorem Lift.q7 {p : ℕ} [ThePrime p] (n : ℕ) (a : Ainf) : (Ideal.Quotient.mk (Ideal.span {↑p})) ((Lift.thetaPhiInv n) a) = (PreTilt.coeff n) (WittVector.constantCoeff a) -- L11
theorem Lift.thetaPhiInv_smul {p : ℕ} [ThePrime p] (n : ℕ) (g : Gp p) (a : Ainf) : (Lift.thetaPhiInv n) (g • a) = g • (Lift.thetaPhiInv n) a -- L13
theorem Lift.frobE_dvd_iff {p : ℕ} [ThePrime p] {c : Lift.Chart} {n : ℕ} {a : Ainf} : ↑(c.frobE n) ∣ a ↔ (Lift.thetaPhiInv n) a = 0 -- L14
-- ... (+79 additional declarations in src/Lib/PadicHodge/Crystalline/RegularityFrobenius.lean)
```

### `Lib.PadicHodge.Limit.LocalLimit` (`src/Lib/PadicHodge/Limit/LocalLimit.lean`)
- **Imports (1):** `Lib.PadicHodge.Comparison.CrystallineLimit`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`3` reachable kernel constants)
```lean
theorem local_clauses_of_trace_limit {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E m I : Type} [Field E] [EmbeddedNumberField E] [Fintype m] {r : GalRep ℓ E m} {A : ClosurePlace} (hr : Continuous ⇑r) (hn : IsTraceNondeg r) (R : ℕ → ℕ → Prop) {R' : ℕ → ℕ → Prop} {J : (E →+* ℂ) → Multiset ℤ} {ι : I → Type} [(η : I) → Fintype (ι η)] (F : Filter I) [F.NeBot] (a : (x : I) → ι x → PadicAlgCl ℓ) (J' : (x : I) → ι x → (E →+* ℂ) → Multiset ℤ) (ρ : (η : I) → ι η → PadicRep Gal(Ω/... -- L46
```

### `Lib.PadicHodge.PeriodRings.Ainf` (`src/Lib/PadicHodge/PeriodRings/Ainf.lean`)
- **Imports (1):** `Lib.PadicHodge.PeriodRings.CpIntegers`
- **Declarations:** `15` theorems/lemmas, `15` definitions/inductives (`50` reachable kernel constants)
```lean
def FrobGal {p : ℕ} [ThePrime p] : Type -- L7
def OFlat {p : ℕ} [ThePrime p] : Type -- L8
def Ainf {p : ℕ} [ThePrime p] : Type -- L10
def CFlat {p : ℕ} [ThePrime p] : Type -- L11
theorem mk_complex_eq_mk_padicAlgCl {p : ℕ} [Fact (Nat.Prime p)] : Cardinal.mk ℂ = Cardinal.mk (PadicAlgCl p) -- L5
theorem theta_teichmuller {p : ℕ} [ThePrime p] (x : OFlat) : theta ((WittVector.teichmuller p) x) = PreTilt.untilt x -- L15
theorem exists_tilt_lift_of_character {p : ℕ} [ThePrime p] (a : Multiplicative ℚ →* ℂ_[p]) (k : a (Multiplicative.ofAdd 1) = 1) : ∃ χ, ∀ (s : Multiplicative ℚ), ↑(PreTilt.untilt (χ s)) = a s -- L17
theorem isPrimitiveRoot_untilt_epsPow {p : ℕ} [ThePrime p] (s : Multiplicative ℚ) : IsPrimitiveRoot (PreTilt.untilt (epsPow s)) (Multiplicative.toAdd s).den -- L20
-- ... (+22 additional declarations in src/Lib/PadicHodge/PeriodRings/Ainf.lean)
```

### `Lib.PadicHodge.PeriodRings.BdR` (`src/Lib/PadicHodge/PeriodRings/BdR.lean`)
- **Imports (2):** `Lib.ClassField.Places.CyclotomicCharacter`, `Lib.PadicHodge.PeriodRings.ThetaKernel`
- **Declarations:** `54` theorems/lemmas, `22` definitions/inductives (`149` reachable kernel constants)
```lean
inductive Lift.AdicBasis.{u, u_1} {S : Type u_1} [CommRing S] (I : Ideal S) (M : Type u) [AddCommGroup M] [_root_.Module S M] : Type (max (u + 1) u_1) -- L19
def Lift.AdicBasis.b.{u, u_1} {S : Type u_1} [CommRing S] {I : Ideal S} {M : Type u} [AddCommGroup M] [_root_.Module S M] (self : Lift.AdicBasis I M) : self.Index → M -- L20
def Lift.AdicBasis.coord.{u, u_1} {S : Type u_1} [CommRing S] {I : Ideal S} {M : Type u} [AddCommGroup M] [_root_.Module S M] (self : Lift.AdicBasis I M) : self.Index → M →ₗ[S] S -- L20
def Lift.AdicBasis.Index.{u, u_1} {S : Type u_1} [CommRing S] {I : Ideal S} {M : Type u} [AddCommGroup M] [_root_.Module S M] (self : Lift.AdicBasis I M) : Type u -- L20
theorem isHausdorff_of_injective_pi.{u_1, u_2, u_3, u_4} {S : Type u_1} {F : Type u_2} {M : Type u_4} [CommRing S] [AddCommGroup F] [_root_.Module S F] [AddCommGroup M] [_root_.Module S M] (I : Ideal S) [IsHausdorff I F] {ι : Type u_3} (f : M →ₗ[S] ι → F) (h : Function.Injective ⇑f := by simp) : IsHausdorff I M -- L9
theorem isAdicComplete_of_free.{u_1, u_2} {S : Type u_1} {M : Type u_2} [CommRing S] [AddCommGroup M] [_root_.Module S M] (I : Ideal S) [IsAdicComplete I S] [Module.Free S M] [Module.Finite S M] : IsAdicComplete I M -- L11
theorem k9.{u_1, u_2, u_3, u_4} {S : Type u_1} {F : Type u_2} {M : Type u_4} [CommRing S] [AddCommGroup F] [_root_.Module S F] [AddCommGroup M] [_root_.Module S M] {C : Type u_3} [AddCommGroup C] [_root_.Module S C] (I : Ideal S) [IsAdicComplete I C] (β : F →ₗ[S] M) (g : F →ₗ[S] C) (h₁ : Function.Surjective ⇑((I • ⊤).mkQ ∘ₗ β)) (h₂ : ∀ (n : ℕ), Submodule.comap β (I ^ (n + n) • ⊤) ≤ Submodule.comap g (I ^ n • ⊤)) : ∃ G, ∀ (f : F), G (β f) = g f -- L12
theorem Lift.AdicBasis.dense.{u, u_1} {S : Type u_1} [CommRing S] {I : Ideal S} {M : Type u} [AddCommGroup M] [_root_.Module S M] (self : Lift.AdicBasis I M) : Function.Surjective ⇑((I • ⊤).mkQ ∘ₗ Finsupp.linearCombination S self.b) -- L21
-- ... (+68 additional declarations in src/Lib/PadicHodge/PeriodRings/BdR.lean)
```

### `Lib.PadicHodge.PeriodRings.CpIntegers` (`src/Lib/PadicHodge/PeriodRings/CpIntegers.lean`)
- **Imports (3):** `Lib.ClassField.Places.ProfiniteGalois`, `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Declarations:** `22` theorems/lemmas, `11` definitions/inductives (`45` reachable kernel constants)
```lean
def adicMap.{u_1, u_2} {R : Type u_1} {S : Type u_2} [CommRing R] [CommRing S] {I : Ideal R} {J : Ideal S} (f : R →+* S) (h : I ≤ Ideal.comap f J) : AdicCompletion I R →+* AdicCompletion J S -- L9
def actionOfHoms.{u_3, u_4} (M : Type u_3) [Monoid M] {B : Type u_4} [CommRing B] (f : M → B →+* B) (h1 : f 1 = 1) (hm : ∀ (a b : M), f (a * b) = f a * f b) : MulSemiringAction M B -- L14
def extendAction.{u_1, u_3, u_4} (M : Type u_3) {R : Type u_1} [Monoid M] [CommRing R] [MulSemiringAction M R] {B : Type u_4} [CommRing B] (i : R →+* B) (f : M → B →+* B) (hf : ∀ (m : M) (a : R), (f m) (i a) = i (m • a)) (h : ∀ {F G : B →+* B}, (∀ (a : R), F (i a) = G (i a)) → F = G) : MulSemiringAction M B -- L16
def locAction.{u_1, u_3, u_4} (M : Type u_3) {R : Type u_1} [Monoid M] [CommRing R] [MulSemiringAction M R] {B : Type u_4} [CommRing B] (x : R) [Algebra R B] [IsLocalization.Away x B] (h : ∀ (m : M), IsUnit (((algebraMap R B).comp (MulSemiringAction.toRingHom M R m)) x)) : MulSemiringAction M B -- L17
theorem evalₐ_adicMap.{u_1, u_2} {R : Type u_1} {S : Type u_2} [CommRing R] [CommRing S] {I : Ideal R} {J : Ideal S} (f : R →+* S) (h : I ≤ Ideal.comap f J) (n : ℕ) (x : AdicCompletion I R) : (AdicCompletion.evalₐ J n) ((adicMap f h) x) = (Ideal.quotientMap (J ^ n) f ⋯) ((AdicCompletion.evalₐ I n) x) -- L11
theorem adicMap_algebraMap.{u_1, u_2} {R : Type u_1} {S : Type u_2} [CommRing R] [CommRing S] {I : Ideal R} {J : Ideal S} (f : R →+* S) (h : I ≤ Ideal.comap f J) (x : R) : (adicMap f h) ↑x = ↑(f x) -- L12
theorem smul_natCast'.{u_1, u_3} (M : Type u_3) {R : Type u_1} [Monoid M] [CommRing R] [MulSemiringAction M R] (m : M) (n : ℕ) : m • ↑n = ↑n -- L15
theorem smul_algebraMap_eq_algebraMap_smul.{u_1, u_3, u_4} {M : Type u_3} {R : Type u_1} [Monoid M] [CommRing R] [MulSemiringAction M R] {A : Type u_4} [CommRing A] [Algebra A R] (m : M) [SMul M A] [SMulDistribClass M A R] (a : A) : m • ↑a = ↑(m • a) -- L21
-- ... (+25 additional declarations in src/Lib/PadicHodge/PeriodRings/CpIntegers.lean)
```

### `Lib.PadicHodge.PeriodRings.ThetaKernel` (`src/Lib/PadicHodge/PeriodRings/ThetaKernel.lean`)
- **Imports (1):** `Lib.PadicHodge.PeriodRings.Ainf`
- **Declarations:** `43` theorems/lemmas, `1` definitions/inductives (`50` reachable kernel constants)
```lean
def toWittResidue {p : ℕ} [ThePrime p] : Ainf →ₐ[ℤ_[p]] WittVector p (IsLocalRing.ResidueField OFlat) -- L19
theorem mem_range_of_approx.{u_1, u_2, u_3, u_4, u_5} {R : Type u_3} {R' : Type u_5} {N : Type u_2} {M : Type u_4} [CommRing R] [CommRing R'] [AddCommGroup N] [_root_.Module R N] [AddCommGroup M] [_root_.Module R' M] {π : R} {π' : R'} [s : Fact (Function.Surjective (shiftDiff N π))] [i : Fact (Function.Injective (shiftDiff M π'))] (f : N →+ M) (hf : ∀ (n : N), f (π • n) = π' • f n) {X : Type u_1} (g : X → M) (h : ∀ (x : X), ∃ n y, g x = f n + π' • g y) (x : X) ... -- L8
theorem exists_eq_pow_mul_of_not_forall_dvd.{u_1} {R : Type u_1} [CommRing R] (π x : R) (h : ¬∀ (n : ℕ), π ^ n ∣ x) : ∃ n c, x = π ^ n * c ∧ ¬π ∣ c -- L12
theorem Witt.p_dvd_iff.{u_1} {p : ℕ} [ThePrime p] {k : Type u_1} [CommRing k] [CharP k p] [PerfectRing k p] {a : WittVector p k} : ↑p ∣ a ↔ WittVector.constantCoeff a = 0 -- L21
theorem Ainf.isUnit_iff_isUnit_constantCoeff.{u_1} {p : ℕ} [ThePrime p] {k : Type u_1} [CommRing k] [CharP k p] {a : WittVector p k} : IsUnit a ↔ IsUnit (WittVector.constantCoeff a) -- L23
theorem Witt.w8.{u_1} {p : ℕ} [ThePrime p] {k : Type u_1} [CommRing k] [CharP k p] [PerfectRing k p] {a : WittVector p k} (F G : k →+* k) (s : WittVector p k) (h : Function.Surjective (⇑F - WittVector.constantCoeff s • ⇑G)) : ∃ b, (WittVector.map F) b - s * (WittVector.map G) b = a -- L24
theorem Witt.mem_span_pair_iff.{u_1} {p : ℕ} [ThePrime p] {k : Type u_1} [CommRing k] [CharP k p] [PerfectRing k p] {a c : WittVector p k} : a ∈ Ideal.span {↑p, c} ↔ WittVector.constantCoeff c ∣ WittVector.constantCoeff a -- L28
-- ... (+37 additional declarations in src/Lib/PadicHodge/PeriodRings/ThetaKernel.lean)
```

### `Lib.PadicHodge.WachGamma.GaloisOnFrames` (`src/Lib/PadicHodge/WachGamma/GaloisOnFrames.lean`)
- **Imports (1):** `Lib.PadicHodge.WachGamma.KisinModuleDefs`
- **Declarations:** `42` theorems/lemmas, `2` definitions/inductives (`0` reachable kernel constants)
```lean
def basisValues:L.Functional→ₗ[BdR] Fin (finrank ℤ_[p] L.Carrier)→ BdR -- L34
def conjForm (μ : L.Functional) (g : Γ):L.Functional -- L40
lemma Hom.b3:∀ x,F.wittMap (m•x)=m•F.wittMap x -- L10
lemma wittMap_mem_ainfLattice F:x∈L.ainfLattice→ L.wittMap L' F x∈L'.ainfLattice -- L11
lemma Hom.comp_wittMap_mem_forms {μ} : μ∈L'.forms→ μ∘ₗ F.wittMap∈L.forms -- L12
lemma Hom.map_mem_kisinAinf:x∈L.kisinAinf→ F.wittMap x∈L'.kisinAinf -- L13
lemma Hom.wittMap_mem_frobKisinAinf:x∈L.frobKisinAinf l→ F.wittMap x∈L'.frobKisinAinf l -- L14
lemma d3 n a t:(L.letterOp i^n) (no_index (.mk a t))=k.letterTeich i⁻¹^n•.mk a (O.ζ.1^n•t) -- L15
-- ... (+36 additional declarations in src/Lib/PadicHodge/WachGamma/GaloisOnFrames.lean)
```

### `Lib.PadicHodge.WachGamma.KisinModuleDefs` (`src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean`)
- **Imports (1):** `Lib.PadicHodge.Limit.LocalLimit`
- **Declarations:** `2` theorems/lemmas, `7` definitions/inductives (`10` reachable kernel constants)
```lean
inductive Lift.GalLattice {p : ℕ} [ThePrime p] (O Γ : Type) [CommRing O] [Algebra ℤ_[p] O] [Group Γ] : Type 1 -- L6
def Lift.GalLattice.Carrier {p : ℕ} [ThePrime p] {O Γ : Type} [CommRing O] [Algebra ℤ_[p] O] [Group Γ] (self : Lift.GalLattice O Γ) : Type -- L7
def Lift.GalLattice.moduleO {p : ℕ} [ThePrime p] {O Γ : Type} [CommRing O] [Algebra ℤ_[p] O] [Group Γ] (self : Lift.GalLattice O Γ) : _root_.Module O self.Carrier -- L7
def Lift.GalLattice.addCommGroup {p : ℕ} [ThePrime p] {O Γ : Type} [CommRing O] [Algebra ℤ_[p] O] [Group Γ] (self : Lift.GalLattice O Γ) : AddCommGroup self.Carrier -- L7
theorem Lift.GalLattice.isScalarTower {p : ℕ} [ThePrime p] {O Γ : Type} [CommRing O] [Algebra ℤ_[p] O] [Group Γ] (self : Lift.GalLattice O Γ) : IsScalarTower ℤ_[p] O self.Carrier -- L9
theorem Lift.InClass.isPotCrys {p : ℕ} [ThePrime p] {O Γ : Type} [CommRing O] [Algebra ℤ_[p] O] [Group Γ] [OverGp Γ p] (F : Filter Γ) (K : Γ → Polynomial O → Prop) (U : (O →ₐ[ℤ_[p]] ℂ_[p]) → Finset ℤ) (Y : Lift.GalLattice O Γ) (h : InClass F K U Y) : IsPotCrys Y.ρ -- L18
-- ... (+3 additional declarations in src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean)
```

### `Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix` (`src/Lib/PadicHodge/WachKisin/CrystallinePeriodMatrix.lean`)
- **Imports (1):** `Lib.PadicHodge.Crystalline.RegularityFrobenius`
- **Declarations:** `6` theorems/lemmas, `0` definitions/inductives (`17` reachable kernel constants)
```lean
theorem IsPotCrys.exists_hodge_basis.{u_1} {p : ℕ} [ThePrime p] {Γ R T : Type} [Group Γ] [CommRing R] [Algebra ℤ_[p] R] [AddCommGroup T] [_root_.Module R T] [_root_.Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [OverGp Γ p] {ρ : Representation R Γ T} {ι : Type u_1} [Fintype ι] (h : IsPotCrys ρ) (e : Module.Basis ι ℤ_[p] T) : ∃ k N, HasJumps (overZp ρ) (Algebra.ofId ℤ_[p] ℂ_[p]) (Multiset.map k Finset.univ.val) ∧ (∀ (g : Γ) (y : ι → BdR), N (((coordAction ρ e) g) y)... -- L7
theorem y2 {p : ℕ} [ThePrime p] (y : Bcris) (a : ℕ) {ν : Ainf} (hν : mu ∣ ν) (h : ∀ (n : ℕ), ↑((Multiplicative.ofAdd n, 1) • y) ∈ hodgeFil (-↑a)) : ∃ c, ↑c = ν ^ a • y -- L50
theorem Bcris.exists_padic_eq_of_frobEnd_fixed {p : ℕ} [ThePrime p] {y : Bcris} (h : frobEnd y = y) {x : BdRPlus} (hx : ↑y = ↑x) : ∃ a, ↑a = y -- L56
theorem Lift.Chart.IsPeriodMatrix.exists_frame {p : ℕ} [ThePrime p] {d : Type} {c : Lift.Chart} [Fintype d] {U : Matrix d d BPlus} {h : ℕ} {v : Ainfˣ} (hU : c.IsPeriodMatrix U h v) : ∃ Q L Z Z' B, Q * L = tau ^ h • 1 ∧ (∀ (i j : d), Z i j ∈ c.bicommutant) ∧ U * Z = ↑c.E ^ h • Q.map ⇑Lift.Chart.ainfToBPlus ∧ Z' * Z = ↑c.E ^ h • 1 ∧ Q.map ⇑frobEnd = v • (Q * B.map Subtype.val) ∧ ∀ (g : Gp p), c.FixesThetaZ g → ∃ G, g • Z = Z * G.map ⇑Lift.Chart.ainfToBPlus -- L70
theorem Lift.Chart.IsChartOf.v1 {p : ℕ} [ThePrime p] {Γ : Type} [Group Γ] [𝒥 : OverGp Γ p] {c : Lift.Chart} (hc : c.IsChartOf toGp) {b : Bcris} (hb : ∀ (g : Γ), toGp g • b = b) : ∃ s ∈ c.bicommutant, ↑s = b -- L123
theorem Lift.Chart.IsChartOf.exists_isPeriodMatrix {p : ℕ} [ThePrime p] {T Γ ι : Type} [AddCommGroup T] [_root_.Module ℤ_[p] T] [Group Γ] [Fintype ι] [𝒥 : OverGp Γ p] {ρ : Representation ℤ_[p] Γ T} (a b : ℕ) {c : Lift.Chart} (hc : c.IsChartOf toGp) (h : IsCrystalline ρ) (e : Module.Basis ι ℤ_[p] T) (hab : ∀ (k : ℤ), jump ρ (Algebra.ofId ℤ_[p] ℂ_[p]) k ≠ 0 → -↑a ≤ k ∧ k ≤ ↑b) : ∃ M U v, (∀ (g : Γ), (((repMatrix ρ e) g).map ⇑(algebraMap ℤ_[p] Bcris) * (↑M).map fu... -- L124
```

### `Lib.PadicHodge.WachKisin.HodgeFrame` (`src/Lib/PadicHodge/WachKisin/HodgeFrame.lean`)
- **Imports (3):** `Lib.ClassField.Places.FrobeniusOnRoots`, `Lib.ClassField.Places.TameInertia`, `Lib.PadicHodge.Crystalline.Defs`
- **Declarations:** `48` theorems/lemmas, `27` definitions/inductives (`99` reachable kernel constants)
```lean
def localFieldOf.{u_1} {p : ℕ} [ThePrime p] (Γ : Type u_1) [Group Γ] [𝒥 : OverGp Γ p] : IntermediateField ℚ_[p] (PadicAlgCl p) -- L65
def tUnit {p : ℕ} [ThePrime p] : BdRˣ -- L75
def hodgeFil {p : ℕ} [ThePrime p] (n : ℤ) : Submodule BdRPlus BdR -- L76
def evalOnBasis.{u_1, u_2, u_3} {p : ℕ} [ThePrime p] {R : Type u_1} {T : Type u_2} {ι : Type u_3} [CommRing R] [AddCommGroup T] [_root_.Module R T] [Algebra ℤ_[p] R] {γ : R →ₐ[ℤ_[p]] ℂ_[p]} (b : Module.Basis ι R T) : (T →ₛₗ[↑γ] ℂ_[p]) ≃ₗ[ℂ_[p]] ι → ℂ_[p] -- L101
theorem exists_cyclotomicGp_eq_of_isClosed {p : ℕ} [ThePrime p] (a : ℕ) {S : Set (Gp p)} (hS : IsClosed S) (H : ∀ (k : ℕ) (ζ : PadicAlgCl p), IsPrimitiveRoot ζ (p ^ (k + 1)) → ∃ g ∈ S, g ζ = ζ ^ a) : ∃ g ∈ S, ↑(cyclotomicGp g) = ↑a -- L6
theorem exists_inertia_cyclotomicGp_eq {p : ℕ} [ThePrime p] (a : ℕ) (c : p.Coprime a) : ∃ g ∈ inertiaGroup (Gp p) (intQpBar p), ↑(cyclotomicGp g) = ↑a -- L11
theorem tate_eq_zero_of_chi_twist {p : ℕ} [ThePrime p] {x : ℂ_[p]} {u v : ℤ} (hu : u ≠ v) (h : ∀ᶠ (g : Gp p) in nhds 1, ↑(cyclotomicGp g ^ u) • g • x = ↑(cyclotomicGp g ^ v) • x) : x = 0 -- L19
theorem b2.{u_1, u_2, u_3} {A : Type u_1} {V : Type u_2} {ι : Type u_3} [CommRing A] [AddCommGroup V] [_root_.Module A V] (b : V ≃ₗ[A] ι →₀ A) {W W' : Submodule A V} (hP : ∀ v ∈ W, v ≠ 0 → (∀ y ∈ W, (∀ (i : ι), (b v) i = 0 → (b y) i = 0) → ∀ (k : ι), (b v) k • y = (b y) k • v) → ∃ u ∈ W ⊓ W', (∃ k, (b u) k = 1) ∧ ∀ (i : ι), (b v) i = 0 → (b u) i = 0) : W ≤ W' -- L46
-- ... (+67 additional declarations in src/Lib/PadicHodge/WachKisin/HodgeFrame.lean)
```

## Lib.Shimura

### `Lib.Shimura.AbelianScheme.KernelRing` (`src/Lib/Shimura/AbelianScheme/KernelRing.lean`)
- **Imports (1):** `Lib.General.Geometry.TensorPowers`
- **Declarations:** `9` theorems/lemmas, `13` definitions/inductives (`0` reachable kernel constants)
```lean
class abbrev AddObj -- L5
class ModuleObj [AddObj A] -- L8
class IsAbelianScheme extends AddObj A,Smooth A.hom,IsProper A.hom -- L12
structure IsGroupBaseChange {B} [AddObj B] [ModuleObj R B] (p : (CategoryTheory.Over.map b).obj B ⟶ A) -- L15
lemma IsLinear.smul_comp [h:IsLinear f] t:(c•t:T ⟶ A) ≫ f=c•t ≫ f -- L23
lemma isAdditive_of_universal (h:(fst A A+snd ..) ≫ f=fst .. ≫ f+snd .. ≫ f):IsAdditive f -- L25
lemma specOver.map_comp:map ψ ≫ map φ = map (ψ.comp φ) -- L48
lemma specOver.map_id:map (.id R C) = 𝟙 _ -- L49
-- ... (+14 additional declarations in src/Lib/Shimura/AbelianScheme/KernelRing.lean)
```

### `Lib.Shimura.AbelianScheme.Specialisation` (`src/Lib/Shimura/AbelianScheme/Specialisation.lean`)
- **Imports (1):** `Lib.Shimura.Uniformisation.HolomorphicFamily`
- **Declarations:** `13` theorems/lemmas, `1` definitions/inductives (`0` reachable kernel constants)
```lean
def AllSpecializeTo S (Q:∀ {k} [Field.{0} k],(Spec ⟨k⟩ ⟶ S)→ _) -- L50
lemma countable_sections {W} (h:IsAffineOpen W):Countable Γ(X,W) -- L6
lemma exists_countable_residue_point {K} [Field K] t:∃ᵉ (z) (φ : X.residueField z→+* K),specMap φ ≫ X.fromSpecResidueField z=t∧Countable (X.residueField z) -- L7
lemma exists_generic_member {φ : P→ (_ ⟶ X)} (u:IsOpen U) (n:IsConnected U) (h:∀ b∈U,HolomorphicAt φ b):∃ b∈U,∀ c∈U, φ b (closedPoint ℂ) ⤳ φ c (closedPoint ℂ) -- L8
lemma IsDenseFamily.surjective (h : IsDenseFamily ξ) f [@UniversallyClosed Y X f] (y : Z→ _) (H : ∀ z,y z ≫ f = ξ z) : Surjective f -- L16
lemma pointFn_ext (hξ : IsSeparatingFamily ξ) {U f g} (hf:IsRegularOn f U) (hg:IsRegularOn g U) (h:∀ z,LandsIn (ξ z) U→ f _ (ξ z)=g _ (ξ z)) A t:LandsIn t U→ f A t=g A t -- L18
lemma hom_ext [IsSeparated G.hom] {f g:X ⟶ G} (h:∀ z,e z ≫ f=e z ≫ g):f=g -- L23
-- ... (+7 additional declarations in src/Lib/Shimura/AbelianScheme/Specialisation.lean)
```

### `Lib.Shimura.AbelianScheme.ThetaFamily` (`src/Lib/Shimura/AbelianScheme/ThetaFamily.lean`)
- **Imports (2):** `Lib.Shimura.Uniformisation.PeriodLattice`, `Lib.Shimura.Uniformisation.UniformisationExists`
- **Declarations:** `20` theorems/lemmas, `10` definitions/inductives (`0` reachable kernel constants)
```lean
structure ThetaFamily S (τ : S ⟶ Spec ⟨𝓞 E⟩) -- L58
abbrev ThetaObject (_:ThetaFamily D Z τ) T -- L77
def groupScheme -- L80
def toFamily:map x x.groupScheme ⟶ X.A -- L81
lemma exists_factor_through_isogeny {k} [CommRing k] [IsArtinianRing k] {A B C} [AddObj A] [IsAbelianScheme B] [IsAbelianScheme C] (f:A ⟶ B) [F:IsIsogeny f] (g:A ⟶ C) [IsAdditive g] (h:∀ S [CommRing S] [IsLocalRing S] [Algebra k S] [Module.Finite k S] [IsNoetherianRing S] (y:specOver k S ⟶ _),y ≫ f=0→ y ≫ g=0):∃ j,IsAdditive j∧f ≫ j=g -- L6
lemma finite_flat_of_quasiFinite {R} [CommRing R] [IsLocalRing R] {A B} [@IsAbelianScheme (Spec ⟨R⟩) A] [IsAbelianScheme B] (f:A ⟶ B) [IsAdditive f] (h:LocallyQuasiFinite f.left) (hf:Surjective f.left):IsIsogeny f -- L15
lemma Uniformisation.linear_ext {F G:V'→L[ℂ] _} (h:∀ z,u.expMap (F z)=u.expMap (G z)):F=G -- L47
lemma relIndex_comap_lattice {L} [IsFullRankLattice L] {F:V→ₗ[ℂ] V} (h:∀ z∈L,F z∈L) (hb:(⇑F).Injective):relIndex L.toAddSubgroup (L.toAddSubgroup.comap F)=F.det*conj F.det -- L48
-- ... (+22 additional declarations in src/Lib/Shimura/AbelianScheme/ThetaFamily.lean)
```

### `Lib.Shimura.ComplexTheta.CanonicalMultiplier` (`src/Lib/Shimura/ComplexTheta/CanonicalMultiplier.lean`)
- **Imports (1):** `Lib.Shimura.Uniformisation.LieExponential`
- **Declarations:** `2` theorems/lemmas, `2` definitions/inductives (`4` reachable kernel constants)
```lean
def canonicalMultiplier {V : Type} [FinComplexSpace V] (B : RealComplexForm V) (b : V →L[ℂ] V) (x : V) : ℂ -- L5
def normalizedShift {V : Type} [FinComplexSpace V] (B : RealComplexForm V) (b : V →L[ℂ] V) (x : V) : (V → ℂ) →ₗ[ℂ] V → ℂ -- L6
theorem thetaShift_prod {V V' ι : Type} [FinComplexSpace V] [FinComplexSpace V'] [Fintype ι] {B : ι → RealComplexForm V} {A : ι → V' →L[ℂ] V} {f : ι → V → ℂ} (u : V') : ((∑ i, pullForm (A i) (B i)).thetaShift u) (∏ i, f i ∘ ⇑(A i)) = ∏ i, ((B i).thetaShift ((A i) u)) (f i) ∘ ⇑(A i) -- L8
theorem mem_thetaSpace_iff_normalizedShift {V : Type} [FinComplexSpace V] {b : V →L[ℂ] V} {L : Submodule ℤ V} {B : LatticeForm L} {f : V → ℂ} : f ∈ thetaSpace (canonicalMultiplier B b) B ↔ Differentiable ℂ f ∧ ∀ l ∈ L, (normalizedShift B b l) f = f -- L10
```

### `Lib.Shimura.ComplexTheta.PeriodVanishing` (`src/Lib/Shimura/ComplexTheta/PeriodVanishing.lean`)
- **Imports (2):** `Lib.SiegelWeil.SingularForms.SingularForms`, `Lib.Weil.DualPair.FourierCoefficient`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`9` reachable kernel constants)
```lean
theorem period_eq_zero {E n n₁ n₂ : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n₁] [Fintype n₂] {T : Set (FinPlace E)} {Y : G E 1 → ℂ} (c : Continuous Y) (hY : (stdSpace E n).Γ.FixesLeft Y) (hK : HasLevel Y (Kf E n ⊓ Gf.supportedOn n T)) (o : n₁ ⊕ n₂ ≃ n) (hs : 1 ∘ ⇑o = Sum.elim 1 1) (h : DescentsVanish (hypSpace E n₁) (stdSpace E n) (1 * WeilData.upsilonU1 ^ Fintype.card n₁) T Y) (h₁ : G E 1) : ∫ (u : G E 1), Y ((G.blockEmb hs) (h₁, u)) ∂(std... -- L6
```

### `Lib.Shimura.ComplexTheta.ThetaDimension` (`src/Lib/Shimura/ComplexTheta/ThetaDimension.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.Analysis.FundamentalDomain`, `Lib.Shimura.Uniformisation.LieExponential`
- **Declarations:** `12` theorems/lemmas, `0` definitions/inductives (`24` reachable kernel constants)
```lean
theorem IsPosRiemann.nondegenerate {V : Type} [FinComplexSpace V] {L : Submodule ℤ V} {B : LatticeForm L} [hp : IsPosRiemann B] : (riemannForm B).Nondegenerate -- L19
theorem IsAppellHumbert.isFullRankLattice_dualLattice {V : Type} [FinComplexSpace V] {L : Submodule ℤ V} [IsFullRankLattice L] {B : LatticeForm L} [hp : IsPosRiemann B] : IsFullRankLattice (RealComplexForm.dualLattice B) -- L23
theorem IsPosRiemann.isDualFamily {V : Type} [FinComplexSpace V] {L : Submodule ℤ V} [IsFullRankLattice L] {B : LatticeForm L} [hp : IsPosRiemann B] : IsDualFamily L.toAddSubgroup fun a x ↦ ↑(Real.fourierChar (((riemannForm B) x) ↑a)) -- L24
theorem IsAppellHumbert.isCompact_range_norm_thetaShift {V : Type} [FinComplexSpace V] {L : Submodule ℤ V} [IsFullRankLattice L] {B : LatticeForm L} {χ f : V → ℂ} [hB : IsAppellHumbert B χ] (hf : f ∈ thetaSpace χ B) : IsCompact (Set.range fun x ↦ ‖(thetaShift B x) f 0‖) -- L31
theorem IsAppellHumbert.apply_smul_of_nonpos {V : Type} [FinComplexSpace V] {L : Submodule ℤ V} [IsFullRankLattice L] {B : LatticeForm L} {χ f : V → ℂ} [hB : IsAppellHumbert B χ] (hf : f ∈ thetaSpace χ B) (u : V) (h : ((riemannForm B) u) (Complex.I • u) ≤ 0) (t : ℂ) : f (t • u) = Complex.exp (t * t * (B u) u / 2) * f 0 -- L33
theorem IsAppellHumbert.summable_and_analyticAt_tsum.{u_1} {V : Type} [FinComplexSpace V] {L : Submodule ℤ V} [IsFullRankLattice L] {B : LatticeForm L} {χ : V → ℂ} [hB : IsAppellHumbert B χ] {P : Type u_1} {b : P} [FinComplexSpace P] {T : P → V →L[ℝ] V} (h : ∀ᶠ (b : P) in nhds b, ∀ (x : V), AnalyticAt ℂ (fun x_1 ↦ (T x_1) x) b) (k : ∀ (x : V), x ≠ 0 → 0 < ((B x) ((T b) x)).re) (p : StrongDual ℂ V × V × V) : have X := fun x l ↦ match x, l with | (c, ξ, u, z), l ... -- L43
-- ... (+6 additional declarations in src/Lib/Shimura/ComplexTheta/ThetaDimension.lean)
```

### `Lib.Shimura.Deformation.DrinfeldLifting` (`src/Lib/Shimura/Deformation/DrinfeldLifting.lean`)
- **Imports (1):** `Lib.Shimura.Extension.ArcExtension`
- **Declarations:** `18` theorems/lemmas, `4` definitions/inductives (`0` reachable kernel constants)
```lean
noncomputable abbrev placeTorsion -- L9
noncomputable def placeTorsionMap:placeTorsion x C→ₗ[𝓞 E] placeTorsion x C' -- L10
noncomputable def absFrobenius -- L156
def AgreeModEps T y y' -- L166
lemma isGoodAt_ker_spec {E} [Field E] [CMBase E] {D:PEL E} {k} [Field k] {ρ : _→+* k} (h:D.IsGoodAt (ker ρ)):Fact (ringChar k).Prime∧(ker ρ≠⊥∧∃ c, ρ c=0∧c≠0∧∃ t,t - 1∈ker ρ∧t•ker ρ≤ Ideal.span {c})∧∃ b:ℤ, ρ (D.β - b)=0∧IsCoprime (D.β - b) (Star.star D.β - b)∧Ideal.span {D.𝔑} ⊔ ker ρ * Ideal.span {↑(ringChar k),Star.star D.β - b} = ⊤ -- L6
lemma placeTorsionMap_comp {C''} [CommRing C''] [Algebra k C''] ψ (y:placeTorsion x C''):placeTorsionMap (G.comp ψ) y=placeTorsionMap G (placeTorsionMap ψ y) -- L11
private lemma cr {V} [CommRing V] {A:Over (Spec ⟨V⟩)} [AddObj A] K [Field.{0} K] [IsAlgClosed K] [CharZero K] [Algebra V K] [FaithfulSMul V K] {S} [CommRing S] [Algebra V S] [Module.Finite V S] [Flat V S] {ι : specOver V S ⟶ A} (_:Mono ι) (h:∀ {T} (x y z:T ⟶ _),∃ w,w ≫ ι = x ≫ ι - y ≫ ι + z ≫ ι) {s} (n:s≠0):∃ o:S→ₐ[V] K,o s≠0 -- L12
private lemma kf {V} [CommRing V] {A B:Over (Spec ⟨V⟩)} [AddObj A] [AddObj B] [ValuativeArc V] [IsSeparated B.hom] (ψ : A ⟶ B) [IsAdditive ψ] [IsFinite ψ.1] [Flat ψ.1] {Y Z j} [@IsClosedImmersion Z Y j] r (hr:∀ s:specOver V ℂ ⟶ A,IsOfFinAddOrder s→ s ≫ ψ = 0→ ∃ l,l ≫ j=s.1 ≫ r) ⦃T⦄ (z:T ⟶ A) (o:z ≫ ψ = 0):∃ l,l ≫ j=z.1 ≫ r -- L19
-- ... (+14 additional declarations in src/Lib/Shimura/Deformation/DrinfeldLifting.lean)
```

### `Lib.Shimura.Eigenspace.EigenQuotient` (`src/Lib/Shimura/Eigenspace/EigenQuotient.lean`)
- **Imports (1):** `Lib.PadicHodge.Comparison.CrystallineLimit`
- **Declarations:** `4` theorems/lemmas, `1` definitions/inductives (`0` reachable kernel constants)
```lean
def IsEigenQuotient -- L4
lemma exists_isEigenQuotient [TopologicalSpace Γ] [IsTopologicalGroup Γ] (h:∀ i s g,Commute (T i s) (ρ i g)) (hc:∀ i x {N} (f:_→ₗ[ℚ_[ℓ]] Fin N→ PadicAlgCl ℓ),Continuous fun g↦f (ρ i g x)):∃ N r F,IsEigenQuotient (N:=N) ρ T θ r F∧Continuous r -- L6
lemma IsEigenQuotient.isCrystalline:IsCrystalline (matrixRep r) -- L17
lemma IsEigenQuotient.isKilledBy {f g} (hg:IsWeilPair (toGp g) f) (hφ : ∀ i y,∑ k∈s,m k•baseChange _ ((T i (t k)).restrictScalars _) (linearFrob (ρ i) (g^d k) (d k*f) y)=0):IsKilledBy (matrixRep r) g f (∑ k∈s,C (m k * θ (t k))*X^d k) -- L19
lemma IsEigenQuotient.exists_word_kill_of_jump_eq_zero {γ : _→ₐ[_] ℂ_[ℓ]} {u} {a:Gp ℓ} (ha:∀ x, γ x=a x) (hc:∀ i s g,Commute (T i s) (ρ i g)) (hc':∀ i s t,Commute (T i s) (T i t)) (e:jump (matrixRep r) γ u=0):∃ c:List σ→₀ _,(c.sum fun L z↦z*(L.map (a∘θ)).prod)=1∧∀ i y,HasHodgeTateWeight (ρ i) u y → (c.sum fun L z↦z•((L.map (T i)).prod.restrictScalars _).baseChange ℂ_[ℓ]) y=0 -- L25
```

### `Lib.Shimura.Extension.ArcExtension` (`src/Lib/Shimura/Extension/ArcExtension.lean`)
- **Imports (2):** `Lib.Shimura.AbelianScheme.ThetaFamily`, `Lib.Shimura.GoodReduction.ThetaOrthogonality`
- **Declarations:** `18` theorems/lemmas, `1` definitions/inductives (`0` reachable kernel constants)
```lean
def ThetaObject.IsRigid (x:ThetaObject X (Spec ⟨R⟩)) -- L6
lemma ThetaObject.obj_isThetaStructure (x:ThetaObject X (Spec ⟨R⟩)) [IsLocalRing R]:IsThetaStructure (D.lagrangian.addSubgroupOf _) (.comp x.levelPoints (inclusion D.T_le_levelTorsion)) x.isProjEmbedding.1 (X.theta_law _ x.isGroupBaseChange).choose -- L7
lemma card_torsionBySet_adelicTorsion {I:Ideal (𝓞 E)} (hI:I≠⊥) : .card (torsionBySet (𝓞 E) (_root_.AdelicTorsion E n) I)=I.absNorm^Fintype.card n -- L10
lemma ThetaObject.finite_flat_surjective_smul {a : 𝓞 E} (ha:a≠0):IsIsogeny (a•𝟙 y.groupScheme) -- L13
lemma ThetaObject.exists_apply_eq_of_torsion (x:ThetaObject X (Spec ⟨ℂ⟩)) {f:_root_.AdelicTorsion E D.Index→ₗ[𝓞 E] 𝟙_ _ ⟶ x.groupScheme} (i:(⇑f).Injective) y:(∃ m≠0,m•y=0)→ ∃ l,f l=y | ⟨m,hm,h⟩ => have c -- L14
lemma Uniformisation.atGeneric_add a z:atGeneric u.expMap (z+a)=atGeneric u.expMap z ≫ (translation (u.expMap a)).1 -- L19
lemma pull {S' L' e' f} F (he:∀ z,e (F z)=e' z ≫ f) (hF:∀ l∈L',F l∈L:=by aesop) : @HasThetaCoords S' _ V' _ L' e' (N.pull f) (B.pullForm F) (χ∘F) (θ∘F) -- L22
-- ... (+12 additional declarations in src/Lib/Shimura/Extension/ArcExtension.lean)
```

### `Lib.Shimura.GoodReduction.ThetaOrthogonality` (`src/Lib/Shimura/GoodReduction/ThetaOrthogonality.lean`)
- **Imports (1):** `Lib.CM.Sigma.SigmaFunction`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem IsAppellHumbert.sum_shift_mul_shift.{u_1} {V : Type} [FinComplexSpace V] {L : Submodule ℤ V} [IsFullRankLattice L] {B : LatticeForm L} {χ : V → ℂ} [hB : IsAppellHumbert B χ] [hp : IsPosRiemann B] (T : Type u_1) [Fintype T] (a : T → SubmoduleElem (RealComplexForm.dualLattice B)) (ha : ∀ (t : SubmoduleElem (RealComplexForm.dualLattice B)), ∃ e, ∀ (s : T), ↑(t + a s - a (e s)) ∈ L) (f g : SubmoduleElem (thetaSpace χ B)) (z w : V) : ↑(L.toAddSubgroup.relInd... -- L74
```

### `Lib.Shimura.HeckeTower.WildType` (`src/Lib/Shimura/HeckeTower/WildType.lean`)
- **Imports (1):** `Lib.Shimura.Uniformisation.RiemannFormAdelic`
- **Declarations:** `23` theorems/lemmas, `2` definitions/inductives (`0` reachable kernel constants)
```lean
def entryConj {R} [CommRing R] [StarRing R] -- L6
def tauHecke:heckeAlgebra n k 𝔑 -- L46
lemma conjAtSplit_unitary:(conjAtSplit w g).1ᴴ * conjAtSplit w g=1 -- L7
lemma conjAtSplit_mem_GU:conjAtSplit w g∈GU E n -- L8
lemma evalAt_conjAtSplit : .map (evalAt _) (conjAtSplit w g)=invTransposeGL g -- L10
lemma evalAt_conjAtSplit_of_ne {u}:u≠w.1→ star u≠w→ (conjAtSplit w g).map (evalAt u)=1 -- L11
lemma dualComponent_conjAtSplit:dualComponent w (conjAtSplit w g)=g -- L12
lemma conj_conjAtSplit {g}:g∈GU E n→ ∀ m,g*conjAtSplit w m*g⁻¹=conjAtSplit w (dualComponent w g*m*(dualComponent w g)⁻¹) -- L13
-- ... (+17 additional declarations in src/Lib/Shimura/HeckeTower/WildType.lean)
```

### `Lib.Shimura.IntegralModel.ModelExistence` (`src/Lib/Shimura/IntegralModel/ModelExistence.lean`)
- **Imports (2):** `Lib.General.Geometry.Lefschetz`, `Lib.Shimura.Uniformisation.LiftedIsogenies`
- **Declarations:** `71` theorems/lemmas, `22` definitions/inductives (`0` reachable kernel constants)
```lean
def ballPeriod : ℂ × BallBase n →ₗ[ℂ] RealVectors E n →ₗ[ℝ] BallFibre E n -- L73
abbrev positiveBall -- L78
abbrev formReflection u -- L79
def AnalyticFamily.ballPoint {ν} (f : AnalyticFamily D) (P : Fin ν → _) (p : _ × _) -- L146
lemma ThetaObject.TorusModel.isRigid_pullback {E O W} [Field E] [CMBase E] [CommRing O] [ValuativeArc O] [FinComplexSpace W] {D : PEL E} {Z τ} {X : ThetaFamily D Z τ} {y : ThetaObject X (Spec ⟨O⟩)} {g ℓ} {Y : PeriodMap D g ℓ W} (a : y.TorusModel Y) {k} [Field k] [IsAlgClosed k] (χ : O →+* k) {x₀ : ThetaObject X _} (h : specMap χ ≫ y = x₀) : x₀.IsRigid -- L7
lemma exists_eq_formReflection (hH : H.IsHermitian) {J} (p : (H * J).PosDef) : IsReflection J → ∃ u, 0 < star u ⬝ᵥ H *ᵥ u ∧ J = formReflection H u | ⟨u, _, _⟩ => ⟨u, by obtain _ := p.dotProduct_mulVec_pos (by aesop : u ≠ 0), star_form p.1 simp_all [star_form hH, ext_iff_mulVec] grind⟩ -- L81
lemma exists_analyticFamily_positiveBall e {H} (hS : IsConnected (positiveBall e H)) (hn : ∀ y ≠ 0, (e (star y)).1 = 0 → star y ⬝ᵥ H *ᵥ y < 0) {ℓ g β} (hβ : IsSignedFrameFor g ℓ β) (hH : β.map (Φ v₀) = H) : ∃ f : AnalyticFamily D, f.U.1 = positiveBall e H ∧ f.frame = g ∧ ∀ b ∈ f.U, f.reflection b = formReflection H (star (e.symm (1, b))) ∧ ⇑(f.torus b).Q = ⇑(ballPeriod E e H (1, b)) -- L86
lemma exists_ball_chart (hH : H.IsHermitian) {u a} (ha : star u ⬝ᵥ H *ᵥ u = a) (hu : 0 < a) : ∃ e, StarConvex ℝ 0 (positiveBall e H) ∧ (∀ y, a * (e y).1 = y ⬝ᵥ H *ᵥ u) ∧ e.symm (1, 0) = star u -- L131
-- ... (+85 additional declarations in src/Lib/Shimura/IntegralModel/ModelExistence.lean)
```

### `Lib.Shimura.IntegralModel.NeatLevel` (`src/Lib/Shimura/IntegralModel/NeatLevel.lean`)
- **Imports (6):** `Lib.Adelic.Adeles.NormAbsValue`, `Lib.Adelic.Adeles.OneSidedPoisson`, `Lib.Adelic.Reduction.MahlerForms`, `Lib.General.NumberTheory.QuadFieldSplitting`, `Lib.Shimura.Uniformisation.Frames`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `9` theorems/lemmas, `7` definitions/inductives (`25` reachable kernel constants)
```lean
def cosetFn.{u_1, u_2} {G : Type u_1} {k : Type u_2} [Group G] [CommRing k] (K : Subgroup G) (a : MonoidAlgebra k G) : G ⧸ K →₀ k -- L13
def IsSplitPrimeToDisc {d : ℕ} [Fact (d % 4 = 3)] (u : FinPlace ↥(QuadField d)) : Prop -- L47
def HasQuadSubfield.toAlgebra {d : outParam ℕ} {E : semiOutParam Type} {inst✝ : semiOutParam (Field E)} [self : HasQuadSubfield d E] : Algebra (↥(QuadField d)) E -- L49
inductive HasQuadSubfield (d : outParam ℕ) (E : semiOutParam Type) [semiOutParam (Field E)] : Type -- L49
theorem trace_eq_weighted_sum.{u_1, u_2, u_3, u_4, u_5, u_6} {A : Type u_1} {G : Type u_2} {Γ : Type u_3} {W : Type u_4} {M : Type u_5} {I : Type u_6} [Group G] [Group Γ] {e : Γ →* G} {K : Subgroup G} [Field A] [AddCommGroup W] [_root_.Module A W] [Module.Finite A W] [AddCommGroup M] [_root_.Module A M] [Fintype I] {ρ : Representation A Γ W} {s : W →ₗ[A] W} {T : M →ₗ[A] M} {D : Set G} {a : MonoidAlgebra A G} (r : I → G) (w : I → A) (ι : M →ₗ[A] G → W) (hM : ι.r... -- L28
theorem HasQuadSubfield.toFact {d : outParam ℕ} (E : semiOutParam Type) {inst✝ : semiOutParam (Field E)} [self : HasQuadSubfield d E] : Fact (d % 4 = 3) -- L49
theorem mem_GUPlus_of_mem_levelGU {E : Type} [Field E] [NumberField E] [NumberField.IsCMField E] {n : Type} [Fintype n] {x : GL n (𝔸f E)} {𝔑 : NumberField.RingOfIntegers E} : x ∈ levelGU n 𝔑 → x ∈ GUPlus E n -- L92
theorem isSignedFrameFor_one {E : Type} [Field E] [Ψ : CMBase E] {n : Type} [Fintype n] (g : Gf E n) : IsSignedFrameFor (↑g) 1 1 -- L99
-- ... (+8 additional declarations in src/Lib/Shimura/IntegralModel/NeatLevel.lean)
```

### `Lib.Shimura.ThetaGroup.ThetaStructure` (`src/Lib/Shimura/ThetaGroup/ThetaStructure.lean`)
- **Imports (3):** `Lib.Cohomology.Etale.TestRings`, `Lib.General.Geometry.ConstantFunctions`, `Lib.Shimura.AbelianScheme.Specialisation`
- **Declarations:** `27` theorems/lemmas, `6` definitions/inductives (`0` reachable kernel constants)
```lean
def IsPullbackVia u -- L34
def IsSectionLift -- L35
abbrev IsTranslationLift [AddObj X] z (Φ : Module.End R (L.H0 R)) -- L36
def coordSection j -- L38
lemma locallyQuasiFinite_of_pull_picClass [IsSeparated B.hom] {ι c m} {N:LineBundle _ ι} (h:N.IsProjEmbedding A.hom) {f:A ⟶ B} (hm:m≠0) (hf : .pull f.left c=m•N.picClass):LocallyQuasiFinite f.1 -- L7
lemma Pic.ParallelogramLaw.pairing_add_add_pairing_sub:c.pairing (x+y) z+c.pairing (x - y) z=2•c.pairing x z -- L17
lemma Pic.ParallelogramLaw.pairing_nsmul_left:c.pairing (m•x) y=m•c.pairing x y -- L18
lemma Pic.ParallelogramLaw.nsmul_class_pairing:(m•c).pairing x y=c.pairing (m•x) y -- L19
-- ... (+25 additional declarations in src/Lib/Shimura/ThetaGroup/ThetaStructure.lean)
```

### `Lib.Shimura.ThetaNormality.NormalGeneration` (`src/Lib/Shimura/ThetaNormality/NormalGeneration.lean`)
- **Imports (2):** `Lib.General.Geometry.ReducedClosure`, `Lib.Shimura.GoodReduction.ThetaOrthogonality`
- **Declarations:** `16` theorems/lemmas, `3` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev formSpan -- L36
def IsIntegralCoords (w:V→ ℂ) (p:V→ v.valuationSubring) -- L40
noncomputable def HasGoodReduction.normBall (_:HasGoodReduction B χ v r) f -- L49
lemma exists_arc {S ι} [IsLocallyNoetherian S] [Finite ι] η (hη : @IsDenseFamily ι S η) s:∃ᵉ (i) (v:Valuation ℂ NNReal) (a),specMap v.valuationSubring.subtype ≫ a = η i∧a (closedPoint _)=s -- L5
lemma map_homogeneousSubmodule_eq_formSpan:(homogeneousSubmodule ι R m).map (aeval x).toLinearMap = _root_.formSpan R x m -- L37
lemma thetaNorm_smul c:B.thetaNorm v (c•f)=v c*B.thetaNorm v f -- L41
lemma thetaNorm_zero:B.thetaNorm v 0=0 -- L42
lemma thetaNorm_pow:(a•B).thetaNorm v (f^a)=B.thetaNorm v f^a -- L43
-- ... (+11 additional declarations in src/Lib/Shimura/ThetaNormality/NormalGeneration.lean)
```

### `Lib.Shimura.ThetaNormality.RiemannRelation` (`src/Lib/Shimura/ThetaNormality/RiemannRelation.lean`)
- **Imports (2):** `Lib.Shimura.ThetaNormality.NormalGeneration`, `Lib.Shimura.Uniformisation.RiemannFormAdelic`
- **Declarations:** `43` theorems/lemmas, `18` definitions/inductives (`0` reachable kernel constants)
```lean
def IsCutOutAt {J I K} [Field K] {S} r i σ (P:I→ LineBundle S J) t (Z:Set (J→ K)) -- L30
def PEL.rescaledBeta -- L83
def PEL.rTorsion -- L85
def ratLift g -- L87
lemma isSeparatingFamily_stalk {A z x} [IsReduced A] (d : @IsDenseFamily W A x) (hx:(range (x · ≫ z)).Finite) s:IsSeparatingFamily fun n : Σ' w ψ,map ψ ≫ S.fromSpecStalk s=x w ≫ z↦lift _ _ n.2.2.symm -- L8
lemma stalk_eq_zero_of_dense (hξ : IsDenseFamily ξ) {x} a (h:∀ n : Σ' i ψ,map ψ ≫ S.fromSpecStalk x = ξ i,n.2.1 a=0):a=0 -- L12
lemma IsSeparatingFamily.prod [IsLocallyNoetherian S] [Flat A.hom] [Flat B.hom] {y:∀ w, .mk (η w) ⟶ B} {e:∀ _,V→ (_ ⟶ A)} (k:IsSeparatingFamily (y · |>.1)) (hξ : IsDenseFamily ξ) (r:IsReduced A.left) (h:∀ w,IsSeparatingFamily fun v↦lift _ (𝟙 _) (e w v).w):IsSeparatingFamily fun z:W×V↦(lift (e _ z.2) (y z.1)).1 -- L16
lemma exists_isLinearSystem {Z J Q X M} [Fintype J] [Fintype Q] {ξ : X→ (_ ⟶ Z)} (w:_→ X→ J→ ℂ) (sep:IsSeparatingFamily ξ) (hM:IsLinearSystem M) (blk:∀ a,M.IsHomogCoords (ξ a) (w false a)) (h:∀ b j s,∃ U,s∈U∧∃ e:Q→ _,∃ c,IsRegularOn c U∧∀ a,LandsIn (ξ a) U→ c _ (ξ a)*∑ q,w (!b) a (e q)=w b a j):∃ N,IsLinearSystem N∧(∀ a,N.IsHomogCoords (ξ a) (w true a))∧N.picClass=M.picClass -- L25
-- ... (+53 additional declarations in src/Lib/Shimura/ThetaNormality/RiemannRelation.lean)
```

### `Lib.Shimura.TraceFormula.DefiniteTrace` (`src/Lib/Shimura/TraceFormula/DefiniteTrace.lean`)
- **Imports (2):** `Lib.GaloisRep.Pseudocharacter.FibreSum`, `Lib.LocalGL.TraceFormula.ChangingSigns`
- **Declarations:** `8` theorems/lemmas, `2` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev definiteForms -- L24
def definiteForms.rep -- L27
lemma ratConj_eigenReflection {ε μ} {y:GL n E} z:ratConj z (eigenReflection ε y μ)=eigenReflection ε (z*y*z⁻¹) μ -- L7
lemma isSignedFrame_mul_iff z (h:g∈GU E n):IsSignedFrame (x*g) ℓ↔IsSignedFrame (toFinGL z*x) (ratConj z ℓ) -- L8
lemma finsum_countTerm_eq_sum w (h:(countTerm ε f 1).support.Finite):∑ᶠ c,countTerm ε f w c=∑ c∈h.toFinset,countTerm ε f 1 c*w c.out.2.1.1.charpoly c.out.2.2 -- L9
lemma isReflection_eigenReflection {y:GL n E} (hz:y.1.charpoly.Separable):(∀ i,IsReflection (eigenReflection True y i))∧∀ J,IsReflection J→ ratConj y J=J→ ∃ i,y.1.map (Φ v₀)*(J+1)=numberedRoots (Φ v₀) y.1.charpoly i•(J+1)∧∀ j,J=eigenReflection True y j↔i=j -- L10
lemma heckeAlgebra.heckeCosetFn_conj (h : x∈levelGU n 𝔑) : heckeCosetFn f (x⁻¹*g*x)=heckeCosetFn f g -- L17
lemma heckeAlgebra.mem_GUPlus_of_ne_zero:heckeCosetFn f g≠0→ g∈GUPlus E n -- L18
-- ... (+2 additional declarations in src/Lib/Shimura/TraceFormula/DefiniteTrace.lean)
```

### `Lib.Shimura.TraceFormula.MarkedEqDefinite` (`src/Lib/Shimura/TraceFormula/MarkedEqDefinite.lean`)
- **Imports (2):** `Lib.Shimura.HeckeTower.WildType`, `Lib.Shimura.TraceFormula.DefiniteTrace`
- **Declarations:** `2` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma finsum_orbits_eq_zero_of_blocks {Γ X} [Group Γ] [MulAction Γ X] {F:orbitRel.Quotient Γ X→ ℂ} (π : X→ _) (hm:∀ p,p∈π p) (hπ : ∀ (z : Γ) {p q},p∈π q→ π (z•p)=z•π q) (h0:∀ s,F ⟦s⟧≠0→ stabilizer Γ s≤ ⊥∧(π s∩support (F ⟦·⟧)).Finite∧∑ᶠ p∈π s,F ⟦p⟧ = 0) : ∑ᶠ c,F c=0 -- L8
lemma sum_countTerm_marked_eq_definite {E n} [Field E] [Ψ : CMBase E] [Fintype n] {𝔑 : 𝓞 E} (hN:IsNeat n 𝔑) (hn:Odd (card n)) {f:heckeAlgebra n ℂ 𝔑} (hr:IsRegularHecke f) {w₀ J χ} (hχ : IsCuspidalType J χ) (hJ : ↑f∈fixedToEigen (levelGU n 𝔑) (conjAtSplit w₀) J χ) w (fin:∀ ε, (countTerm ε f 1).support.Finite):∑ᶠ c,countTerm True f w c=∑ᶠ c,countTerm False f w c -- L18
```

### `Lib.Shimura.Transfer.PELDataExistence` (`src/Lib/Shimura/Transfer/PELDataExistence.lean`)
- **Imports (4):** `Lib.Adelic.CuspForms.WeightParameter`, `Lib.GaloisRep.Main.SplitPlaceCount`, `Lib.General.Geometry.Lefschetz`, `Lib.LocalGL.Iwahori.ExponentOfLabel`
- **Declarations:** `7` theorems/lemmas, `1` definitions/inductives (`0` reachable kernel constants)
```lean
structure IsTestVector 𝔑 (π : Representation ℂ (GL (Fin a) (𝔸f E)) W) (v:W) (w₀ w₁:SplitFinPlace E) {J} χ -- L16
lemma det_zpow_add {r:Fin a→ ℂ} {g:GL (Fin a) ℂ} (h:∀ i,g.1.charpoly.IsRoot (r i)) d (k:_→ ℤ):(Matrix.of fun i j↦r i^(d+k j)).det=Finset.univ.prod r^d*(Matrix.of (r · ^ k ·)).det -- L7
lemma trace_weylRep κ e {g : ι→ GL (Fin a) ℂ} {x : ι→ Fin a ↪ ℂ} (hg:∀ v i,(g v).1.charpoly.IsRoot (x v i)):(weylRep κ e g).trace*∏ v,(Matrix.vandermonde (x v)).det=∏ v,Matrix.det (.of fun i j:Fin a↦x v i^(e v + ↑(diagramWeight (rankAt (Fin a)) κ (v,j.rev)+j))) -- L8
lemma exists_local_hecke_element (π : Representation ℂ _ W) {w J z} (c:J≤ Kw ..) (χ : J→* ℂ) (hχ : ∀ g,conjAtSplit w g∈levelGU (Fin a) 𝔑→ ∃ h, χ ⟨g,h⟩=1) (hw : 𝔑∉(star w.1).1) t (cz:∀ g,Commute g z) (o:z*conjAtSplit w t∈GUPlus E _):let r (j:J) -- L24
lemma exists_test_function {w₀ w₁ J χ π} {φ : W} (h₂ : φ∈levelSpace π (levelGU (Fin a) 𝔑)):IsTestVector 𝔑 π φ _ w₁ χ→ ∀ {c:heckeAlgebra _ ℂ 𝔑},c.1∈spanOn ℂ (GU E _ ⊓ (dualComponent w₁).ker).carrier→ π.asAlgebraHom c φ = φ→ ∃ b,∀ m, π.asAlgebraHom ((b*c)^m).1 φ≠0∧let f -- L37
lemma exists_occursInWeight {E} [Field E] [CMType E] {a d₀} [HasQuadSubfield d₀ E] (ha:Odd a) (i:QuadField d₀→+* E) s₀ (κ : Weight E):∃ (ξ : Representation ℂ (GL (Fin a) E) _) (μ N:ℕ) (A:_→ ℤ),A s₀ = μ∧(∀ y,(stdSpace E _).weightRep κ.1 κ.2 (entryConj y) = ξ y.1)∧(∀ x:(QuadField d₀)ˣ, ξ (.scalar _ (star (x.map i)))=(∏ s,s x^(-A s))•1)∧∀ σ, σ.comp i=s₀→ ∀ z∈jumps κ a σ,0≤ z + μ∧∀ [Ψ : CMBase E] {𝔑 w₀ w₁ J χ φ} {θ : ... -- L65
private lemma exists_lagrangian {V G} [AddCommGroup V] [CommGroup G] (e:V→ V→ G) (l:∀ x y z,e (x - y) z=e x z / e y z∧e z (x - y)=e z x / e z y) (h:∀ x,e x x=1) S (i:IsChain (e · · = 1) S):∃ Λ : AddSubgroup V,S⊆Λ∧∀ x,x∈Λ↔∀ y∈Λ,e x y=1 -- L123
-- ... (+1 additional declarations in src/Lib/Shimura/Transfer/PELDataExistence.lean)
```

### `Lib.Shimura.Uniformisation.AppellHumbert` (`src/Lib/Shimura/Uniformisation/AppellHumbert.lean`)
- **Imports (2):** `Lib.General.Geometry.SerreSaturation`, `Lib.Shimura.AbelianScheme.ThetaFamily`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma Uniformisation.appell_humbert {A} [AddObj A] {ι V} [Finite ι] [FinComplexSpace V] (u:Uniformisation (O:=ℂ) A V) {N} (hN : @IsProjEmbedding _ _ ι N A.hom) (c:N.picClass.ParallelogramLaw):∃ B χ θ,HasThetaCoords u.L (atGeneric u.expMap) N B χ θ∧IsPosRiemann B -- L8
```

### `Lib.Shimura.Uniformisation.Frames` (`src/Lib/Shimura/Uniformisation/Frames.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Declarations:** `2` theorems/lemmas, `12` definitions/inductives (`19` reachable kernel constants)
```lean
inductive CMBase.{u_1} (E : Type u_1) [Field E] : Type u_1 -- L5
def CMBase.v₀.{u_1} {E : Type u_1} {inst✝ : Field E} [self : CMBase E] : NumberField.InfinitePlace E -- L5
def CMBase.toCMType.{u_1} {E : Type u_1} {inst✝ : Field E} [self : CMBase E] : CMType E -- L5
def AdelicTorsion (E : Type) [Field E] [NumberField E] (n : Type) : Type -- L9
theorem CMBase.toNontrivial.{u_1} {E : Type u_1} {inst✝ : Field E} [self : CMBase E] : Nontrivial (NumberField.InfinitePlace E) -- L5
theorem IsFrameFor.mul_iff {E : Type} [Field E] [NumberField E] {n : Type} [Fintype n] [NumberField.IsCMField E] (β : Matrix n n E) (x : GL n (𝔸f E)) {c : E} {g : GL n (𝔸f E)} : IsFrameFor β x → (IsFrameFor (c • β) (x * g) ↔ IsFrameFor (c • 1) g) -- L13
-- ... (+8 additional declarations in src/Lib/Shimura/Uniformisation/Frames.lean)
```

### `Lib.Shimura.Uniformisation.HolomorphicFamily` (`src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean`)
- **Imports (5):** `Lib.Adelic.Adeles.AdditiveCharBasic`, `Lib.General.LinearAlgebra.CommonEigenvectors`, `Lib.Shimura.AbelianScheme.KernelRing`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`, `Lib.Shimura.Uniformisation.Frames`
- **Declarations:** `2` theorems/lemmas, `1` definitions/inductives (`5` reachable kernel constants)
```lean
inductive ValuativeArc (O : Type) [CommRing O] : Type -- L197
theorem ValuativeArc.toValuationRing {O : Type} {inst✝ : CommRing O} [self : ValuativeArc O] : ValuationRing O -- L197
theorem ValuativeArc.toIsDomain {O : Type} {inst✝ : CommRing O} [self : ValuativeArc O] : IsDomain O -- L197
```

### `Lib.Shimura.Uniformisation.LieExponential` (`src/Lib/Shimura/Uniformisation/LieExponential.lean`)
- **Imports (1):** `Lib.General.Analysis.HolomorphicIntegral`
- **Declarations:** `33` theorems/lemmas, `17` definitions/inductives (`61` reachable kernel constants)
```lean
def FinComplexSpace.toNormedSpace.{u_1} {V : Type u_1} [self : FinComplexSpace V] : NormedSpace ℂ V -- L9
inductive FinComplexSpace.{u_1} (V : Type u_1) : Type u_1 -- L9
def FinComplexSpace.toNormedAddCommGroup.{u_1} {V : Type u_1} [self : FinComplexSpace V] : NormedAddCommGroup V -- L9
def RealComplexForm.{u_1} (V : Type u_1) [FinComplexSpace V] : Type u_1 -- L13
theorem coe_fourierChar_eq_exp (t : ℝ) : ↑(Real.fourierChar t) = Complex.exp (2 * ↑Real.pi * Complex.I * ↑t) -- L8
theorem FinComplexSpace.toFinite.{u_1} {V : Type u_1} [self : FinComplexSpace V] : Module.Finite ℂ V -- L9
theorem IsFullRankLattice.toDiscreteTopology.{u_1} {V : Type u_1} {inst✝ : FinComplexSpace V} {L : Submodule ℤ V} [self : IsFullRankLattice L] : DiscreteTopology (SubmoduleElem L) -- L16
theorem IsFullRankLattice.toIsZLattice.{u_1} {V : Type u_1} {inst✝ : FinComplexSpace V} {L : Submodule ℤ V} [self : IsFullRankLattice L] : IsZLattice ℝ L -- L16
-- ... (+42 additional declarations in src/Lib/Shimura/Uniformisation/LieExponential.lean)
```

### `Lib.Shimura.Uniformisation.LiftedIsogenies` (`src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean`)
- **Imports (3):** `Lib.Shimura.Deformation.DrinfeldLifting`, `Lib.Shimura.ThetaNormality.RiemannRelation`, `Lib.Shimura.Uniformisation.AppellHumbert`
- **Declarations:** `16` theorems/lemmas, `3` definitions/inductives (`0` reachable kernel constants)
```lean
structure ThetaObject.TorusModel -- L16
noncomputable def fullStructure:y.FullStructure -- L53
structure AnalyticFamily (D:PEL E) -- L90
lemma exMatTC:∃ h,∀ y,torsionClass (h *ᵥ frameCoords 1 y) = φ y -- L7
lemma PeriodMap.exists_uniformisation_of_dense {A N} [IsAbelianScheme A] d (h:SmoothOfRelativeDimension d A.hom) (hN:IsProjEmbedding N A.hom) (w:N.picClass.ParallelogramLaw) (e:V→+ ComplexPoint A) (hd:IsSeparatingFamily (atGeneric e)) (hl:∀ z,N.IsHomogCoords (e z).left (Y.thetaCoord · z)) (hL:∀ l∈Y.periodLattice,e l=0):∃ u:Uniformisation A V,HasThetaCoords u.L (atGeneric u.expMap) N Y.B Y.multiplier (flip Y.thetaC... -- L24
lemma exURoU (φ : O→+* ℂ):∃ ε : (Ô ℚ)ˣ,∀ t,∃ c,algebraMap O ℂ c = ψf E t∧φ c = ψf E (t*finAdeleIncl ℚ E ε) -- L48
lemma tpFTC z:m.fullStructure.torsionPoint (frameTorsionClass g z)=m.uniformisation.expMap (Y.periodPoint z) -- L59
lemma exists_isTranslationLift_of_dualLattice:∀ b∈Y.B.dualLattice (L:=m.uniformisation.L),Nat.card D.T•b∈m.uniformisation.L∧∃ Φ,IsTranslationLift _ (m.uniformisation.expMap b) Φ∧span O (range (coordSection y.isProjEmbedding.1))∈Φ.invtSubmodule -- L60
-- ... (+11 additional declarations in src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean)
```

### `Lib.Shimura.Uniformisation.PeriodLattice` (`src/Lib/Shimura/Uniformisation/PeriodLattice.lean`)
- **Imports (4):** `Lib.Adelic.Adeles.MatrixApprox`, `Lib.Adelic.Unitary.SpaceBasic`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`, `Lib.Shimura.Uniformisation.Frames`
- **Declarations:** `10` theorems/lemmas, `6` definitions/inductives (`19` reachable kernel constants)
```lean
def RealVectors (E n : Type) [Field E] : Type -- L19
def cmEmbedding {E : Type} [Field E] [CMType E] : E →+* NumberField.InfinitePlace E → ℂ -- L24
def frameCoords {E n : Type} [Field E] [NumberField E] [Fintype n] (g : GL n (𝔸f E)) : (n → E) →ₗ[E] n → 𝔸f E -- L25
def frameTorsionClass {E n : Type} [Field E] [NumberField E] [Fintype n] (g : GL n (𝔸f E)) : (n → E) →ₗ[NumberField.RingOfIntegers E] AdelicTorsion E n -- L26
theorem torsionClass_eq_iff {E n : Type} [Field E] [NumberField E] {x y : n → 𝔸f E} : torsionClass x = torsionClass y ↔ ∀ (i : n), x i - y i ∈ Ô E -- L12
theorem torsionClass_eq_zero {E n : Type} [Field E] [NumberField E] {x : n → 𝔸f E} : torsionClass x = 0 ↔ ∀ (i : n), x i ∈ Ô E -- L13
theorem torsionClass_induction {E n : Type} [Field E] [NumberField E] {p : AdelicTorsion E n → Prop} : (∀ (y : n → 𝔸f E), p (torsionClass y)) → ∀ (s : AdelicTorsion E n), p s -- L14
theorem exists_nsmul_adelicTorsion_eq_zero {E n : Type} [Field E] [NumberField E] [Fintype n] (s : AdelicTorsion E n) : ∃ m, m ≠ 0 ∧ m • s = 0 -- L16
-- ... (+8 additional declarations in src/Lib/Shimura/Uniformisation/PeriodLattice.lean)
```

### `Lib.Shimura.Uniformisation.RiemannFormAdelic` (`src/Lib/Shimura/Uniformisation/RiemannFormAdelic.lean`)
- **Imports (3):** `Lib.General.Geometry.LocalTerms`, `Lib.Shimura.AbelianScheme.ThetaFamily`, `Lib.Shimura.IntegralModel.NeatLevel`
- **Declarations:** `5` theorems/lemmas, `6` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev BallBase -- L6
abbrev BallFibre -- L7
noncomputable def IsPeriodMap.complexMul:(InfinitePlace E→ ℂ)→+* V→L[ℂ] V -- L13
structure Model {E} [Field E] [CMBase E] n [Fintype n] d₀ [HasQuadSubfield d₀ E] 𝔑 ν (R:Subalgebra (𝓞 E) E) -- L15
lemma smul_re_im (a:ℂ) (z:V):a•z=a.re•z+a.im•Complex.I•z -- L9
lemma IsPeriodMap.finrank_eq_abelianDim (_:IsPeriodMap ℓ Q):finrank ℂ V=abelianDim E n -- L10
lemma IsPeriodMap.ratConj_eq {J R} (p : IsPeriodMap J R) {z : GL n E} (F : V→ₗ[ℂ] V') (k : ∀ w,F (Q w)=R (realVecAction z w)) : ratConj z ℓ = J -- L12
lemma polarisationForm_toRealVectors y z:polarisationForm _ β' (toRealVectors y) (toRealVectors z)=Algebra.trace ℚ E (D'.ξ * star z ⬝ᵥ β' *ᵥ y) -- L51
-- ... (+3 additional declarations in src/Lib/Shimura/Uniformisation/RiemannFormAdelic.lean)
```

### `Lib.Shimura.Uniformisation.UniformisationExists` (`src/Lib/Shimura/Uniformisation/UniformisationExists.lean`)
- **Imports (1):** `Lib.Shimura.ThetaGroup.ThetaStructure`
- **Declarations:** `8` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma isReduced_of_etale {A B} [CommRing A] [CommRing B] [IsDomain A] {_:Algebra A B} (_:Etale A B):IsReduced B -- L4
lemma section_eq_zero_of_torsion {R K g} [CommRing R] [IsLocalRing R] {B:Over (Spec ⟨R⟩)} [IsAbelianScheme B] (hd:SmoothOfRelativeDimension g B.hom) {m:ℕ} (u:IsUnit (m:R)) {x} (e:m•x=(0:_ ⟶ B)) [CommRing K] [Nontrivial K] {s:Spec ⟨K⟩ ⟶ _} (h:toUnit (.mk s) ≫ x=0):x=0 -- L15
lemma eqPZS c (h:pull (f ▷ A').1 c=0):c=pull (A₁ ◁ 0).1 c -- L25
lemma pairing_eq_of_fpqc_cover {c c'} a (b : _ ⟶ B) [IsAdditive b] a' (b' : A' ⟶ B') [IsAdditive b'] (h : ∀ ⦃T⦄ (x : T ⟶ A) y,pairing c (x ≫ f ≫ a) (y ≫ b)=pairing c' (x ≫ f ≫ a') (y ≫ b')) ⦃T⦄ (x : T ⟶ A₁) y : c.pairing (x ≫ a) (y ≫ b)=c'.pairing (x ≫ a') (y ≫ b') -- L30
lemma contCP:ContinuousAt γ t₀↔HasGermAt (ContinuousAt · t₀) (γ · |>.1) t₀ -- L35
lemma exHolC (hd:SmoothOfRelativeDimension d A.hom) x:∃ᵉ (φ) (ψ : (Fin d→ ℂ)→ ComplexPoint A), φ x=0∧(∀ᶠ y in 𝓝 x, ψ (φ y)=y∧ContinuousAt φ y)∧φ∘ψ =ᶠ[𝓝 0] id∧HolomorphicAt (ψ · |>.1) 0∧∀ {P} [FinComplexSpace P] {γ} {w:P}, γ w=x→ HolomorphicAt (γ · |>.1) w→ AnalyticAt ℂ (φ∘γ) w∧∀ v,IsFirstOrderConst (γ · |>.1) w v→ fderiv ℂ (φ∘γ) w v=0 -- L36
-- ... (+2 additional declarations in src/Lib/Shimura/Uniformisation/UniformisationExists.lean)
```

## Lib.SiegelWeil

### `Lib.SiegelWeil.Formula.SiegelWeilFormula` (`src/Lib/SiegelWeil/Formula/SiegelWeilFormula.lean`)
- **Imports (5):** `Lib.SiegelWeil.Formula.ZeroTermHeight`, `Lib.Weil.DualPair.DatumLevel`, `Lib.Weil.Lift.Edge`, `Lib.Weil.MixedModel.EquivariantCoefficients`, `Lib.Weil.Unramified.UniformiserScalar`
- **Declarations:** `23` theorems/lemmas, `3` definitions/inductives (`44` reachable kernel constants)
```lean
def formLift.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] {S : Space E n s} {T : Space E n' t} (K : ThetaKernel X S T) (e : GInf E s → ℂ) (e' : GInf E t → ℂ) : X →ₗ[ℂ] S.Form e →ₗ[ℂ] T.Form e' -- L10
def IsArrow.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] {S : Space E n s} {T : Space E n' t} (K : ThetaKernel X S T) (e : GInf E s → ℂ) (e' : GInf E t → ℂ) (φ : X) : Prop -- L11
def conjForm {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {S : Space E n s} {e e' : GInf E s → ℂ} (h : e' = star e) : S.Form e →ₗ⋆[ℂ] S.Form e' -- L13
theorem IsEdge.isArrow {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {S : Space E n s} {T : Space E n' t} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} [WeilData E] {γ γ' : NumberField.InfinitePlace E → ℤ} {Φ : fockSpace (realSigns E (homSigns s t))} {ψ ψ' : (w : FinPlace E) → MulChar (ResField w) ℂ} {f : 𝒮 (S.hom T)} (h : IsEdge (⇑(realPairWeil γ γ')) e e' Φ) (a b : AutChar E) [a.HasWeight γ ψ] [b.HasWeight γ' ψ'] (hf : f ∈ ... -- L15
theorem IsArrow.coe_formLift.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] {S : Space E n s} {T : Space E n' t} {K : ThetaKernel X S T} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} {φ : X} (h : IsArrow K e e' φ) (y : S.Form e) : ↑(((formLift K e e') φ) y) = Space.lift K φ ↑y -- L21
theorem IsArrow.formRep_formLift.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] {S : Space E n s} {T : Space E n' t} {K : ThetaKernel X S T} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} {φ : X} (h : IsArrow K e e' φ) (k : Gf E n) (k' : Gf E n') (y : S.Form e) : ((T.formRep e') k') (((formLift K e e') φ) y) = ((formLift K e e') ((K.ω ((1, k), 1, k'... -- L22
theorem IsArrow.formRep_formLift_of_eq_smul.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] {S : Space E n s} {T : Space E n' t} {K : ThetaKernel X S T} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} {φ φ' : X} (h : IsArrow K e e' φ) {k : Gf E n} {k' : Gf E n'} {c : ℂ} (H : (K.ω ((1, k), 1, k')) φ = c • φ') (y : S.Form e) : ((T.formRep e') k') (((for... -- L23
theorem IsArrow.integral_mul_formLift_swap.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] {S : Space E n s} {T : Space E n' t} {K : ThetaKernel X S T} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} {φ : X} (h : IsArrow K e e' φ) {ε : GInf E s → ℂ} {ε' : GInf E t → ℂ} (h' : IsArrow K.swap ε' ε φ) (y : S.Form e) (z : T.Form ε') : ∫ (g : G E t), ↑z g *... -- L25
-- ... (+18 additional declarations in src/Lib/SiegelWeil/Formula/SiegelWeilFormula.lean)
```

### `Lib.SiegelWeil.Formula.ZeroTermHeight` (`src/Lib/SiegelWeil/Formula/ZeroTermHeight.lean`)
- **Imports (1):** `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Declarations:** `13` theorems/lemmas, `9` definitions/inductives (`27` reachable kernel constants)
```lean
def CompleteSplitting {E m : Type} [Field E] [CMType E] [Fintype m] {t : m → ℤˣ} (T : Space E m t) (p : Type) [Fintype p] : Type -- L6
def sw {E n m : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} (S' : Space E n s) (T' : Space E m t) : G E s × G E t →* 𝒮 (S'.hom T') →L[ℂ] 𝒮 (S'.hom T') -- L7
def Lagrangian {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (S' : Space E n s) : Type -- L8
def mV {E n m : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} (T : Space E m t) {p : Type} [Fintype p] (P : CompleteSplitting S p) (x : Matrix m p (𝔸 E)) : 𝒮 (S.hom T) →L[ℂ] ℂ -- L18
theorem sourceTerm_zero {E n m n₁ r : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] [Fintype n₁] [Fintype r] {s : n → ℤˣ} {t : m → ℤˣ} {s₁ : n₁ → ℤˣ} {S : Space E n s} {S₁ : Space E n₁ s₁} (T : Space E m t) (D₁ : S.Splitting S₁ r) : D₁.sourceTerm T 0 = Space.Splitting.zeroTerm -- L9
theorem forall_colSpan_dot_eq_zero_iff {E n r : Type} [Field E] [CMType E] [Fintype n] [Fintype r] {A : Matrix n r E} {y : n → E} : (∀ x ∈ colSpan A, star x ⬝ᵥ y = 0) ↔ A.conjTranspose.mulVec y = 0 -- L16
theorem exDecO {E n n₁ r : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n₁] [Fintype r] {s : n → ℤˣ} {s₁ : n₁ → ℤˣ} {S : Space E n s} {S₁ : Space E n₁ s₁} (D₁ : S.Splitting S₁ r) (y : n → E) : D₁.k.conjTranspose.mulVec (S.J.mulVec y) = 0 → ∃ a w, D₁.k.mulVec a + D₁.i.mulVec w = y -- L17
theorem ztLag {E n m : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} (T : Space E m t) {p : Type} [Fintype p] (P : CompleteSplitting S p) (f : 𝒮 (S.hom T)) : (Lagrangian.zeroTerm T P.lagrangian) f = ((stdSpace E Empty).hom T).θ (Space.Splitting.zeroTerm f) -- L29
-- ... (+14 additional declarations in src/Lib/SiegelWeil/Formula/ZeroTermHeight.lean)
```

### `Lib.SiegelWeil.Mass.TorusMajorant` (`src/Lib/SiegelWeil/Mass/TorusMajorant.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.OneSidedPoisson`, `Lib.General.Algebra.LatticeComplement`, `Lib.Weil.Construction.FiniteVacuum`
- **Declarations:** `9` theorems/lemmas, `3` definitions/inductives (`16` reachable kernel constants)
```lean
def codifferent.{u_1} (E : Type u_1) [Field E] [NumberField E] [NumberField.IsCMField E] (M : 𝔸f E) : AddSubgroup ↥(selfAdjoint (𝔸f E)) -- L7
def idealZeta {A : Type} [CommRing A] (R : Subring A) (s : ℕ) : ENNReal -- L15
def pAU.{u_1} (E : Type u_1) [Field E] [CMType E] : Subgroup (𝔸 E)ˣ -- L46
theorem isOpen_codifferent.{u_1} (E : Type u_1) [Field E] [NumberField E] [NumberField.IsCMField E] (M : 𝔸f E) : (codifferent E M).IsOpen -- L8
theorem isCompact_codifferent.{u_1} (E : Type u_1) [Field E] [NumberField E] [NumberField.IsCMField E] {M : 𝔸f E} (hM : IsUnit M) : IsCompact ↑(codifferent E M) -- L9
theorem volume_codifferent.{u_1} (E : Type u_1) [Field E] [NumberField E] [NumberField.IsCMField E] : MeasureTheory.volume ↑(codifferent E 1) = 1 -- L12
theorem le_two_of_pow_le_ofReal {μ e : ℕ} {x : ENNReal} (h : x ^ (μ + 1) ≤ ENNReal.ofReal (1 + 2⁻¹ ^ e)) : x ≤ 2 -- L16
theorem lintegral_le_idealZeta_mul.{u_1} {A : Type} [CommRing A] {R : Subring A} {μ : ℕ} (hμ : idealZeta R μ ≤ 2) {α : Type u_1} [MeasurableSpace α] {ρ : MeasureTheory.Measure α} {f : α → ENNReal} {V : ENNReal} {s : Set α} (S : Ideal ↥R → Set α) (h : ∀ᵐ (x : α) ∂ρ, x ∈ s → ∃ I, Submodule.cardQuot I ≠ 0 ∧ x ∈ S I ∧ ↑(Submodule.cardQuot I) ^ μ * (f x * ρ (S I)) ≤ V) : ∫⁻ (x : α) in s, f x ∂ρ ≤ idealZeta R μ * V -- L17
-- ... (+4 additional declarations in src/Lib/SiegelWeil/Mass/TorusMajorant.lean)
```

### `Lib.SiegelWeil.OneVector.OneVector` (`src/Lib/SiegelWeil/OneVector/OneVector.lean`)
- **Imports (2):** `Lib.Analytic.Landau.PolarLandau`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`
- **Declarations:** `2` theorems/lemmas, `0` definitions/inductives (`4` reachable kernel constants)
```lean
theorem intFC {k : ℕ} (hk : 1 ≤ k) {x : ℝ} (hx : 0 ≤ x) : ∫ (z : ℝ), ↑(Real.fourierChar (x * z)) * ((1 + 2 * ↑Real.pi * Complex.I * ↑z) ^ (k + 1))⁻¹ = ↑x ^ k * Complex.exp (-↑x) / ↑k.factorial -- L7
theorem classSum_norm_eq {E κ : Type} [Field E] [CMType E] [WeilData E] [Fintype κ] (hk : 3 ≤ Fintype.card κ) (K : Subgroup (Gf E κ)) [ho : IsLevel K] (Φ₀ : LocallyConstant (κ → 𝔸f E) NNReal) (hi : ∀ k ∈ K, ∀ (x : κ → 𝔸f E), Φ₀ ((↑↑k).mulVec x) = Φ₀ x) (b : HasCompactSupport ⇑Φ₀) {α : E} (hα : star α = α) (hα' : ∀ (v : NumberField.InfinitePlace E), 0 < ((Φ v) α).re) : have F := fun z ↦ ∫ (x : κ → 𝔸f E), ↑((ψf E) ((algebraMap E (𝔸f E)) 2⁻¹ * (↑z * (star x ⬝ᵥ x -... -- L12
```

### `Lib.SiegelWeil.RallisInner.SharpData` (`src/Lib/SiegelWeil/RallisInner/SharpData.lean`)
- **Imports (5):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`, `Lib.Weil.DualPair.Flip`, `Lib.Weil.Lift.Staircase`, `Lib.Weil.Periods.DegreeOfT`
- **Declarations:** `29` theorems/lemmas, `16` definitions/inductives (`56` reachable kernel constants)
```lean
def vacuumCoeff {E n : Type} [Field E] [CMType E] [WeilData E] [Fintype n] (M : ℕ) (b : AutChar E) (g : Gf E n) : ℂ -- L14
def cosetRep {E n : Type} [Field E] [CMType E] [Fintype n] {A : Set (FinPlace E)} (γ : Gf E n ⧸ localLevel n A) : ↥(Gf.supportedOn n A) -- L15
def dD {E n m : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} {T : Space E m t} : 𝒮 (S.hom T) →L⋆[ℂ] 𝒮 (S.hom T) →L[ℂ] 𝒮 ((S.sum S.neg).hom T) -- L16
def gS {E n : Type} [Field E] [CMType E] [WeilData E] [Fintype n] {s : n → ℤˣ} (S : Space E n s) (δ : ↥(U S.J)) : CompleteSplitting (S.sum S.neg) n -- L18
theorem index_pi_univ.{u_1, u_2} {I : Type u_1} {G : I → Type u_2} [Fintype I] [(i : I) → Group (G i)] (H : (i : I) → Subgroup (G i)) : (Subgroup.pi Set.univ H).index = ∏ i, (H i).index -- L7
theorem IsSharp.self_ne_zero {E n m : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} {T : Space E m t} {b : AutChar E} {S₀ : Set (FinPlace E)} {F : 𝒮 (S.hom T)} {J : Subgroup (Gf E n)} {c : ℂ} (self : IsSharp b S₀ F J c) : ((S.hom T).dataInner F) F ≠ 0 -- L23
theorem IsSharp.mem_finitePart {E n m : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} {T : Space E m t} {b : AutChar E} {S₀ : Set (FinPlace E)} {F : 𝒮 (S.hom T)} {J : Subgroup (Gf E n)} {c : ℂ} (self : IsSharp b S₀ F J c) : F ∈ (S.hom T).finitePart -- L24
theorem IsSharp.vacuum_off {E n m : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} {T : Space E m t} {b : AutChar E} {S₀ : Set (FinPlace E)} {F : 𝒮 (S.hom T)} {J : Subgroup (Gf E n)} {c : ℂ} (self : IsSharp b S₀ F J c) (A : Set (FinPlace E)) (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E (homSigns s t)))) : Disjoint S₀ A → ((S.hom T).projOn A) (((S.hom T).integrated v) F) = ((S.hom T).integrate... -- L25
-- ... (+37 additional declarations in src/Lib/SiegelWeil/RallisInner/SharpData.lean)
```

### `Lib.SiegelWeil.SingularForms.AdaptedHom` (`src/Lib/SiegelWeil/SingularForms/AdaptedHom.lean`)
- **Imports (2):** `Lib.SiegelWeil.Mass.TorusMajorant`, `Lib.Weil.DualPair.PairSplitting`
- **Declarations:** `16` theorems/lemmas, `4` definitions/inductives (`27` reachable kernel constants)
```lean
def Space.Splitting.radicalCentre.{u_1, u_2, u_3, u_4} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} {n₀ : Type u_3} {p : Type u_4} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {W : Space E n s} {W₀ : Space E n₀ s₀} (H : W.Splitting W₀ p) : AddChar (Matrix p p (𝔸 E)) (G E s) -- L7
def Space.Splitting.centreCoeff.{u_1, u_2, u_3, u_4} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} {n₀ : Type u_3} {p : Type u_4} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {W : Space E n s} {W₀ : Space E n₀ s₀} (H : W.Splitting W₀ p) (T : Matrix p p E) (D : G E s → ℂ) (g : G E s) : ℂ -- L15
def IsAutFunction.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (W : Space E n s) (D : G E s → ℂ) : Prop -- L27
def adaptedHomBasis.{u_1, u_2, u_3} {E : Type u_1} [Field E] [CMType E] {r : Type u_2} (p : Type u_3) [Fintype r] [Fintype p] {t : r → ℤˣ} (T : Space E r t) : GL (r × p) (𝔸 E) -- L47
theorem Space.Splitting.mat_radicalCentre.{u_1, u_2, u_3, u_4} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_3} {n₀ : Type u_4} {p : Type u_2} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {W : Space E n s} {W₀ : Space E n₀ s₀} (H : W.Splitting W₀ p) (M : Matrix p p (𝔸 E)) : (H.radicalCentre M).mat = 1 + H.kAdelic * (M - M.conjTranspose) * H.lCoord -- L9
theorem Space.Splitting.mulRC.{u_1, u_2, u_3, u_4} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} {n₀ : Type u_4} {p : Type u_3} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {W : Space E n s} {W₀ : Space E n₀ s₀} (H : W.Splitting W₀ p) {g : G E s} {c : Matrix p p (𝔸 E)} (h : H.ActsOnFrame g c) (M : Matrix p p (𝔸 E)) : g * H.radicalCentre M = H.radicalCentre (c * M * c.conjTranspose) * g -- L10
theorem Space.Splitting.continuous_radicalCentre.{u_1, u_2, u_3, u_4} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_3} {n₀ : Type u_4} {p : Type u_2} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {W : Space E n s} {W₀ : Space E n₀ s₀} (H : W.Splitting W₀ p) : Continuous ⇑H.radicalCentre -- L14
theorem Space.Splitting.iwWitt.{u_1, u_2, u_3, u_4, u_5} {E : Type u_1} [Field E] [CMType E] {n : Type u_3} {n₀ : Type u_5} {p : Type u_4} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {W : Space E n s} {W₀ : Space E n₀ s₀} (H : W.Splitting W₀ p) {wt : p → ℕ} {S : Type u_2} [CommRing S] [StarRing S] {A : Matrix n n S} {P : Set (Matrix n p S)} {C : Set ↥(U A)} (f : 𝔸 E →+* S) (u : ↥(U A)) (hP : ∀ {X : Matrix n p S}, HasLeftInv X → ∃ b ∈ parabo... -- L17
-- ... (+12 additional declarations in src/Lib/SiegelWeil/SingularForms/AdaptedHom.lean)
```

### `Lib.SiegelWeil.SingularForms.SingularForms` (`src/Lib/SiegelWeil/SingularForms/SingularForms.lean`)
- **Imports (2):** `Lib.SiegelWeil.SingularForms.AdaptedHom`, `Lib.Weil.DualPair.PairSumNegation`
- **Declarations:** `17` theorems/lemmas, `7` definitions/inductives (`32` reachable kernel constants)
```lean
def Space.Splitting.bCC {E n n₂ p : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n₂] [Fintype p] {s : n → ℤˣ} {s₂ : n₂ → ℤˣ} {W : Space E n s} {W₀ : Space E ((p ⊕ p) ⊕ n₂) (Sum.elim (hypSigns p) s₂)} {W₂ : Space E n₂ s₂} (A : W.Splitting W₀ Unit) (B : W₀.Splitting W₂ p) (T : Matrix p p E) (f : G E s → ℂ) (σ : Matrix Unit (Unit ⊕ p) E) (g : G E s) : ℂ -- L28
def Space.Splitting.RadicalInvariant {E n n₂ p : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n₂] [Fintype p] {s : n → ℤˣ} {s₂ : n₂ → ℤˣ} {W : Space E n s} {W₀ : Space E ((p ⊕ p) ⊕ n₂) (Sum.elim (hypSigns p) s₂)} {W₂ : Space E n₂ s₂} (A : W.Splitting W₀ Unit) (B : W₀.Splitting W₂ p) (T : Matrix p p E) (f : G E s → ℂ) (e : 𝔸 E) (g : G E s) : Prop -- L29
def Space.Splitting.sh {E n n₂ p : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n₂] [Fintype p] {s : n → ℤˣ} {s₂ : n₂ → ℤˣ} {W : Space E n s} {W₀ : Space E ((p ⊕ p) ⊕ n₂) (Sum.elim (hypSigns p) s₂)} {W₂ : Space E n₂ s₂} {A : W.Splitting W₀ Unit} (B : W₀.Splitting W₂ p) (x : Matrix Unit p (𝔸 E)) : G E s -- L32
def closureIntegers {E : Type} [Field E] [NumberField E] [NumberField.IsCMField E] (S : Set (FinPlace E)) : Subring (𝔸 E) -- L63
theorem intKL {E : Type} [Field E] [CMType E] {n m p : Type} [Fintype n] [Fintype m] [Fintype p] {s : n → ℤˣ} {t : m → ℤˣ} {V' : Space E m t} {V : Space E n s} (D : V'.Splitting V p) [h : IsBaseAdapted D] : have O := Subring.comap (RingHom.snd (NumberField.InfinitePlace E → ℂ) (𝔸f E)) (Ô E); IsIntMatrix O D.kAdelic ∧ IsIntMatrix O D.lCoord -- L9
theorem exists_isBaseAdapted_reindex {E : Type} [Field E] [CMType E] [WeilData E] {n m p : Type} [Fintype n] [Fintype m] [Fintype p] {s : n → ℤˣ} {t : m → ℤˣ} {V' : Space E m t} {V : Space E n s} (D : V'.Splitting V p) [h : IsBaseAdapted D] (e : Unit ≃ p) : ∃ A', IsBaseAdapted A' ∧ A'.k = D.k.submatrix id ⇑e ∧ A'.i = D.i -- L12
theorem exists_isBaseAdapted_stage {E : Type} [Field E] [CMType E] [WeilData E] {n m p q n₁ : Type} [Fintype n] [Fintype m] [Fintype p] [Fintype q] [Fintype n₁] {s : n → ℤˣ} {t : m → ℤˣ} {V' : Space E m t} {V : Space E n s} (D : V'.Splitting V p) [h : IsBaseAdapted D] (e : n₁ ⊕ q ≃ p) : ∃ A₁, IsBaseAdapted A₁ ∧ (A₁.comp (removePlanes q V)).k = D.k.submatrix id ⇑e ∧ (A₁.comp (removePlanes q V)).i = D.i -- L13
theorem Space.Splitting.comp_lCoord {E n n₂ p : Type} [Field E] [CMType E] [Fintype n] [Fintype n₂] [Fintype p] {s : n → ℤˣ} {s₂ : n₂ → ℤˣ} {W : Space E n s} {W₀ : Space E ((p ⊕ p) ⊕ n₂) (Sum.elim (hypSigns p) s₂)} {W₂ : Space E n₂ s₂} (A : W.Splitting W₀ Unit) (B : W₀.Splitting W₂ p) : (A.comp B).lCoord = A.lCoord.fromRows (B.lCoord * A.iCoord) -- L27
-- ... (+16 additional declarations in src/Lib/SiegelWeil/SingularForms/SingularForms.lean)
```

### `Lib.SiegelWeil.StrongApproximation.EqualRankConstant` (`src/Lib/SiegelWeil/StrongApproximation/EqualRankConstant.lean`)
- **Imports (1):** `Lib.SiegelWeil.SingularForms.SingularForms`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`7` reachable kernel constants)
```lean
theorem IsAutFunction.apply_eq_apply_one {E n m : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s : n → ℤˣ} {s₀ : m → ℤˣ} {W : Space E n s} {W₀ : Space E m s₀} (H : W.Splitting W₀ Unit) {S : Set (FinPlace E)} {D : G E s → ℂ} (hD : IsAutFunction W D) (hS : S.Nonempty) (on : HasLevel D (Gf.supportedOn n S)) (hK : HasLevel D (Kf E n ⊓ Gf.trivialOn n S)) (h : (∀ (c : Matrix m Unit (𝔸 E)) (z : Matrix Unit Unit (𝔸 E)) (g : G E s), D (H.radicalElt c... -- L5
```

### `Lib.SiegelWeil.Tower.LargeSideConstantTerm` (`src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean`)
- **Imports (1):** `Lib.Weil.MixedModel.EquivariantCoefficients`
- **Declarations:** `11` theorems/lemmas, `4` definitions/inductives (`35` reachable kernel constants)
```lean
def radicalMeasure.{u_1, u_2} {E : Type u_1} {n : Type u_2} [Field E] [CMType E] [Fintype n] : MeasureTheory.Measure (Matrix n Unit (𝔸 E) × Matrix Unit Unit (𝔸 E)) -- L27
def constTermAt {E n n' r : Type} {s : n → ℤˣ} {s' : n' → ℤˣ} {t : r → ℤˣ} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype r] {W : Space E n s} {W' : Space E n' s'} {V : Space E r t} (A : W'.Splitting W Unit) (x : Matrix r Unit E) (f : 𝒮 (W'.hom V)) : ℂ -- L28
def lValueProd {E : Type} [Field E] [CMType E] (S : Set (FinPlace E)) (ν : AutChar E) (e : ℕ) : ℝ -- L85
def lValueProdInt {E : Type} [Field E] [CMType E] {μ : NumberField.InfinitePlace E → ℤ} (𝔠 : SplitTameChar E μ) (e : ℤ) : ℝ -- L87
theorem exLTLD {E n n' r r' b : Type} {s : n → ℤˣ} {s' : n' → ℤˣ} {t : r → ℤˣ} {t' : r' → ℤˣ} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype r] [Fintype r'] {W : Space E n s} {W' : Space E n' s'} {V : Space E r t} {V' : Space E r' t'} (A : W'.Splitting W Unit) [Fintype b] (σ' : b ⊕ r' ≃ n') (σ : b ⊕ r ≃ n) (X : V'.Splitting V Unit) [IsBaseAdapted A] [IsBaseAdapted X] : ∃ l, ∀ {F : Type} [inst : SemilocalField F] {S : Set (FinPlace E)} {π : ... -- L8
theorem ctInt {E n n' r : Type} {s : n → ℤˣ} {s' : n' → ℤˣ} {t : r → ℤˣ} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype r] {W : Space E n s} {W' : Space E n' s'} {V : Space E r t} (A : W'.Splitting W Unit) (a b : AutChar E) (x : Matrix r Unit E) (f : 𝒮 (W'.hom V)) : constTermAt A x f = ∫ (q : Matrix n Unit (𝔸 E) × Matrix Unit Unit (𝔸 E)), A.thetaTerm V a b f (lineRadical A q) x 1 ∂radicalMeasure -- L31
theorem hsCT {E n n' r : Type} {s : n → ℤˣ} {s' : n' → ℤˣ} {t : r → ℤˣ} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype r] {W : Space E n s} {W' : Space E n' s'} {V : Space E r t} (A : W'.Splitting W Unit) (a b : AutChar E) {f : 𝒮 (W'.hom V)} : HasSum (fun x ↦ constTermAt A (Matrix.replicateCol Unit x) f) (∫ (q : Matrix n Unit (𝔸 E) × Matrix Unit Unit (𝔸 E)), pairTheta W' V a b f (lineRadical A q, 1) ∂radicalMeasure) -- L32
theorem constTermAt_zero {E n n' r : Type} {s : n → ℤˣ} {s' : n' → ℤˣ} {t : r → ℤˣ} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype r] {W : Space E n s} {W' : Space E n' s'} {V : Space E r t} (A : W'.Splitting W Unit) (f : 𝒮 (W'.hom V)) : constTermAt A 0 f = (W.hom V).θ ((A.sourceTerm V 0) f) -- L33
-- ... (+7 additional declarations in src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean)
```

## Lib.Weil

### `Lib.Weil.CompactLift.BranchingPeriod` (`src/Lib/Weil/CompactLift/BranchingPeriod.lean`)
- **Imports (3):** `Lib.Adelic.CuspForms.AlgebraicForms`, `Lib.General.Algebra.JetChainRule`, `Lib.Weil.DualPair.DatumLevel`
- **Declarations:** `15` theorems/lemmas, `9` definitions/inductives (`28` reachable kernel constants)
```lean
def IsLiftWeight {Φ : Type} (n n' : Type) [Fintype n] [Fintype n'] (κ : Φ → ℕ → ℕ) (eb e : Φ → ℤ) : Prop -- L10
def schurCoeffPoly {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {κ : NumberField.InfinitePlace E → ℕ → ℕ} (A : WeylIndex n' κ → ℂ) (ξ : WeylIndex n κ → ℂ) : MvPolynomial (NumberField.InfinitePlace E × n' × n) ℂ -- L12
def Space.heisFinPart {E n : Type} [Field E] [CMType E] [WeilData E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) (x : n → 𝔸f E) : Module.End ℂ (SubmoduleElem V.finitePart) -- L13
def pairWeilFinite {E n n' : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} (V : Space E n s) (T : Space E n' s') (a b : AutChar E) : Gf E n × Gf E n' →* Module.End ℂ (SubmoduleElem (V.hom T).finitePart) -- L14
theorem jet_rename {σ τ R : Type} (e : σ ↪ τ) [CommRing R] {P : MvPolynomial σ R} {Q : MvPolynomial τ R} (h : (MvPolynomial.rename ⇑e) P = Q) (F : MvPowerSeries σ R) : ((jet R) Q) ((MvPowerSeries.rename ⇑e) F) = ((jet R) P) F -- L5
theorem Space.heisFinPart_apply_coe {E n : Type} [Field E] [CMType E] [WeilData E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) (x : n → 𝔸f E) (c : ↥V.finitePart) : ↑((V.heisFinPart x) c) = (V.finHeisOp x) ↑c -- L13
theorem pairWeilFinite_apply_apply_coe {E n n' : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} (V : Space E n s) (T : Space E n' s') (a b : AutChar E) (p : Gf E n × Gf E n') (c : ↥(V.hom T).finitePart) : ↑(((pairWeilFinite V T a b) p) c) = ((pairWeil V T a b) ((1, p.1), 1, p.2)) ↑c -- L14
theorem Kernel.equivariant.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e ea : NumberField.InfinitePlace E → ℤ} {K : Subgroup (Gf E n)} {S : Type u_1} [AddCommGroup S] [_root_.Module ℂ S] (self : Kernel n n' κ e ea K S) (γ : ↥(U (stdSpace E n).J)) (δ : ↥(U (stdSpace E n').J)) (Φ : S) (v : WeylIndex n κ → ℂ) : (self.jetMatrix ((self.ω (stdEmbFin γ, stdEmbFin δ)) Φ)) (((Space.weightRep κ e (stdSpac... -- L20
-- ... (+16 additional declarations in src/Lib/Weil/CompactLift/BranchingPeriod.lean)
```

### `Lib.Weil.CompactLift.RallisFormula` (`src/Lib/Weil/CompactLift/RallisFormula.lean`)
- **Imports (6):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.LocalGL.Green.LabelIdempotents`, `Lib.Shimura.IntegralModel.NeatLevel`, `Lib.SiegelWeil.OneVector.OneVector`, `Lib.SiegelWeil.RallisInner.SharpData`, `Lib.Weil.Periods.BesselIntegral`
- **Declarations:** `11` theorems/lemmas, `1` definitions/inductives (`24` reachable kernel constants)
```lean
def Space.periodPairing {E n m : Type} [Field E] [CMType E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} {T : Space E m t} {k : Bool → GInf E s → ℂ} {d : Bool} {e : GInf E t → ℂ} (h : IsConjKernelPair k) (w : S.ModerateWeight T) (r : GInf E t) : S.Form (k d) →ₗ[ℂ] T.Form e →ₗ[ℂ] ℂ -- L57
theorem abs_log_mass_ratio_sub_le (E : Type) [Field E] [CMType E] [WeilData E] (j u : ℕ) (hu : 8 * numInfPlaces E ≤ 2 ^ u) (hj : 4 * u + 12 ≤ j) : |Real.log (mass E (j + 1)) - Real.log (mass E j) - ↑(numInfPlaces E) * ((↑j + 1 / 2) * Real.log (NumberField.rootDiscr E) + Real.log ↑j.factorial - (↑j + 1) * Real.log (2 * Real.pi))| ≤ 2 / 2 ^ u -- L10
theorem IsHCParam.paramsCorrespond_iff {E n n' : Type} [Field E] [NumberField E] [Fintype n] [Fintype n'] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {l : NumberField.InfinitePlace E → n → ℤ} {l' : NumberField.InfinitePlace E → n' → ℤ} {ea eb ec : NumberField.InfinitePlace E → ℤ} (h : IsHCParam κ ec l) (F : IsLiftWeight n n' κ eb ec) : ParamsCorrespond ea eb l l' 1 1 ↔ IsHCParam κ ea l' -- L26
theorem exists_lift_ofAlgForm_eq_smul {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {l : NumberField.InfinitePlace E → n → ℤ} {l' : NumberField.InfinitePlace E → n' → ℤ} {ea eb ec : NumberField.InfinitePlace E → ℤ} [WeilData E] (h : IsHCParam κ ec l) (h' : IsHCParam κ ea l') (hκ : IsLiftWeight n n' κ eb ec) {c : ℂ} (hc : c ≠ 0) : ∃ β, ∀ {a b : AutChar E} {ψ ψ' : (w : FinPlace E) → MulChar (ResField w) ℂ}... -- L30
theorem isThetaLift_thetaKernel.{u_1} {E n n' : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e ea eb : NumberField.InfinitePlace E → ℤ} [Nonempty n] [Nonempty n'] {O : Type u_1} {a : O → (n : Type) → [Fintype n] → AutChar E} {c : ℂ} {K : Subgroup (Gf E n)} [IsLevel K] {hκ : IsLiftWeight n n' κ eb e} (hc : c ≠ 0) {ψ ψ' : O → (w : FinPlace E) → MulChar (ResField w) ℂ} {ha : ∀ (x : O), (a x n).HasWeigh... -- L40
theorem Space.height_reindex {E n m : Type} [Field E] [CMType E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} (e : n ≃ m) (he : s ∘ ⇑e.symm = t) (g : G E s) : (S.reindex e he).height ((G.reindex e he) g) = S.height g -- L55
theorem Space.integrable_moderate_mul_forms {E n m : Type} [Field E] [CMType E] [Fintype n] [Fintype m] {s : n → ℤˣ} {t : m → ℤˣ} {S : Space E n s} {T : Space E m t} {k : Bool → GInf E s → ℂ} {d : Bool} {e : GInf E t → ℂ} {r : G E t} (h : IsConjKernelPair k) (w : S.ModerateWeight T) (f : S.Form (k d)) (y : T.Form e) : MeasureTheory.Integrable (fun z ↦ w.weightFn z * ↑f z * ↑y (w.groupMap z * r)) S.quotMeasure -- L56
-- ... (+5 additional declarations in src/Lib/Weil/CompactLift/RallisFormula.lean)
```

### `Lib.Weil.Construction.DataProduct` (`src/Lib/Weil/Construction/DataProduct.lean`)
- **Imports (2):** `Lib.GLn.SchurModule.RationalRep`, `Lib.Weil.Construction.PairDefs`
- **Declarations:** `12` theorems/lemmas, `6` definitions/inductives (`23` reachable kernel constants)
```lean
inductive Space.IsStd {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {s : n → ℤˣ} (V : Space E n s) : Prop -- L7
def Space.jetSeries {E : Type} [Field E] [CMType E] [WeilData E] {n : Type} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (a : ℂ) : 𝒮 V →ₗ[ℂ] MvPowerSeries (NumberField.InfinitePlace E × n) ℂ -- L12
def boxes {Φ : Type} [Fintype Φ] (κ : Φ → ℕ → ℕ) (N : ℕ) : ℕ -- L14
def schurJet {n n' : Type} [Fintype n] [Fintype n'] {Φ R : Type} [Fintype Φ] [CommRing R] (κ : Φ → ℕ → ℕ) : MvPowerSeries (Φ × n' × n) R →ₗ[R] Matrix (WeylIndexFam (fun τ ↦ n') κ) (WeylIndexFam (fun τ ↦ n) κ) R -- L15
theorem Space.IsStd.signs_eq_one {E : Type} {inst✝ : Field E} {inst✝¹ : CMType E} {n : Type} {inst✝² : Fintype n} {s : n → ℤˣ} (V : Space E n s) [self : V.IsStd] : s = 1 -- L8
theorem Space.IsStd.point_eq_one {E : Type} {inst✝ : Field E} {inst✝¹ : CMType E} {n : Type} {inst✝² : Fintype n} {s : n → ℤˣ} {V : Space E n s} [self : V.IsStd] : V.x = 1 -- L9
theorem Space.jetSeries_apply {E : Type} [Field E] [CMType E] [WeilData E] {n : Type} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (a : ℂ) (c : 𝒮 V) (i : NumberField.InfinitePlace E × n →₀ ℕ) : (V.jetSeries a) c i = (a ^ Finsupp.degree i / i.prod fun x x_1 ↦ ↑x_1.factorial) * ((V.integrated ((polyVector (realSigns E s)) ((MvPolynomial.monomial i) 1))) c) 0 -- L12
theorem Space.jet_jetSeries_eq_theta {E : Type} [Field E] [CMType E] [WeilData E] {n : Type} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (f : 𝒮 V) (P : MvPolynomial (NumberField.InfinitePlace E × n) ℂ) (a : ℂ) : ((jet ℂ) P) ((V.jetSeries a) f) = V.θ ((V.integrated ((polyVector (realSigns E s)) ((MvPolynomial.aeval fun x ↦ a • MvPolynomial.X x) P))) f) -- L13
-- ... (+10 additional declarations in src/Lib/Weil/Construction/DataProduct.lean)
```

### `Lib.Weil.Construction.FiniteVacuum` (`src/Lib/Weil/Construction/FiniteVacuum.lean`)
- **Imports (3):** `Lib.Adelic.Adeles.AdeleSelfDual`, `Lib.Adelic.Unitary.SpaceGram`, `Lib.General.NumberTheory.UpsilonValues`
- **Declarations:** `18` theorems/lemmas, `11` definitions/inductives (`33` reachable kernel constants)
```lean
def G.ofMat.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (m : Matrix n n (𝔸 E)) (h : m.conjTranspose * stdForm E s * m = stdForm E s) : G E s -- L7
def vacuumFn.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] (x : n → 𝔸 E) : ℂ -- L13
def adelicHeis.{u_1, u_2} (E : Type u_1) [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] (s : n → ℤˣ) : Heisenberg (n → 𝔸 E) -- L14
def stdLattice.{u_1, u_2} (E : Type u_1) (ι : Type u_2) [Field E] [NumberField E] : AddSubgroup (ι → 𝔸f E) -- L19
theorem stdLattice.psi₀_apply.{u_1} {E : Type u_1} [Field E] [CMType E] [WeilData E] (z : 𝔸f E) : (stdLattice.psi₀ E) z = ↑((ψf E) ((algebraMap E (𝔸f E)) WeilData.j * ↑WeilData.α * star ↑WeilData.α * z)) -- L24
theorem stdLattice.norm_psi₀.{u_1} {E : Type u_1} [Field E] [CMType E] [WeilData E] (z : 𝔸f E) : ‖(stdLattice.psi₀ E) z‖ = 1 -- L25
theorem stdLattice.continuous_psi₀.{u_1} {E : Type u_1} [Field E] [CMType E] [WeilData E] : Continuous ⇑(stdLattice.psi₀ E) -- L26
theorem stdLattice.psi₀_star.{u_1} {E : Type u_1} [Field E] [CMType E] [WeilData E] (z : 𝔸f E) : (stdLattice.psi₀ E) (star z) = (stdLattice.psi₀ E) (-z) -- L27
-- ... (+21 additional declarations in src/Lib/Weil/Construction/FiniteVacuum.lean)
```

### `Lib.Weil.Construction.FockThetaFunctions` (`src/Lib/Weil/Construction/FockThetaFunctions.lean`)
- **Imports (3):** `Lib.Shimura.GoodReduction.ThetaOrthogonality`, `Lib.Shimura.Uniformisation.PeriodLattice`, `Lib.Weil.MixedModel.NameWeilAction`
- **Declarations:** `7` theorems/lemmas, `5` definitions/inductives (`16` reachable kernel constants)
```lean
def finiteImage {E I : Type} [Field E] [CMType E] [WeilData E] : (I → E) →ₗ[E] I → 𝔸f E -- L6
def IsTightFrame {E I : Type} [Field E] [CMType E] [WeilData E] (w : I → E) [Fintype I] (m : I → ℕ) (M : ℕ) : Prop -- L7
inductive Space.VacuumExpansion {E n : Type} [Field E] [CMType E] [WeilData E] [Fintype n] {s : n → ℤˣ} (V : Space E n s) (δ : E) (N : ℕ) (F : 𝒮 V) : Type 1 -- L9
def Space.IsJetConjugate {I : Type} [Field I] [CMType I] [WeilData I] {n : Type} [Fintype n] {s : n → ℤˣ} {V : Space I n s} (σ : ℂ →+* ℂ) (π : Equiv.Perm (NumberField.InfinitePlace I)) (t t' : ℂ) (f f' : 𝒮 V) : Prop -- L13
theorem IsTightFrame.repeat_vectors {E I : Type} [Field E] [CMType E] [WeilData E] (w : I → E) [Fintype I] {m : I → ℕ} {M : ℕ} (h : IsTightFrame w m M) : IsTightFrame (fun x ↦ w x.fst) 1 M -- L8
theorem Space.constantCoeff_jetSeries {E I : Type} [Field E] [CMType E] [WeilData E] [Fintype I] {s : I → ℤˣ} {V : Space E I s} (t : ℂ) (f : 𝒮 V) : MvPowerSeries.constantCoeff ((V.jetSeries t) f) = V.θ (V.projReal f) -- L14
theorem denseRange_finiteImage {E n : Type} [Field E] [CMType E] [WeilData E] : DenseRange ⇑finiteImage -- L24
theorem exists_finiteImage_approx {E n : Type} [Field E] [CMType E] [WeilData E] [Fintype n] {ε : n → ℤˣ} {V : Space E n ε} {F : 𝒮 V} (hF : F ∈ V.finitePart) (x : n → 𝔸f E) : ∃ γ, finiteImage γ - x ∈ stdLattice E n ∧ (V.ϱ (finVec (finiteImage γ))) F = (V.ϱ (finVec x)) F -- L29
-- ... (+4 additional declarations in src/Lib/Weil/Construction/FockThetaFunctions.lean)
```

### `Lib.Weil.Construction.PairDefs` (`src/Lib/Weil/Construction/PairDefs.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.Weil.Construction.ThetaFunctional`
- **Declarations:** `29` theorems/lemmas, `31` definitions/inductives (`70` reachable kernel constants)
```lean
def 𝒮.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} : Space E n s → Type (max u_1 u_2) -- L8
def realVec.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} : (NumberField.InfinitePlace E × n → ℂ) →+ n → 𝔸 E -- L9
def realCoord.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} (y : n → 𝔸 E) (p : NumberField.InfinitePlace E × n) : ℂ -- L11
def finCoord.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} (y : n → 𝔸 E) (i : n) : 𝔸f E -- L12
theorem realVec_realCoord_add.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} (y : n → 𝔸 E) : (realVec (realCoord y) + fun x ↦ (0, (y x).2)) = y -- L16
theorem adelicSum_real_eq_realVec.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] (s : n → ℤˣ) (y : NumberField.InfinitePlace E × n → ℂ) : (adelicSum E s).equiv (y, 0) = realVec y -- L18
theorem adelicHeis_beta_eq_prod.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (x y : n → 𝔸 E) : (adelicHeis E s).β x y = ∏ i, (adelicHeis E fun x ↦ s i).β (fun x_1 ↦ x i) fun x ↦ y i -- L20
theorem vacuumFn_eq_prod.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] (x : n → 𝔸 E) : vacuumFn x = ∏ i, vacuumFn fun x_1 ↦ x i -- L23
-- ... (+52 additional declarations in src/Lib/Weil/Construction/PairDefs.lean)
```

### `Lib.Weil.Construction.Projections` (`src/Lib/Weil/Construction/Projections.lean`)
- **Imports (2):** `Lib.Weil.Construction.PairDefs`, `Lib.Weil.Fock.FockHarmonicCoeff`
- **Declarations:** `40` theorems/lemmas, `0` definitions/inductives (`45` reachable kernel constants)
```lean
theorem Space.heisRep_left_rho.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (y : NumberField.InfinitePlace E × n → ℂ) : (V.heisRep.left (adelicSum E s)).ρ y = V.ϱ (realVec y) -- L9
theorem Space.heisRep_right_rho.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (y : n → 𝔸f E) : (V.heisRep.right (adelicSum E s)).ρ y = V.ϱ (finVec y) -- L15
theorem Space.rho_finVec.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (x y : n → 𝔸f E) (f : 𝒮 V) : (V.ϱ (finVec x)) ((V.ϱ (finVec y)) f) = (stdLattice.psi₀ E) (stdLattice.half * star y ⬝ᵥ x) • (V.ϱ (finVec (x + y))) f -- L16
theorem Space.finHeisOp_finHeisOp.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (x y : n → 𝔸f E) (f : 𝒮 V) : (V.finHeisOp x) ((V.finHeisOp y) f) = (stdLattice.psi₀ E) (star stdLattice.traceOneAdele * star y ⬝ᵥ x) • (V.finHeisOp (x + y)) f -- L18
theorem Space.dataInner_finHeisOp.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (x : n → 𝔸f E) (f f' : 𝒮 V) : (V.dataInner ((V.finHeisOp x) f)) ((V.finHeisOp x) f') = (V.dataInner f) f' -- L20
theorem Space.ϱ_swap.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (x y : n → 𝔸 E) (f : 𝒮 V) : (V.ϱ x) ((V.ϱ y) f) = (adelicHeis E s).β x y ^ 2 • (V.ϱ y) ((V.ϱ x) f) -- L23
-- ... (+34 additional declarations in src/Lib/Weil/Construction/Projections.lean)
```

### `Lib.Weil.Construction.SubmoduleNormedSpace` (`src/Lib/Weil/Construction/SubmoduleNormedSpace.lean`)
- **Imports (1):** `Lib.General.Groups.ValuationPair`
- **Declarations:** `11` theorems/lemmas, `1` definitions/inductives (`14` reachable kernel constants)
```lean
def Heisenberg.Rep.moveBy.{u_1, u_2, u_3} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} [MeasurableSpace W] {μ : MeasureTheory.Measure W} {e : W → ℂ} {X : Type u_2} [NormedAddCommGroup X] [NormedSpace ℂ X] (R : H.Rep X) {G : Type u_3} [Group G] [TopologicalSpace G] [DistribMulAction G W] [ContinuousSMul G W] {c : G → G → ℂ} (A : H.MultiplierAction μ e G c) (g : G) : H.Rep X -- L25
theorem Heisenberg.β_zero_left.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} (y : W) : H.β 0 y = 1 -- L9
theorem Heisenberg.β_mul_β.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} (x y : W) : H.β x y * H.β y x = 1 -- L10
theorem Heisenberg.β_zero_right.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} (y : W) : H.β y 0 = 1 -- L11
theorem Heisenberg.β_neg_left.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} (x y : W) : H.β (-x) y = H.β y x -- L12
theorem Heisenberg.β_neg_right.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} (x y : W) : H.β x (-y) = H.β y x -- L13
theorem Heisenberg.conj_β.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} (x y : W) : (starRingEnd ℂ) (H.β x y) = H.β y x -- L14
-- ... (+5 additional declarations in src/Lib/Weil/Construction/SubmoduleNormedSpace.lean)
```

### `Lib.Weil.Construction.ThetaFunctional` (`src/Lib/Weil/Construction/ThetaFunctional.lean`)
- **Imports (3):** `Lib.Adelic.Unitary.SpaceBasic`, `Lib.Weil.MixedModel.AdelicSum`, `Lib.Weil.Unramified.HeckeGL`
- **Declarations:** `34` theorems/lemmas, `14` definitions/inductives (`58` reachable kernel constants)
```lean
def Sat.{u_4} {B : Type u_4} [Ring B] (S : Subring B) (g u : Bˣ) : Prop -- L8
def saturatingElem.{u_1, u_2} {E : Type u_1} {ι : Type u_2} [Field E] [Fintype ι] [NumberField E] (g : GL ι (𝔸f E)) : { u // Sat (Ô E).matrix g u } -- L20
def chiAdelic.{u_1} {E : Type u_1} [Field E] [CMType E] [WeilData E] : (𝔸 E)ˣ →* ℂ -- L24
def chiFin.{u_1} {E : Type u_1} [Field E] [CMType E] [WeilData E] : (𝔸f E)ˣ →* ℂ -- L25
theorem Sat.inv_mul_mem.{u_4} {B : Type u_4} [Ring B] {S : Subring B} {g u : Bˣ} (x : B) (p : Prop) : Sat S g u → x ∈ S ∧ ↑g * x ∈ S ∧ p → ↑u⁻¹ * x ∈ S -- L11
theorem Sat.map_of_le_comap.{u_4, u_5} {B : Type u_4} [Ring B] {S : Subring B} {g u : Bˣ} {B' : Type u_5} [Ring B'] (h : Sat S g u) (f : B →+* B') {S' : Subring B'} : S ≤ Subring.comap f S' → Sat S' ((Units.map ↑f) g) ((Units.map ↑f) u) -- L12
theorem Sat.of_mem.{u_4} {B : Type u_4} [Ring B] {S : Subring B} {g : Bˣ} : ↑g ∈ S → Sat S g 1 -- L13
theorem ideleAbs_locFullIdele.{u_1} {E : Type u_1} [Field E] [NumberField E] (w : FinPlace E) (x : (LocField w)ˣ) : ideleAbs ((locFullIdele w) x) = ‖↑x‖ -- L18
-- ... (+40 additional declarations in src/Lib/Weil/Construction/ThetaFunctional.lean)
```

### `Lib.Weil.DualPair.DatumLevel` (`src/Lib/Weil/DualPair/DatumLevel.lean`)
- **Imports (2):** `Lib.General.LinearAlgebra.BlockMatrices`, `Lib.Weil.DualPair.PairReal`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem exists_level_pairWeil.{u_1} {E : Type u_1} {n n' : Type} {s : n → ℤˣ} {s' : n' → ℤˣ} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] {S : Space E n s} {T : Space E n' s'} (a b : AutChar E) {f : 𝒮 (S.hom T)} (hf : f ∈ (S.hom T).finitePart) : ∃ K K', ∀ k ∈ K, ∀ k' ∈ K', ((pairWeil S T a b) ((1, k), 1, k')) f = f -- L3
```

### `Lib.Weil.DualPair.Flip` (`src/Lib/Weil/DualPair/Flip.lean`)
- **Imports (1):** `Lib.Weil.DualPair.PairSumNegation`
- **Declarations:** `6` theorems/lemmas, `4` definitions/inductives (`12` reachable kernel constants)
```lean
def flipIdele {E : Type} [Field E] [CMType E] [WeilData E] (c : (↥(Ô E))ˣ) (t : ℤˣ) : (𝔸 E)ˣ -- L7
def flipCoords {E : Type} [Field E] [CMType E] [WeilData E] {n a : Type} [Fintype n] [Fintype a] {s : n → ℤˣ} {t t' : a → ℤˣ} {c : (↥(Ô E))ˣ} (hc : star ↑↑c * ↑↑c = -1) (ht : t' = -t) : Std E (RingHom.id ℂ) (homSigns t s) (homSigns s t') -- L10
def flipSpace {E : Type} [Field E] [CMType E] [WeilData E] {a : Type} [Fintype a] {t : a → ℤˣ} (V : Space E a t) : Space E a (-t) -- L28
def flipPoly {E : Type} [Field E] {n a : Type} (t : a → ℤˣ) (s : n → ℤˣ) : MvPolynomial (NumberField.InfinitePlace E × n × a) ℂ →ₐ[ℂ] MvPolynomial (NumberField.InfinitePlace E × a × n) ℂ -- L41
theorem val_flipIdele {E : Type} [Field E] [CMType E] [WeilData E] (c : (↥(Ô E))ˣ) (t : ℤˣ) : ↑(flipIdele c t) = (↑↑t, ↑↑c * ↑WeilData.α * star ↑WeilData.α⁻¹) -- L7
theorem flipCoords_apply {E : Type} [Field E] [CMType E] [WeilData E] {n a : Type} [Fintype n] [Fintype a] {s : n → ℤˣ} {t t' : a → ℤˣ} {c : (↥(Ô E))ˣ} (hc : star ↑↑c * ↑↑c = -1) (ht : t' = -t) (x : a × n → 𝔸 E) : (flipCoords hc ht).φ x = matToVec (↑(flipIdele c 1) • (stdForm E s * (vecToMat x).conjTranspose * stdForm E t)) -- L16
theorem flipCoords_map_omega {E : Type} [Field E] [CMType E] [WeilData E] {n a : Type} [Fintype n] [Fintype a] {s : n → ℤˣ} {t : a → ℤˣ} {c : (↥(Ô E))ˣ} (hc : star ↑↑c * ↑↑c = -1) (V : Space E a t) (W : Space E n s) {V' : Space E a (-t)} (g : G E t) (h : G E s) (f : 𝒮 (V.hom W)) : (flipCoords hc ⋯).map (((V.hom W).ω (G.onHom (g, h))) f) = (pairChar (WeilData.upsilonU1 ^ Fintype.card n) (WeilData.upsilonU1 ^ Fintype.card a)) (h, g) • ((W.hom V').ω (G.onHom (h, G... -- L18
theorem flipSpace_x {E : Type} [Field E] [CMType E] [WeilData E] {a : Type} [Fintype a] {t : a → ℤˣ} (V : Space E a t) : (flipSpace V).x = (Matrix.GeneralLinearGroup.scalar a) (star (flipIdele Weil.normNegOne 1)) * V.x -- L28
-- ... (+2 additional declarations in src/Lib/Weil/DualPair/Flip.lean)
```

### `Lib.Weil.DualPair.FourierCoefficient` (`src/Lib/Weil/DualPair/FourierCoefficient.lean`)
- **Imports (2):** `Lib.SiegelWeil.SingularForms.AdaptedHom`, `Lib.Weil.DualPair.ModularDataDecay`
- **Declarations:** `7` theorems/lemmas, `4` definitions/inductives (`15` reachable kernel constants)
```lean
def vacuumFactor.{u_1} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n n₀ p : Type} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {V : Space E n s} {V₀ : Space E n₀ s₀} {D : V.Splitting V₀ p} {t : GL p (𝔸 E)} (h : D.IsAdapted 1 t) : ℂˣ -- L9
def Space.Splitting.IsAdapted.mixedModel {E : Type} [Field E] [CMType E] [WeilData E] {n n₀ p : Type} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {V : Space E n s} {V₀ : Space E n₀ s₀} {D : V.Splitting V₀ p} {t : GL p (𝔸 E)} (h : D.IsAdapted 1 t) : MixedModel (realSigns E s) (realSigns E s₀) (NumberField.InfinitePlace E × p) -- L18
def Space.Splitting.thetaTerm {E : Type} [Field E] [CMType E] [WeilData E] {n n' n₀ p : Type} [Fintype n] [Fintype n'] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s' : n' → ℤˣ} {s₀ : n₀ → ℤˣ} {S : Space E n s} {S₀ : Space E n₀ s₀} (D : S.Splitting S₀ p) (T : Space E n' s') (a b : AutChar E) (f : 𝒮 (S.hom T)) (g : G E s) (x : Matrix n' p E) (h : G E s') : ℂ -- L41
def Space.Splitting.HasIntegrableTerms {E : Type} [Field E] [CMType E] [WeilData E] {n n' n₀ p : Type} [Fintype n] [Fintype n'] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s' : n' → ℤˣ} {s₀ : n₀ → ℤˣ} {S : Space E n s} {S₀ : Space E n₀ s₀} (D : S.Splitting S₀ p) (T : Space E n' s') (a b : AutChar E) (f : 𝒮 (S.hom T)) (g : G E s) (y : G E s' → ℂ := fun x ↦ 1) : Prop -- L42
theorem zeroTerm_integrated {E : Type} [Field E] [CMType E] [WeilData E] {n n₀ p : Type} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {V : Space E n s} {V₀ : Space E n₀ s₀} {D : V.Splitting V₀ p} {t : GL p (𝔸 E)} (h : D.IsAdapted 1 t) (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E s))) (f : 𝒮 V) : Space.Splitting.zeroTerm ((V.integrated v) f) = (V₀.integrated ((h.mixedModel.slice 0) v)) (Space.Splitting.zeroTerm (V.projReal f)) -- L30
theorem mixedTerm_integrated {E : Type} [Field E] [CMType E] [WeilData E] {n n₀ p : Type} [Fintype n] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s₀ : n₀ → ℤˣ} {V : Space E n s} {V₀ : Space E n₀ s₀} {D : V.Splitting V₀ p} {t : GL p (𝔸 E)} (h : D.IsAdapted 1 t) (x : p → 𝔸 E) (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E s))) (f : 𝒮 V) : (Space.Splitting.mixedTerm ((↑t⁻¹).conjTranspose.mulVec x)) ((V.integrated v) f) = (V₀.integrated ((h.mixedModel.slice (real... -- L33
theorem Space.Splitting.thetaTerm_ratEmbed_mul {E : Type} [Field E] [CMType E] [WeilData E] {n n' n₀ p : Type} [Fintype n] [Fintype n'] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s' : n' → ℤˣ} {s₀ : n₀ → ℤˣ} {S : Space E n s} {S₀ : Space E n₀ s₀} (D : S.Splitting S₀ p) (T : Space E n' s') (a b : AutChar E) (f : 𝒮 (S.hom T)) (g : G E s) (γ : ↥(U T.J)) (x : Matrix n' p E) (h : G E s') : (S₀.hom T).θ ((D.sourceTerm T (↑T.x⁻¹ * (↑↑γ * x).map ⇑toAdele)) (((pairWeil S T ... -- L43
theorem Space.Splitting.exists_tsum_thetaTerm_le {E : Type} [Field E] [CMType E] [WeilData E] {n n' n₀ p : Type} [Fintype n] [Fintype n'] [Fintype n₀] [Fintype p] {s : n → ℤˣ} {s' : n' → ℤˣ} {s₀ : n₀ → ℤˣ} {S : Space E n s} {S₀ : Space E n₀ s₀} (D : S.Splitting S₀ p) (T : Space E n' s') (a b : AutChar E) (g : G E s) : ∃ C B, ∀ (f : 𝒮 (S.hom T)) (h : G E s'), ∑' (x : Matrix n' p E), ‖(S₀.hom T).θ ((D.sourceTerm T (↑T.x⁻¹ * x.map ⇑toAdele)) (((pairWeil S T a b) (... -- L46
-- ... (+3 additional declarations in src/Lib/Weil/DualPair/FourierCoefficient.lean)
```

### `Lib.Weil.DualPair.Kronecker` (`src/Lib/Weil/DualPair/Kronecker.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.ExtendColumns`
- **Declarations:** `2` theorems/lemmas, `2` definitions/inductives (`4` reachable kernel constants)
```lean
def kroneckerGL.{u_1, u_2, u_3} {m : Type u_1} {n : Type u_2} {R : Type u_3} [Fintype m] [Fintype n] [CommSemiring R] (x : GL m R) (y : GL n R) : GL (m × n) R -- L6
def U.kron.{u_1, u_2, u_3} {m : Type u_1} {n : Type u_2} {R : Type u_3} [Fintype m] [Fintype n] [CommRing R] [StarRing R] {S K : Matrix n n R} {T : Matrix m m R} {J : Matrix (m × n) (m × n) R} (hS : S * K = 1) (h : J = Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) T K.transpose) : ↥(U S) × ↥(U T) →* ↥(U J) -- L8
theorem U.val_kron_apply_coe.{u_1, u_2, u_3} {m : Type u_1} {n : Type u_2} {R : Type u_3} [Fintype m] [Fintype n] [CommRing R] [StarRing R] {S K : Matrix n n R} {T : Matrix m m R} {J : Matrix (m × n) (m × n) R} (hS : S * K = 1) (h : J = Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) T K.transpose) (p : ↥(U S) × ↥(U T)) : ↑↑((U.kron hS h) p) = Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) (↑↑p.2) (↑↑p.1)⁻¹.transpose -- L8
theorem map_kronecker.{u_4, u_5, u_6, u_7, u_8, u_9} {a : Type u_4} {b : Type u_5} {c : Type u_6} {d : Type u_7} {R : Type u_8} {S : Type u_9} [Ring R] [Ring S] (f : R →+* S) (A : Matrix a b R) (B : Matrix c d R) : (Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) A B).map ⇑f = Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) (A.map ⇑f) (B.map ⇑f) -- L11
```

### `Lib.Weil.DualPair.ModularDataDecay` (`src/Lib/Weil/DualPair/ModularDataDecay.lean`)
- **Imports (1):** `Lib.Weil.DualPair.PairReal`
- **Declarations:** `29` theorems/lemmas, `9` definitions/inductives (`48` reachable kernel constants)
```lean
def Space.lift.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] {S : Space E n s} {T : Space E n' t} (K : ThetaKernel X S T) (φ : X) (y : G E s → ℂ) (h : G E t) : ℂ -- L9
inductive Space.ModerateWeight {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} (S : Space E n s) (T : Space E n' t) : Type -- L11
def Space.ModerateWeight.weightFn {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {S : Space E n s} {T : Space E n' t} (self : S.ModerateWeight T) : C(G E s, ℂ) -- L12
def Space.ModerateWeight.groupMap {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {S : Space E n s} {T : Space E n' t} (self : S.ModerateWeight T) : C(G E s, G E t) -- L12
theorem Space.ModerateWeight.isModerate {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {S : Space E n s} {T : Space E n' t} (self : S.ModerateWeight T) : S.IsModerate ⇑self.weightFn -- L12
theorem Space.ModerateWeight.height_le {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {S : Space E n s} {T : Space E n' t} (self : S.ModerateWeight T) : ∃ C, ∀ (g : G E s), T.height (self.groupMap g) ≤ S.height g * C -- L13
theorem lift_mul_right.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] {S : Space E n s} {T : Space E n' t} {φ : X} {y : G E s → ℂ} (K : ThetaKernel X S T) (h k : G E t) : Space.lift K φ y (h * k) = Space.lift K ((K.ω (1, k)) φ) y h -- L17
theorem ThetaKernel.theta_rat_mul.{u_1} {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] {s : n → ℤˣ} {t : n' → ℤˣ} {X : Type u_1} [NormedAddCommGroup X] [NormedSpace ℂ X] {S : Space E n s} {T : Space E n' t} {φ : X} (K : ThetaKernel X S T) {h : G E t} (γ : G E s) : γ ∈ S.Γ → ∀ (g : G E s), K.θ ((K.ω (γ * g, h)) φ) = K.θ ((K.ω (g, h)) φ) -- L22
-- ... (+30 additional declarations in src/Lib/Weil/DualPair/ModularDataDecay.lean)
```

### `Lib.Weil.DualPair.PairReal` (`src/Lib/Weil/DualPair/PairReal.lean`)
- **Imports (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.Weil.DualPair.PairSplitting`
- **Declarations:** `8` theorems/lemmas, `4` definitions/inductives (`12` reachable kernel constants)
```lean
def PairFock (E : Type) [Field E] [NumberField E] {n n' : Type} [Fintype n] [Fintype n'] (s : n → ℤˣ) (s' : n' → ℤˣ) : Type -- L8
def pairHomInf {E : Type} [Field E] [NumberField E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} : GInf E s × GInf E s' →* ↥(USign fun x ↦ homSigns s s' x.2) -- L10
def realPairWeil {E : Type} [Field E] [NumberField E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} (γ γ' : NumberField.InfinitePlace E → ℤ) : GInf E s × GInf E s' →* PairFock E s s' →L[ℂ] PairFock E s s' -- L11
def pairThetaKer {E : Type} [Field E] [CMType E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} [WeilData E] (S : Space E n s) (T : Space E n' s') (a b : AutChar E) : ThetaKernel (𝒮 (S.hom T)) S T -- L40
theorem realPairWeil_apply_apply {E : Type} [Field E] [NumberField E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} (γ γ' : NumberField.InfinitePlace E → ℤ) (p : GInf E s × GInf E s') (a : fockSpace fun x ↦ homSigns s s' x.2) : ((realPairWeil γ γ') p) a = ((∏ x, (↑↑(p.2 x)).det ^ γ x) * (∏ x, (↑↑(p.1 x)).det ^ γ' x)⁻¹) • (realWeil (pairHomInf p)) a -- L11
theorem continuous_realPairWeil {E : Type} [Field E] [NumberField E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} (γ γ' : NumberField.InfinitePlace E → ℤ) : Continuous fun q ↦ ((realPairWeil γ γ') q.1) q.2 -- L14
theorem det_eq_prod_principalMinor {n : Type} [Fintype n] {s : n → ℤˣ} {u : ↥(USign s)} (h : ↑↑u ∈ blockDiagAlg s) : (↑↑u).det = ∏ σ, principalMinor ↑↑u fun x ↦ s x = σ -- L20
theorem realPairWeil_polyVector {E : Type} [Field E] [NumberField E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} (γ γ' : NumberField.InfinitePlace E → ℤ) {x : GInf E s} {y : GInf E s'} (hx : ∀ (w : NumberField.InfinitePlace E), ↑↑(x w) ∈ blockDiagAlg s) (hy : ∀ (w : NumberField.InfinitePlace E), ↑↑(y w) ∈ blockDiagAlg s') (P : MvPolynomial (NumberField.InfinitePlace E × n' × n) ℂ) : ((realPairWeil γ γ') (x, y)) ((polyVector (realSigns E (... -- L23
-- ... (+4 additional declarations in src/Lib/Weil/DualPair/PairReal.lean)
```

### `Lib.Weil.DualPair.PairSplitting` (`src/Lib/Weil/DualPair/PairSplitting.lean`)
- **Imports (3):** `Lib.Adelic.Landherr.WeakApprox`, `Lib.Weil.Fock.OscillatorPair`, `Lib.Weil.MixedModel.AdaptedSplitting`
- **Declarations:** `44` theorems/lemmas, `4` definitions/inductives (`56` reachable kernel constants)
```lean
def Space.dualFrame.{u_1} {E : Type u_1} [Field E] [CMType E] {n : Type} [Fintype n] {s : n → ℤˣ} (S : Space E n s) : GL n (𝔸 E) -- L101
def Space.Splitting.homSource.{u_1} {E : Type u_1} [Field E] [CMType E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} {n₀ p : Type} [Fintype n₀] [Fintype p] {s₀ : n₀ → ℤˣ} {V : Space E n s} {V₀ : Space E n₀ s₀} (D : V.Splitting V₀ p) (T : Space E n' s') : (V.hom T).Splitting (V₀.hom T) (n' × p) -- L110
def Space.Splitting.homTarget.{u_1} {E : Type u_1} [Field E] [CMType E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} {n₀ p : Type} [Fintype n₀] [Fintype p] {s₀ : n₀ → ℤˣ} {V : Space E n s} {V₀ : Space E n₀ s₀} (D : V.Splitting V₀ p) (T : Space E n' s') : (T.hom V).Splitting (T.hom V₀) (p × n') -- L113
def Space.Splitting.sourceTerm.{u_1} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} {n₀ p : Type} [Fintype n₀] [Fintype p] {s₀ : n₀ → ℤˣ} {V : Space E n s} {V₀ : Space E n₀ s₀} (D : V.Splitting V₀ p) (T : Space E n' s') (x : Matrix n' p (𝔸 E)) : 𝒮 (V.hom T) →L[ℂ] 𝒮 (V₀.hom T) -- L141
theorem Space.theta_omega_ratEmbed_of_mul_k.{u_1, u_5, u_6} {E : Type u_1} [Field E] [CMType E] {n : Type u_5} {p : Type u_6} [Fintype n] {s : n → ℤˣ} {V : Space E n s} [Fintype p] [WeilData E] (γ : ↥(U V.J)) (D : V.Splitting (stdSpace E Empty) p) (a : GL p E) (h : ↑↑γ * D.k = D.k * ↑a) (f : 𝒮 V) : V.θ ((V.ω (V.ratEmbed γ)) f) = V.θ f -- L11
theorem Space.theta_omega_ratEmbed.{u_1, u_5} {E : Type u_1} [Field E] [CMType E] {n : Type u_5} [Fintype n] {s : n → ℤˣ} {V : Space E n s} [WeilData E] (γ : ↥(U V.J)) (f : 𝒮 V) : V.θ ((V.ω (V.ratEmbed γ)) f) = V.θ f -- L18
theorem Space.hom_point_inv_mul_kronecker.{u_1, u_5, u_6} {E : Type u_1} [Field E] [CMType E] {n₁ n' : Type} [Fintype n₁] [Fintype n'] {s₁ : n₁ → ℤˣ} {s' : n' → ℤˣ} {V' : Space E n₁ s₁} (T : Space E n' s') {m : Type u_5} {m' : Type u_6} (A : Matrix n' m' E) (B : Matrix m n₁ E) : ↑(V'.hom T).x⁻¹ * (Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) A B.transpose).map ⇑toAdele = Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) (↑T.x⁻¹ * A.map ⇑toAdele) (B.map ⇑toAdele * ↑V'.x).t... -- L38
theorem vecToMat_matToVec.{u_2, u_3, u_4} {m : Type u_2} {m' : Type u_3} {R : Type u_4} (x : Matrix m' m R) : vecToMat (matToVec x) = x -- L41
-- ... (+40 additional declarations in src/Lib/Weil/DualPair/PairSplitting.lean)
```

### `Lib.Weil.DualPair.PairSumNegation` (`src/Lib/Weil/DualPair/PairSumNegation.lean`)
- **Imports (1):** `Lib.Weil.DualPair.PairSplitting`
- **Declarations:** `27` theorems/lemmas, `2` definitions/inductives (`33` reachable kernel constants)
```lean
def scalarFin.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (n : Type) [Fintype n] : ↥(unitary (𝔸f E)) →* Gf E n -- L17
def negSource {E : Type} [Field E] [CMType E] [WeilData E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} : Std E (starRingEnd ℂ) (homSigns s s') (homSigns (-s) s') -- L102
theorem onHom_snd_inv_mulVec.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} {p : G E s × G E s'} (x : n' × n → 𝔸f E) : (↑↑(G.onHom p).2⁻¹).mulVec x = matToVec (↑↑p.2.2⁻¹ * vecToMat x * ↑↑p.1.2) -- L11
theorem G.onHom_atPlace_mem.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} {p : G E s × G E s'} {w : FinPlace E} : (Gf.atPlace w) p.1.2 ∈ Kw n w → (Gf.atPlace w) p.2.2 ∈ Kw n' w → (Gf.atPlace w) (G.onHom p).2 ∈ Kw (n' × n) w -- L15
theorem commute_scalarFin.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {n : Type} [Fintype n] (g : Gf E n) {ν : ↥(unitary (𝔸f E))} : Commute ((scalarFin n) ν) g -- L19
theorem G.det_of_supportedOn.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {n : Type} [Fintype n] {s : n → ℤˣ} {A : Set (FinPlace E)} (hA : A.IsConjDisjoint) {g : Gf E n} (hg : g ∈ Gf.supportedOn n A) : detFin s g = divStar ((detOn A) ↑g) -- L20
theorem G.mat_scalarFin.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {n : Type} [Fintype n] {s : n → ℤˣ} (ν : ↥(unitary (𝔸f E))) : G.mat (1, (scalarFin n) ν) = (1, ↑ν) • 1 -- L25
theorem G.onHom_scalarFin.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {s' : n' → ℤˣ} (ν ν' : ↥(unitary (𝔸f E))) : G.onHom ((1, (scalarFin n) ν), 1, (scalarFin n') ν') = (1, (scalarFin (n' × n)) (ν' / ν)) -- L27
-- ... (+21 additional declarations in src/Lib/Weil/DualPair/PairSumNegation.lean)
```

### `Lib.Weil.DualPair.ThetaIntegralLaws` (`src/Lib/Weil/DualPair/ThetaIntegralLaws.lean`)
- **Imports (3):** `Lib.ClassField.HeckeCharacter.LocalCharacters`, `Lib.Weil.DualPair.FourierCoefficient`, `Lib.Weil.DualPair.PairSumNegation`
- **Declarations:** `20` theorems/lemmas, `11` definitions/inductives (`41` reachable kernel constants)
```lean
def Modulus.reductionK₀.{u_1} {E : Type} [Field E] [NumberField E] [NumberField.IsCMField E] {n : Type u_1} [Fintype n] (𝔪 : Modulus E) : ↥(Kf E n) →* GL n 𝔪.ResRing -- L11
def modKernelI {E : Type} [Field E] [CMType E] {n n' : Type} [Fintype n] [Fintype n'] [WeilData E] {s : n → ℤˣ} (S : Space E n s) (a b : AutChar E) (𝔪 : Modulus E) (Ψ : Matrix n' n 𝔪.ResRing → ℂ) (P : MvPolynomial (NumberField.InfinitePlace E × n' × n) ℂ) (g : G E s) (h : Gf E n') : ℂ -- L19
def vacuumDatum {E : Type} [Field E] [CMType E] {n n' : Type} [Fintype n] [Fintype n'] [WeilData E] {s : n → ℤˣ} {s' : n' → ℤˣ} (S : Space E n s) (T : Space E n' s') (𝔪 : Modulus E) (Ψ : Matrix n' n 𝔪.ResRing → ℂ) : ↥(S.hom T).finitePart -- L20
def renameRowsCols.{u_1, u_2, u_3, u_4, u_5} {ι : Type u_1} {a : Type u_2} {b : Type u_3} {c : Type u_4} {d : Type u_5} (e : a → c) (f : b → d) : MvPolynomial (ι × a × b) ℂ →ₐ[ℂ] MvPolynomial (ι × c × d) ℂ -- L21
theorem Modulus.factor_reductionK₀.{u_1} {E : Type} [Field E] [CMType E] {n : Type u_1} [Fintype n] {𝔪 𝔫 : Modulus E} {h : 𝔫.ideal ≤ 𝔪.ideal} {k : ↥(Kf E n)} : (↑(𝔫.reductionK₀ k)).map ⇑(Ideal.Quotient.factor h) = ↑(𝔪.reductionK₀ k) -- L13
theorem modKernelBilin_apply {E : Type} [Field E] [CMType E] {n n' : Type} [Fintype n] [Fintype n'] [WeilData E] {s : n → ℤˣ} {s' : n' → ℤˣ} (S : Space E n s) (T : Space E n' s') (a b : AutChar E) (𝔪 : Modulus E) (g : G E s) (h : G E s') (Ψ : Matrix n' n 𝔪.ResRing → ℂ) (P : MvPolynomial (NumberField.InfinitePlace E × n' × n) ℂ) : ((modKernelBilin S T a b 𝔪 g h) Ψ) P = modKernel S T a b 𝔪 Ψ P g h -- L24
theorem modKernel_twist {E : Type} [Field E] [CMType E] {n n' : Type} [Fintype n] [Fintype n'] [WeilData E] {s : n → ℤˣ} {s' : n' → ℤˣ} (S : Space E n s) (T : Space E n' s') (a b : AutChar E) (𝔪 : Modulus E) (μ μ' : AutChar E) (Ψ : Matrix n' n 𝔪.ResRing → ℂ) (P : MvPolynomial (NumberField.InfinitePlace E × n' × n) ℂ) (g : G E s) (h : G E s') : modKernel S T (a * μ) (b * μ') 𝔪 Ψ P g h = ↑(↑μ (G.det h)) / ↑(↑μ' (G.det g)) * modKernel S T a b 𝔪 Ψ P g h -- L25
theorem pairWeil_modDatum_Kf {E : Type} [Field E] [CMType E] {n n' : Type} [Fintype n] [Fintype n'] [WeilData E] {s : n → ℤˣ} {s' : n' → ℤˣ} (S : Space E n s) (T : Space E n' s') (a b : AutChar E) (𝔪 : Modulus E) (k : ↥(Kf E n)) (k' : ↥(Kf E n')) (Ψ : Matrix n' n 𝔪.ResRing → ℂ) (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E (homSigns s s')))) : ((pairWeil S T a b) ((1, ↑k), 1, ↑k')) (modDatum S T 𝔪 Ψ v) = ↑(↑a (detFin s' ↑k') * (↑b (detFin s ↑k))⁻¹) • mo... -- L27
-- ... (+23 additional declarations in src/Lib/Weil/DualPair/ThetaIntegralLaws.lean)
```

### `Lib.Weil.DualPair.TwoEdgesOnePair` (`src/Lib/Weil/DualPair/TwoEdgesOnePair.lean`)
- **Imports (2):** `Lib.Weil.DualPair.Flip`, `Lib.Weil.Periods.BesselIntegral`
- **Declarations:** `19` theorems/lemmas, `5` definitions/inductives (`26` reachable kernel constants)
```lean
def flipSum {E ι ι'' : Type} [Field E] [CMType E] [WeilData E] [Fintype ι] [Fintype ι''] {ε : ι → ℤˣ} {ε'' : ι'' → ℤˣ} (V : Space E ι ε) (V'' : Space E ι'' ε'') : Space E (ι ⊕ ι'') (Sum.elim (-ε) ε'') -- L42
def arrowProduct {E ι ι' ι'' : Type} [Field E] [CMType E] [WeilData E] [Fintype ι] [Fintype ι'] [Fintype ι''] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {ε'' : ι'' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} {V'' : Space E ι'' ε''} : 𝒮 (V.hom V') →L[ℂ] 𝒮 (V'.hom V'') →L[ℂ] 𝒮 (V'.hom (flipSum V V'')) -- L43
def tripleWeil {E ι ι' ι'' : Type} [Field E] [CMType E] [WeilData E] [Fintype ι] [Fintype ι'] [Fintype ι''] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {ε'' : ι'' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} {V'' : Space E ι'' ε''} (a b : AutChar E) (g : G E ε × G E ε' × G E ε'') : 𝒮 (V'.hom (flipSum V V'')) →L[ℂ] 𝒮 (V'.hom (flipSum V V'')) -- L44
def arrowTensor {E ι ι' ι'' : Type} [Field E] [CMType E] [WeilData E] [Fintype ι] [Fintype ι'] [Fintype ι''] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {ε'' : ι'' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} {V'' : Space E ι'' ε''} : TensorProduct ℂ ↥(V.hom V').finitePart ↥(V'.hom V'').finitePart →ₗ[ℂ] 𝒮 (V'.hom (flipSum V V'')) -- L45
theorem x_inv_mulVec_matToVec {E ι ι' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} (w : Matrix ι' ι (𝔸 E)) : (↑(V.hom V').x⁻¹).mulVec (matToVec w) = (V.homAtPoint V') w -- L4
theorem ratCoordMatrix_onHom {E n n₀ : Type} [Field E] [CMType E] [Fintype n] [Fintype n₀] {t : n → ℤˣ} {t₀ : n₀ → ℤˣ} {g : G E t} {g₀ : G E t₀} {U : Space E n t} {V₀ : Space E n₀ t₀} : (U.hom V₀).ratCoordMatrix (G.onHom (g, g₀)) = Matrix.kroneckerMap (fun x1 x2 ↦ x1 * x2) (V₀.ratCoordMatrix g₀) (U.ratCoordMatrix g⁻¹).transpose -- L12
theorem pairWeil_homHeisOp {E n n₀ : Type} [Field E] [CMType E] [Fintype n] [Fintype n₀] {t : n → ℤˣ} {t₀ : n₀ → ℤˣ} {g : G E t} {g₀ : G E t₀} {U : Space E n t} {V₀ : Space E n₀ t₀} [WeilData E] (a b : AutChar E) (w : Matrix n₀ n (𝔸 E)) (f : 𝒮 (U.hom V₀)) : ((pairWeil U V₀ a b) (g, g₀)) ((Space.homHeisOp w) f) = (Space.homHeisOp (V₀.ratCoordMatrix g₀ * w * U.ratCoordMatrix g⁻¹)) (((pairWeil U V₀ a b) (g, g₀)) f) -- L14
theorem det_ratCoordMatrix {E n : Type} [Field E] [CMType E] [Fintype n] {t : n → ℤˣ} {U : Space E n t} (g : G E t) : (U.ratCoordMatrix g).det = ↑(G.det g) -- L16
-- ... (+16 additional declarations in src/Lib/Weil/DualPair/TwoEdgesOnePair.lean)
```

### `Lib.Weil.Fock.EntireTheta` (`src/Lib/Weil/Fock/EntireTheta.lean`)
- **Imports (2):** `Lib.Weil.Construction.DataProduct`, `Lib.Weil.Construction.Projections`
- **Declarations:** `5` theorems/lemmas, `1` definitions/inductives (`8` reachable kernel constants)
```lean
def Space.entireTheta.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} (f : 𝒮 V) (y : NumberField.InfinitePlace E × n → ℂ) : ℂ -- L16
theorem Space.dataInner_integrated.{u_1, u_2} {E : Type u_1} {n : Type u_2} {s : n → ℤˣ} [Field E] [CMType E] [WeilData E] [Fintype n] (V : Space E n s) (v w : Heisenberg.IsVacuum.Model (realHeis (realSigns E s))) (f f' : 𝒮 V) : (V.dataInner ((V.integrated v) f)) ((V.integrated w) f') = (realInner v) w * (V.dataInner (V.projReal f)) (V.projReal f') -- L6
theorem Space.theta_integrated.{u_1, u_2} {E : Type u_1} {n : Type u_2} {s : n → ℤˣ} [Field E] [CMType E] [WeilData E] [Fintype n] (V : Space E n s) (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E s))) (f : 𝒮 V) : V.θ ((V.integrated v) f) = ∫ (y : NumberField.InfinitePlace E × n → ℂ), ↑v y * f (realVec y) ∂realMeasure (NumberField.InfinitePlace E × n) -- L9
theorem Space.continuous_realVec.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} : Continuous ⇑realVec -- L15
theorem Space.entireTheta_eq_integral.{u_1, u_2} {E : Type u_2} [Field E] [CMType E] [WeilData E] {n : Type u_1} [Fintype n] {s : n → ℤˣ} {V : Space E n s} {f : 𝒮 V} (hs : s = 1) (h : V.projReal f = f) (y : NumberField.InfinitePlace E × n → ℂ) : Space.entireTheta f y = ∫ (w : NumberField.InfinitePlace E × n → ℂ), Complex.exp (∑ p, y p * (starRingEnd ℂ) (w p)) * (realVac w * f (realVec w)) ∂realMeasure (NumberField.InfinitePlace E × n) -- L21
theorem Space.differentiable_entireTheta.{u_1, u_2} {E : Type u_2} [Field E] [CMType E] [WeilData E] {n : Type u_1} [Fintype n] {s : n → ℤˣ} {V : Space E n s} {f : 𝒮 V} (hs : s = 1) (h : V.projReal f = f) : Differentiable ℂ (Space.entireTheta f) -- L25
```

### `Lib.Weil.Fock.FockHarmonicCoeff` (`src/Lib/Weil/Fock/FockHarmonicCoeff.lean`)
- **Imports (4):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.GLn.SchurModule.Nabla`, `Lib.Weil.Fock.MixedFockModel`
- **Declarations:** `8` theorems/lemmas, `2` definitions/inductives (`13` reachable kernel constants)
```lean
def fockMatrixCoeff.{u_2} {ι : Type u_2} [Fintype ι] {ε : ι → ℤˣ} (u : ↥(USign ε)) (P Q : MvPolynomial ι ℂ) : ℂ -- L27
def complexLinearPart.{u_2} {ι : Type u_2} [Fintype ι] {ε : ι → ℤˣ} (u : ↥(USign ε)) : Matrix ι ι ℂ -- L47
theorem exists_enorm_le_mul_weightedNorm_of_sub.{u_2} {ι : Type u_2} [Fintype ι] {ε : ι → ℤˣ} (N : ℕ) : ∃ C, ∀ (t : ℝ) (ℓ : fockSpace ε →L[ℂ] ℂ) {v : fockSpace ε}, 0 ≤ t → (t < 1 → ∀ (v : fockSpace ε) (B : ℝ), (∀ (y : ι → ℂ), ‖y‖ ≤ t → ‖ℓ v - ℓ ((realHeisOp y) v)‖ ≤ B) → ‖ℓ v‖ ≤ B) → ‖ℓ v‖ₑ ≤ ENNReal.ofReal (↑C * ‖ℓ‖ * t ^ N) * weightedNorm N v -- L7
theorem realWeil_vacVector_zero.{u_2} {ι : Type u_2} [Fintype ι] {ε : ι → ℤˣ} (u : ↥(USign ε)) : ↑((realWeil u) vacVector) 0 = (principalMinor ↑↑u fun x ↦ ε x = -1)⁻¹ -- L25
theorem fockMatrixCoeff_raiseOp_lowerOp.{u_2} {ι : Type u_2} [Fintype ι] {ε : ι → ℤˣ} (u : ↥(USign ε)) (P Q : MvPolynomial ι ℂ) (j : ι) : fockMatrixCoeff u Q ((raiseOp ε j) P) = ∑ i, ↑↑u i j * ↑↑(ε i) * fockMatrixCoeff u ((lowerOp ε i) Q) P ∧ ↑↑(ε j) * fockMatrixCoeff u Q ((lowerOp ε j) P) = ∑ i, (starRingEnd ℂ) (↑↑u i j) * fockMatrixCoeff u ((raiseOp ε i) Q) P -- L28
theorem realInner_X_mul.{u_2} {ι : Type u_2} [Fintype ι] {ε : ι → ℤˣ} (P Q : MvPolynomial ι ℂ) (i : ι) : (realInner ((polyVector ε) (MvPolynomial.X i * P))) ((polyVector ε) Q) = (realInner ((polyVector ε) P)) ((polyVector ε) ((MvPolynomial.pderiv i) Q)) -- L36
theorem realInner_polyVector {ι : Type} [Fintype ι] {ε : ι → ℤˣ} (P Q : MvPolynomial ι ℂ) : (realInner ((polyVector ε) P)) ((polyVector ε) Q) = ((fockPairing ℂ) ((MvPolynomial.map (starRingEnd ℂ)) P)) Q -- L38
theorem denseRange_polyVector.{u_2} {ι : Type u_2} [Fintype ι] {ε : ι → ℤˣ} : DenseRange ⇑(polyVector ε) -- L41
-- ... (+2 additional declarations in src/Lib/Weil/Fock/FockHarmonicCoeff.lean)
```

### `Lib.Weil.Fock.FockTensor` (`src/Lib/Weil/Fock/FockTensor.lean`)
- **Imports (4):** `Lib.DiscreteSeries.Haar.UnitaryNorm`, `Lib.General.Analysis.HolomorphicIntegral`, `Lib.General.Measure.HaarModulus`, `Lib.Weil.Construction.SubmoduleNormedSpace`
- **Declarations:** `71` theorems/lemmas, `31` definitions/inductives (`124` reachable kernel constants)
```lean
def Heisenberg.IsVacuum.modelSubmodule.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] (H : Heisenberg W) [MeasurableSpace W] [IsTopologicalAddGroup W] [BorelSpace W] [SecondCountableTopology W] {μ : MeasureTheory.Measure W} {e : W → ℂ} [he : H.IsVacuum μ e] : Submodule ℂ (W → ℂ) -- L17
def Heisenberg.IsVacuum.Model.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] (H : Heisenberg W) [MeasurableSpace W] [IsTopologicalAddGroup W] [BorelSpace W] [SecondCountableTopology W] {μ : MeasureTheory.Measure W} {e : W → ℂ} [he : H.IsVacuum μ e] : Type u_1 -- L20
def Heisenberg.IsVacuum.toL1.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] (H : Heisenberg W) [MeasurableSpace W] [IsTopologicalAddGroup W] [BorelSpace W] [SecondCountableTopology W] {μ : MeasureTheory.Measure W} {e : W → ℂ} [he : H.IsVacuum μ e] : Heisenberg.IsVacuum.Model H →ₗ[ℂ] ↥(MeasureTheory.Lp ℂ 1 μ) -- L23
def Heisenberg.IsVacuum.heisRep.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} [MeasurableSpace W] [IsTopologicalAddGroup W] [BorelSpace W] [SecondCountableTopology W] {μ : MeasureTheory.Measure W} [μ.IsAddHaarMeasure] {e : W → ℂ} [he : H.IsVacuum μ e] : H.Rep (Heisenberg.IsVacuum.Model H) -- L44
theorem Heisenberg.IsVacuum.integrable_mul_kernel.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] (H : Heisenberg W) [MeasurableSpace W] [IsTopologicalAddGroup W] [BorelSpace W] [SecondCountableTopology W] {μ : MeasureTheory.Measure W} {e : W → ℂ} [he : H.IsVacuum μ e] (x : W) {f : W → ℂ} : MeasureTheory.Integrable f μ → MeasureTheory.Integrable (fun y ↦ f y * (H.β y x * e (x - y))) μ -- L15
theorem Heisenberg.IsVacuum.smul_apply.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} [MeasurableSpace W] [IsTopologicalAddGroup W] [BorelSpace W] [SecondCountableTopology W] {μ : MeasureTheory.Measure W} {e : W → ℂ} [he : H.IsVacuum μ e] (x : W) (v : Heisenberg.IsVacuum.Model H) (c : ℂ) : ↑(c • v) x = c * ↑v x -- L32
theorem Heisenberg.IsVacuum.ext.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} [MeasurableSpace W] [IsTopologicalAddGroup W] [BorelSpace W] [SecondCountableTopology W] {μ : MeasureTheory.Measure W} {e : W → ℂ} [he : H.IsVacuum μ e] {v w : Heisenberg.IsVacuum.Model H} : (∀ (x : W), ↑v x = ↑w x) → v = w -- L34
theorem Heisenberg.IsVacuum.norm_eq.{u_1} {W : Type u_1} [AddCommGroup W] [TopologicalSpace W] {H : Heisenberg W} [MeasurableSpace W] [IsTopologicalAddGroup W] [BorelSpace W] [SecondCountableTopology W] {μ : MeasureTheory.Measure W} {e : W → ℂ} [he : H.IsVacuum μ e] (v : Heisenberg.IsVacuum.Model H) : ‖v‖ = ∫ (x : W), ‖↑v x‖ ∂μ -- L35
-- ... (+94 additional declarations in src/Lib/Weil/Fock/FockTensor.lean)
```

### `Lib.Weil.Fock.MixedFockModel` (`src/Lib/Weil/Fock/MixedFockModel.lean`)
- **Imports (1):** `Lib.Weil.Fock.FockTensor`
- **Declarations:** `19` theorems/lemmas, `7` definitions/inductives (`32` reachable kernel constants)
```lean
def weightedNorm.{u_1} {ι : Type u_1} [Fintype ι] {ε : ι → ℤˣ} (N : ℕ) (v : fockSpace ε) : ENNReal -- L6
def IsRapidDatum.{u_1} {ι : Type u_1} [Fintype ι] {ε : ι → ℤˣ} (v : fockSpace ε) : Prop -- L11
inductive MixedModel.{u_1} {ι ι' : Type} [Fintype ι] [Fintype ι'] (ε' : ι' → ℤˣ) (ε : ι → ℤˣ) (p : Type u_1) [Fintype p] : Type u_1 -- L35
def MixedModel.L.{u_1} {ι ι' : Type} [Fintype ι] [Fintype ι'] {ε' : ι' → ℤˣ} {ε : ι → ℤˣ} {p : Type u_1} [Fintype p] (self : MixedModel ε' ε p) : Matrix ι' p ℂ -- L36
theorem weightedNorm_zero.{u_1} {ι : Type u_1} [Fintype ι] {ε : ι → ℤˣ} (v : fockSpace ε) : weightedNorm 0 v = ‖v‖ₑ -- L7
theorem weightedNorm_smul.{u_1} {ι : Type u_1} [Fintype ι] {ε : ι → ℤˣ} (N : ℕ) (c : ℂ) (v' : fockSpace ε) : weightedNorm N (c • v') = ‖c‖ₑ * weightedNorm N v' -- L8
theorem weightedNorm_eq.{u_1} {ι : Type u_1} [Fintype ι] {ε : ι → ℤˣ} (N : ℕ) (v : fockSpace ε) : weightedNorm N v = ∫⁻ (y : ι → ℂ), ENNReal.ofReal ((1 + ‖y‖) ^ N * ‖↑v y‖) ∂realMeasure ι -- L9
theorem weightedNorm_realHeisOp_le.{u_1} {ι : Type u_1} [Fintype ι] {ε : ι → ℤˣ} (N : ℕ) (v : fockSpace ε) (y : ι → ℂ) : weightedNorm N ((realHeisOp y) v) ≤ (1 + ‖y‖ₑ) ^ N * weightedNorm N v -- L10
-- ... (+18 additional declarations in src/Lib/Weil/Fock/MixedFockModel.lean)
```

### `Lib.Weil.Fock.OscillatorPair` (`src/Lib/Weil/Fock/OscillatorPair.lean`)
- **Imports (3):** `Lib.DiscreteSeries.Rigidity.AnalyticVectors`, `Lib.Weil.DualPair.Kronecker`, `Lib.Weil.Fock.FockHarmonicCoeff`
- **Declarations:** `14` theorems/lemmas, `4` definitions/inductives (`25` reachable kernel constants)
```lean
def pairHom {R C : Type} [Fintype R] [Fintype C] (ε : R → ℤˣ) (ε' : C → ℤˣ) : ↥(USign ε') × ↥(USign ε) →* ↥(USign (pairSign 1 ε ε')) -- L20
def detTwist {R C : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} (f : ↥(USign ε) →* ↥(USign ε')) (γ : ℤ) : ↥(USign ε) →* fockSpace ε' →L[ℂ] fockSpace ε' -- L24
inductive OscillatorRep {R C : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} {ι : Type} [Fintype ι] {η : ι → ℤˣ} (T : FockDualPair ε ε' ι) (π : ↥(USign ε) →* fockSpace η →L[ℂ] fockSpace η) : Prop -- L36
inductive OscillatorPair {R C : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} {ι : Type} [Fintype ι] {η : ι → ℤˣ} (T : FockDualPair ε ε' ι) (π : ↥(USign ε) →* fockSpace η →L[ℂ] fockSpace η) (π' : ↥(USign ε') →* fockSpace η →L[ℂ] fockSpace η) : Prop -- L40
theorem hasDerivAt_realWeil {ι : Type} [Fintype ι] {ε : ι → ℤˣ} {γ : ℝ → ↥(USign ε)} {Y : Matrix ι ι ℂ} (h0 : γ 0 = 1) (h : HasDerivAt (fun x ↦ ↑↑(γ x)) Y 0) (P : MvPolynomial ι ℂ) : HasDerivAt (fun t ↦ (realWeil (γ t)) ((polyVector ε) P)) ((polyVector ε) (((weilDeriv ε) Y) P)) 0 -- L6
theorem norm_pairHom_le {R C : Type} [Fintype R] [Fintype C] (ε : R → ℤˣ) (ε' : C → ℤˣ) (g : ↥(USign ε')) (h : ↥(USign ε)) : ‖↑↑((pairHom ε ε') (g, h))‖ ≤ ‖↑↑g‖ * ‖↑↑h‖ -- L22
theorem detTwist_apply {R C : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} (f : ↥(USign ε) →* ↥(USign ε')) (γ : ℤ) (g : ↥(USign ε)) : (detTwist f γ) g = (↑↑g).det ^ γ • realWeil (f g) -- L24
theorem isUnitaryRep_detTwist {R C : Type} [Fintype R] [Fintype C] {ε : R → ℤˣ} {ε' : C → ℤˣ} {f : ↥(USign ε) →* ↥(USign ε')} {γ : ℤ} {a : ℝ} (hn : ∀ {g : ↥(USign ε)}, ‖↑↑(f g)‖ ≤ a * ‖↑↑g‖) (hf : Continuous ⇑f := by rw [continuous_U_iff_matrix]; fun_prop [kroneckerMap]) : IsUnitaryRep (Fintype.card C) (detTwist f γ) realInner -- L26
-- ... (+10 additional declarations in src/Lib/Weil/Fock/OscillatorPair.lean)
```

### `Lib.Weil.Fock.ReproducingFormula` (`src/Lib/Weil/Fock/ReproducingFormula.lean`)
- **Imports (2):** `Lib.Cohomology.Etale.TestRings`, `Lib.GaloisRep.EvenRank.ThetaLift`
- **Declarations:** `6` theorems/lemmas, `0` definitions/inductives (`6` reachable kernel constants)
```lean
theorem linSubst_letterMinor {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {E : Type} [Field E] [CMType E] {p : Type} [Fintype p] {s' : n' → ℤˣ} {i : p → n'} {c : p → n} {κ : ℤˣ} (hi : ∀ (a : p), s' (i a) = κ) (hc : Function.Injective c) (h : ∀ (k : n), s k = κ ↔ k ∈ Set.range c) (u : GInf E s) (τ : NumberField.InfinitePlace E) : (linSubst (complexLinearPart (pairHomInf (u⁻¹, 1)))) (letterMinor τ i c) = (principalMinor ↑↑(u τ) fun x ↦ s x = κ) • letterMin... -- L6
theorem realInner_realPairWeil_eq_holMinorsPi {n n' : Type} [Fintype n] [Fintype n'] {E : Type} [Field E] [CMType E] (s : n → ℤˣ) (s' : n' → ℤˣ) (P : MvPolynomial (NumberField.InfinitePlace E × n' × n) ℂ) (hP : P ∈ MvPolynomial.supported ℂ {p | realSigns E (homSigns s s') p = 1}) {ν c : NumberField.InfinitePlace E → ℕ} (γ e : NumberField.InfinitePlace E → ℤ) (h : ∀ (u : GInf E s), (linSubst (complexLinearPart (pairHomInf (u⁻¹, 1)))) P = (∏ w, (principalMinor ↑↑... -- L7
theorem prod_letterMinor_mem_holomorphicData {n' : Type} [Fintype n'] {E : Type} [Field E] [CMType E] {p q : Type} [Fintype p] [Fintype q] {O : p ⊕ q → ℤ} (ho : IsPosFirstOrder (Sum.elim 1 (-1)) O) (i : p ↪ n') (d : ℕ) (γ : NumberField.InfinitePlace E → ℤ) : have Q := ∏ w, ∏ x, letterMinor w (⇑i) Sum.inl; Q ≠ 0 ∧ (polyVector (realSigns E (homSigns (Sum.elim 1 (-1)) 1))) Q ∈ holomorphicData (Sum.elim 1 (-1)) 1 O (fun x ↦ Sum.elim (-↑d) ↑(Fintype.card n')) γ 0 -- L11
theorem realPairWeil_mem_span_pairedDetProd {n' : Type} [Fintype n'] {E : Type} [Field E] [CMType E] {p q : Type} [Fintype p] [Fintype q] (i : p → n') {Y : Matrix n' n' E} (hY : IsUnit Y) (d : ℕ) (γ : NumberField.InfinitePlace E → ℤ) (y : GInf E 1) : ((realPairWeil γ 0) (1, y)) ((polyVector (realSigns E (homSigns (Sum.elim 1 (-1)) 1))) (∏ w, ∏ x, letterMinor w i Sum.inl)) ∈ Submodule.span ℂ (Set.range fun I ↦ (polyVector (realSigns E (homSigns (Sum.elim 1 (-1))... -- L12
theorem letterPoly_highestVector_holomorphic {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {O : n → ℤ} (ho : IsPosFirstOrder s O) {E : Type} [Field E] [CMType E] {o : n → ℕ} {l : n → ℤ} (hl : ∀ (a b : n), s a = s b → O a < O b → l a < l b) (hi : Function.Injective (-l)) (hO : ∀ (a : n), o a = {b | s b = s a ∧ ↑(s a) * l a < ↑(s a) * l b}.card) (c : ℤˣ) {κ : NumberField.InfinitePlace E → ℕ → ℕ} {γ w : NumberField.InfinitePlace E → ℤ} (hκ : ∀ (τ : NumberFie... -- L16
theorem reproducing_formula_modKernel.{u_1} {n n' : Type} [Fintype n] [Fintype n'] {s : n → ℤˣ} {O : n → ℤ} (ho : IsPosFirstOrder s O) {E : Type} [Field E] [CMType E] [WeilData E] {𝔪 : Modulus E} {N : NumberField.RingOfIntegers E} [Fact (N ≠ 0)] (hN : 𝔪.ideal = Ideal.span {N}) (h𝔪 : Nonempty ↑𝔪.places) (S : Space E n s) {c b : AutChar E} {γ' γ : NumberField.InfinitePlace E → ℤ} {u : NumberField.InfinitePlace E → n → ℤ} (hc : c.HasWeight γ' 1) (hb : b.HasWeight ... -- L17
```

### `Lib.Weil.GaussSum.LocalHomUnit` (`src/Lib/Weil/GaussSum/LocalHomUnit.lean`)
- **Imports (1):** `Lib.General.LinearAlgebra.AdelicRingDefs`
- **Declarations:** `14` theorems/lemmas, `8` definitions/inductives (`23` reachable kernel constants)
```lean
def matrixFourier.{u_1, u_2, u_3} {R : Type u_1} {a : Type u_2} {N : Type u_3} [CommRing R] [Fintype R] [Fintype a] [Fintype N] (ψ' : AddChar R ℂ) (f : Matrix N a R → ℂ) (ρ : Matrix a N R) : ℂ -- L5
def IsPrimitiveMulChar.{u_1} {R : Type u_1} [CommRing R] (χ : MulChar R ℂ) : Prop -- L6
def compUpTo.{u_1, u_2} {R : Type u_1} [CommRing R] {M : ℕ → Type u_2} [(j : ℕ) → AddCommGroup (M j)] [(j : ℕ) → _root_.Module R (M j)] (L : (j : ℕ) → M j →ₗ[R] M (j + 1)) (j : ℕ) : M 0 →ₗ[R] M j -- L15
def TensorChain (S : ℕ → Type) [(j : ℕ) → AddCommGroup (S j)] [(j : ℕ) → _root_.Module ℂ (S j)] : ℕ → ModuleCat ℂ -- L23
theorem exists_primitive_residue_addChar.{u_1, u_2} {R : Type u_1} {F : Type u_2} [CommRing R] [CommRing F] {O : Subring F} {π : ↥O →+* R} {g : F} {ψ : AddChar F ℂ} (h : Function.Surjective ⇑π ∧ ∀ (x : ↥O), π x = 0 ↔ g * ↑x ∈ O) (hψ : ∀ (t : F), (∀ s ∈ O, ψ (t * s) = 1) ↔ t ∈ O) : ∃ φ, φ.IsPrimitive ∧ ∀ (x : ↥O), φ (π x) = ψ (g * ↑x) -- L3
theorem sum_addChar_dotProduct.{u_1, u_2} {R : Type u_1} {a : Type u_2} [CommRing R] [Fintype R] [Fintype a] {ψ : AddChar R ℂ} (hψ : ψ.IsPrimitive) (z : a → R) : ∑ x, ψ (z ⬝ᵥ x) = ↑(if z = 0 then Fintype.card (a → R) else 0) -- L8
theorem sum_addChar_trace_mul.{u_1, u_2, u_3} {R : Type u_3} {a : Type u_1} {N : Type u_2} [CommRing R] [Fintype R] [Fintype a] [Fintype N] {ψ : AddChar R ℂ} (hψ : ψ.IsPrimitive) (ρ : Matrix a N R) : ∑ v, ψ (ρ * v).trace = ↑(if ρ = 0 then Fintype.card (Matrix N a R) else 0) -- L9
theorem matrixFourier_matrixFourier.{u_1, u_2, u_3} {R : Type u_3} {a : Type u_2} {N : Type u_1} [CommRing R] [Fintype R] [Fintype a] [Fintype N] {ψ : AddChar R ℂ} (hψ : ψ.IsPrimitive) (f : Matrix N a R → ℂ) (y : Matrix N a R) : matrixFourier ψ (matrixFourier ψ f) y = f (-y) * ↑(Fintype.card (Matrix a N R)) -- L10
-- ... (+14 additional declarations in src/Lib/Weil/GaussSum/LocalHomUnit.lean)
```

### `Lib.Weil.Lift.Edge` (`src/Lib/Weil/Lift/Edge.lean`)
- **Imports (3):** `Lib.Adelic.CuspForms.ReproducingKernel`, `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence`, `Lib.Weil.DualPair.FourierCoefficient`
- **Declarations:** `9` theorems/lemmas, `5` definitions/inductives (`18` reachable kernel constants)
```lean
inductive IsHalfEdge {E n n' ι : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype ι] {s : n → ℤˣ} {t : n' → ℤˣ} {η : ι → ℤˣ} (Ω : GInf E s × GInf E t → fockSpace (realSigns E η) →L[ℂ] fockSpace (realSigns E η)) (e : GInf E s → ℂ) (e' : GInf E t → ℂ) (Φ : fockSpace (realSigns E η)) : Prop -- L7
inductive IsEdge {E n n' ι : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype ι] {s : n → ℤˣ} {t : n' → ℤˣ} {η : ι → ℤˣ} (Ω : GInf E s × GInf E t → fockSpace (realSigns E η) →L[ℂ] fockSpace (realSigns E η)) (e : GInf E s → ℂ) (e' : GInf E t → ℂ) (Φ : fockSpace (realSigns E η)) : Prop -- L11
def negIf.{u_1} {α : Type u_1} [Neg α] (d : Bool) (l : α) : α -- L13
def ParamsCorrespond {E n n' : Type} [Field E] [Fintype n] [Fintype n'] (γ γ' : NumberField.InfinitePlace E → ℤ) (l : NumberField.InfinitePlace E → n → ℤ) (l' : NumberField.InfinitePlace E → n' → ℤ) (s : n → ℤˣ) (t : n' → ℤˣ) : Prop -- L14
theorem IsHalfEdge.isCuspKernel_source {E n n' ι : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype ι] {s : n → ℤˣ} {t : n' → ℤˣ} {η : ι → ℤˣ} {Ω : GInf E s × GInf E t → fockSpace (realSigns E η) →L[ℂ] fockSpace (realSigns E η)} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} {Φ : fockSpace (realSigns E η)} (self : IsHalfEdge Ω e e' Φ) : IsCuspKernel 0 e -- L8
theorem IsHalfEdge.inner_ne_zero {E n n' ι : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype ι] {s : n → ℤˣ} {t : n' → ℤˣ} {η : ι → ℤˣ} {Ω : GInf E s × GInf E t → fockSpace (realSigns E η) →L[ℂ] fockSpace (realSigns E η)} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} {Φ : fockSpace (realSigns E η)} (self : IsHalfEdge Ω e e' Φ) : ∫ (x : GInf E s), (realInner Φ) ((Ω (x, 1)) Φ) * ((starRingEnd ℂ) (e x) / e 1) ≠ 0 -- L9
theorem IsHalfEdge.lift_isForm_and_eq_realConv {E n n' ι : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype ι] {s : n → ℤˣ} {t : n' → ℤˣ} {η : ι → ℤˣ} {Ω : GInf E s × GInf E t → fockSpace (realSigns E η) →L[ℂ] fockSpace (realSigns E η)} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} {Φ : fockSpace (realSigns E η)} (self : IsHalfEdge Ω e e' Φ) (v : fockSpace (realSigns E η)) : v ∈ Set.range ⇑(polyVector (realSigns E η)) → ∃ α, ∀ {V : Space E ι η... -- L10
theorem IsEdge.toIsHalfEdge {E n n' ι : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] [Fintype ι] {s : n → ℤˣ} {t : n' → ℤˣ} {η : ι → ℤˣ} {Ω : GInf E s × GInf E t → fockSpace (realSigns E η) →L[ℂ] fockSpace (realSigns E η)} {e : GInf E s → ℂ} {e' : GInf E t → ℂ} {Φ : fockSpace (realSigns E η)} (self : IsEdge Ω e e' Φ) : IsHalfEdge Ω e e' Φ -- L11
-- ... (+6 additional declarations in src/Lib/Weil/Lift/Edge.lean)
```

### `Lib.Weil.Lift.Staircase` (`src/Lib/Weil/Lift/Staircase.lean`)
- **Imports (2):** `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.Weil.Lift.Edge`
- **Declarations:** `15` theorems/lemmas, `6` definitions/inductives (`23` reachable kernel constants)
```lean
def traceChar {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] [WeilData E] {𝔪 : Modulus E} (u : Matrix n n' 𝔪.ResRing) (y : Matrix n' n 𝔪.ResRing) : ℂ -- L6
def holomorphicData {E n n' : Type} [Field E] [NumberField E] [Fintype n] (s : n → ℤˣ) [Fintype n'] (s' : n' → ℤˣ) (o : n → ℤ) (u : NumberField.InfinitePlace E → n → ℤ) (γ e : NumberField.InfinitePlace E → ℤ) : Set (PairFock E s s') -- L10
def IsAdelicHol {E n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {s : n → ℤˣ} (o' : n → ℤ) (u' : NumberField.InfinitePlace E → n → ℤ) (F' : G E s → ℂ) : Prop -- L11
def rapidOfLevel {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} (V' : Space E n s) (a' : NumberField.RingOfIntegers E) : Submodule ℂ (G E s → ℂ) -- L13
theorem prod_mem_holomorphicData {E n n' : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} [Fintype n'] {o : n → ℤ} {u : NumberField.InfinitePlace E → n → ℤ} {γ e : NumberField.InfinitePlace E → ℤ} (ho : IsPosFirstOrder s o) {P : NumberField.InfinitePlace E → MvPolynomial (n' × n) ℂ} {l' : NumberField.InfinitePlace E → HCParam 1} {ν : NumberField.InfinitePlace E → n' → ℤ} {l : NumberField.InfinitePlace E → HCParam s} (hl : ∀ (w : NumberField.InfinitePlace E... -- L14
theorem mem_holomorphicData_of_highestVector {E n n' : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} [Fintype n'] {o : n → ℤ} {u : NumberField.InfinitePlace E → n → ℤ} {γ e : NumberField.InfinitePlace E → ℤ} {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e' : NumberField.InfinitePlace E → ℤ} {l : NumberField.InfinitePlace E → n' → ℤ} {ξ : WeylIndex n' κ → ℂ} (f : (WeylIndex n' κ → ℂ) →ₗ[ℂ] PairFock E s 1) (hl : ∀ (w : NumberField.InfinitePlace E), Function.In... -- L18
theorem isAdelicHol_pairTheta {E n n' : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} [Fintype n'] {o : n → ℤ} {u : NumberField.InfinitePlace E → n → ℤ} {γ e : NumberField.InfinitePlace E → ℤ} {s' : n' → ℤˣ} [WeilData E] {S : Space E n s} {T : Space E n' s'} {a b : AutChar E} {φ ψ : (w : FinPlace E) → MulChar (ResField w) ℂ} {v : PairFock E s s'} {f : 𝒮 (S.hom T)} {k : G E s'} [a.HasWeight γ φ] (h : v ∈ holomorphicData s s' o u γ e) [b.HasWeight e ψ] : Is... -- L19
theorem star_mem_rapidOfLevel {E n : Type} [Field E] [CMType E] [Fintype n] {s : n → ℤˣ} {V : Space E n s} {a : NumberField.RingOfIntegers E} {F : G E s → ℂ} (h : F ∈ rapidOfLevel V a) : star F ∈ rapidOfLevel V a -- L23
-- ... (+13 additional declarations in src/Lib/Weil/Lift/Staircase.lean)
```

### `Lib.Weil.MixedModel.AdaptedSplitting` (`src/Lib/Weil/MixedModel/AdaptedSplitting.lean`)
- **Imports (2):** `Lib.Adelic.Landherr.Landherr`, `Lib.Weil.MixedModel.NameWeilAction`
- **Declarations:** `89` theorems/lemmas, `31` definitions/inductives (`143` reachable kernel constants)
```lean
def hypSigns.{u_1} (p : Type u_1) : p ⊕ p → ℤˣ -- L7
def hypSpace.{u_1, u_2} (E : Type u_1) [Field E] [CMType E] [WeilData E] (p : Type u_2) [Fintype p] : Space E (p ⊕ p) (hypSigns p) -- L11
def IsOrthoIntegral.{u_1, u_2, u_3} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} {m : Type u_3} [Fintype m] (M : Matrix m n (𝔸 E)) : Prop -- L16
inductive Space.Splitting.{u_1, u_2, u_4, u_7} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) {n₀ : Type u_4} [Fintype n₀] {s₀ : n₀ → ℤˣ} (V₀ : Space E n₀ s₀) (p : Type u_7) [Fintype p] : Type (max (max (max u_1 u_2) u_4) u_7) -- L63
theorem hypSpace_J.{u_1, u_2} (E : Type u_1) [Field E] [CMType E] [WeilData E] (p : Type u_2) [Fintype p] : (hypSpace E p).J = Matrix.fromBlocks 0 1 1 0 -- L11
theorem signs_comp_refl.{u_1} {m : Sort u_1} {t : m → ℤˣ} : t ∘ ⇑(Equiv.refl m) = t -- L15
theorem isOrthoIntegral_hypSpace.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {p : Type u_2} [Fintype p] : IsOrthoIntegral ↑(hypSpace E p).x ∧ IsOrthoIntegral ↑(hypSpace E p).x⁻¹ -- L17
theorem IsOrthoIntegral.of_stdForm.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] {n : Type u_2} [Fintype n] (s : n → ℤˣ) : IsOrthoIntegral (stdForm E s) -- L20
-- ... (+112 additional declarations in src/Lib/Weil/MixedModel/AdaptedSplitting.lean)
```

### `Lib.Weil.MixedModel.AdelicSum` (`src/Lib/Weil/MixedModel/AdelicSum.lean`)
- **Imports (2):** `Lib.Weil.Construction.FiniteVacuum`, `Lib.Weil.Fock.FockTensor`
- **Declarations:** `23` theorems/lemmas, `10` definitions/inductives (`44` reachable kernel constants)
```lean
def integralBox.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] (n : Type u_2) (S : Set (FinPlace E)) : AddSubgroup (n → 𝔸f E) -- L11
def boxIndicator.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] (n : Type u_2) (S : Set (FinPlace E)) (x : n → 𝔸f E) : ℂ -- L12
inductive IsSchwartzBruhat.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} (S : Set (FinPlace E)) (Ψ : (n → 𝔸f E) → ℂ) : Prop -- L14
def detOn.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] (S : Set (FinPlace E)) : GL n (𝔸f E) →* (𝔸 E)ˣ -- L18
theorem IsSchwartzBruhat.locally_constant.{u_1, u_2} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : NumberField E} {n : Type u_2} (S : Set (FinPlace E)) {Ψ : (n → 𝔸f E) → ℂ} [self : IsSchwartzBruhat S Ψ] : IsLocallyConstant Ψ -- L16
theorem IsSchwartzBruhat.compact_support.{u_1, u_2} {E : Type u_1} {inst✝ : Field E} {inst✝¹ : NumberField E} {n : Type u_2} {S : Set (FinPlace E)} {Ψ : (n → 𝔸f E) → ℂ} [self : IsSchwartzBruhat S Ψ] : ∃ C, IsCompact C ∧ ∀ (x : n → 𝔸f E), Ψ x ≠ 0 → idem S • x ∈ C -- L17
theorem val_detOn_apply_fst.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} [Fintype n] (S : Set (FinPlace E)) (x : GL n (𝔸f E)) (a✝ : NumberField.InfinitePlace E) : (↑((detOn S) x)).1 a✝ = 1 -- L18
theorem boxIndicator_apply.{u_1, u_2} {E : Type u_1} [Field E] [NumberField E] {n : Type u_2} {S : Set (FinPlace E)} (x : n → 𝔸f E) : boxIndicator n S x = if x ∈ integralBox n S then 1 else 0 -- L22
-- ... (+25 additional declarations in src/Lib/Weil/MixedModel/AdelicSum.lean)
```

### `Lib.Weil.MixedModel.EquivariantCoefficients` (`src/Lib/Weil/MixedModel/EquivariantCoefficients.lean`)
- **Imports (2):** `Lib.SiegelWeil.StrongApproximation.EqualRankConstant`, `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Declarations:** `10` theorems/lemmas, `3` definitions/inductives (`24` reachable kernel constants)
```lean
def coneIntegrand {E : Type} [Field E] [CMType E] [WeilData E] {n n' r r' : Type} [Fintype n] [Fintype n'] [Fintype r] [Fintype r'] {s : n → ℤˣ} {s' : n' → ℤˣ} {t : r → ℤˣ} {t' : r' → ℤˣ} {W : Space E n s} {W' : Space E n' s'} {V : Space E r t} {V' : Space E r' t'} (A : W'.Splitting W Unit) (X : V'.Splitting V Unit) [IsBaseAdapted A] [IsBaseAdapted X] (μ : NumberField.InfinitePlace E → ℤ) (β : Bool) (σ : ℝ) (v : PairFock E s' t') (p : ↥(maxCompact E t') × (... -- L5
def ReadsAt.ψ {E : Type} [Field E] [CMType E] [WeilData E] {F : Type} [V : SemilocalField F] {S : Set (FinPlace E)} {π : 𝔸f E →+* F} (h : ReadsAt S π) : AddChar F ℂ -- L14
def adaptedFrame {E : Type} [Field E] [CMType E] {n n' r' : Type} [Fintype n] [Fintype n'] [Fintype r'] {s : n → ℤˣ} {s' : n' → ℤˣ} {W : Space E n s} {W' : Space E n' s'} {F : Type} [V : SemilocalField F] {S : Set (FinPlace E)} {π : 𝔸f E →+* F} (h : ReadsAt S π) (A : W'.Splitting W r') [k : IsBaseAdapted A] : IntegralFrame F n' n r' -- L24
theorem integrable_coneIntegrand {E : Type} [Field E] [CMType E] [WeilData E] {n n' r r' : Type} [Fintype n] [Fintype n'] [Fintype r] [Fintype r'] {s : n → ℤˣ} {s' : n' → ℤˣ} {t : r → ℤˣ} {t' : r' → ℤˣ} {W : Space E n s} {W' : Space E n' s'} {V : Space E r t} {V' : Space E r' t'} (A : W'.Splitting W Unit) (X : V'.Splitting V Unit) [IsBaseAdapted A] [IsBaseAdapted X] (μ : NumberField.InfinitePlace E → ℤ) (β : Bool) {σ : ℝ} (h : 1 ≤ σ) {v : fockSpace (realSigns E... -- L7
theorem ReadsAt.psi_apply {E : Type} [Field E] [CMType E] [WeilData E] {F : Type} [V : SemilocalField F] {S : Set (FinPlace E)} {π : 𝔸f E →+* F} (h : ReadsAt S π) (z : 𝔸f E) : h.ψ (π z) = (stdLattice.psi₀ E) (idem S * z) -- L15
theorem ReadsAt.hasIntegralConductor_psi {E : Type} [Field E] [CMType E] [WeilData E] {F : Type} [V : SemilocalField F] {S : Set (FinPlace E)} {π : 𝔸f E →+* F} (h : ReadsAt S π) : HasIntegralConductor h.ψ -- L16
theorem mixedTerm_localDatum {E : Type} [Field E] [CMType E] [WeilData E] {n n' r r' : Type} [Fintype n] [Fintype n'] [Fintype r] [Fintype r'] {s : n → ℤˣ} {s' : n' → ℤˣ} {t : r → ℤˣ} {t' : r' → ℤˣ} {W : Space E n s} {W' : Space E n' s'} {V' : Space E r' t'} {F : Type} [V : SemilocalField F] {S : Set (FinPlace E)} {π : 𝔸f E →+* F} {p : Type} {T : Space E r t} [Fintype p] (h : ReadsAt S π) {D : (W'.hom V').Splitting (W.hom T) p} {u : GL p (𝔸 E)} (hu : D.IsAdapte... -- L18
theorem ReadsAt.sourceTerm_localDatum {E : Type} [Field E] [CMType E] [WeilData E] {n a b m : Type} [Fintype n] [Fintype a] [Fintype b] [Fintype m] {s : n → ℤˣ} {t : a → ℤˣ} {r : m → ℤˣ} {X : Space E m r} {W₁ : Space E n s} (D : X.Splitting W₁ b) (V : Space E a t) {F : Type} [SemilocalField F] {S : Set (FinPlace E)} {π : 𝔸f E →+* F} (h : ReadsAt S π) [IsBaseAdapted D] {G : Matrix a (b ⊕ n) F → ℂ} {Φ : Matrix a m F → ℂ} {U : Set (Matrix a m F)} (k : Φ ∈ schwartz... -- L29
-- ... (+5 additional declarations in src/Lib/Weil/MixedModel/EquivariantCoefficients.lean)
```

### `Lib.Weil.MixedModel.NameModulus` (`src/Lib/Weil/MixedModel/NameModulus.lean`)
- **Imports (2):** `Lib.General.Algebra.LatticeComplement`, `Lib.Weil.Construction.Projections`
- **Declarations:** `32` theorems/lemmas, `12` definitions/inductives (`51` reachable kernel constants)
```lean
def Space.heisenbergComb.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (S : Set (FinPlace E)) : ((n → 𝔸f E) →₀ ℂ) →ₗ[ℂ] 𝒮 V →L[ℂ] 𝒮 V -- L8
def Space.name.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) (S : Set (FinPlace E)) : ((n → 𝔸f E) → ℂ) →ₗ[ℂ] 𝒮 V →L[ℂ] 𝒮 V -- L9
inductive Modulus.{u_1} (E : Type u_1) [Field E] [NumberField E] [NumberField.IsCMField E] : Type u_1 -- L36
def Modulus.ideal.{u_1} {E : Type u_1} [Field E] [NumberField E] [NumberField.IsCMField E] (self : Modulus E) : Ideal (NumberField.RingOfIntegers E) -- L37
theorem Space.integrated_name.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {S : Set (FinPlace E)} (V : Space E n s) {Ψ : (n → 𝔸f E) → ℂ} (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E s))) (f : 𝒮 V) : (V.integrated v) (((V.name S) Ψ) f) = ((V.name S) Ψ) ((V.integrated v) f) -- L11
theorem Space.name_projOn.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {S : Set (FinPlace E)} (V : Space E n s) {Ψ : (n → 𝔸f E) → ℂ} (f : 𝒮 V) : ((V.name S) Ψ) ((V.projOn S) f) = ((V.name S) Ψ) f -- L12
theorem Space.smul_name.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {S : Set (FinPlace E)} (V : Space E n s) {Ψ : (n → 𝔸f E) → ℂ} (c : ℂ) (f : 𝒮 V) : c • ((V.name S) Ψ) f = ((V.name S) (c • Ψ)) f -- L13
theorem Space.projOn_name_vacElem.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {S : Set (FinPlace E)} (V : Space E n s) {Ψ : (n → 𝔸f E) → ℂ} {T : Set (FinPlace E)} (hT : Disjoint S.conjClosure T) : (V.projOn T) (((V.name S) Ψ) V.vacElem) = ((V.name S) Ψ) V.vacElem -- L14
-- ... (+36 additional declarations in src/Lib/Weil/MixedModel/NameModulus.lean)
```

### `Lib.Weil.MixedModel.NameWeilAction` (`src/Lib/Weil/MixedModel/NameWeilAction.lean`)
- **Imports (2):** `Lib.Weil.Fock.EntireTheta`, `Lib.Weil.MixedModel.NameModulus`
- **Declarations:** `30` theorems/lemmas, `8` definitions/inductives (`41` reachable kernel constants)
```lean
def Space.finitePart.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} (V : Space E n s) : Submodule ℂ (𝒮 V) -- L8
inductive Std.{u_1, u_2, u_3} (E : Type u_3) [Field E] [CMType E] [WeilData E] {n : Type u_1} [Fintype n] {n₁ : Type u_2} [Fintype n₁] (σ : ℂ →+* ℂ) (s₁ : n₁ → ℤˣ) (s : n → ℤˣ) : Type (max (max u_1 u_2) u_3) -- L48
def Std.φ.{u_1, u_2, u_3} {E : Type u_3} [Field E] [CMType E] [WeilData E] {n : Type u_1} [Fintype n] {n₁ : Type u_2} [Fintype n₁] {σ : ℂ →+* ℂ} {s₁ : n₁ → ℤˣ} {s : n → ℤˣ} (self : Std E σ s₁ s) : (n → 𝔸 E) ≃ₜ+ (n₁ → 𝔸 E) -- L49
def Std.realEquiv.{u_1, u_2, u_3} {E : Type u_3} [Field E] [CMType E] [WeilData E] {n : Type u_1} [Fintype n] {n₁ : Type u_2} [Fintype n₁] {σ : ℂ →+* ℂ} {s₁ : n₁ → ℤˣ} {s : n → ℤˣ} (self : Std E σ s₁ s) : (NumberField.InfinitePlace E × n → ℂ) ≃ₜ+ (NumberField.InfinitePlace E × n₁ → ℂ) -- L50
theorem Space.vacElem_mem_finitePart.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} : V.vacElem ∈ V.finitePart -- L9
theorem Space.finHeisOp_mem_finitePart.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} {f : 𝒮 V} (x : n → 𝔸f E) : f ∈ V.finitePart → (V.finHeisOp x) f ∈ V.finitePart -- L10
theorem Space.rho_finVec_mem_finitePart.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} {f : 𝒮 V} (x : n → 𝔸f E) : f ∈ V.finitePart → (V.ϱ (finVec x)) f ∈ V.finitePart -- L14
theorem Space.projReal_of_mem_finitePart.{u_1, u_2} {E : Type u_1} [Field E] [CMType E] [WeilData E] {n : Type u_2} [Fintype n] {s : n → ℤˣ} {V : Space E n s} {f : 𝒮 V} : f ∈ V.finitePart → V.projReal f = f -- L15
-- ... (+30 additional declarations in src/Lib/Weil/MixedModel/NameWeilAction.lean)
```

### `Lib.Weil.MixedModel.RapidSections` (`src/Lib/Weil/MixedModel/RapidSections.lean`)
- **Imports (2):** `Lib.General.LinearAlgebra.SmoothMatrices`, `Lib.Weil.Fock.MixedFockModel`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`4` reachable kernel constants)
```lean
theorem MixedModel.exists_section {ι ι' : Type} [Fintype ι] [Fintype ι'] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {p : Type} [Fintype p] (h : MixedModel ε' ε p) {τ : (p → ℂ) → ℂ} (hτ : ContDiff ℝ (↑⊤) τ) (hc : HasCompactSupport τ) {u : (p → ℂ) → ↥(USign ε)} (hu : ContDiff ℝ ↑⊤ fun x ↦ ↑↑(u x)) {ξ : fockSpace ε} (hξ : IsRapidDatum ξ) : ∃ Φ, IsRapidDatum Φ ∧ ∀ (x : p → ℂ), (h.slice x) Φ = τ x • (realWeil (u x)) ξ -- L4
```

### `Lib.Weil.Periods.BesselIntegral` (`src/Lib/Weil/Periods/BesselIntegral.lean`)
- **Imports (2):** `Lib.Weil.CompactLift.BranchingPeriod`, `Lib.Weil.Periods.DegreeOfT`
- **Declarations:** `6` theorems/lemmas, `6` definitions/inductives (`15` reachable kernel constants)
```lean
def Space.homAtPoint {E ι ι' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} (V : Space E ι ε) (V' : Space E ι' ε') : Matrix ι' ι (𝔸 E) →+ ι' × ι → 𝔸 E -- L6
def Space.homBicharacter {E ι ι' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} (V : Space E ι ε) (V' : Space E ι' ε') [A : WeilData E] (x y : Matrix ι' ι (𝔸 E)) : ℂ -- L8
def Space.twistedPairWeil {E ι ι' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} [A : WeilData E] (a : (n : Type) → [Fintype n] → AutChar E) : G E ε × G E ε' →* 𝒮 (V.hom V') →L[ℂ] 𝒮 (V.hom V') -- L9
def Space.homHeisOp {E ι ι' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} [A : WeilData E] (x : Matrix ι' ι (𝔸 E)) : 𝒮 (V.hom V') →L[ℂ] 𝒮 (V.hom V') -- L12
theorem Space.homBicharacter_eq {E ι ι' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} [A : WeilData E] (x y : Matrix ι' ι (𝔸 E)) : V.homBicharacter V' x y = ↑((stdAddChar E) (toAdele (WeilData.j / 2) * (V.formAdjoint V' y * x).trace)) -- L10
theorem Space.finCoord_homAtPoint {E ι ι' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} [A : WeilData E] (x : Matrix ι' ι (𝔸 E)) : finCoord ((V.homAtPoint V') x) = matToVec (↑WeilData.α⁻¹ • (↑V'.xFin⁻¹ * x.map Prod.snd * ↑V.xFin)) -- L11
theorem Grading.isCocompact_ratBessel {E ι X : Type} [Field E] [CMType E] [Fintype ι] [Fintype X] {s : ℕ} {ε : ι → ℤˣ} {N : E} {V : Space E ι ε} (Y : Grading V N X s) : (Y.ratBessel.subgroupOf Y.besselGroup).Cocpt -- L18
theorem Grading.exists_eichlerMap {E ι X : Type} [Field E] [CMType E] [Fintype ι] [Fintype X] {s : ℕ} {ε : ι → ℤˣ} {N : E} {V : Space E ι ε} (Y : Grading V N X s) (x y : ι → 𝔸 E) (k : ℤ) (h : ∀ (p : ι), Y.gradeOf p ≤ max 0 k → x p = 0 := by grind) (h' : ∀ (q : ι), Y.gradeOf q ≠ -k → y q = 0 := by grind) : have J := V.J.map ⇑toAdele; ∃ u ∈ Y.unipotent, V.ratCoordMatrix u = eichlerMap J x y (toAdele 2⁻¹ * star y ⬝ᵥ J.mulVec y) -- L24
-- ... (+4 additional declarations in src/Lib/Weil/Periods/BesselIntegral.lean)
```

### `Lib.Weil.Periods.DegreeOfT` (`src/Lib/Weil/Periods/DegreeOfT.lean`)
- **Imports (1):** `Lib.Weil.Periods.FiniteBesselGroup`
- **Declarations:** `2` theorems/lemmas, `1` definitions/inductives (`3` reachable kernel constants)
```lean
def ideleLogVal.{u_1} {E : Type u_1} [Field E] [NumberField E] (x : (𝔸f E)ˣ) (w : IsDedekindDomain.HeightOneSpectrum (NumberField.RingOfIntegers E)) : ℤ -- L2
theorem Grading.hasDegreeGe_neg_one_stringMap {E ι ι' X X' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {s : ℕ} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {N : E} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) {Y' : Grading V' N X' (s - 1)} : HasDegreeGe Y'.gradeOf Y.gradeOf (-1) (Y.stringMap Y') -- L7
theorem Grading.hasDegreeGe_zero_mul_stringMap_mul_sub {E ι ι' X X' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] [Fintype X] [Fintype X'] {s : ℕ} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {N : E} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) {Y' : Grading V' N X' (s - 1)} {g : G E ε} {δ : G E ε'} : g ∈ Y.besselGroup → δ ∈ Y'.besselGroup → HasDegreeGe Y'.gradeOf Y.gradeOf 0 (V'.ratCoordMatrix δ * (Y.stringMap Y' * V.ratCoordMatrix g) - Y.stringMap Y') -- L8
```

### `Lib.Weil.Periods.FiniteBesselGroup` (`src/Lib/Weil/Periods/FiniteBesselGroup.lean`)
- **Imports (2):** `Lib.Adelic.Unitary.SpaceBasic`, `Lib.General.NumberTheory.UpsilonValues`
- **Declarations:** `34` theorems/lemmas, `23` definitions/inductives (`66` reachable kernel constants)
```lean
def gradedBlocks.{u_2, u_3, u_4, u_5, u_6} {R : Type u_2} {X : Type u_3} {X' : Type u_4} {ι : Type u_5} {ι' : Type u_6} {s s' : ℕ} [CommRing R] (e' : X' ⊕ Fin s' ≃ ι') (e : X ⊕ Fin s ≃ ι) (A : Matrix X' X R) (B : Matrix (Fin s') (Fin s) R) : Matrix ι' ι R -- L7
def gradedGram.{u_2, u_3, u_4} {R : Type u_2} {X : Type u_3} {ι : Type u_4} {s : ℕ} [CommRing R] (e : X ⊕ Fin s ≃ ι) (N : R) : Matrix ι ι R -- L8
def Space.ratCoordMatrix.{u_1, u_2} {ι : Type u_2} {E : Type u_1} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} (V : Space E ι ε) : G E ε →* Matrix ι ι (𝔸 E) -- L10
inductive Grading.{u_1, u_2, u_3} {ι : Type u_2} {E : Type u_1} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} (V : Space E ι ε) (N : E) (X : Type u_3) (s : ℕ) : Type (max (max u_1 u_2) u_3) -- L11
theorem Grading.gram_eq.{u_1, u_2, u_3} {ι : Type u_2} {E : Type u_1} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {V : Space E ι ε} {N : E} {X : Type u_3} {s : ℕ} (self : Grading V N X s) : V.J = gradedGram self.indexEquiv N -- L13
theorem Grading.gradeOf_inl.{u_1, u_2, u_3} {X : Type u_3} {ι : Type u_2} {s : ℕ} {E : Type u_1} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {N : E} {V : Space E ι ε} (a : X) (Y : Grading V N X s) : Y.gradeOf (Y.indexEquiv (Sum.inl a)) = 0 -- L20
theorem Grading.gradeOf_inr.{u_1, u_2, u_3} {X : Type u_3} {ι : Type u_2} {s : ℕ} {E : Type u_1} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {N : E} {V : Space E ι ε} (a : Fin s) (Y : Grading V N X s) : Y.gradeOf (Y.indexEquiv (Sum.inr a)) = ↑s - 1 - 2 * ↑↑a -- L22
theorem Grading.ratCoordMatrix_inclX.{u_1, u_2, u_3} {X : Type u_2} {ι : Type u_3} {s : ℕ} {E : Type u_1} [Field E] [CMType E] [Fintype ι] [Fintype X] {ε : ι → ℤˣ} {N : E} {V : Space E ι ε} (Y : Grading V N X s) (h : G E 1) : V.ratCoordMatrix (Y.inclX h) = gradedBlocks Y.indexEquiv Y.indexEquiv h.mat 1 -- L25
-- ... (+49 additional declarations in src/Lib/Weil/Periods/FiniteBesselGroup.lean)
```

### `Lib.Weil.Periods.UnfoldingStep` (`src/Lib/Weil/Periods/UnfoldingStep.lean`)
- **Imports (1):** `Lib.Weil.DualPair.TwoEdgesOnePair`
- **Declarations:** `15` theorems/lemmas, `5` definitions/inductives (`36` reachable kernel constants)
```lean
def Grading.Survives {E ι ι' X X' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {s : ℕ} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {N : E} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) (Y' : Grading V' N X' (s - 1)) [WeilData E] (D : ι' → ℤ) (w : Matrix ι' ι (𝔸 E)) : Prop -- L12
def Space.ratParabolic {E ι' : Type} [Field E] [CMType E] [Fintype ι'] {ε' : ι' → ℤˣ} (d : ι' → ℤ) (V : Space E ι' ε') : Subgroup (G E ε') -- L80
def Grading.constTerm {E ι ι' X : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {s : ℕ} {N : E} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) (d : ι' → ℤ) [WeilData E] (f : 𝒮 (V.hom V')) (w : Matrix ι' ι (𝔸 E)) : ℂ -- L82
def Grading.constTermAtT {E ι ι' X X' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {s s' : ℕ} {N : E} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) (Y' : Grading V' N X' s') [WeilData E] (α : (n : Type) → [Fintype n] → AutChar E) (f : 𝒮 (V.hom V')) (g : G E ε) (h : G E ε') : ℂ -- L83
theorem Grading.exists_gradeOf_succ_isUnit_stringMap {E ι ι' X X' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] [Fintype X'] {s : ℕ} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {N : E} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) (Y' : Grading V' N X' (s - 1)) (k : ι') : (if (Y'.indexEquiv.symm k).isRight = true then 0 else 1) ≤ Y'.gradeOf k → ∃ a, Y.gradeOf a = Y'.gradeOf k + 1 ∧ IsUnit (Y.stringMap Y' k a) ∧ ∀ {w : Matrix ι' ι (𝔸 E)}, Y.AgreesWithT Y'... -- L31
theorem Grading.agreesWithT_mul_iff {E ι ι' X X' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] [Fintype X] [Fintype X'] {s : ℕ} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {N : E} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) (Y' : Grading V' N X' (s - 1)) {w : Matrix ι' ι (𝔸 E)} {γ : G E ε} (hγ : γ ∈ Y.besselGroup) (hw : Y.AgreesWithT Y' w) (δ : G E ε') : Y.AgreesWithT Y' (V'.ratCoordMatrix δ * (w * V.ratCoordMatrix γ)) ↔ δ ∈ Y'.besselGroup -- L35
theorem Grading.hasDegreeGe_of_survives {E ι ι' X X' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] [Fintype X] [Fintype X'] {s : ℕ} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {N : E} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) (Y' : Grading V' N X' (s - 1)) [WeilData E] {w : Matrix ι' ι (𝔸 E)} (hw : Y.AgreesWithT Y' w) (H : Y.Survives Y' Y'.gradeOf w) : HasDegreeGe Y'.gradeOf Y.gradeOf 0 (w - Y.stringMap Y') -- L42
theorem Grading.exists_agreesWithT {E ι ι' X X' : Type} [Field E] [CMType E] [Fintype ι] [Fintype ι'] [Fintype X] [Fintype X'] {s : ℕ} {ε : ι → ℤˣ} {ε' : ι' → ℤˣ} {N : E} {V : Space E ι ε} {V' : Space E ι' ε'} (Y : Grading V N X s) (Y' : Grading V' N X' (s - 1)) [WeilData E] (w : Matrix ι' ι (𝔸 E)) : w ∈ ratMatrices E ι' ι → Y.Survives Y' 0 w → ∃ δ ∈ V'.Γ, Y.AgreesWithT Y' (V'.ratCoordMatrix δ * w) -- L47
-- ... (+12 additional declarations in src/Lib/Weil/Periods/UnfoldingStep.lean)
```

### `Lib.Weil.Unramified.HeckeGL` (`src/Lib/Weil/Unramified/HeckeGL.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.Adelic.Unitary.CongruenceLevel`
- **Declarations:** `24` theorems/lemmas, `4` definitions/inductives (`37` reachable kernel constants)
```lean
def localCongruence.{u_1, u_4} (n : Type u_1) {E : Type u_4} [Fintype n] [Field E] [NumberField E] (w : FinPlace E) (m : ℕ) : Subgroup (GL n (LocField w)) -- L11
def residueOrZero.{u_4} {E : Type u_4} [Field E] [NumberField E] {w : FinPlace E} (x : LocField w) : ResField w -- L19
def residueKer.{u_1, u_4, u_5} {n : Type u_1} {E : Type u_4} [Fintype n] [Field E] [NumberField E] {w : FinPlace E} {m : Type u_5} (z : Matrix m n (LocField w)) : Submodule (ResField w) (n → ResField w) -- L20
def basicCosetRep.{u_1, u_4} {n : Type u_1} {E : Type u_4} [Fintype n] [Field E] [NumberField E] {w : FinPlace E} (U : Submodule (ResField w) (n → ResField w)) : GL n (LocField w) -- L33
theorem residueOrZero.fun_cases_unfolding.{u_4} {E : Type u_4} [Field E] [NumberField E] {w : FinPlace E} (x : LocField w) (motive : ResField w → Prop) (case1 : ∀ (h : Valued.v x ≤ 1), motive ((IsLocalRing.residue ↥(LocInt w)) ⟨x, h⟩)) (case2 : ¬Valued.v x ≤ 1 → motive 0) : motive (residueOrZero x)
theorem mem_localCongruence_zero.{u_1, u_4} {n : Type u_1} {E : Type u_4} [Fintype n] [Field E] [NumberField E] {w : FinPlace E} {g : GL n (LocField w)} : g ∈ localCongruence n w 0 ↔ ∃ (h : g ∈ intGL n Valued.v.integer), reduceGL ⟨g, h⟩ = 1 -- L14
theorem eventually_localCongruence_subset.{u_1, u_4} {n : Type u_1} {E : Type u_4} [Fintype n] [Field E] [NumberField E] {w : FinPlace E} {s : Set (GL n (LocField w))} : s ∈ nhds 1 → ∀ᶠ (m : ℕ) in Filter.atTop, ↑(localCongruence n w m) ⊆ s -- L16
theorem pow_pow_mem_localCongruence.{u_1, u_4} {n : Type u_1} {E : Type u_4} [Fintype n] [Field E] [NumberField E] {w : FinPlace E} {g : GL n (LocField w)} {q : ℕ} (hq : ↑q ∈ w.asIdeal) (h : g ∈ localCongruence n w 0) (k : ℕ) : g ^ q ^ k ∈ localCongruence n w k -- L17
-- ... (+20 additional declarations in src/Lib/Weil/Unramified/HeckeGL.lean)
```

### `Lib.Weil.Unramified.SphericalHecke` (`src/Lib/Weil/Unramified/SphericalHecke.lean`)
- **Imports (2):** `Lib.General.LinearAlgebra.CommonEigenvectors`, `Lib.Weil.Unramified.HeckeGL`
- **Declarations:** `24` theorems/lemmas, `15` definitions/inductives (`43` reachable kernel constants)
```lean
def maxCompactAt.{u_1, u_5} (n : Type u_1) {E : Type u_5} [Fintype n] [Field E] [NumberField E] [NumberField.IsCMField E] (w : FinPlace E) : Subgroup (Gf E n) -- L8
def heckeSplit.{u_1, u_2, u_3, u_5} {n : Type u_1} {A : Type u_2} {W : Type u_3} {E : Type u_5} [Fintype n] [Field E] [NumberField E] [NumberField.IsCMField E] [CommRing A] [AddCommGroup W] [_root_.Module A W] {w : FinPlace E} (π : Representation A (Gf E n) W) (hw : w.IsSplit) (j : ℕ) : Module.End A W -- L9
def sphericalAt.{u_1, u_2, u_3, u_5} {n : Type u_1} {A : Type u_2} {W : Type u_3} {E : Type u_5} [Fintype n] [Field E] [NumberField E] [NumberField.IsCMField E] [CommRing A] [AddCommGroup W] [_root_.Module A W] (π : Representation A (Gf E n) W) (w : FinPlace E) : Submodule A W -- L10
def Weight (E : Type) [Field E] : Type -- L28
theorem FinPlace.IsSplit.star.{u_5} {E : Type u_5} [Field E] [NumberField E] [NumberField.IsCMField E] {w : FinPlace E} : w.IsSplit → (star w).IsSplit -- L12
theorem Gf.supportedOn_star.{u_1, u_5} {n : Type u_1} {E : Type u_5} [Fintype n] [Field E] [NumberField E] [NumberField.IsCMField E] {w : FinPlace E} : Gf.supportedOn n {star w} = Gf.supportedOn n {w} -- L13
theorem levelSpace_le_sphericalAt.{u_1, u_2, u_3, u_5} {n : Type u_1} {A : Type u_2} {W : Type u_3} {E : Type u_5} [Fintype n] [Field E] [NumberField E] [NumberField.IsCMField E] [CommRing A] [AddCommGroup W] [_root_.Module A W] {w : FinPlace E} {π : Representation A (Gf E n) W} {S : Finset (FinPlace E)} : w ∉ S → star w ∉ S → levelSpace π (Kf E n ⊓ Gf.trivialOn n ↑S) ≤ sphericalAt π w -- L14
theorem mem_sphericalAt_iff.{u_1, u_2, u_3, u_5} {n : Type u_1} {A : Type u_2} {W : Type u_3} {E : Type u_5} [Fintype n] [Field E] [NumberField E] [NumberField.IsCMField E] [CommRing A] [AddCommGroup W] [_root_.Module A W] {w : FinPlace E} {π : Representation A (Gf E n) W} {v : W} (hw : w.IsSplit) : v ∈ sphericalAt π w ↔ v ∈ levelSpace (MonoidHom.comp π (atSplit hw)) (Kw n w) -- L15
-- ... (+31 additional declarations in src/Lib/Weil/Unramified/SphericalHecke.lean)
```

### `Lib.Weil.Unramified.UniformiserScalar` (`src/Lib/Weil/Unramified/UniformiserScalar.lean`)
- **Imports (1):** `Lib.ClassField.HeckeL.AutCharLFunction`
- **Declarations:** `0` theorems/lemmas, `1` definitions/inductives (`1` reachable kernel constants)
```lean
def AutChar.frobValue.{u_1} {E : Type} [Field E] [CMType E] [WeilData E] (a : AutChar E) (n : Type u_1) [Fintype n] (w : FinPlace E) : ℂ -- L2
```

## Main

### `Main` (`src/Main.lean`)
- **Imports (1):** `New.Main`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`5` reachable kernel constants)
```lean
theorem riemannHypothesis : RiemannHypothesis -- L4
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine -- L6
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf -- L8
theorem LFunction_eq_zero_re : DirichletLZerosOnLine -- L10
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine -- L12
```

## New.Columns

### `New.Columns.ChainValuation` (`src/New/Columns/ChainValuation.lean`)
- **Imports (2):** `New.Rows.MemberKernels`, `New.Trace.GoodIdempotent`
- **Declarations:** `44` theorems/lemmas, `13` definitions/inductives (`75` reachable kernel constants)
```lean
def Data.IsMarked.markOperator {P : Parameters} {D : Data P} {p : ℕ} [hq : Fact (Nat.Prime p)] [PadicPlace p] {Λ : Finset (FinPlace D.E)} (h : Data.IsMarked Λ) (l : ↥Λ) : Module.End (↥embValRing) (SubmoduleElem D.Column) -- L58
def Data.jetExponent {P : Parameters} {D : Data P} (p j : ℕ) (ev : Finset D.Φ) : ℝ -- L59
def detKernel {E : Type} (n : Type) [Field E] [CMType E] [WeilData E] [Fintype n] (α : AutChar E) (c : NumberField.InfinitePlace E → ℕ) (𝔪 : Modulus E) (Ψ : Matrix n n 𝔪.ResRing → ℂ) : Gf E n → ℂ -- L132
def detPeriod {E : Type} (n : Type) [Field E] [CMType E] [WeilData E] [Fintype n] (α : AutChar E) (c : NumberField.InfinitePlace E → ℕ) (𝔪 : Modulus E) (ψ : (w : FinPlace E) → MulChar (ResField w) ℂ) : ℂ -- L133
theorem Data.IsServed.m_dvd_orderOf {P : Parameters} {D : Data P} {p : ℕ} [hq : Fact (Nat.Prime p)] (h : D.IsServed p) : D.m ∣ orderOf (D.placeOfInt (-↑p)) -- L8
theorem Data.le_loss {P : Parameters} (D' : Data P) (p : ℕ) : ↑D'.f * D'.logB ^ 2 * (↑D'.a / ↑p) ≤ D'.loss p -- L16
theorem Data.p_mem_inducedPlace {P : Parameters} (D' : Data P) {p : ℕ} [hq : Fact (Nat.Prime p)] [PadicPlace p] (σ : D'.Φ) : ↑p ∈ (Data.inducedPlace σ).asIdeal -- L21
theorem Data.inducedPlace_neg_pow_mul_of_odd {P : Parameters} (D' : Data P) {e p : ℕ} [hq : Fact (Nat.Prime p)] [PadicPlace p] (h : (chiK P.d) ↑p = -1) (he : Odd e) (σ : D'.Φ) : Data.inducedPlace (D'.placeOfInt (-↑p ^ e) * σ) = star (Data.inducedPlace σ) -- L27
-- ... (+49 additional declarations in src/New/Columns/ChainValuation.lean)
```

### `New.Columns.ColumnDefs` (`src/New/Columns/ColumnDefs.lean`)
- **Imports (5):** `Lib.Shimura.IntegralModel.NeatLevel`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`, `New.Curve.ConjugatesOfJets`, `New.Seesaw.IndexTypes`, `New.Seesaw.NamesAtSplitLevel`
- **Declarations:** `23` theorems/lemmas, `20` definitions/inductives (`56` reachable kernel constants)
```lean
def Data.TameChar.pow {P : Parameters} {D : Data P} (ϑ : D.TameChar) (n : ℕ) : D.TameChar -- L9
inductive Data.MFoldTwist {P : Parameters} (D : Data P) : Type -- L10
def Data.MFoldTwist.toTwist {P : Parameters} {D : Data P} (self : D.MFoldTwist) : D.Twist -- L10
def Data.chainChar {P : Parameters} (D : Data P) (ϑ : D.TameChar) (j : ℕ) : AutChar D.E -- L11
theorem Data.finite_pair {P : Parameters} {D : Data P} : Finite D.Pair -- L8
theorem Data.summable_localAsk {P : Parameters} (D : Data P) {p : ℕ} [Fact (Nat.Prime p)] (h : (chiK P.d) ↑p ≠ 1) (y : ℝ) (σ : D.Φ) : Summable fun e ↦ if 0 < e ∧ (Odd e ∨ p = P.d) then (y / ↑p ^ e - D.nominalWeight (D.placeOfInt (-↑p ^ e) * σ))⁺ else 0 -- L27
theorem Data.exists_isFrobPacking {P : Parameters} (D : Data P) {p : ℕ} {n : D.Φ → ℕ} (hn : ∀ (σ : D.Φ), D.nominalWeight σ ≤ ↑(n σ) ∧ ↑(n σ) ≤ D.nominalWeight σ + D.x ^ 42) (hp : Nat.Prime p) (h : (chiK P.d) ↑p ≠ 1) : ∃ i y, IsFrobPacking p n i y ∧ have L := D.forcedPart p + ∑ s, ↑(padicValNat p (D.depthLossInt (n s))); (chiK P.d) ↑p = -1 ∧ i = 1 ∧ ∑ s, (↑(padicValNat p (n s).factorial) - ↑(y s)) ≤ L ∨ ∑ s, ((1 / (↑p - 1) - nonsplitWeight P.d p) * ↑(n s) + ↑D.b... -- L31
theorem exists_hasLargeSplit_of_pairs {P : Parameters} {s p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p] (l : (chiK P.d) ↑p ≠ 1) {N : (NumberField.InfinitePlace (P.E s) × Unit →₀ ℕ) → NNReal} {Θ : MvPowerSeries (NumberField.InfinitePlace (P.E s) × Unit) ℂ_[p]} {i y : P.Φ s → ℕ} {n : P.Φ s × Unit →₀ ℕ} (A : IsFrobPacking p (fun σ ↦ n (σ, ())) i y) (h0 : IsCarriedBy N 1 Θ) (h1 : MvPowerSeries.constantCoeff Θ = 1) (r : IsCarriedBy N 5 Θ⁻¹) (H : Θ ∈ P.thetaProduct... -- L86
-- ... (+35 additional declarations in src/New/Columns/ColumnDefs.lean)
```

### `New.Columns.SizeEstimates` (`src/New/Columns/SizeEstimates.lean`)
- **Imports (2):** `New.Columns.ColumnDefs`, `New.Filling.BoxPartition`
- **Declarations:** `8` theorems/lemmas, `3` definitions/inductives (`19` reachable kernel constants)
```lean
def Data.heightPerRow {P : Parameters} (D : Data P) : ℝ -- L31
def Data.nonsplitPrimes {P : Parameters} (D : Data P) : Finset ℕ -- L32
def Data.allowedLoss {P : Parameters} (D : Data P) (p : ℕ) : ℝ -- L69
theorem Space.card_classes_le {E : Type} [Field E] [CMType E] {N : ℕ} [NeZero N] (h : ↑N ∈ differentIdeal ℤ (NumberField.RingOfIntegers E)) {n : Type} [Fintype n] : Nat.card (StdClasses (Kf E n)) ≤ (1 + 2 * Space.shortBasisConst E n N ^ 3) ^ (4 * numInfPlaces E * Fintype.card n ^ 2) -- L5
theorem Data.primeSum_eq_sum_localAsk {P : Parameters} (D : Data P) {U : ℕ} (hU : ⌈D.x₁⌉₊ ≤ U) {y : ℝ} (σ : D.Φ) (hy : y ≤ ↑D.a) : D.primeSum y σ = ∑ p ∈ Finset.range U with Nat.Prime p, 2 * D.localAsk p y σ * Real.log ↑p -- L33
theorem Data.diagramWeight_le_by_index {P : Parameters} (D : Data P) {j : ℕ} (hj : j < D.m) (τ : D.Φ) (i : ℕ) : (diagramWeight (rankAt fun x ↦ D.X (j + 1)) D.κ) (τ, i) ≤ (if i = 0 then D.κ τ 1 else if i < D.k then D.w 0 τ else 0) + ((if i = 0 then D.b₁ + D.b₂ else 0) + D.h₂ ^ 2) -- L44
theorem Data.norm_map_star_piG_sq {P : Parameters} (D : Data P) (σ : ℂ ≃+* ℂ) : ‖σ (star ↑↑D.piG)‖ ^ 2 = ↑D.gProd -- L49
theorem Data.jetSize_le_add {P : Parameters} (D : Data P) {l r e : ℕ} (h : l ≤ r + e) : D.jetSize l ≤ D.jetSize r + (Real.log (↑(r + e) + 1) - Real.log (P.bigOmega D.s / ↑D.gProd)) * ↑e -- L51
-- ... (+3 additional declarations in src/New/Columns/SizeEstimates.lean)
```

### `New.Columns.TwistedHeckeType` (`src/New/Columns/TwistedHeckeType.lean`)
- **Imports (2):** `New.Seesaw.LiftCharacters`, `New.TwistedHecke.ElementaryDivisors`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`9` reachable kernel constants)
```lean
theorem Data.norm_detCharAt_diagN_le {P : Parameters} (D : Data P) (ϑ : D.TameChar) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] {i : ℕ} (hi : i ≤ 2 * D.m) (k j : ℕ) (S : Finset (FinPlace D.E)) : ‖ιₚ ↑((IsSplitLevel.detCharAt (AutChar.baseChange (D.chainChar ϑ i)) k) (IsSplitLevel.diagN (D.InitIndex j) S))‖ ≤ ↑D.N ^ (2 * ↑D.f * D.b) -- L7
theorem Data.name_lastColDatum_mem_raises {P : Parameters} (D : Data P) (ϑ : D.TameChar) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (x : Data.Translations) {j : ℕ} (hj : j < D.m) : (IsSplitLevel.name (IsSplitLevel.lastColDatum IsSplitLevel.lastBasisVector)) (Data.translateDatum x j) ∈ (Data.liftKernel ϑ j).raises 1 1 (↑D.N ^ (↑D.f * D.b)) -- L16
theorem Data.chain₂_pairTranslates_eq_smul_chain {P : Parameters} (D : Data P) [PadicPlace D.N] (ϑ : D.TameChar) (l : IsSplitLevel D.nonInducedPlaces D.N := ⋯) : ∃ t, ‖ιₚ t‖ ≤ ↑D.N ^ (2 * ↑D.m * ↑D.f * D.b) ∧ ∀ (v : (x : ℕ) → ↥(Data.homX x).finitePart), ∀ φ ∈ D.ramifiedColumns, (chain₂ (Data.liftKernel ϑ) (Data.pairTranslates fun x ↦ ((Data.homX x).projOnFinPart ↑D.piPlaces) (v x)) (D.ϱ + 1)) ↑φ = t • (chain (Data.liftKernel ϑ) (fun j ↦ ((Data.liftKernel ϑ j).ω... -- L45
theorem Data.gaugeLe_Bmu_at_N {P : Parameters} (D : Data P) [PadicPlace D.N] (l : IsSplitLevel D.nonInducedPlaces D.N := ⋯) {ϑ : D.Twist} {Ψ : Data.Translations →₀ ℂ} (H : Data.IsGoodDatum ϑ Ψ) {φ : SubmoduleElem D.Column} (r : φ ∈ D.ramifiedColumns) (hφ : (IsSplitLevel.fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1)) ↑φ ∈ integralFormsAt D.Column (D.diagPointN 0)) : GaugeLe 1 (↑D.N ^ (3 * ↑D.m * ↑D.f * D.b)) ((Data.Bμ ϑ.toTameChar Ψ) φ) -- L65
theorem Columns.hasType_markOperator {P : Parameters} {p : ℕ} {D : Data P} [Fact (Nat.Prime p)] [PadicPlace p] {Λ : Finset (FinPlace D.E)} {l : FinPlace D.E} {N : ℕ} {W : ValuationSubring D.E} {ℓ : ℕ} {x y z : ℝ} {Q : D.Φ → Prop} [NeZero N] (L : Data.IsMarked Λ) (a : l ∈ Λ) (hW : W = (IsDedekindDomain.HeightOneSpectrum.valuation D.E l).valuationSubring) (T : TwistingData N ↥W ↥embValRing) (hp : ¬IsUnit ↑T.p) (e : T.p = p) (t : ZMod N ≃ Subtype Q) (hS : ∀ (σ : D... -- L86
```

## New.Core

### `New.Core.ModuleIndex` (`src/New/Core/ModuleIndex.lean`)
- **Imports (1):** `Lib.Adelic.Witt.FrameAction`
- **Declarations:** `7` theorems/lemmas, `2` definitions/inductives (`10` reachable kernel constants)
```lean
def IndexDvd.{u_1, u_2} {O : Type u_1} {V : Type u_2} [CommRing O] [AddCommGroup V] [_root_.Module O V] (M N : Submodule O V) (z : O) : Prop -- L7
def HasType.{u_1, u_2} {O : Type u_1} {V : Type u_2} [CommRing O] [AddCommGroup V] [_root_.Module O V] (p : O) (M : Submodule O V) (n : ℕ) (y : Module.End O V) (c : ℝ) : Prop -- L23
theorem IndexDvd.comap.{u_1, u_2, u_3} {O : Type u_1} {U : Type u_3} {V : Type u_2} [CommRing O] [AddCommGroup U] [_root_.Module O U] [AddCommGroup V] [_root_.Module O V] {M N : Submodule O V} {M' N' : Submodule O U} {z : O} (h : IndexDvd M N z) (f : U →ₗ[O] V) : M' ≤ Submodule.comap f M → (∀ x ∈ M', f x ∈ N → x ∈ N') → IndexDvd M' N' z -- L8
theorem IndexDvd.trans.{u_1, u_2} {O : Type u_1} {V : Type u_2} [CommRing O] [AddCommGroup V] [_root_.Module O V] {M N P : Submodule O V} {z a : O} (h : IndexDvd M N z) (g : IndexDvd N P a) : IndexDvd M P (z * a) -- L11
theorem IndexDvd.map.{u_1, u_2, u_3} {O : Type u_1} {U : Type u_3} {V : Type u_2} [CommRing O] [AddCommGroup U] [_root_.Module O U] [AddCommGroup V] [_root_.Module O V] {M N : Submodule O V} {M' N' : Submodule O U} {z : O} (h : IndexDvd M N z) (f : V →ₗ[O] U) : M' ≤ Submodule.map f M ⊔ N' → Submodule.map f N ≤ N' → IndexDvd M' N' z -- L13
theorem IndexDvd.sup.{u_1, u_2, u_3, u_4} {O : Type u_1} {U : Type u_3} {V : Type u_2} {ι : Type u_4} [CommRing O] [AddCommGroup U] [_root_.Module O U] [AddCommGroup V] [_root_.Module O V] {M : Submodule O V} {N' : Submodule O U} {z : O} {f : ι → V →ₗ[O] U} (h : ∀ (i : ι), IndexDvd M (Submodule.comap (f i) N') z) (s : Finset ι) : IndexDvd (Submodule.span O (Set.image2 (fun x ↦ ⇑(f x)) ↑s ↑M ∪ ↑N')) N' (z ^ s.card) -- L18
theorem IndexDvd.comp.{u_1, u_2} {O : Type u_2} {V : Type u_1} [CommRing O] [AddCommGroup V] [_root_.Module O V] {M N : Submodule O V} {z z' a : O} {f : V →ₗ[O] V} (e : Submodule.map f M ≤ M) : IndexDvd M (Submodule.map f M ⊔ a • M) z → IndexDvd M (N ⊔ a • M) z' → IndexDvd M (Submodule.map f N ⊔ a • M) (z * z') -- L21
theorem HasType.prod.{u_1, u_2, u_3} {O : Type u_1} {V : Type u_2} {ι : Type u_3} [CommRing O] [AddCommGroup V] [_root_.Module O V] {M : Submodule O V} {z : O} {s : ℕ} {T : ι → Module.End O V} {t : ι → ℝ} (L : List ι) : (∀ l ∈ L, HasType z M s (T l) (t l)) → HasType z M s (List.map T L).prod (List.map t L).sum -- L24
-- ... (+1 additional declarations in src/New/Core/ModuleIndex.lean)
```

## New.Curve

### `New.Curve.ConjugatesOfJets` (`src/New/Curve/ConjugatesOfJets.lean`)
- **Imports (6):** `Lib.CM.Reciprocity.SemilinearWeilLaw`, `Lib.Cohomology.Etale.TestRings`, `New.Core.ModuleIndex`, `New.Data.Weights`, `New.Rows.StackedDeterminants`, `New.Seesaw.AdmissibleComb`
- **Declarations:** `21` theorems/lemmas, `23` definitions/inductives (`54` reachable kernel constants)
```lean
def Data.localAsk {P : Parameters} (D : Data P) (p : ℕ) (y : ℝ) (σ : D.Φ) : ℝ -- L12
def Data.forcedPart {P : Parameters} (D : Data P) (p : ℕ) : ℝ -- L13
def Data.gain {P : Parameters} (D : Data P) (p : ℕ) : ℝ -- L14
def Data.IsSmallNonsplit {P : Parameters} (D : Data P) (p : ℕ) : Prop -- L15
theorem Data.κ_le {P : Parameters} (D : Data P) (τ : D.Φ) (h a : ℕ) : (if h = 1 then a else D.κ τ h) ≤ ((if h = 1 then a else 0) + if h = D.k then D.w 1 τ else 0) + D.h -- L31
theorem hasSum_live_inv_pow {d p : ℕ} [Fact (Nat.Prime d)] [Fact (Nat.Prime p)] (h : (chiK d) ↑p ≠ 1) (c : ℝ) : HasSum (fun e ↦ if 0 < e ∧ (Odd e ∨ p = d) then c / ↑p ^ e else 0) (2 / (1 - ↑((chiK d) ↑p)) * c * (1 / (↑p - 1) - nonsplitWeight d p)) -- L36
theorem exists_null_coupling_frames.{u_1, u_2, u_3} {p : ℕ} [Fact (Nat.Prime p)] {Φ : Type u_1} {n : Type u_2} [Fintype Φ] [Fintype n] (pr : ℕ → Φ → Φ) (S : Finset ℕ) (N : ℕ) (κ : Φ → ℕ → ℕ) (ev : Finset Φ) (Y : Φ → n → ℕ → ↥(valRingCp p)) (θ : ↥(valRingCp p)) : ∃ M, ‖θ‖ ^ ∑ e ∈ S, ∑ σ, couplingCount p κ N ev σ (pr e σ) e ≤ ∏ j, ‖(M j.fst ↑j.snd).det‖ ^ κ j.fst ↑j.snd ∧ ∀ {R : Type u_3} [inst : CommRing R] [CharP R p] (g : ↥(valRingCp p) →+* R), g θ = 0 → ∀ (j ... -- L46
theorem norm_schurJet_le {p : ℕ} [Fact (Nat.Prime p)] {Φ n n' : Type} [Fintype Φ] [Fintype n] [Fintype n'] {κ : Φ → ℕ → ℕ} (hκ : FitsRanks (fun x ↦ n) (fun x ↦ n') κ) {pr : ℕ → Φ → Φ} {S : Finset ℕ} {ρ ω : ℝ} {ϖ : ℂ_[p]} {θ : ↥(valRingCp p)} {Θ : MvPowerSeries (Φ × n' × n) ℂ_[p]} {ev : Finset Φ} (hϖ : ‖ϖ‖ = ↑p ^ (-ρ)) (hπ : ‖↑θ‖ = ↑p ^ ω) (g : Φ → ℕ → n' → ℕ) (hg : ∀ e ∈ S, ∀ (σ : Φ) (h : ℕ) (b : n'), σ ∈ ev ∨ h = 1 ∧ pr e σ ∈ ev → g σ 1 b ≠ 0 ∨ g (pr e σ) h b ... -- L70
-- ... (+36 additional declarations in src/New/Curve/ConjugatesOfJets.lean)
```

### `New.Curve.KatzDivisibility` (`src/New/Curve/KatzDivisibility.lean`)
- **Imports (2):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.General.Algebra.DepthBounds`
- **Declarations:** `6` theorems/lemmas, `1` definitions/inductives (`12` reachable kernel constants)
```lean
def IsIntegralOnNullCone.{u_1, u_2} {p : ℕ} [Fact (Nat.Prime p)] {Φ : Type u_1} {c : Type u_2} [Fintype Φ] [Fintype c] (pr : ℕ → Φ → Φ) (S : Finset ℕ) (ϖ : ℂ_[p]) (θ : ↥(valRingCp p)) (B : ℕ) (Θ : MvPowerSeries (Φ × c) ℂ_[p]) : Prop -- L57
theorem CMLattice.jet_theta_prod_integral.{u_1} {d : ℕ} [PrimeSevenModEight d] (C : CMLattice d) {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] {I : Type u_1} {σ : Type} [Fintype I] [Fintype σ] {c : I → σ → ℂ_[p]} {δ : ℂ} (k : ∀ (i : I) (x : σ), ‖(ιₚ ((starRingEnd ℂ) δ))⁻¹ * c i x / ↑d‖ ≤ 1) (u : δ ∈ quadInt d) (h0 : δ ≠ 0) {y : I → ℂ} (w : ∀ (i : I), δ * y i ∈ C.Λ) (Q : MvPolynomial σ ↥(Subring.comap ιₚ (valRingCp p))) : ((jet ℂ_[p]) ((MvPolynomial.map ιₚ) ((MvPo... -- L7
theorem exists_norm_eq_inv_pow_bounds {p e Q : ℕ} [h : Fact (Nat.Prime p)] (x t ε J k : ℕ) (hQ : p ^ e = Q + 1) (H : e ≠ 0 ∧ ε ≤ 1 ∧ x + 1 + Q * J = p * t + ε + Q * k := by omega) : ∃ a, ‖↑x + 1‖ = (↑p)⁻¹ ^ a ∧ (1 < a → p < x + 1) ∧ (a = 0 ∨ k ≡ ε + J [MOD p]) ∧ ∀ n ≤ p, n * (a - e) ≤ k + t -- L29
theorem norm_coeff_le_of_deriv {p e Q : ℕ} [h : Fact (Nat.Prime p)] (hp : 13 ≤ p) (he : e = 1 ∨ e = 2) (hQ : p ^ e = Q + 1) {ϖ : ℂ_[p]} (hπ : ‖ϖ ^ Q‖ ^ 2 = (↑p)⁻¹ ^ e) (ϖ0 : ϖ ≠ 0) {m n Z μ : PowerSeries ℂ_[p]} (hn : PowerSeries.derivative n ∈ seriesToCp.range) (hw : PowerSeries.derivative Z ∈ seriesToCp.range) (hn0 : (PowerSeries.coeff 0) n = 0) (R : ∀ (j : ℕ), ¬Q ∣ j → (PowerSeries.coeff (j + 1)) Z = 0) (nc : (PowerSeries.coeff (Q + 1)) Z = -(ϖ ^ Q)⁻¹) (m0 : ... -- L37
theorem coeff_subst_tangent {p : ℕ} [Fact (Nat.Prime p)] {Z : PowerSeries ℂ_[p]} {m : ℕ} (h : PowerSeries.X ^ (m + 1) ∣ Z - PowerSeries.X) (k : ℕ) (hk : k ≤ m + 1) (g : PowerSeries ℂ_[p]) : (PowerSeries.coeff k) (PowerSeries.subst Z g) = (PowerSeries.coeff k) g + (PowerSeries.coeff 1) g * (PowerSeries.coeff k) (Z - PowerSeries.X) -- L64
theorem CMLattice.exists_formal_parameter {d : ℕ} [PrimeSevenModEight d] (C : CMLattice d) {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] : ∃ e ϖ π S E, (e ≠ 0 ∧ ‖ϖ‖ = ↑p ^ (-nonsplitWeight d p) ∧ (↑p)⁻¹ ≤ ‖↑π‖ ∧ ‖↑π‖ < 1 ∧ MvPowerSeries.constantCoeff (seriesToCp S) = 0 ∧ S - S ^ p ^ e = PowerSeries.X + π • E ∧ ∃ T ∈ C.phiSeriesRing, (PowerSeries.rescale ϖ) T = ϖ • seriesToCp S) ∧ ((chiK d) ↑p ≠ 1 → 13 ≤ p → ∃ u₀ u₁ u₂ R ψ, ‖↑π‖ = ↑p ^ ((↑((chiK d) ↑p) - 1) / 2) ∧... -- L69
theorem CMLattice.katz_divisibility_limit {d : ℕ} [PrimeSevenModEight d] (C : CMLattice d) {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] (n : ℕ) : ∃ f ∈ C.phiSeriesRing, (↑p ^ (nonsplitWeight d p - 1 / (↑p - 1))) ^ n ≤ ‖↑n.factorial * (PowerSeries.coeff n) f‖ -- L171
```

## New.Data

### `New.Data.Weights` (`src/New/Data/Weights.lean`)
- **Imports (4):** `Lib.ClassField.HeckeCharacter.SplittingCharExists`, `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.Weil.Construction.FockThetaFunctions`, `New.Curve.KatzDivisibility`
- **Declarations:** `132` theorems/lemmas, `79` definitions/inductives (`309` reachable kernel constants)
```lean
def lambdaClass (d : ℕ) [Fact (Nat.Prime d)] (M ν : ℕ) : ℝ -- L9
def lambdaSum (d : ℕ) [Fact (Nat.Prime d)] (M r : ℕ) (y : ℝ) : ℝ -- L10
def logDerivMean (d : ℕ) [Fact (Nat.Prime d)] (M : ℕ) [NeZero M] (s : ℂ) : ℂ -- L11
def primeError (d : ℕ) [Fact (Nat.Prime d)] (M : ℕ) [NeZero M] (x : ℝ) : ℝ -- L12
theorem lambdaClass_nonneg_and_abs_le (d : ℕ) [Fact (Nat.Prime d)] (M ν : ℕ) : 0 ≤ lambdaClass d M ν ∧ |lambdaClass d M ν| ≤ 2 * ↑ν -- L13
theorem abs_lambdaSum_exp_le (d : ℕ) [Fact (Nat.Prime d)] (M r : ℕ) (v : ℝ) : |lambdaSum d M r (Real.exp v)| ≤ 2 * Real.exp v -- L16
theorem re_logDerivMean_one (d : ℕ) [Fact (Nat.Prime d)] : (logDerivMean d 1 1).re = -1 - chowlaSelbergConst d -- L19
theorem primeError_eq_sum {d : ℕ} [Fact (Nat.Prime d)] {M : ℕ} [NeZero M] (A : ℕ) {z : ℝ} (u : 0 < z) (h : z ≤ ↑A) : primeError d M z = ∑ ν ∈ Finset.Icc 1 A, lambdaClass d M ν * (↑A / ↑ν - ↑A / z)⁺ / ↑A - Real.log z / ↑M.totient - (logDerivMean d M 1).re -- L23
-- ... (+203 additional declarations in src/New/Data/Weights.lean)
```

## New.DiscreteSeries

### `New.DiscreteSeries.BesselExistence` (`src/New/DiscreteSeries/BesselExistence.lean`)
- **Imports (2):** `New.DiscreteSeries.RestrictionLemma`, `New.RealPlace.BesselOrthonormal`
- **Declarations:** `11` theorems/lemmas, `8` definitions/inductives (`30` reachable kernel constants)
```lean
inductive Frame (𝔰 : Shape) (ε : outParam (𝔰.BesselIndex → ℤˣ)) : Type -- L4
def Frame.toSignFrame {𝔰 : Shape} {ε : outParam (𝔰.BesselIndex → ℤˣ)} [self : Frame 𝔰 ε] : SignFrame 𝔰.J₁ ε -- L4
inductive Filling.IsBessel {𝔰 : Shape} {ε : 𝔰.BesselIndex → ℤˣ} {b : ℝ} {f : ℕ} [Frame 𝔰 ε] (B : BesselSystem 𝔰 b f) (l : HCParam ε) (kw : ℕ → ℕ) : Prop -- L6
def Shape.besselGraph (𝔰 : Shape) : Subgroup (↥𝔰.G₁ × ↥(U 1)) -- L15
theorem Frame.mem_unitary {𝔰 : Shape} {ε : outParam (𝔰.BesselIndex → ℤˣ)} [self : Frame 𝔰 ε] : ↑SignFrame.p ∈ unitary (Matrix 𝔰.BesselIndex 𝔰.BesselIndex ℂ) -- L5
theorem Shape.besselGraphChart_apply_coe (𝔰 : Shape) (q : ↥besselU × ↥(U 1)) : ↑(𝔰.besselGraphChart q) = (embedH q.2 * ↑q.1, q.2) -- L20
theorem Shape.besselGraphMeasure_finiteOnCompacts (𝔰 : Shape) : MeasureTheory.IsFiniteMeasureOnCompacts 𝔰.besselGraphMeasure -- L25
theorem Shape.besselGraphMeasure_isMulRightInvariant (𝔰 : Shape) : 𝔰.besselGraphMeasure.IsMulRightInvariant -- L26
-- ... (+11 additional declarations in src/New/DiscreteSeries/BesselExistence.lean)
```

### `New.DiscreteSeries.RestrictionLemma` (`src/New/DiscreteSeries/RestrictionLemma.lean`)
- **Imports (3):** `Lib.DiscreteSeries.FlenstedJensen.TailBounds`, `Lib.General.LinearAlgebra.FramedCoefficient`, `Lib.Weil.DualPair.ModularDataDecay`
- **Declarations:** `27` theorems/lemmas, `6` definitions/inductives (`49` reachable kernel constants)
```lean
def gapWeightedNormSq.{u_1} {n : Type u_1} [Fintype n] (w : n → ℤ) (X : Matrix n n ℂ) : ℝ -- L88
def HCParam.phase {n m : Type} [Fintype n] [Fintype m] {ε : n → ℤˣ} (l : HCParam ε) {η : m → ℤˣ} (k : HCParam η) (x : Matrix n n ℂ × Matrix m m ℂ) : ℂ -- L154
inductive IsSteep {n X : Type} [Fintype n] {ε : n → ℤˣ} (l : HCParam ε) (B : ℝ) {M : ℕ} (e : X ⊕ Fin M ≃ n) : Prop -- L155
def subOnePair {n m S : Type} [Fintype n] [Fintype m] [Group S] {ε : n → ℤˣ} {η : m → ℤˣ} (j : S →* ↥(USign ε) × ↥(USign η)) (s : S) : Matrix n n ℂ × Matrix m m ℂ -- L161
theorem exists_det_compress_eq_exp_logOneAdd.{u_1} {n : Type u_1} [Fintype n] {P Q X Y : Matrix n n ℂ} {δ c : ℝ} (hP : IsStarProjection P) (hQ : IsStarProjection Q) (hδ : δ ≤ 2⁻¹) (hX : ‖X‖ ≤ δ) (h0 : (⁅P, Q⁆ * Y).trace = 0) (h1 : ‖⁅P, X⁆ - Y‖ ≤ δ * c) (hY : ‖Y‖ ≤ c) (hD : ‖Q - P‖ ≤ c) : ∃ r, (1 + P * X).det = Complex.exp ((Q * logOneAdd X).trace - 4⁻¹ * (Y * Y).trace + r) ∧ ‖r‖ ≤ 100 * δ * c ^ 2 -- L9
theorem exists_principalMinor_eq_exp {n : Type} [Fintype n] {ε : n → ℤˣ} {h : ℝ} {l : HCParam ε} (hg : l.HasGap h) (g : ↥(USign ε)) : have X := ↑↑g - 1; ‖X‖ < 1000⁻¹ → ∃ y, l.dsCoeff ↑↑g = l.flenstedJensen 1 y ∧ ∀ (p : n → Prop) [inst : DecidablePred p], (∀ (i j : n), p i → ¬p j → l i < l j) → ∀ (k : ↥(maxCompactU ε)), have k := ↑↑↑k; ∃ r, principalMinor (k.conjTranspose * y * k) p = Complex.exp ((coordProj p * logOneAdd X).trace + ↑‖⁅coordProj p, X⁆‖ ^ 2 / 4 +... -- L31
theorem sum_norm_lie_coordProj_sq {n : Type} [Fintype n] (w : n → ℤ) (X : Matrix n n ℂ) : ∑ t ∈ Finset.Ioc (-∑ j, |w j|) (∑ j, |w j|), ‖⁅coordProj fun x ↦ t ≤ w x, X⁆‖ ^ 2 = gapWeightedNormSq w X ∧ ∑ t ∈ Finset.Ioc (-∑ j, |w j|) (∑ j, |w j|), ((coordProj fun x ↦ t ≤ w x) * X).trace = ∑ i, (↑(w i) + ↑(∑ j, |w j|)) * X i i -- L89
theorem norm_weightMinors_sq_le_exp {n : Type} [Fintype n] {ε : n → ℤˣ} (w : n → ℤ) (k : ↥(maxCompactU ε)) : ‖weightMinors w ↑↑↑k‖ ^ 2 ≤ Real.exp (-(gapWeightedNormSq w ↑↑↑k / 2)) -- L94
-- ... (+25 additional declarations in src/New/DiscreteSeries/RestrictionLemma.lean)
```

## New.Endgame

### `New.Endgame.LongForms` (`src/New/Endgame/LongForms.lean`)
- **Imports (4):** `New.Exchange.CrudeRows`, `New.Rows.LiftVolumeHeight`, `New.Seesaw.SeesawTheorem`, `New.Selmer.FitTwistsExist`
- **Declarations:** `22` theorems/lemmas, `8` definitions/inductives (`37` reachable kernel constants)
```lean
def Data.liftLoss {P : Parameters} {D : Data P} {p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p] (Λ : Finset (FinPlace D.E)) (j : ℕ) : ℝ -- L62
def Data.mainHeight {P : Parameters} (D : Data P) : ℝ -- L259
def Data.mainAsk {P : Parameters} (D : Data P) : ℝ -- L260
def Data.remainder {P : Parameters} (D : Data P) : ℝ -- L261
theorem Data.IsMarked.hasType_markOperator {P : Parameters} {p : ℕ} {D : Data P} [h₀ : Fact (Nat.Prime p)] [PadicPlace p] {Λ : Finset (FinPlace D.E)} (hΛ : Data.IsMarked Λ) (s : ℕ) {l : FinPlace D.E} (hl : l ∈ Λ) : HasType (↑p) Data.integralColumns s (hΛ.markOperator ⟨l, hl⟩) ((128 * ↑(Data.markExponent l) * (D.logB / (↑D.m * ↑p)) + 1 / D.x ^ 14 * ↑s + D.x ^ 40) * ↑(Module.finrank ℂ (SubmoduleElem D.Column))) -- L8
theorem Data.IsGoodDatum.exists_hecke_transfer {P : Parameters} {D : Data P} {p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p] {Λ : Finset (FinPlace D.E)} {ϑ : D.Twist} {Ψ : Data.Translations →₀ ℂ} (H : Data.IsGoodDatum ϑ Ψ) (hQ : p.Coprime ϑ.levelNorm) (hΛ : Data.IsMarked Λ) (l : FinPlace D.E) (hl : l ∈ Λ) (hw : star l ≠ l) (j : ℕ) : ∃ c, (j < D.m → ∀ (i : ℕ), c i ∈ embValRing) ∧ ∀ x ∈ Ψ.support, have C := chain (Data.liftKernel ϑ.toTameChar) (Data.translateDat... -- L64
theorem Data.IsGoodDatum.mem_raises {P : Parameters} {D : Data P} {p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p] {Λ : Finset (FinPlace D.E)} {ϑ : D.Twist} {Ψ : Data.Translations →₀ ℂ} (H : Data.IsGoodDatum ϑ Ψ) (hQ : p.Coprime ϑ.levelNorm) (hΛ : Data.IsMarked Λ) {x : Data.Translations} (h : x ∈ Ψ.support) (j : ℕ) {g : (i : ↥Λ) → GL (D.X (j + 1)) (LocField ↑i)} (hc : ∀ (l : ↥Λ), ∃ i ≤ D.ceilLogM p, g l ∈ basicDoubleCoset (D.X (j + 1)) (↑l) i) : ((Data.liftKern... -- L112
theorem Data.IsGoodDatum.exists_move_markOperator {P : Parameters} {D : Data P} {p : ℕ} [hp : Fact (Nat.Prime p)] [PadicPlace p] {Λ : Finset (FinPlace D.E)} {ϑ : D.Twist} {Ψ : Data.Translations →₀ ℂ} (H : Data.IsGoodDatum ϑ Ψ) (hQ : p.Coprime ϑ.levelNorm) (hΛ : Data.IsMarked Λ) (j : ℕ) {L : List ↥Λ} (hn : L.Nodup) : ∃ t, ∀ x ∈ Ψ.support, have Φ := t (Data.translateDatum x j); have k := Data.liftKernel ϑ.toTameChar j; have C := chain (Data.liftKernel ϑ.toTameCha... -- L142
-- ... (+22 additional declarations in src/New/Endgame/LongForms.lean)
```

## New.Exchange

### `New.Exchange.AlgebraicPartDefs` (`src/New/Exchange/AlgebraicPartDefs.lean`)
- **Imports (2):** `New.Forms.AuxiliaryPair`, `New.Trace.GoodIdempotent`
- **Declarations:** `23` theorems/lemmas, `18` definitions/inductives (`47` reachable kernel constants)
```lean
def chosenIndexEmb {n : Type} [h : Nonempty n] : Unit ↪ n -- L28
inductive LValueData (E n : Type) [Field E] [CMType E] [Fintype n] : Type 1 -- L29
def LValueData.toLevelPlaces {E n : Type} [Field E] [CMType E] [Fintype n] (self : LValueData E n) : LevelPlaces E -- L29
def LValueData.jetDeg {E n : Type} [Field E] [CMType E] [Fintype n] (self : LValueData E n) : NumberField.InfinitePlace E → ℕ -- L30
theorem Data.card_Y_le {P : Parameters} (D : Data P) {j : ℕ} (hj : j ≤ D.m) : Fintype.card (D.Y j) ≤ D.n D.m -- L8
theorem Data.isHCParam_Y {P : Parameters} (D : Data P) : IsHCParam D.columnsY (D.lastEntry D.m) (D.paramY D.m) -- L9
theorem Data.card_V {P : Parameters} (D : Data P) : Fintype.card (D.RowIndex ⊕ Fin D.t) = D.r + D.t -- L13
theorem Data.card_filter_basisNumber {P : Parameters} (D : Data P) {q : D.RowIndex → Prop} [DecidablePred q] (a b : ℕ) (hq : ∀ (x : D.RowIndex), q x ↔ ↑(D.basisNumber x) ∈ Finset.Ico a b) (h : b ≤ D.r) : {x | q x}.card = b - a -- L14
-- ... (+33 additional declarations in src/New/Exchange/AlgebraicPartDefs.lean)
```

### `New.Exchange.ChainNorms` (`src/New/Exchange/ChainNorms.lean`)
- **Imports (2):** `New.Exchange.TriangleLevelExponent`, `New.SiegelWeil.DescentsVanishPlanes`
- **Declarations:** `23` theorems/lemmas, `8` definitions/inductives (`40` reachable kernel constants)
```lean
inductive IsTriangle {I V : Type} {F : ℕ → ℕ → Type} [(i n : ℕ) → NormedAddCommGroup (F i n)] [(i n : ℕ) → InnerProductSpace ℂ (F i n)] [NormedAddCommGroup V] [InnerProductSpace ℂ V] (m : ℕ) (w : I → ℕ → ℕ) (M : ℕ → (I → ℂ) → Prop) (a : I → (i n : ℕ) → F i n →ₗ[ℂ] F i (n + 1)) (d : I → (i n : ℕ) → F i (n + 1) →ₗ[ℂ] F (i + 1) n) (j : (i : ℕ) → V →ₗᵢ[ℂ] F i 0) (G : Prop) : Prop -- L10
def weightedChain {I : Type} {F : ℕ → ℕ → Type} [(i n : ℕ) → NormedAddCommGroup (F i n)] [(i n : ℕ) → InnerProductSpace ℂ (F i n)] (w : I → ℕ → ℕ) (a : I → (i n : ℕ) → F i n →ₗ[ℂ] F i (n + 1)) (t : I) (i j : ℕ) : F i 0 →ₗ[ℂ] F i j -- L18
def Data.CostsSquares {P : Parameters} (D : Data P) (n : ℕ) (c : D.MFoldTwist → ℂ) : Prop -- L50
def formNegEquiv {E N : Type} [Field E] [CMType E] [WeilData E] [Fintype N] {s : N → ℤˣ} (S : Space E N s) (l : NumberField.InfinitePlace E → N → ℤ) : S.Form (typeKernel l s) ≃ₗᵢ[ℂ] S.neg.Form (typeKernel l (-s)) -- L194
theorem IsTriangle.cost_one {I V : Type} {F : ℕ → ℕ → Type} [(i n : ℕ) → NormedAddCommGroup (F i n)] [(i n : ℕ) → InnerProductSpace ℂ (F i n)] [NormedAddCommGroup V] [InnerProductSpace ℂ V] {m : ℕ} {w : I → ℕ → ℕ} {M : ℕ → (I → ℂ) → Prop} {a : I → (i n : ℕ) → F i n →ₗ[ℂ] F i (n + 1)} {d : I → (i n : ℕ) → F i (n + 1) →ₗ[ℂ] F (i + 1) n} {j : (i : ℕ) → V →ₗᵢ[ℂ] F i 0} {G : Prop} (self : IsTriangle m w M a d j G) : M 0 1 -- L11
theorem IsTriangle.cost_mul {I V : Type} {F : ℕ → ℕ → Type} [(i n : ℕ) → NormedAddCommGroup (F i n)] [(i n : ℕ) → InnerProductSpace ℂ (F i n)] [NormedAddCommGroup V] [InnerProductSpace ℂ V] {m : ℕ} {w : I → ℕ → ℕ} {M : ℕ → (I → ℂ) → Prop} {a : I → (i n : ℕ) → F i n →ₗ[ℂ] F i (n + 1)} {d : I → (i n : ℕ) → F i (n + 1) →ₗ[ℂ] F (i + 1) n} {j : (i : ℕ) → V →ₗᵢ[ℂ] F i 0} {G : Prop} (self : IsTriangle m w M a d j G) {n n' N : ℕ} {c c' : I → ℂ} : M n c → M n' c' → n + ... -- L12
theorem IsTriangle.square_law {I V : Type} {F : ℕ → ℕ → Type} [(i n : ℕ) → NormedAddCommGroup (F i n)] [(i n : ℕ) → InnerProductSpace ℂ (F i n)] [NormedAddCommGroup V] [InnerProductSpace ℂ V] {m : ℕ} {w : I → ℕ → ℕ} {M : ℕ → (I → ℂ) → Prop} {a : I → (i n : ℕ) → F i n →ₗ[ℂ] F i (n + 1)} {d : I → (i n : ℕ) → F i (n + 1) →ₗ[ℂ] F (i + 1) n} {j : (i : ℕ) → V →ₗᵢ[ℂ] F i 0} {G : Prop} (self : IsTriangle m w M a d j G) (i n : ℕ) (h : i + (n + 1) < m) : ∃ β, (∀ (t : I) ... -- L13
theorem IsTriangle.length_one {I V : Type} {F : ℕ → ℕ → Type} [(i n : ℕ) → NormedAddCommGroup (F i n)] [(i n : ℕ) → InnerProductSpace ℂ (F i n)] [NormedAddCommGroup V] [InnerProductSpace ℂ V] {m : ℕ} {w : I → ℕ → ℕ} {M : ℕ → (I → ℂ) → Prop} {a : I → (i n : ℕ) → F i n →ₗ[ℂ] F i (n + 1)} {d : I → (i n : ℕ) → F i (n + 1) →ₗ[ℂ] F (i + 1) n} {j : (i : ℕ) → V →ₗᵢ[ℂ] F i 0} {G : Prop} (self : IsTriangle m w M a d j G) (i : ℕ) (h : i < m) (t : I) (y : V) : (∀ (z : F i ... -- L16
-- ... (+23 additional declarations in src/New/Exchange/ChainNorms.lean)
```

### `New.Exchange.CrudeRows` (`src/New/Exchange/CrudeRows.lean`)
- **Imports (2):** `New.Exchange.RowLadder`, `New.Exchange.SteepParameters`
- **Declarations:** `17` theorems/lemmas, `1` definitions/inductives (`43` reachable kernel constants)
```lean
def Data.HasRoute {P : Parameters} (D : Data P) {i j : ℕ} (h : i ≤ D.m) (h' : j ≤ D.m) (k : ℕ) : Prop -- L328
theorem Data.iotaPlus_adjoint_weightedChain {P : Parameters} (D : Data P) (z : Bool) (ϑ : D.MFoldTwist) {i : ℕ} (h : i ≤ D.m) (y : D.TriForm z 0 0) : have U := (weightedChain (Data.triangleOrder z) (D.triLift z) ϑ 0 i) y; have ι := Data.iotaPlus ϑ z; (i ≠ 0 → (∀ (φ : Data.GridForm z 0 D.m) (u : ↥(Kf D.E (D.GridIndex z 0 (i - 1)))), (Data.triangleModulus z ϑ).reductionK₀ u = 1 → (((Data.gridSpace 0 z 0 (i - 1)).formRep (Data.gridKernel z 0 (i - 1) true)) ↑u) ((ι... -- L5
theorem Data.gridLevelForms_eq_map_iotaPlus {P : Parameters} (D : Data P) : Data.gridLevelForms 0 = Submodule.map (Data.iotaPlus 1 true 0) (Data.gridLevelForms D.m) -- L17
theorem Data.triangleOrder_eq_mul_levelIndex {P : Parameters} (D : Data P) (j : ℕ) : ∃ C, ∀ (ϑ : D.MFoldTwist), ↑(Data.triangleOrder false ϑ j) = C * Data.levelIndex ϑ false 0 j -- L123
theorem Data.diagonalPeriodForm_formRep {P : Parameters} (D : Data P) (ϑ : D.MFoldTwist) {j : ℕ} {h : j ≤ D.m} {g : GInf D.E (D.gridSigns true 0 j j)} (u : Gf D.E (D.GridIndex false j j)) (y : (Data.gridSpace 0 false j j).Form (Data.gridKernel false j j true)) (φ : (Data.gridSpace 0 true j j).Form (Data.gridKernel true j j true)) : ((Data.diagonalPeriodForm ϑ h g) ((((Data.gridSpace 0 false j j).formRep (Data.gridKernel false j j true)) u) y)) ((((Data.gridSpac... -- L131
theorem Data.exists_restrict_bordered {P : Parameters} (D : Data P) (g : GInf D.E (D.gridSigns true 0 0 0)) : ∃ r, ∀ (φ : SubmoduleElem (Data.gridLevelForms 0)) (ϑ : D.MFoldTwist), ∀ y ∈ levelSpace ((Data.gridSpace 0 false 0 0).formRep (Data.gridKernel false 0 0 false)) (levelOf (D.levelPlaces ϑ.toTameChar).placeAt ⊥), (Data.gridSpace 0 false 0 0).petersson ↑y ↑↑(r φ) = ((Data.diagonalPeriodForm ϑ ⋯ g) ((conjForm ⋯) y)) ↑φ -- L137
theorem Data.formRep_legDescents_tupleAction {P : Parameters} {D : Data P} {ϑ : D.MFoldTwist} {g : (p : Data.Node) → GL (Data.NodeIndex p) (Data.gridModulus ϑ).ResRing} (h : ∀ (z : Bool), g (z, 0, D.m) = 1) {z : Bool} {b : ℕ} (S : Data.EdgeTuple ϑ) (F : Data.GridForm z 0 D.m) (k : ↥(Kf D.E (Data.NodeIndex (z, 0, b)))) (e : g (z, 0, b) = (Data.gridModulus ϑ).reductionK₀ k) (n : b = D.m → k = 1 := by simp [m_eq_two_mul_varrho_add_two]) : (((Data.gridSpace 0 z 0 b... -- L160
-- ... (+11 additional declarations in src/New/Exchange/CrudeRows.lean)
```

### `New.Exchange.ExchangeTheorem` (`src/New/Exchange/ExchangeTheorem.lean`)
- **Imports (5):** `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.SiegelWeil.Tower.LargeSideConstantTerm`, `Lib.Weil.DualPair.Flip`, `Lib.Weil.MixedModel.RapidSections`, `New.Exchange.SquareLawFourier`
- **Declarations:** `31` theorems/lemmas, `9` definitions/inductives (`83` reachable kernel constants)
```lean
def localSection {F : Type} [SemilocalField F] {b n : Type} [Fintype b] [Fintype n] (χ : MulChar F ℂ) (y : Matrix n b F) : (Matrix n b F → ℂ) →ₗ[ℂ] ℂ -- L11
def matchingPairs {F : Type} [SemilocalField F] {a b n : Type} [Fintype a] [Fintype b] [Fintype n] (χ : MulChar F ℂ) (e : b ⊕ a ≃ n) : Submodule ℂ ((Matrix a n F → ℂ) × (Matrix n b F → ℂ)) -- L12
def thetaSmall {E : Type} [Field E] [CMType E] [WeilData E] {n a : Type} [Fintype n] [Fintype a] {s : n → ℤˣ} {t : a → ℤˣ} {μ : NumberField.InfinitePlace E → ℤ} (W : Space E n s) (V : Space E a t) (𝔠 : SplitTameChar E μ) (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E (homSigns s t)))) (Ψ : Matrix n a (LocProd 𝔠.S) → ℂ) (g : G E s) : ℂ -- L78
def thetaOnRealData {E : Type} [Field E] [CMType E] [WeilData E] {n a : Type} [Fintype n] [Fintype a] {s : n → ℤˣ} {t : a → ℤˣ} (W₁ : Space E n s) (V : Space E a t) (α γ : AutChar E) (F : 𝒮 (W₁.hom V)) (x : Matrix a n (𝔸 E)) (p : G E s × G E t) : Heisenberg.IsVacuum.Model (realHeis (realSigns E (homSigns s t))) →L[ℂ] ℂ -- L183
theorem exists_common_coset_reps {F : Type} [SemilocalField F] {b n : Type} [Fintype b] [Fintype n] : ∃ ℓ r, (∀ (t : Finset (GL b F ⧸ intGL b SemilocalField.O)) (f : GL b F → ℂ), (∀ (q : GL b F ⧸ intGL b SemilocalField.O), f (r q) ≠ 0 → q ∈ t) → ℓ f = ∑ q ∈ t, f (r q)) ∧ ∀ (y : Matrix n b F), HasLeftInv y → (∃! q, IsPrimitiveMatrix SemilocalField.O (y * ↑(r q))) ∧ ∃! q, IsPrimitiveMatrix SemilocalField.O (y * (↑(r q))⁻¹) -- L10
theorem localSection_of_primitive {F : Type} [SemilocalField F] {b n : Type} [Fintype b] [Fintype n] (χ : MulChar F ℂ) (y : Matrix n b F) (hy : HasLeftInv y) : ∃ g, IsPrimitiveMatrix SemilocalField.O (y * ↑g) ∧ ∀ (Ψ : Matrix n b F → ℂ), (∀ (x : Matrix n b F), Ψ x ≠ 0 → IsPrimitiveMatrix SemilocalField.O x) → (localSection χ y) Ψ = χ (↑g).det * Ψ (y * ↑g) -- L13
theorem TameLocalChar.isClopen_primitive {F : Type} [SemilocalField F] {a b n : Type} [Fintype a] [Fintype b] [Fintype n] (χ : MulChar F ℂ) : ∀ (x : TameLocalChar χ) (e : b ⊕ a ≃ n), IsClopen {y | IsPrimitiveMatrix SemilocalField.O y} -- L14
theorem matchingPairs.translate_mem {F : Type} [SemilocalField F] {a b n : Type} [Fintype a] [Fintype b] [Fintype n] (χ : MulChar F ℂ) (e : b ⊕ a ≃ n) {p : (Matrix a n F → ℂ) × (Matrix n b F → ℂ)} (h : p ∈ matchingPairs χ e) (g : GL n F) : (χ (↑g).det • fun x ↦ p.1 (x * ↑g), fun x ↦ p.2 (↑g⁻¹ * x)) ∈ matchingPairs χ e -- L15
-- ... (+32 additional declarations in src/New/Exchange/ExchangeTheorem.lean)
```

### `New.Exchange.RowLadder` (`src/New/Exchange/RowLadder.lean`)
- **Imports (1):** `New.Exchange.ChainNorms`
- **Declarations:** `13` theorems/lemmas, `35` definitions/inductives (`57` reachable kernel constants)
```lean
def Data.EdgeTuple {P : Parameters} {D' : Data P} (ϑ : D'.MFoldTwist) : Type -- L7
def Data.GridDatum {P : Parameters} {D' : Data P} (ϑ : D'.MFoldTwist) : Type -- L8
def Data.IsMuEdge (p q : Data.Node) : Prop -- L9
def Data.edgeChar {P : Parameters} {D' : Data P} (ϑ : D'.MFoldTwist) (e : Data.Node × Data.Node) : MulChar (Data.gridModulus ϑ).ResRing ℂ -- L10
theorem Data.legDescents.induct_unfolding {P : Parameters} {D : Data P} {ϑ : D.MFoldTwist} (S : Data.EdgeTuple ϑ) (z : Bool) (motive : (b : ℕ) → (Data.GridForm z 0 D.m →ₗ[ℂ] Data.GridForm z 0 b) → Prop) (case1 : ∀ x < D.m, motive (x + 1) (Data.legDescents S z (x + 1)) → motive x (Data.descentMove (S (Data.verticalEdge z 0 x)) ∘ₗ Data.legDescents S z (x + 1))) (case2 : ∀ (x : ℕ), ¬x < D.m → motive x (Pi.single D.m LinearMap.id x)) (b : ℕ) : motive b (Data.legDes...
theorem Data.IsTidy.equivariant {P : Parameters} {D : Data P} {ϑ : D.MFoldTwist} {n : ℕ} {w : Finset (Data.Node × Data.Node)} {Λ : Data.GridDatum ϑ} (self : Data.IsTidy n w Λ) (g : (p : Data.Node) → GL (Data.NodeIndex p) (Data.gridModulus ϑ).ResRing) : Data.IsAdmissibleFamily g → ∀ (f : Data.EdgeTuple ϑ → ℂ), (Λ fun x ↦ f (Data.tupleAction g x)) = Data.edgeCharProd g w * Λ f -- L20
theorem Data.IsTidy.isShortSum {P : Parameters} {D : Data P} {ϑ : D.MFoldTwist} {n : ℕ} {w : Finset (Data.Node × Data.Node)} {Λ : Data.GridDatum ϑ} (self : Data.IsTidy n w Λ) : Data.IsShortSum n w Λ -- L21
theorem Data.edgeCharProd_mul {P : Parameters} {D' : Data P} {ϑ' : D'.MFoldTwist} (g : (p : Data.Node) → GL (Data.NodeIndex p) (Data.gridModulus ϑ').ResRing) (w : Finset (Data.Node × Data.Node)) (g' : (p : Data.Node) → GL (Data.NodeIndex p) (Data.gridModulus ϑ').ResRing) : Data.edgeCharProd (g * g') w = Data.edgeCharProd g w * Data.edgeCharProd g' w -- L39
-- ... (+40 additional declarations in src/New/Exchange/RowLadder.lean)
```

### `New.Exchange.SquareLawFourier` (`src/New/Exchange/SquareLawFourier.lean`)
- **Imports (1):** `Lib.Weil.MixedModel.EquivariantCoefficients`
- **Declarations:** `17` theorems/lemmas, `6` definitions/inductives (`28` reachable kernel constants)
```lean
inductive SquareLaw {R : Type} [CommRing R] [Fintype R] {a b n : Type} [Fintype a] [Fintype b] [Fintype n] (χ : MulChar R ℂ) (σ : b ⊕ a ≃ n) (c : ℂ) (L : Matrix a n R → ℂ) (L' : Matrix n b R → ℂ) : Prop -- L29
def inclusionDatum (R : Type) [CommRing R] {a b : Type} : Matrix (a ⊕ b) a R → ℂ -- L33
def nextDatum {R : Type} [CommRing R] [Fintype R] {a b n : Type} [Fintype b] [Fintype n] (p : Matrix n a R → ℂ) (y : Matrix (n ⊕ b) (a ⊕ b) R) : ℂ -- L34
def swapFirstTwo {a b n : Type} : a ⊕ n ⊕ b ≃ n ⊕ a ⊕ b -- L35
theorem partner_block {n a b R : Type} [Fintype n] [Fintype a] [Fintype b] [CommRing R] (e : b ⊕ a ≃ n) (χ : MulChar R ℂ) (f : Matrix a b R → ℂ) : IsPartner ⊤ e χ (fun x ↦ have x := x.submatrix id ⇑e; χ⁻¹ x.toCols₂.det * f (x.toCols₂⁻¹ * x.toCols₁)) fun y ↦ have y := y.submatrix (⇑e) id; χ⁻¹ y.toRows₁.det * f (-(y.toRows₂ * y.toRows₁⁻¹)) -- L4
theorem isForm_neg_iff_and_integral_neg {E : Type} [Field E] [CMType E] {n : Type} [Fintype n] {s : n → ℤˣ} (W : Space E n s) (S : Space E n (-s)) (Γ : ∀ (g : G E s), G.neg g ∈ S.Γ ↔ g ∈ W.Γ := by simp [Space.neg, flipSpace, Space.mem_Γ_iff_range, ← map_inv, ← smul_one_eq_diagonal, ← mul_assoc, ← star_mul]) : (∀ (l : NumberField.InfinitePlace E → n → ℤ) (F : G E (-s) → ℂ), (W.IsForm (typeKernel l s) fun x ↦ F (G.neg x)) ↔ S.IsForm (typeKernel l (-s)) F) ∧ ∀ (F ... -- L14
theorem thetaLarge_move {E : Type} [Field E] [CMType E] {n a : Type} [Fintype n] [Fintype a] {s : n → ℤˣ} {t : a → ℤˣ} (W W₁ : Space E n s) (V V₁ : Space E a t) [WeilData E] (c : GL n E) (k : G E s) (hk : W.x = ((Matrix.GeneralLinearGroup.map toAdele) c)⁻¹ * W₁.x * ↑(G.toUnitary k)) {μ : NumberField.InfinitePlace E → ℤ} (𝔠 : SplitTameChar E μ) : ∃ u, ∀ (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E (homSigns s t)))) (Φ : Matrix a n (LocProd 𝔠.S) → ℂ) (g ... -- L19
theorem SquareLaw.left_mul {R : Type} [CommRing R] [Fintype R] {a b n : Type} [Fintype a] [Fintype b] [Fintype n] {χ : MulChar R ℂ} {σ : b ⊕ a ≃ n} {c : ℂ} {L : Matrix a n R → ℂ} {L' : Matrix n b R → ℂ} (self : SquareLaw χ σ c L L') (k : GL a R) (x : Matrix a n R) : L (↑k * x) = χ (↑k).det * L x -- L30
-- ... (+15 additional declarations in src/New/Exchange/SquareLawFourier.lean)
```

### `New.Exchange.SteepParameters` (`src/New/Exchange/SteepParameters.lean`)
- **Imports (2):** `New.DiscreteSeries.RestrictionLemma`, `New.Trace.GoodIdempotent`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem Data.exists_isSteep {P : Parameters} (D : Data P) (z : Bool) : ∃ e, ∀ (τ : D.Φ), IsSteep (D.gridParam z 0 0 0 τ) (↑(D.w 0 τ)) e -- L4
```

### `New.Exchange.TriangleLevelExponent` (`src/New/Exchange/TriangleLevelExponent.lean`)
- **Imports (3):** `New.Columns.SizeEstimates`, `New.Exchange.ExchangeTheorem`, `New.Seesaw.PairTensorData`
- **Declarations:** `24` theorems/lemmas, `6` definitions/inductives (`40` reachable kernel constants)
```lean
def AuxPair.gramFactor {E r n : Type} [Field E] [CMType E] [Fintype n] [Fintype r] (O : AuxPair E r n) : ℂ -- L78
def Data.rallisTerm {P : Parameters} (D : Data P) (ϑ : D.TameChar) {s : D.RowIndex → ℤˣ} (j : ℕ) (V : Space D.E D.RowIndex s) (y' y : SubmoduleElem (D.principalForms V)) (γ : Gf D.E D.RowIndex ⧸ localLevel D.RowIndex (D.𝔪 ϑ 1).places.conjClosureᶜ) : ℂ -- L79
def Data.TameChar.IsIntegralMeasure {P : Parameters} {D : Data P} (ϑ : D.TameChar) (F : D.TameChar → ℂ) : Prop -- L162
def Data.Pair.pointDatum {P : Parameters} {D : Data P} {p : D.Pair} {n : Type} [Fintype n] (H : p.HasLiftRank n) (ϑ : D.TameChar) : ↥((stdSpace D.E Unit).hom (stdSpace D.E n)).finitePart -- L170
theorem Data.norm_mul_gProd_pow_mem_modulus {P : Parameters} {D : Data P} {ϑ : D.TameChar} {c : ℕ} : ↑(ϑ.levelNorm * D.gProd ^ c) ∈ (D.𝔪 ϑ c).ideal -- L7
theorem AuxPair.adjoint_theta_eq_formLift {E r n : Type} [Field E] [CMType E] [Fintype n] [Fintype r] [WeilData E] (O : AuxPair E r n) [Nonempty r] {l : NumberField.InfinitePlace E → r → ℤ} (h : O.FitsParams l) {y : O.W.Form (typeKernel l O.signs)} {z : O.FormV} (a : ∀ (Ξ : O.FormV), inner ℂ z Ξ = O.W.petersson (↑y) (O.θ Ξ)) : ↑z = ((stdSpace E n).toAlgForm ⋯) (((formLift O.pairThetaKernel (typeKernel l O.signs) (typeKernel O.paramV 1)) (O.fockDatum (highestVec... -- L64
theorem AuxPair.lift_auxDatum_eq_lift_modDatum {E r n : Type} [Field E] [CMType E] [Fintype n] [Fintype r] [WeilData E] (O : AuxPair E r n) (v : Heisenberg.IsVacuum.Model (realHeis (realSigns E (homSigns O.signs 1)))) {y : G E O.signs → ℂ} (hy : y ∈ Space.rapidFunctions) (h : HasLevel y (levelOf O.chosenPlace ⊥)) : Space.lift O.pairThetaKernel (((O.W.hom (stdSpace E n)).integrated v) ↑O.auxDatum) y = Space.lift O.pairThetaKernel (modDatum O.W (stdSpace E n) (O.... -- L67
theorem AuxPair.levelIndicator_support_and_normSq {E r n : Type} [Field E] [CMType E] [Fintype n] [Fintype r] (O : AuxPair E r n) : have F := ↑(Nat.card (O.TwistGL r)) • O.levelIndicator; (∀ (y : Matrix n r (O.levelModulus 1).ResRing), F y ≠ 0 → (inclMatrix (O.levelModulus 1).ResRing ⇑O.incl).transpose * y = 1) ∧ star F ⬝ᵥ F = ↑(Nat.card (O.TwistGL r)) ^ 2 * ↑(∏ i, (O.twistPlace i).q) ^ (O.rankDiff * Fintype.card r) -- L72
-- ... (+22 additional declarations in src/New/Exchange/TriangleLevelExponent.lean)
```

## New.Filling

### `New.Filling.AmplitudeSums` (`src/New/Filling/AmplitudeSums.lean`)
- **Imports (1):** `New.Filling.UnipotentCovolume`
- **Declarations:** `13` theorems/lemmas, `0` definitions/inductives (`17` reachable kernel constants)
```lean
theorem Filling.isStable_besselS {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} : S.IsStable ↑besselS -- L6
theorem Filling.measurePreserving_pi_orbitMeasure.{u_1} {𝔰 : Shape} {A : Subgroup ↥𝔰.G₁} (ν : MeasureTheory.Measure ↥A) [h : IsUnimodularHaar ν] {P : Type u_1} [Fintype P] : MeasureTheory.MeasurePreserving (fun p ↦ (fun x ↦ ↑(p.2 x)) * p.1) ((MeasureTheory.Measure.pi fun x ↦ orbitMeasure ν MeasureTheory.volume).prod (MeasureTheory.Measure.pi fun x ↦ ν)) MeasureTheory.volume -- L12
theorem Filling.tsum_integral_apply.{u_1, u_2, u_3} {X : Type u_1} {J : Type u_2} {I : Type u_3} [MeasurableSpace X] {μ : MeasureTheory.Measure X} [Countable J] [Fintype I] {g : J → X → EuclideanSpace ℂ I} (m : ∀ (j : J), Measurable (g j)) (h : ∑' (j : J), ∫⁻ (x : X), ‖g j x‖ₑ ∂μ < ⊤) (i : I) : (∑' (j : J), ∫ (x : X), g j x ∂μ).ofLp i = ∫ (x : X), ∑' (j : J), (g j x).ofLp i ∂μ -- L13
theorem Filling.besselFn_mul_of_mem_classUnip {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} [σ : Side] {c : S.Classes} (u : ↥(S.classUnip c)) (y : NumberField.InfinitePlace E → ↥𝔰.G₁) : S.besselFn (S.ratToInf ↑u * y) = S.besselFn y -- L19
theorem Filling.besselKernel_besselU_mul {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} [σ : Side] {u u' : ↥(S.ratMiddle E).G} (a : u ∈ besselU) (a' : u' ∈ besselU) (γ : ↥(S.G E)) (y : NumberField.InfinitePlace E → ↥𝔰.G₁) : S.besselKernel (u * γ * u'⁻¹) (S.ratToInf u * y) = ((S.unipotentChar (S.ratToFin u))⁻¹ * S.unipotentChar (S.ratToFin u')) • S.besselKernel γ y -- L23
theorem Filling.lintegral_classCutoff_mul_prod {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} [StablyUnram E] [S.IsAdmissible] {w : NumberField.InfinitePlace E → ↥(𝔰.middleGram 1).G → ENNReal} (hm : ∀ (v : NumberField.InfinitePlace E), Measurable (w v)) (hU : ∀ (v : NumberField.InfinitePlace E), besselU.FixesLeft (w v)) (c : S.Classes) : ∫⁻ (y : NumberField.InfinitePlace E → ↥𝔰.G₁), S.classCutoff c y * ∏ v, w v (y v) = ENNReal.ofReal S.unipCovolu... -- L28
-- ... (+7 additional declarations in src/New/Filling/AmplitudeSums.lean)
```

### `New.Filling.BesselSystem` (`src/New/Filling/BesselSystem.lean`)
- **Imports (2):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`, `New.Filling.EichlerFlag`
- **Declarations:** `15` theorems/lemmas, `21` definitions/inductives (`43` reachable kernel constants)
```lean
def Shape.openCellConst (𝔰 : Shape) : ℝ -- L6
def Shape.bandConst (𝔰 : Shape) : ℝ -- L8
def besselSize {𝔰 : Shape} (y : ↥𝔰.G₁) : ℝ -- L10
def InCut {𝔰 : Shape} (y : ↥𝔰.G₁) (b : ℝ) : Prop -- L11
theorem Shape.openCellConst_pos (𝔰 : Shape) : 0 < 𝔰.openCellConst -- L7
theorem IsCutPair.isBesselFunction {𝔰 : Shape} {I : Type} [Fintype I] {b : ℝ} {f : ℕ} {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {W : Side → C(↥𝔰.G₁, EuclideanSpace ℂ I)} (self : IsCutPair b f rep W) (t : Side) : IsBesselFunction rep ⇑(W t) -- L22
theorem IsCutPair.integrable {𝔰 : Shape} {I : Type} [Fintype I] {b : ℝ} {f : ℕ} {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {W : Side → C(↥𝔰.G₁, EuclideanSpace ℂ I)} (self : IsCutPair b f rep W) : MeasureTheory.Integrable (⇑(W Side.full)) besselQuotMeasure -- L23
theorem IsCutPair.lintegral_sq_full_eq {𝔰 : Shape} {I : Type} [Fintype I] {b : ℝ} {f : ℕ} {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {W : Side → C(↥𝔰.G₁, EuclideanSpace ℂ I)} (self : IsCutPair b f rep W) : ∫⁻ (y : ↥𝔰.G₁), ‖(W Side.full) y‖ₑ ^ 2 ∂besselQuotMeasure = ↑(Fintype.card I) -- L24
-- ... (+28 additional declarations in src/New/Filling/BesselSystem.lean)
```

### `New.Filling.BlockBound` (`src/New/Filling/BlockBound.lean`)
- **Imports (2):** `New.Filling.ThinClasses`, `New.RealPlace.OpenCellBound`
- **Declarations:** `7` theorems/lemmas, `0` definitions/inductives (`25` reachable kernel constants)
```lean
theorem Filling.sum_latticeDisc_inv_le {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} [StablyUnram E] [ok : S.IsAdmissible] (s : ℕ) : ∑ c, ∑' (T : { T // Module.finrank E (SubmoduleElem T) + s = 𝔰.k }), ENNReal.ofReal (S.latticeDisc c ↑T ^ (𝔰.k + 1))⁻¹ ≤ ENNReal.ofReal (↑(Fintype.card S.Classes) / ↑S.N ^ (𝔰.k * numInfPlaces E) * S.tailScale ^ (s + 1)) -- L7
theorem Filling.HasLevel.norm_shared_vector_lt {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} [S.IsAdmissible] {γ : ↥(S.G E)} {j : Fin (𝔰.ϱ + 2)} (h : S.IsNear γ ∧ S.HasLevel j γ) {u : ↥(S.ratMiddle E).G} {b : Fin (𝔰.ϱ + 1)} {Y : Matrix (Fin (𝔰.ϱ + 1)) (Fin (𝔰.ϱ + 1)) E} (U : u ∈ besselU0) (hb : ↑j ≤ ↑b) (H : Filling.paddedLeading j (S.frameProducts γ) = Y) (v : NumberField.InfinitePlace E) (a : Fin 𝔰.ϱ) : 2 * ‖(Φ v) ((frameImage ↑↑(u * γ)).mulVe... -- L67
theorem Filling.tsum_invPowWeight_le_of_codim_le {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} [S.IsAdmissible] {c : S.Classes} {j : Fin (𝔰.ϱ + 2)} {A : Set (S.Classes × ↥(S.G E))} [StablyUnram E] {t : ↥(S.reducedImage besselS)} (s : ℕ) (h : A ⊆ {p | S.IsLabelledTerm j c t p}) (T : Submodule E (𝔰.κ → E)) {n : ↥S.GFin → ℕ} (hQ : ∀ p ∈ A, S.frameValueIndex c (S.termElem c p) S.gIdele T ∣ n (S.termElem c p)) (hT : 𝔰.k ≤ Module.finrank E (SubmoduleE... -- L94
theorem Filling.submoduleIndex_gIdele_smul.{u_1} {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {n : Type u_1} {M N : Submodule (↥(Ô E)) (n → 𝔸f E)} (h : 1 ≤ submoduleIndex N M) (i : N ≤ M) : submoduleIndex (S.gIdele • M) M = submoduleIndex (S.gIdele • N) N -- L174
theorem Filling.sum_pairWeight_le {E : Type} [Field E] [CMType E] {𝔰 : Shape} {j : Fin (𝔰.ϱ + 2)} [StablyUnram E] {S : Filling E 𝔰} [S.IsAdmissible] : ∑ c, ∑ c', ∑' (γ : ↥(S.G E)) (γ' : ↥(S.G E)), S.pairWeight j c c' γ γ' ≤ ENNReal.ofReal (2 * S.tailScale ^ 2) -- L179
theorem Filling.enorm_amplitudeSum_le_classSize_top {E : Type} [Field E] [CMType E] {𝔰 : Shape} [StablyUnram E] {S : Filling E 𝔰} [S.IsAdmissible] {T : Set ↥(S.G E)} (hT : S.IsStable T) (h : ∀ γ ∈ T, S.termDisc γ ≠ 0) (c : S.Classes) (s : S.GRes) (c' : S.Classes) : ‖S.amplitudeSum T c s c'‖ₑ ≤ ∑' (γ : ↑(T ∩ S.termsOver c s c')), if S.IsNearRep c c' ↑γ then ENNReal.ofReal (S.unipCovolume * S.classSize ⊤ (S.termDiscNorm ↑γ)) else 0 -- L241
-- ... (+1 additional declarations in src/New/Filling/BlockBound.lean)
```

### `New.Filling.BoxPartition` (`src/New/Filling/BoxPartition.lean`)
- **Imports (2):** `Lib.General.LinearAlgebra.PartnerAlgebra`, `New.Filling.NearTerms`
- **Declarations:** `34` theorems/lemmas, `20` definitions/inductives (`72` reachable kernel constants)
```lean
def Filling.linkMetric {E : Type} [Field E] [CMType E] {𝔰 : Shape} (S : Filling E 𝔰) : Matrix (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) E -- L15
def Filling.linkDiscSq {E : Type} [Field E] [CMType E] {𝔰 : Shape} {τ' : Type} [Fintype τ'] (S : Filling E 𝔰) (v : Matrix (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) τ' E) (e : GL τ' (𝔸f E)) : ℝ -- L16
def Filling.HasIntegralLifts {E : Type} [Field E] [CMType E] {𝔰 : Shape} {τ : Type} {S : Filling E 𝔰} (c : S.Classes) (γ : ↥(S.G E)) (m : Matrix (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) τ (𝔸f E)) : Prop -- L24
def Filling.IndexBelow {𝔰 : Shape} (j : Fin (𝔰.ϱ + 2)) : Type -- L129
theorem Filling.liouville_gram {E : Type} [Field E] [CMType E] {σ τ : Type} [Fintype σ] [Fintype τ] [StablyUnram E] {Q : Matrix τ τ E} (hQ : ∀ (w : NumberField.InfinitePlace E), (Q.map ⇑(Φ w)).PosDef) (a b : Matrix τ σ E) (v v' : GL σ (𝔸f E)) (h : (a.conjTranspose * Q * b).det ≠ 0) {x : ℝ} (hx : 0 ≤ x) (i : have δ := ((↑v).conjTranspose * (Filling.finAdeleMat (a.conjTranspose * Q * b) * ↑v')).det; IsUnit δ → x ≤ genIndex δ) : x ^ 2 ≤ genIndex (↑v).det ^ 2 * (|↑... -- L8
theorem Filling.framePair_last_eq_zFormPair_mul.{u_1} {𝔰 : Shape} {R : Type u_1} [CommRing R] [StarRing R] {T : 𝔰.Form R} (k : ↥T.G) : ((framePair k).submatrix id (Sum.map (fun x ↦ 𝔰.top) fun x ↦ 𝔰.top)).conjTranspose * T.splitGram = Filling.zFormPair T * linkMatrix k -- L20
theorem Filling.classCoord_eq_fromBlocks {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} (c : S.Classes) : S.classCoord c = Matrix.fromBlocks 1 0 0 (Matrix.fromBlocks ((S.classCoordX₀ c).fromCols (Matrix.fromRows 0 1)) 0 0 1) -- L21
theorem Filling.finrank_link {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} (γ : ↥(S.G E)) : Module.finrank E (SubmoduleElem (link γ)) = 𝔰.k + 1 -- L25
-- ... (+46 additional declarations in src/New/Filling/BoxPartition.lean)
```

### `New.Filling.CrudeBoundDefs` (`src/New/Filling/CrudeBoundDefs.lean`)
- **Imports (1):** `New.Filling.LevelBridge`
- **Declarations:** `1` theorems/lemmas, `18` definitions/inductives (`19` reachable kernel constants)
```lean
def Filling.vectorFixer {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {i : Fin 2} (w : ↑(S.chosenPlaces i)) (d : Bool × { v // v ≠ 0 }) : Subgroup S.GRes -- L6
def Filling.FixesNormAtLeast {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} (s : S.GRes) (x : ℕ) : Prop -- L7
def Filling.fixingSet {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} (Sg : Finset ↑(S.chosenPlaces 0)) (d : (x : ↑(S.chosenPlaces 0)) → Bool × { v // v ≠ 0 }) : Set S.GRes -- L8
def Filling.zFormPair.{u_1} {R : Type u_1} [CommRing R] {𝔰 : Shape} (T : 𝔰.Form R) : Matrix (Unit ⊕ Unit) (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) R -- L10
theorem Filling.reduction_apply_congr {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {k : ↥S.latStabilizer} (l : ↥S.latStabilizer) (i : Fin 2) (w : ↑(S.chosenPlaces i)) {a b : 𝔰.BesselIndex} (h : ↑↑↑k a b = ↑↑↑l a b) : ↑(S.reduction k i w) a b = ↑(S.reduction l i w) a b -- L5
-- ... (+14 additional declarations in src/New/Filling/CrudeBoundDefs.lean)
```

### `New.Filling.DegreeBounds` (`src/New/Filling/DegreeBounds.lean`)
- **Imports (1):** `New.Seesaw.BesselGeneric`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`1` reachable kernel constants)
```lean
theorem Data.exists_last_stage_map {P : Parameters} (D : Data P) {M : ℕ} (e : D.m = M) : ∃ R, (∀ {ϑ : D.TameChar} {Ψ : Data.Translations →₀ ℂ} {y : SubmoduleElem (D.principalForms (D.spaceY 0))} {φ : SubmoduleElem D.Column}, (Data.liftChainY ϑ M) y = R ((Data.chainComb ϑ Ψ Data.translateDatum M) ↑φ) → (Data.ι ϑ) y = (Data.Bμ ϑ Ψ) φ) ∧ ∀ (t : (WeylIndex (D.InitIndex M ⊕ Unit) D.κ → ℂ) →ₗ[ℂ] ℂ), ∃ C, ∀ (x : Data.FormY M) {ψ : SubmoduleElem (AlgForm (D.InitIndex M... -- L4
```

### `New.Filling.EichlerFlag` (`src/New/Filling/EichlerFlag.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.General.Topology.LocalDefs`
- **Declarations:** `15` theorems/lemmas, `12` definitions/inductives (`31` reachable kernel constants)
```lean
def latMiddleGram.{u_1} {R : Type u_1} [CommRing R] (𝔰 : Shape) (N : R) : 𝔰.Form R -- L6
def middleBaseChange.{u_1} {R : Type u_1} [CommRing R] (𝔰 : Shape) [StarRing R] (p : Rˣ) : Matrix (𝔰.κ ⊕ Unit) 𝔰.κ R -- L12
def besselLatticeBasis.{u_1} {R : Type u_1} [CommRing R] (𝔰 : Shape) [StarRing R] (p : Rˣ) : GL 𝔰.BesselIndex R -- L13
def frameDisc.{u_1} {R : Type u_1} [CommRing R] {𝔰 : Shape} [StarRing R] (N : R) (Z : Matrix (Fin (𝔰.ϱ + 1)) (Fin (𝔰.ϱ + 1)) R) : R -- L16
theorem gram_besselLatticeBasis.{u_1} {R : Type u_1} [CommRing R] {𝔰 : Shape} [StarRing R] (p : Rˣ) (N : R) : ↑p * star ↑p = N → (↑(besselLatticeBasis 𝔰 p)).conjTranspose * (𝔰.middleGram N).splitGram * ↑(besselLatticeBasis 𝔰 p) = (latMiddleGram 𝔰 N).splitGram -- L17
theorem SieveSystem.psi_zero {C U : Type} [CommRing C] [MeasureTheory.MeasureSpace C] [TopologicalSpace U] {u : C → U} {ι : U → C} {n : ℕ} {J : ℕ → (ℕ → U) → (ℕ → U) → ℂ} {ψ : C → ℂ} {En : ℝ} {Λ : ℕ → (ℕ → U) → ℝ} {β : C → ℝ} (self : SieveSystem u ι n J ψ En Λ β) : ψ 0 = 1 -- L28
theorem SieveSystem.step {C U : Type} [CommRing C] [MeasureTheory.MeasureSpace C] [TopologicalSpace U] {u : C → U} {ι : U → C} {n : ℕ} {J : ℕ → (ℕ → U) → (ℕ → U) → ℂ} {ψ : C → ℂ} {En : ℝ} {Λ : ℕ → (ℕ → U) → ℝ} {β : C → ℝ} (self : SieveSystem u ι n J ψ En Λ β) (i : ℕ) (p q : ℕ → U) (ξ : C) : i ≤ n → let f := fun c ↦ ψ (ξ * c) * J (i + 1) (Function.update p i (u c)) (Function.update q i (u c)); MeasureTheory.Integrable f MeasureTheory.volume ∧ (ξ = 0 → ∫ (c : C),... -- L29
theorem SieveSystem.posSemidef {C U : Type} [CommRing C] [MeasureTheory.MeasureSpace C] [TopologicalSpace U] {u : C → U} {ι : U → C} {n : ℕ} {J : ℕ → (ℕ → U) → (ℕ → U) → ℂ} {ψ : C → ℂ} {En : ℝ} {Λ : ℕ → (ℕ → U) → ℝ} {β : C → ℝ} (self : SieveSystem u ι n J ψ En Λ β) {κ : Type} [Fintype κ] (a : κ → ℕ → U) (t : U) : (∀ (i : κ), a i n = t) → (Matrix.of fun i j ↦ J (n + 1) (a i) (a j)).PosSemidef -- L31
-- ... (+19 additional declarations in src/New/Filling/EichlerFlag.lean)
```

### `New.Filling.FillingAdmissible` (`src/New/Filling/FillingAdmissible.lean`)
- **Imports (2):** `Lib.Adelic.Adeles.FinitePlaceDensity`, `New.Filling.DegreeBounds`
- **Declarations:** `76` theorems/lemmas, `22` definitions/inductives (`148` reachable kernel constants)
```lean
def ji {A : Type} {𝔰 : Shape} [CommRing A] [StarRing A] (π : Aˣ) (t : A) (x : 𝔰.κ → A) : 𝔰.BesselIndex → A -- L6
def Level.congGroup {ι : Type} {𝔰 : Shape} [Fintype ι] {m : ℕ} {A : Type} [SemilocalField A] [StarRing A] [P : IntegralPlace A] {T : 𝔰.Form A} [IsHermUnit T.splitGram] (F : _root_.Level ι T m) : Subgroup ↥(U T.splitGram) -- L27
inductive IntegralPlace.IsLatticeLevel {ι : Type} {𝔰 : Shape} [Fintype ι] {m : ℕ} {A : Type} [SemilocalField A] [StarRing A] [P : IntegralPlace A] {T : 𝔰.Form A} [IsHermUnit T.splitGram] (F : _root_.Level ι T m) : Prop -- L28
inductive IntegralPlace.IsStdLevel {ι : Type} {𝔰 : Shape} [Fintype ι] {m : ℕ} {A : Type} [SemilocalField A] [StarRing A] [P : IntegralPlace A] {T : 𝔰.Form A} [IsHermUnit T.splitGram] (F : _root_.Level ι T (m + 1)) : Prop -- L36
theorem IntegralPlace.phase.fun_cases_unfolding {A : Type} {𝔰 : Shape} [SemilocalField A] [StarRing A] [P : IntegralPlace A] {T : 𝔰.Form A} (g : Aˣ) (z : ↥T.G) (motive : ℂ → Prop) (case1 : ∀ (h : ∃ u ∈ besselU, u⁻¹ * z ∈ unitaryLevel IntegralPlace.R g T.splitGram), motive (Place.ψ (↑g⁻¹ * simpleRootSum h.choose))) (case2 : (¬∃ u ∈ besselU, u⁻¹ * z ∈ unitaryLevel IntegralPlace.R g T.splitGram) → motive 0) : motive (IntegralPlace.phase g z)
theorem jj {A : Type} {𝔰 : Shape} [CommRing A] [StarRing A] {π : Aˣ} {N t : A} {x : 𝔰.κ → A} (hN : ↑π * star ↑π = N) : have J := (latMiddleGram 𝔰 N).splitGram; have e := ji π t x; star e ⬝ᵥ J.mulVec e = star x ⬝ᵥ x - ↑(π * star π)⁻¹ * t * star t ∧ J.mulVec e 𝔰.z = t -- L9
theorem continuous_tailVector {A : Type} {𝔰 : Shape} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] {π : Aˣ} [P : Place A] : Continuous fun z ↦ ji π z.1 z.2 -- L14
theorem HyperbolicBasis.jk {A ι : Type} {𝔰 : Shape} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [Fintype ι] {m : ℕ} {π : Aˣ} {N : A} [P : Place A] [IsHermUnit (latMiddleGram 𝔰 N).splitGram] (F : HyperbolicBasis ι (latMiddleGram 𝔰 N) m) (hN : ↑π * star ↑π = N) {Φ : (𝔰.BesselIndex → A) → NNReal} (hΦ : Continuous Φ) (cΦ : HasCompactSupport Φ) {c : ENNReal} (hc : ∫⁻ (e : 𝔰.BesselIndex → A), ↑(Φ e) ∂F.floorQuadric 𝔰.top < c) : ∀ᶠ (S... -- L16
-- ... (+90 additional declarations in src/New/Filling/FillingAdmissible.lean)
```

### `New.Filling.FillingTheorem` (`src/New/Filling/FillingTheorem.lean`)
- **Imports (3):** `New.Filling.BlockBound`, `New.Filling.RowDimension`, `New.Seesaw.UnfoldingStages`
- **Declarations:** `25` theorems/lemmas, `3` definitions/inductives (`50` reachable kernel constants)
```lean
def zm.{u_1, u_2, u_3} {H : Type u_1} {n : Type u_2} {m : Type u_3} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Fintype n] [Fintype m] (b : OrthonormalBasis m ℂ H) (v : n → H) : TensorProduct ℂ (WithLp 2 (m → ℂ)) H -- L17
def IsSpread.{u_1} {V S : Type} [AddCommGroup V] [_root_.Module ℂ V] {W : Type u_1} [AddCommMonoid W] [_root_.Module ℂ W] (B : S → V →ₗ[ℂ] W) (η : ℝ) : Prop -- L26
def Data.poincare {P : Parameters} (D : Data P) : SubmoduleElem D.Column →ₗ[ℂ] SubmoduleElem (D.principalForms (D.spaceY 0)) -- L572
theorem zk.{u_1, u_2} {G : Type u_2} {H : Type u_1} [Group G] [Fintype G] [NormedAddCommGroup H] [InnerProductSpace ℂ H] {u v : G → H} (f : G → ℂ) (h : ∀ (a b : G), inner ℂ (u a) (v b) = f (a⁻¹ * b)) : inner ℂ (∑ a, u a) (∑ a, v a) = ↑(Fintype.card G) * Finset.univ.sum f -- L7
theorem zl.{u_1, u_2, u_3, u_4, u_5} {G : Type u_2} {H : Type u_5} {k : Type u_1} {n : Type u_3} {m : Type u_4} [Group G] [Fintype G] [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Field k] [Fintype n] [Fintype m] {u : G → H} [Fintype k] (π : G →* GL n k) (A : Bool → Matrix n m k) {Θ : G → ℝ} (h0 : ∀ (s : G), 0 ≤ Θ s) (hu : ∀ (a b : G), inner ℂ (u a) (u b) = ↑(Θ (a⁻¹ * b))) (Y : ℝ) (hY : 0 ≤ Y) (h : ∀ (b : Bool) (v : m → k), v ≠ 0 → ∑ s with (A b).mulVec v = (... -- L9
theorem inner_dyadSum.{u_1, u_2, u_3, u_4} {H : Type u_3} {n : Type u_4} {m : Type u_2} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Fintype n] [Fintype m] (b : OrthonormalBasis m ℂ H) {l : Type u_1} [Fintype l] (v : n → H) (w : l → H) : inner ℂ (zm b v) (zm b w) = ↑(∑ x, ∑ y, ‖inner ℂ (w y) (v x)‖ ^ 2) -- L18
theorem zn.{u_1, u_2, u_3} {H : Type u_1} {n : Type u_2} {m : Type u_3} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [Fintype n] [Fintype m] (b : OrthonormalBasis m ℂ H) [FiniteDimensional ℂ H] (P : EuclideanSpace ℂ n →ₗ[ℂ] H) (R : Module.End ℂ H) (U : Submodule ℂ (EuclideanSpace ℂ n)) (A : Submodule ℂ H) {ε : ℝ} (k : ∑ x, ‖(LinearMap.adjoint P ∘ₗ P - 1) (EuclideanSpace.single x 1)‖ ≤ ε) (h : ∀ v ∈ U, P v - R (P v) ∈ A) : ↑(Module.finrank ℂ (SubmoduleElem U))... -- L20
theorem exists_few_translates {Θ V W : Type} [AddCommGroup V] [_root_.Module ℂ V] [NormedAddCommGroup W] [InnerProductSpace ℂ W] [Module.Finite ℂ V] [Module.Finite ℂ W] {B : Θ → V →ₗ[ℂ] W} {η : ℝ} (hη : 0 < η) (h : IsSpread B η) [Nontrivial V] : ∃ t, ↑t.card * ↑(Module.finrank ℂ V) ≤ 5 * ↑(Module.finrank ℂ W) * Real.log (1 + η⁻¹) ∧ (1 - 4 * η) * ↑(Module.finrank ℂ W) ≤ ↑(Module.finrank ℂ (SubmoduleElem (⨆ s ∈ t, (B s).range))) -- L29
-- ... (+20 additional declarations in src/New/Filling/FillingTheorem.lean)
```

### `New.Filling.LatticeChart` (`src/New/Filling/LatticeChart.lean`)
- **Imports (1):** `New.Filling.CrudeBoundDefs`
- **Declarations:** `11` theorems/lemmas, `0` definitions/inductives (`13` reachable kernel constants)
```lean
theorem Filling.continuous_besselFn {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} [σ : Side] (i : S.BesselCoord) : Continuous fun x ↦ S.besselFn x i -- L5
theorem Filling.continuous_besselKernel {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} [σ : Side] {γ : ↥(S.G E)} : Continuous (S.besselKernel γ) -- L6
theorem Filling.enorm_besselKernel {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} [σ : Side] {γ : ↥(S.G E)} (y : NumberField.InfinitePlace E → ↥𝔰.G₁) : ‖S.besselKernel γ y‖ₑ = (∏ v, ‖((S.besselSys v).W σ) (y v)‖ₑ) * ∏ v, ‖((S.besselSys v).W σ) (((S.ratToInf γ)⁻¹ * y) v)‖ₑ -- L8
theorem Filling.enorm_amplitude_le {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} [σ : Side] {γ : ↥(S.G E)} (c c' : S.Classes) : ‖S.amplitude c c' γ‖ₑ ≤ S.amplitudeAbs c c' γ -- L9
theorem Filling.isIntMatrix_middleBaseChange_mul.{u_1} {E : Type} [Field E] [CMType E] {𝔰 : Shape} (S : Filling E 𝔰) {m : Type u_1} {l : Matrix 𝔰.κ m (𝔸f E)} : (IsIntMatrix (Ô E) (Filling.scaleAt (↑S.piBar⁻¹) 𝔰.k₀ * l) → IsIntMatrix (Ô E) (middleBaseChange 𝔰 S.piBar * l)) ∧ (IsIntMatrix (Ô E) (middleBaseChange 𝔰 S.piBar * l) ↔ IsIntMatrix (Ô E) l ∧ ∀ (j : m), l 𝔰.k₀ j ∈ ↥(Ô E) ∙ ↑S.piBar) -- L13
theorem Filling.forall_inclHFin_sub_one_iff {E : Type} [Field E] [CMType E] {𝔰 : Shape} (S : Filling E 𝔰) {k : ↥(U 1)} (P : 𝔸f E → Prop) : P 0 → ((∀ (a b : 𝔰.BesselIndex), P ((↑↑(S.inclHFin k) - 1) a b)) ↔ ∀ (a : 𝔰.κ ⊕ Unit) (b : 𝔰.κ), P ((middleBaseChange 𝔰 S.piBar * ((↑↑k - 1) * Filling.scaleAt (star ↑S.piBar⁻¹) 𝔰.k₀)) a b)) -- L14
-- ... (+5 additional declarations in src/New/Filling/LatticeChart.lean)
```

### `New.Filling.LevelBridge` (`src/New/Filling/LevelBridge.lean`)
- **Imports (2):** `Lib.Adelic.Transference.MassBasic`, `New.Filling.BesselSystem`
- **Declarations:** `87` theorems/lemmas, `70` definitions/inductives (`174` reachable kernel constants)
```lean
inductive Filling (E : Type) [Field E] [CMType E] (𝔰 : Shape) : Type 1 -- L6
def Filling.chosenPlaces {E : Type} [Field E] [CMType E] {𝔰 : Shape} (self : Filling E 𝔰) : Fin 2 → Set (FinPlace E) -- L7
def Filling.b {E : Type} [Field E] [CMType E] {𝔰 : Shape} (self : Filling E 𝔰) : ℝ -- L7
def Filling.N {E : Type} [Field E] [CMType E] {𝔰 : Shape} (self : Filling E 𝔰) : ℕ -- L7
theorem Filling.aut_columnLevel {E : Type} [Field E] [CMType E] {𝔰 : Shape} (self : Filling E 𝔰) (g : Gf E 𝔰.κ) : classAut (stdSpace E 𝔰.κ).Γf self.columnLevel g = ⊥ -- L9
theorem Filling.hasFiniteType_columnLevel {E : Type} [Field E] [CMType E] {𝔰 : Shape} (self : Filling E 𝔰) : IsLevel self.columnLevel -- L9
theorem Filling.piBar_mul_star {E : Type} [Field E] [CMType E] {𝔰 : Shape} (self : Filling E 𝔰) : ↑self.piBar * star ↑self.piBar = ↑self.N -- L11
theorem Filling.N_prime {E : Type} [Field E] [CMType E] {𝔰 : Shape} (self : Filling E 𝔰) : Nat.Prime self.N -- L12
-- ... (+149 additional declarations in src/New/Filling/LevelBridge.lean)
```

### `New.Filling.LinkPairing` (`src/New/Filling/LinkPairing.lean`)
- **Imports (1):** `New.Filling.BoxPartition`
- **Declarations:** `9` theorems/lemmas, `0` definitions/inductives (`23` reachable kernel constants)
```lean
theorem Filling.HasLevel.j2 {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {j : Fin (𝔰.ϱ + 1 + 1)} {γ : ↥(S.G E)} (h : S.HasLevel j γ) : have r := Equiv.sumCompl fun x ↦ ↑x < ↑j; have m := isotropicFramePair γ; have f := Sum.map (⇑r) (⇑r ∘ Sum.inl); have s := (Matrix.diagonal 1).submatrix id (Sum.inr ∘ Sum.inr ∘ ⇑r ∘ Sum.inr); have p := (framePair γ).submatrix id (Sum.map (fun x ↦ 𝔰.top) fun x ↦ 𝔰.top); have P := (m.submatrix id f).fromCols (s.fr... -- L8
theorem Filling.s20_j3 {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {c c' : S.Classes} {j : Fin (𝔰.ϱ + 1 + 1)} {γ : ↥(S.G E)} {τ : Type} [StablyUnram E] [Fintype τ] {t : S.GRes} (hk : γ ∈ S.termsOver c t c') (hj : S.HasLevel j γ) {v : Matrix (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) τ E} (hv : HasLeftInv v) (hL : colSpan v = link γ) : have k := S.termPosition c c' γ; have w := ↑(S.xRowsIndex j k) * ↑(S.xRowsIndex j k⁻¹) * ↑(S.saturationIndex k); ∃ e, Fil... -- L28
theorem Filling.HasIntegralLifts.j4 {E : Type} [Field E] [CMType E] {𝔰 : Shape} {τ : Type} {S : Filling E 𝔰} {c : S.Classes} {γ : ↥(S.G E)} {m : Matrix (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) τ (𝔸f E)} (c' : S.Classes) : Filling.HasIntegralLifts c γ m → have k := S.termPosition c c' γ; have T := S.latMiddle (𝔸f E); ∃ n, IsIntMatrix (Ô E) n ∧ Filling.zFormPair T * linkMatrix k * n = Filling.finAdeleMat (Filling.zFormPair (S.ratMiddle E)) * m ∧ (isotropicFramePair k).con... -- L72
theorem Filling.HasIntegralLifts.j5 {E : Type} [Field E] [CMType E] {𝔰 : Shape} {τ : Type} {S : Filling E 𝔰} {c : S.Classes} [StablyUnram E] [Fintype τ] {γ : ↥(S.G E)} {m : Matrix (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) τ E} {s : ℕ} {y : Matrix (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex) (Fin s) E} {f : GL (τ ⊕ Fin s) (𝔸f E)} (o : m.conjTranspose * S.linkMetric * y = 0) : Filling.HasIntegralLifts c γ (Filling.finAdeleMat (m.fromCols y) * ↑f) → ∃ a v z, Filling.HasIntegralLifts c γ... -- L80
theorem Filling.HasLevel.j6 {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {γ : ↥(S.G E)} {j : Fin (𝔰.ϱ + 1 + 1)} (h : S.HasLevel j γ) : ∃ a y, Sum.elim (Sum.elim a (-1)) (Sum.elim 0 y) ∈ link γ ∧ S.termDisc γ = leadingMinor (S.frameProducts γ) j * star (leadingMinor (S.frameProducts γ) j) * (1 - star (y ()) * y ()) -- L87
theorem Filling.one_le_xRowsIndex_and_saturationIndex {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {c : S.Classes} [StablyUnram E] {c' : S.Classes} {γ : ↥(S.G E)} {j : Fin (𝔰.ϱ + 1 + 1)} {s : S.GRes} (h : γ ∈ S.termsOver c s c') (hc : S.HasLevel j γ) : 1 ≤ S.xRowsIndex j (S.termPosition c c' γ) ∧ 1 ≤ S.saturationIndex (S.termPosition c c' γ) ∧ 0 < S.classGauge j c c' γ -- L91
-- ... (+3 additional declarations in src/New/Filling/LinkPairing.lean)
```

### `New.Filling.NearTerms` (`src/New/Filling/NearTerms.lean`)
- **Imports (5):** `Lib.General.Algebra.LatticeComplement`, `Lib.Shimura.IntegralModel.NeatLevel`, `New.Filling.LatticeChart`, `New.Filling.StableCells`, `New.RealPlace.FrameNorm`
- **Declarations:** `35` theorems/lemmas, `3` definitions/inductives (`58` reachable kernel constants)
```lean
def Filling.finAdeleMat {E m n : Type} [Field E] [NumberField E] (M : Matrix m n E) : Matrix m n (𝔸f E) -- L10
def Filling.sublatticeBasis {E P σ : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype P] [Fintype σ] [StablyUnram E] {L : Matrix σ P (𝔸f E)} {H : Matrix P σ (𝔸f E)} (u : L * H = 1) (V : Submodule E (σ → E)) {s : ℕ} (hs : Module.finrank E (SubmoduleElem V) = s := by rfl) : { m // IsPrimitiveMatrix (Ô E) (H * m) ∧ ∃ y a, HasLeftInv y ∧ colSpan y = V ∧ m = Filling.finAdeleMat y * ↑a } -- L22
def Filling.sublatticeDisc {E P σ : Type} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype P] [Fintype σ] [StablyUnram E] {L : Matrix σ P (𝔸f E)} {H : Matrix P σ (𝔸f E)} (u : L * H = 1) (V : Submodule E (σ → E)) : ℝ -- L24
theorem Filling.finAdeleMat_conjTranspose {E m n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] (M : Matrix m n E) : Filling.finAdeleMat M.conjTranspose = (Filling.finAdeleMat M).conjTranspose -- L11
theorem Filling.map_conjTranspose {E m n : Type} [Field E] [NumberField E] [NumberField.IsCMField E] (M : Matrix m n E) (φ : E →+* ℂ) : M.conjTranspose.map ⇑φ = (M.map ⇑φ).conjTranspose -- L12
theorem Filling.finAdeleMat_smul {E m n : Type} [Field E] [NumberField E] (M : Matrix m n E) (a : E) : Filling.finAdeleMat (a • M) = (algebraMap E (𝔸f E)) a • Filling.finAdeleMat M -- L14
theorem Filling.mul_eq_zero_of_range_le_ker {P σ τ k : Type} [Fintype P] [Field k] {y : Matrix P τ k} {A : Matrix σ P k} [Fintype τ] : colSpan y ≤ A.mulVecLin.ker → A * y = 0 -- L16
theorem Filling.exists_basis_extend_ker {P σ k : Type} [Fintype P] [Field k] {A : Matrix σ P k} [Fintype σ] {x : Matrix P σ k} (h : (A * x).det ≠ 0) {L : Submodule k (P → k)} (hL : colSpan x ≤ L) : ∃ s y, Module.finrank k (SubmoduleElem (L ⊓ A.mulVecLin.ker)) = s ∧ HasLeftInv (x.fromCols y) ∧ colSpan (x.fromCols y) = L ∧ colSpan y ≤ L ∧ A * y = 0 ∧ ∀ (t : Fin s → k), y.mulVec t ∈ colSpan x → t = 0 -- L18
-- ... (+30 additional declarations in src/New/Filling/NearTerms.lean)
```

### `New.Filling.PoincareSeries` (`src/New/Filling/PoincareSeries.lean`)
- **Imports (3):** `New.DiscreteSeries.BesselExistence`, `New.Filling.AmplitudeSums`, `New.Seesaw.GradingsOfY`
- **Declarations:** `14` theorems/lemmas, `9` definitions/inductives (`30` reachable kernel constants)
```lean
inductive Filling.Fits {E : Type} {𝔰 : Shape} {ε : 𝔰.BesselIndex → ℤˣ} [Field E] [CMType E] [p : Frame 𝔰 ε] (S : Filling E 𝔰) (V : Space E 𝔰.BesselIndex ε) (l : NumberField.InfinitePlace E → HCParam ε) (kw : NumberField.InfinitePlace E → ℕ → ℕ) (Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)) (η : Gf E 𝔰.κ) : Prop -- L8
def Filling.stdPrincipalLevel {E : Type} {𝔰 : Shape} [Field E] [CMType E] (S : Filling E 𝔰) : OpenSubgroup (Gf E 𝔰.BesselIndex) -- L15
def Filling.Fits.ratEquiv {E : Type} {𝔰 : Shape} {ε : 𝔰.BesselIndex → ℤˣ} [Field E] [CMType E] [p : Frame 𝔰 ε] {S : Filling E 𝔰} {V : Space E 𝔰.BesselIndex ε} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} (X : S.Fits V l kw Y η) : ↥(S.G E) ≃* ↥V.Γ -- L20
def Filling.Fits.adelicEquiv {E : Type} {𝔰 : Shape} {ε : 𝔰.BesselIndex → ℤˣ} [Field E] [CMType E] [p : Frame 𝔰 ε] {S : Filling E 𝔰} {V : Space E 𝔰.BesselIndex ε} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} (X : S.Fits V l kw Y η) : G E ε ≃* ↥(S.G (𝔸 E)) -- L21
theorem Filling.Fits.index_eq {E : Type} {𝔰 : Shape} {ε : 𝔰.BesselIndex → ℤˣ} [Field E] [CMType E] [p : Frame 𝔰 ε] {S : Filling E 𝔰} {V : Space E 𝔰.BesselIndex ε} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} (self : S.Fits V l kw Y η) : Y.indexEquiv = 𝔰.besselIndexEquiv -- L10
theorem Filling.Fits.point_eq {E : Type} {𝔰 : Shape} {ε : 𝔰.BesselIndex → ℤˣ} [Field E] [CMType E] [p : Frame 𝔰 ε] {S : Filling E 𝔰} {V : Space E 𝔰.BesselIndex ε} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} (self : S.Fits V l kw Y η) : ∃ k, (∀ (i : Fin 2) (w : ↑(S.chosenPlaces i)), (intGL.map (reduceAt ↑w)) k = 1) ∧ ∃ u, V.xFin = u • ↑((toBesselH 𝔰 ↑S.N) η) * S.... -- L12
theorem Filling.Fits.central {E : Type} {𝔰 : Shape} {ε : 𝔰.BesselIndex → ℤˣ} [Field E] [CMType E] [p : Frame 𝔰 ε] {S : Filling E 𝔰} {V : Space E 𝔰.BesselIndex ε} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} (self : S.Fits V l kw Y η) (a : Gf E 𝔰.κ) : Commute η a -- L14
theorem Filling.Fits.adelicEquiv_ratEquiv {E : Type} {𝔰 : Shape} {ε : 𝔰.BesselIndex → ℤˣ} [Field E] [CMType E] [p : Frame 𝔰 ε] {S : Filling E 𝔰} {V : Space E 𝔰.BesselIndex ε} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} (X : S.Fits V l kw Y η) (γ : ↥(S.G E)) : X.adelicEquiv ↑(X.ratEquiv γ) = S.ratToAdelic γ -- L22
-- ... (+15 additional declarations in src/New/Filling/PoincareSeries.lean)
```

### `New.Filling.RowDimension` (`src/New/Filling/RowDimension.lean`)
- **Imports (2):** `New.Rows.Separation`, `New.Trace.GoodFormTransfer`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`0` reachable kernel constants)
```lean
lemma Data.decrPosition_paramW {P} (D:Data P) v i:decrPosition (D.paramW v) i=D.basisNumber i -- L3
```

### `New.Filling.StableCells` (`src/New/Filling/StableCells.lean`)
- **Imports (1):** `New.Filling.CrudeBoundDefs`
- **Declarations:** `13` theorems/lemmas, `0` definitions/inductives (`17` reachable kernel constants)
```lean
theorem splitGram_mulVec.{u_1} {F : Type u_1} [CommRing F] {𝔰 : Shape} {T : 𝔰.Form F} (v : 𝔰.BesselIndex → F) : T.splitGram.mulVec v = Sum.elim (fun x ↦ v (eStar x)) (Sum.elim (Matrix.mulVec T fun x ↦ v (Sum.inr (Sum.inl x))) fun x ↦ v (Sum.inl x)) -- L6
theorem linkMatrix_mulVec.{u_1} {F : Type u_1} [CommRing F] [StarRing F] {𝔰 : Shape} {T : 𝔰.Form F} {γ : ↥T.G} (t : 𝔰.BesselIndex → F) : (linkMatrix γ).mulVec t = Sum.elim (fun x ↦ t (Sum.inr (Sum.inl x))) fun x ↦ (↑↑γ⁻¹).mulVec t (Sum.inr (Sum.inl x)) -- L7
theorem isotropicFramePair_mulVec_eq_zero_iff.{u_1} {F : Type u_1} [CommRing F] [StarRing F] {𝔰 : Shape} {T : 𝔰.Form F} {γ : ↥T.G} {t : 𝔰.BesselIndex → F} : t ∈ ((isotropicFramePair γ).conjTranspose * T.splitGram).mulVecLin.ker ↔ (∀ (a : Fin 𝔰.ϱ), t (eStar a) = 0) ∧ ∀ (a : Fin 𝔰.ϱ), (↑↑γ⁻¹).mulVec t (eStar a) = 0 -- L8
theorem mem_link.{u_1} {F : Type u_1} [CommRing F] [StarRing F] {𝔰 : Shape} {T : 𝔰.Form F} {γ : ↥T.G} {p : 𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex → F} : p ∈ link γ ↔ ∃ a, (↑↑γ).mulVec (Sum.elim a (Sum.elim (p ∘ Sum.inr) 0)) ∘ Sum.inr = Sum.elim (p ∘ Sum.inl) 0 -- L12
theorem IsNormalForm.inv.{u_1} {F : Type u_1} [CommRing F] [StarRing F] {𝔰 : Shape} {T : 𝔰.Form F} {j : ℕ} {γ : ↥T.G} : IsNormalForm j γ → IsNormalForm j γ⁻¹ -- L16
theorem Filling.exists_frameImage_eq_of_isNormalForm.{u_1} {F : Type u_1} [CommRing F] [StarRing F] {𝔰 : Shape} {T : 𝔰.Form F} {γ : ↥T.G} {j : Fin (𝔰.ϱ + 2)} (h : IsNormalForm (↑j) γ) (y : Fin (𝔰.ϱ + 1) → F) : ∃ x y', (∀ (a : Fin (𝔰.ϱ + 1)), ↑j ≤ ↑a → y' a = y a) ∧ (frameImage 1).mulVec x = (frameImage ↑↑γ).mulVec y' -- L19
-- ... (+7 additional declarations in src/New/Filling/StableCells.lean)
```

### `New.Filling.ThinClasses` (`src/New/Filling/ThinClasses.lean`)
- **Imports (2):** `New.Filling.AmplitudeSums`, `New.RealPlace.VolumeKernel`
- **Declarations:** `12` theorems/lemmas, `6` definitions/inductives (`29` reachable kernel constants)
```lean
def Filling.energy.{u_1} {E : Type} [Field E] [CMType E] {𝔰 : Shape} {V : Type u_1} {S : Filling E 𝔰} [NormedAddCommGroup V] (A : S.Classes → S.GRes → S.Classes → V) (Ω : Set S.GRes) : ℝ -- L11
def Filling.linkEnergy {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} (T : Set ↥(S.G E)) (Ω' : Set S.GRes) [Side] (R : Set (Submodule E (𝔰.MiddleIndex ⊕ 𝔰.MiddleIndex → E))) : ENNReal -- L12
def Filling.classSize {E : Type} [Field E] [CMType E] {𝔰 : Shape} (S : Filling E 𝔰) (j : Fin (𝔰.ϱ + 2)) (x : ℝ) : ℝ -- L38
def Filling.boxCutoff {E : Type} [Field E] [CMType E] {𝔰 : Shape} (S : Filling E 𝔰) (c : S.Classes) (x : NumberField.InfinitePlace E → ↥𝔰.G₁) : ENNReal -- L59
theorem Filling.amplitudeSum_split {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} (T : Set ↥(S.G E)) [StablyUnram E] [S.IsAdmissible] (U : Set ↥(S.G E)) [Side] : S.amplitudeSum T = S.amplitudeSum (T ∩ Uᶜ) + S.amplitudeSum (T ∩ U) -- L15
theorem Filling.energy_add_le.{u_1} {E : Type} [Field E] [CMType E] {𝔰 : Shape} {V : Type u_1} {S : Filling E 𝔰} [NormedAddCommGroup V] {ε : ℝ} {A B : S.Classes → S.GRes → S.Classes → V} {Ω : Set S.GRes} (hε : 0 < ε) : Filling.energy (A + B) Ω ≤ (1 + ε) * Filling.energy A Ω + (1 + ε⁻¹) * Filling.energy B Ω -- L19
theorem Filling.energy_sub_cut_le {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} [StablyUnram E] [S.IsAdmissible] (U : Set ↥(S.G E)) {Ω : Set S.GRes} : Filling.energy (S.amplitudeSum U - S.amplitudeSum U) Ω ≤ (S.b ^ 30)⁻¹ * S.besselEnergy -- L23
theorem Filling.IsNear.le_classSize_and_cellMass_le {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {γ : ↥(S.G E)} [ok : S.IsAdmissible] (n : S.IsNear γ) (N : 1 ≤ S.termDiscNorm γ) : (S.b ^ (𝔰.k ^ 3 * numInfPlaces E))⁻¹ ≤ S.classSize ⊤ (S.termDiscNorm γ) ∧ ∏ v, cellMass (S.ratToInf γ v) (S.besselSys v).deg S.boxSize ↑(Fintype.card (S.besselSys v).I) ≤ (S.unipCovolume * S.classSize ⊤ (S.termDiscNorm γ) / 2) ^ 2 -- L39
-- ... (+10 additional declarations in src/New/Filling/ThinClasses.lean)
```

### `New.Filling.UnipotentCovolume` (`src/New/Filling/UnipotentCovolume.lean`)
- **Imports (3):** `Lib.General.NumberTheory.FundamentalDomains`, `New.Filling.BoxPartition`, `New.RealPlace.BesselOrthonormal`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`6` reachable kernel constants)
```lean
theorem Filling.lintegral_classCutoff_eq_unipCovolume {E : Type} [Field E] [CMType E] [StablyUnram E] {𝔰 : Shape} (S : Filling E 𝔰) (c : S.Classes) [S.IsAdmissible] (y : NumberField.InfinitePlace E → ↥𝔰.G₁) : (∫⁻ (u : NumberField.InfinitePlace E → ↥besselU), S.classCutoff c fun v ↦ ↑(u v) * y v ∂MeasureTheory.Measure.pi fun x ↦ Shape.besselHaar) = ENNReal.ofReal S.unipCovolume -- L9
```

## New.Forms

### `New.Forms.AuxiliaryPair` (`src/New/Forms/AuxiliaryPair.lean`)
- **Imports (2):** `Lib.Weil.Lift.Staircase`, `New.Rows.StackedDeterminants`
- **Declarations:** `14` theorems/lemmas, `5` definitions/inductives (`23` reachable kernel constants)
```lean
def LevelPlaces.TwistGL.{u_1} {E : Type} [Field E] [CMType E] (S : LevelPlaces E) (n : Type u_1) [Fintype n] : Type u_1 -- L4
def LevelPlaces.twistLift {E n : Type} [Field E] [CMType E] [Fintype n] (S : LevelPlaces E) (A : S.TwistGL n) : ↥(Kf E n) -- L7
def AuxPair.levelIndicator {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] (O : AuxPair E n n') (y : Matrix n' n (O.levelModulus 1).ResRing) : ℂ -- L8
def AuxPair.paramV {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] (O : AuxPair E r n) (w : NumberField.InfinitePlace E) (i : n) : ℤ -- L23
theorem AuxPair.upsilon_eq_sum {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] [WeilData E] (O : AuxPair E n n') : ↑O.auxDatum = ∑ A, (O.pairThetaKernel.ω ((1, ↑(O.twistLift A)), 1)) (modDatum O.W (stdSpace E n') (O.levelModulus 1) O.levelIndicator vacVector) -- L12
theorem AuxPair.pairWeil_upsilon {E n n' : Type} [Field E] [CMType E] [Fintype n] [Fintype n'] [WeilData E] (O : AuxPair E n n') (k : ↥(Kf E n)) (k' : ↥(Kf E n')) (j : ↥(auxLevel O.toLevelPlaces O.incl)) (h : (Kf.reduceFamily O.placeAt) k' = (firstBlockHom O.toLevelPlaces O.incl) ((Kf.reduceFamily O.chosenPlace) k) * ↑j) : (O.pairThetaKernel.ω ((1, ↑k), 1, ↑k')) ↑O.auxDatum = ((∏ i, (O.ψ (O.chosenPlace i)) (↑((Kf.reduceFamily O.chosenPlace) k i)).det)⁻¹ * O.aux... -- L15
theorem AuxPair.isHCParam_paramV {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] (O : AuxPair E r n) : IsHCParam O.κ O.detExp O.paramV -- L24
theorem AuxPair.FitsParams.paramsCorrespond {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} {l : NumberField.InfinitePlace E → r → ℤ} (self : O.FitsParams l) : ParamsCorrespond (fun x ↦ ↑(negCount O.signs)) (fun x ↦ ↑(Fintype.card n / 2) + O.weight x) l O.paramV O.signs 1 -- L26
-- ... (+11 additional declarations in src/New/Forms/AuxiliaryPair.lean)
```

## New.Lift

### `New.Lift.CokernelKillers` (`src/New/Lift/CokernelKillers.lean`)
- **Imports (2):** `Lib.PadicHodge.BlochKato.BlochKato`, `New.Lift.HodgeExpansion`
- **Declarations:** `19` theorems/lemmas, `17` definitions/inductives (`0` reachable kernel constants)
```lean
structure KummerChart.PairingSide (O:Coeffs) extends kerLattice : JumpLattice O -- L7
abbrev KummerChart.PairingSide.extLattice -- L10
abbrev KummerChart.PairingSide.trivLattice:JumpLattice O -- L13
abbrev KummerChart.PairingSide.projTriv:S.extLattice.Hom S.trivLattice -- L14
lemma zq:∀ x,S.wittFst (n•x)=n•S.wittFst x+S.trivLattice.wittMap S.kerLattice (.fst ..∘ₗ extensionRep S.α (snd n)∘ₗ .inr ..) (n•S.projTriv.wittMap x) -- L22
lemma Pairing.zr x y:n•P.wittPairing x y=P.wittPairing (n•x) (n•y) -- L23
lemma Pairing.ScaledCupBounds.of_isSafe {e₁ e₂ e₃ c c'} x w x' (he:e₁+e₂+e₃≤e) (hx:S.projTriv.wittMap x=p^e₁•.mk 1 c) (hw:S.projTriv.wittMap w=p^e₁•.mk 1 c) (hx':S'.projTriv.wittMap x'=p^e₂•.mk 1 c') (H:∀ g:k.galMonoid,(∀ h:k.galMonoid,P.IsSafe e₃ (g•x - x) (g•(h•x' - x')))∧P.IsSafe e₃ (w - x) (g•x' - x')∧P.IsSafe e₃ (g•w - w) (g•(φ•x' - x'))∧P.IsSafe e₃ (φ•x - w) (g•φ•x' - φ•x')):P.ScaledCupBounds e c c' -- L26
lemma sum_twoWindows_le {n p d} {c:ℤ} (m H:ℕ) (e:n≤p*m) (hH : |c| + n≤H):(twoWindows n c).sum (padicValInt p · + d)≤(4*m+2)*p.log H+(4*n+2)*d -- L57
-- ... (+28 additional declarations in src/New/Lift/CokernelKillers.lean)
```

### `New.Lift.ExponentLattices` (`src/New/Lift/ExponentLattices.lean`)
- **Imports (1):** `Lib.PadicHodge.WachGamma.GaloisOnFrames`
- **Declarations:** `27` theorems/lemmas, `4` definitions/inductives (`0` reachable kernel constants)
```lean
def Lift.KummerChart.cost a n -- L7
def withExponents:Submodule Ainf L.Ambient -- L39
abbrev locLetterPart -- L40
def coordRetract -- L90
lemma Lift.KummerChart.exists_depth_step (hn:n≠0):∃ g:galMonoid,∃ ω : _ˣ,∃ υ X,g•(k.frobE a).1=↑ω * k.frobE a∧(∀ s:k.S,(k.frobE a).1∣g•s - s)∧(k.frobE a).1∣υ * X - p^cost a n∧zTau*X=(ω ^ n).1 - 1 -- L10
lemma Lift.KummerChart.exists_depth_step_zero:∃ t:Fin (p^cost a 0)→ galMonoid,∀ (g:galMonoid) (s:k.S),(k.frobE a).1∣g•∑ l,t l•s.1 - ∑ l,t l•s.1 -- L29
lemma valueAt_zero:L.valueAt 0 μ x = μ x -- L42
lemma zs:(k.frobE a).1•x∈kisinLocAinf↔x∈kisinLocAinf -- L43
-- ... (+23 additional declarations in src/New/Lift/ExponentLattices.lean)
```

### `New.Lift.ExponentTheorems` (`src/New/Lift/ExponentTheorems.lean`)
- **Imports (2):** `Lib.PadicHodge.Crystalline.GoodCriterion`, `New.Lift.CokernelKillers`
- **Declarations:** `37` theorems/lemmas, `17` definitions/inductives (`0` reachable kernel constants)
```lean
noncomputable abbrev Lift.KummerChart.wK {p:ℕ} [ThePrime p] [Γ:GroupOverGp p] {k:KummerChart Γ} O:JumpLattice O -- L5
abbrev kJ:S.Hom S.extLattice -- L10
noncomputable abbrev wJ -- L11
noncomputable def qZ o -- L12
lemma kU (i:Letter):i.stepBack 0=i -- L9
lemma wL:∀ y,wittFst _ (S.kJ.wittMap y)=y∧S.projTriv.wittMap (S.kJ.wittMap y)=0 -- L19
lemma wX {u v:_→ _} (h:∀ i,u i∈S.extLattice.letterPart i∧v i∈S'.extLattice.letterPart i) (f:∀ i,P.IsSafe κ (u i) (v i)):P.IsSafe κ (∑ i,u i) (∑ i,v i) -- L20
lemma kM (W:Submodule BdRPlus _) {μ} (h:μ∈S.forms) (m:∀ t,μ (.mk 1 t)∈W):∃ ν∈S.extLattice.forms,S.extLattice.ainfLattice≤ (W.restrictScalars _).comap ν∧ν∘ₗS.kJ.wittMap=μ -- L25
-- ... (+46 additional declarations in src/New/Lift/ExponentTheorems.lean)
```

### `New.Lift.HodgeExpansion` (`src/New/Lift/HodgeExpansion.lean`)
- **Imports (1):** `New.Lift.ExponentLattices`
- **Declarations:** `14` theorems/lemmas, `5` definitions/inductives (`0` reachable kernel constants)
```lean
abbrev s21_z0 -- L8
def s21_q6 -- L9
abbrev s21_v7 (lo hi:ℕ→ ℤ→ ℤ) a u -- L11
abbrev wittPairing:A.Ambient→ₗ[WittCFlat] L.Ambient→ₗ[WittCFlat] C.Ambient -- L26
lemma jF (hk:IsUnramified):(↑p∣n→ n=0)→ k.cost a n≤ 3*a -- L10
lemma zU {lo hi} (hx:x∈withExponents i lo) (H:x∈s21_q6 (withExponents i hi)):x∈withExponents i (s21_v7 lo hi) -- L12
lemma jY (c:localFieldOf k.Γ'):∀ g:k.galMonoid,g•(c:BdR)=c -- L13
lemma kR a n:∃ m,∃ t:Fin m→ galMonoid,∃ υ:Ainf,∀ x∈kisinLoc,∀ μ∈L.forms,(∃ c:localFieldOf Γ',valueAt a μ x-c∈hodgeFil n)→ ∃ c:localFieldOf Γ',valueAt a μ (p^cost a n•x+∑ l,υ•zTauUnit⁻¹•(t l•x-x))-c∈hodgeFil (n+1) -- L14
-- ... (+11 additional declarations in src/New/Lift/HodgeExpansion.lean)
```

## New.Main

### `New.Main` (`src/New/Main.lean`)
- **Imports (3):** `Lib.Analytic.QuadraticTwist.ZeroFreeTwist`, `New.Endgame.LongForms`, `Statements`
- **Declarations:** `11` theorems/lemmas, `0` definitions/inductives (`24` reachable kernel constants)
```lean
theorem entireL_ne_zero_of_primeError_le {M : ℕ} [NeZero M] {a : ZMod M} {β : ℝ} (hβ : 1 / 2 < β) (ha : IsUnit a) (h : ∀ (d : Nat.Primes), ↑↑d = a → (↑d % 8 = 7 ∧ M.Coprime ↑d) ∧ ∀ᶠ (x : ℝ) in Filter.atTop, primeError (↑d) M x ≤ x ^ (β - 1)) (ρ : ℂ) (hρ : β < ρ.re) (χ : DirichletCharacter ℂ M) : entireL χ ρ ≠ 0 -- L7
theorem IsPolar.eventually_moment_le {E : ℝ → ℝ} {r : ℂ → ℂ} (h : IsPolar E r) : ∀ᶠ (R : ℝ) in nhdsWithin 3 (Set.Ioi 3), ∀ᶠ (t : ℝ) in Filter.atTop, (∀ v ≥ 0, |E v| ≤ t * Real.exp v) ∧ ∀ (k : ℕ), have F := fun v ↦ v ^ k * Real.exp (-3 * v) * E v; MeasureTheory.IntegrableOn F (Set.Ioi 0) MeasureTheory.volume ∧ |∫ (v : ℝ) in Set.Ioi 0, F v| ≤ ↑k.factorial * t / R ^ k -- L13
theorem IsPolar.exists_window_sub_mul_le {E : ℝ → ℝ} {r : ℂ → ℂ} {E' : ℝ → ℝ} {r' : ℂ → ℂ} (h : IsPolar E r) (h' : IsPolar E' r') : ∀ᶠ (t : ℝ) in Filter.atTop, ∀ X ∈ Set.Icc 0 (Real.exp t), ∃ u ∈ Set.Icc t (t ^ 2), E u - X * E' u ≤ Real.exp (-t) -- L37
theorem exists_three_term_free.{u_1, u_2} {G : Type u_1} {H : Type u_2} [CommGroup G] [CommGroup H] (φ : G →* H) (c g : G) (n M L : ℕ) (hL : 0 < L) (h : (L * M) ^ n ≤ orderOf (φ g)) : ∃ T, (∀ σ ∈ T, ∃ e, σ = c * g ^ e) ∧ ↑M ^ n / (↑n * ↑M ^ 2) ≤ ↑T.card ∧ ∀ (i j : ℕ), 0 < i → i < j → j ≤ L → ∀ σ ∈ T, ∀ τ ∈ T, ∀ ρ ∈ T, φ (τ / σ) ^ j = φ (ρ / σ) ^ i → φ (τ / σ) = 1 -- L61
theorem exists_mul_principal.{u_1} {K : Type u_1} [Field K] [NumberField K] {I J : Fin (NumberField.classNumber K + 1) → FinPlace K} (H : ∀ (i : Fin (NumberField.classNumber K + 1)), Submodule.IsPrincipal ((I i).asIdeal * (J i).asIdeal)) : ∃ i j, i ≠ j ∧ Submodule.IsPrincipal ((I i).asIdeal * (J j).asIdeal) -- L76
theorem exists_data (P : Parameters) {ε : ℝ} (e0 : 0 < ε / 6) (e1 : ε < 1 / 100) : ∀ᶠ (x : ℝ) in Filter.atTop, ∃ D, D.x = x ∧ Real.log D.x₁ = x ^ (ε / 6) ∧ (1e6 * Real.log x) ^ 2 ≤ Real.log D.x₁ ∧ Real.log (Real.log D.b) = ε * Real.log x ∧ ↑(towerDeg D.s) / Real.log D.b ≤ ↑D.thick.card -- L80
-- ... (+5 additional declarations in src/New/Main.lean)
```

## New.Patching

### `New.Patching.OnePrimeTie` (`src/New/Patching/OnePrimeTie.lean`)
- **Imports (3):** `Lib.GaloisRep.LocalGlobal.TypeFrobenius`, `Lib.LocalGL.TaylorWiles.AuxPlaceOperators`, `New.Selmer.RibetFirstOrder`
- **Declarations:** `6` theorems/lemmas, `2` definitions/inductives (`17` reachable kernel constants)
```lean
def zO.{u_1, u_2} {Γ : Type u_1} {R : Type u_2} [Group Γ] [Fintype Γ] [Ring R] {m : ℕ} (ρ : Γ →* R) (c : Γ →* Multiplicative (ZMod m)) : (ZMod m → ℤ) →+ R -- L25
def BaseLevel.jC {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] [Algebra E Ω] {n : Type} [Fintype n] [Nonempty n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {c : ℕ} {D : BaseLevel V κ c} {N : Isotypic V κ → GalRep ℓ E n} {L : J → FinPlace E} [V.IsStd] [WeilData E] {a : Gal(Ω/E) →* EllAdicIntegers} (hN : ∀ (x : Isotypic V κ) (g : Gal(Ω/E)), ↑((N x) g) = (algebraMap EllAdicIntegers (PadicAlgCl ℓ)) (a g) • ↑(x.galRep g)) (P : Po... -- L64
theorem kP.{u_1} {E : Type u_1} [Field E] [NumberField E] {w : FinPlace E} (N : ℕ) [NeZero N] {m : ℕ} (hm : m ∣ w.q - 1) {u : (IsDedekindDomain.HeightOneSpectrum.adicCompletion E w)ˣ} {h : u ∈ (LocInt w).unitGroup} (hu : ∀ (z : (IsLocalRing.ResidueField ↥(LocInt w))ˣ), z ∈ Subgroup.zpowers ((LocInt w).unitGroupToResidueFieldUnits ⟨u, h⟩)) : ∃ H a lg d γ, (∀ (g : ↥(Kw (Fin N) w)), (reduceGL g ∈ H ↔ ↑g ∈ blockParahoric (min 1)) ∧ (∀ (h : reduceGL g ∈ H), a ⟨reduc... -- L6
theorem vO.{u_1, u_2} {Γ : Type u_2} {R : Type u_1} [Group Γ] [Fintype Γ] [Ring R] {m : ℕ} (ρ : Γ →* R) (c : Γ →* Multiplicative (ZMod m)) (f : ZMod m → ℤ) (g : Γ) : ρ g * (zO ρ c) f = (zO ρ c) fun x ↦ f (x - Multiplicative.toAdd (c g)) -- L27
theorem BaseLevel.k4.{u_1} {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] [Algebra E Ω] {n : Type} [Fintype n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {ν c : ℕ} {D : BaseLevel V κ c} (Q : TaylorWilesPlaces E J (ℓ ^ ν)) {j : J} {r s : ↥(BaseLevel.heckeAlgebra Q.w)} {Γ : Type u_1} [Group Γ] [Fintype Γ] {ρ : Γ →* ↥(BaseLevel.integralEnd Q.w)} {c✝ : Γ →* Multiplicative (ZMod (ℓ ^ ν))} {g : ZMod (ℓ ^ ν) → ℤ} {b : ↥(BaseLevel.integr... -- L55
theorem BaseLevel.charpoly_mem_heckeAlgebra {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] [Algebra E Ω] {n : Type} [Fintype n] [Nonempty n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {c : ℕ} {D : BaseLevel V κ c} {N : Isotypic V κ → GalRep ℓ E n} {L : J → FinPlace E} [V.IsStd] [WeilData E] {a : Gal(Ω/E) →* EllAdicIntegers} (hN : ∀ (x : Isotypic V κ) (g : Gal(Ω/E)), ↑((N x) g) = (algebraMap EllAdicIntegers (PadicAlgCl ℓ)) (a g) •... -- L61
theorem BaseLevel.wY.{u_1} {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] [Algebra E Ω] {n : Type} [Fintype n] [Nonempty n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {ν c : ℕ} {D : BaseLevel V κ c} (Q : TaylorWilesPlaces E J (ℓ ^ ν)) (hQ : ∀ (j : J), BaseLevel.IsOffLevel ![] (Q.w j)) {N : Isotypic V κ → GalRep ℓ E n} [V.IsStd] [WeilData E] {a : Gal(Ω/E) →* EllAdicIntegers} (hN : ∀ (x : Isotypic V κ) (g : Gal(Ω/E)), ↑((N x) g) = ... -- L68
theorem BaseLevel.exists_diagOp_mem_ellIntegralForms {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {E : Type} [Field E] [CMType E] [Algebra E Ω] {n : Type} [Fintype n] [Nonempty n] {V : Space E n 1} {κ : Weight E} {J : Type} [Fintype J] {ν c : ℕ} {D : BaseLevel V κ c} (Q : TaylorWilesPlaces E J (ℓ ^ ν)) (hQ : ∀ (j : J), BaseLevel.IsOffLevel ![] (Q.w j)) {N : Isotypic V κ → GalRep ℓ E n} [V.IsStd] [WeilData E] {a : Gal(Ω/E) →* EllAdicIntegers} (hN : ∀ (x : Isotypic V κ) (g ... -- L108
```

## New.RealPlace

### `New.RealPlace.BandLimits` (`src/New/RealPlace/BandLimits.lean`)
- **Imports (4):** `Lib.DiscreteSeries.Bruhat.ComplexFloorMeasure`, `New.Filling.StableCells`, `New.RealPlace.BesselOrthonormal`, `New.RealPlace.LocalTheorem`
- **Declarations:** `23` theorems/lemmas, `6` definitions/inductives (`43` reachable kernel constants)
```lean
inductive RealPlaceSizes (𝔰 : Shape) (ρ : ℝ) (s : ℕ) (b : ℝ) : Prop -- L7
def RealPlaceSizes.complexLevel {𝔰 : Shape} {ρ : ℝ} {s : ℕ} {b : ℝ} (hF : RealPlaceSizes 𝔰 ρ s b) : _root_.Level { i // i ≠ 𝔰.k₀ } (𝔰.middleGram 1) 0 -- L16
def RealPlaceSizes.j9 {𝔰 : Shape} {ρ : ℝ} {s : ℕ} {b : ℝ} (hF : RealPlaceSizes 𝔰 ρ s b) : ENNReal -- L21
def RealPlaceSizes.gauge {𝔰 : Shape} {ρ : ℝ} {s : ℕ} {b L : ℝ} (hF : RealPlaceSizes 𝔰 ρ s b) (hρ : ρ ≤ L := by rfl) : Gauge hF.complexLevel -- L69
theorem RealPlaceSizes.rho_eq {𝔰 : Shape} {ρ : ℝ} {s : ℕ} {b : ℝ} (self : RealPlaceSizes 𝔰 ρ s b) : ρ = b ^ (6 * 𝔰.n + 2) -- L8
theorem RealPlaceSizes.eight_mul_r_le_rho {𝔰 : Shape} {ρ : ℝ} {s : ℕ} {b : ℝ} (self : RealPlaceSizes 𝔰 ρ s b) : 8 * ↑𝔰.r ≤ ρ -- L9
theorem RealPlaceSizes.k_eq {𝔰 : Shape} {ρ : ℝ} {s : ℕ} {b : ℝ} (self : RealPlaceSizes 𝔰 ρ s b) : 𝔰.k = s + 3 * 𝔰.n + 2 -- L10
theorem RealPlaceSizes.mul_cube_lt_s {𝔰 : Shape} {ρ : ℝ} {s : ℕ} {b : ℝ} (self : RealPlaceSizes 𝔰 ρ s b) : 10 ^ 9 * 𝔰.n ^ 3 < s -- L11
-- ... (+21 additional declarations in src/New/RealPlace/BandLimits.lean)
```

### `New.RealPlace.BesselCut` (`src/New/RealPlace/BesselCut.lean`)
- **Imports (2):** `New.DiscreteSeries.BesselExistence`, `New.RealPlace.OpenCellBound`
- **Declarations:** `2` theorems/lemmas, `0` definitions/inductives (`4` reachable kernel constants)
```lean
theorem IsBesselFunction.hasSchurBound_of_convolve_eq {𝔰 : Shape} {I : Type} {ε : 𝔰.BesselIndex → ℤˣ} [Fintype I] [p : Frame 𝔰 ε] {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {A : ℕ} {l : HCParam ε} {L : ℕ} (hg : l.HasLargeGap A) (hL : ∀ (a : 𝔰.BesselIndex), |l a| ≤ ↑L) {F : ↥𝔰.G₁ → EuclideanSpace ℂ I} (hW : IsBesselFunction rep F) (h2 : MeasureTheory.Integrable F besselQuotMeasure) (B : ℝ) : have e := fun x ↦ ↑l.formalDegree * l.psiInFrame x; convolve F e = F ... -- L7
theorem HasPeakAt.exists_cut_isCutPair {𝔰 : Shape} {I : Type} {ε : 𝔰.BesselIndex → ℤˣ} [Fintype I] [p : Frame 𝔰 ε] {rep : ↥(U 1) →* ↥(Matrix.unitaryGroup I ℂ)} {A : ℕ} {l : HCParam ε} (hg : l.HasLargeGap A) {L : ℕ} (hL : ∀ (a : 𝔰.BesselIndex), |l a| ≤ ↑L) (f : ℕ) [NeZero f] {n : ℕ} {Y : ↥𝔰.G₁ → EuclideanSpace ℂ I} {b : ℝ} {x : ↥𝔰.G₁} (H : HasPeakAt l rep Y x (b ^ n)) (hR : besselSize x ≤ b ^ (5 * 𝔰.n)) (b2 : 2000 ≤ b) (hM : n + 99 * 𝔰.r ^ 2 ≤ 𝔰.r ^ 3) (hb : ↑𝔰.... -- L32
```

### `New.RealPlace.BesselOrthonormal` (`src/New/RealPlace/BesselOrthonormal.lean`)
- **Imports (4):** `Lib.DiscreteSeries.Bessel.BesselNormInvariance`, `Lib.DiscreteSeries.Bessel.RealMeasures`, `Lib.General.Analysis.HolomorphicIntegral`, `New.RealPlace.FrameNorm`
- **Declarations:** `23` theorems/lemmas, `11` definitions/inductives (`50` reachable kernel constants)
```lean
def jU {𝔰 : Shape} (Z : 𝔰.FrameMat) : ℂ -- L8
def Shape.j1 {𝔰 : Shape} : Set 𝔰.FrameMat -- L9
def zM {𝔰 : Shape} (Z : 𝔰.FrameMat) : ℝ -- L10
def jP {𝔰 : Shape} (Z : 𝔰.FrameMat) (P : ℝ) : Prop -- L11
theorem vP {𝔰 : Shape} {Z : 𝔰.FrameMat} (h : Matrix.det Z ≠ 0) : gramDiscReal Z = ‖Matrix.det Z‖ ^ 2 * zM Z -- L20
theorem jD {𝔰 : Shape} {Z : 𝔰.FrameMat} : Z ∈ Shape.j1 ↔ 0 < gramDiscReal Z -- L22
theorem kY {𝔰 : Shape} : Continuous gramDiscReal -- L23
theorem jO {𝔰 : Shape} : IsOpen Shape.j1 -- L24
-- ... (+26 additional declarations in src/New/RealPlace/BesselOrthonormal.lean)
```

### `New.RealPlace.FrameNorm` (`src/New/RealPlace/FrameNorm.lean`)
- **Imports (1):** `New.Filling.BesselSystem`
- **Declarations:** `17` theorems/lemmas, `0` definitions/inductives (`19` reachable kernel constants)
```lean
theorem wU {𝔰 : Shape} (a : Fin (𝔰.ϱ + 1)) : Continuous fun x ↦ frameVector x a -- L4
theorem frameVector_mul {𝔰 : Shape} {y s : ↥𝔰.G₁} (hs : s ∈ besselU0 ⊔ besselH) : frameVector (s * y) = frameVector y -- L5
theorem frameVector_eq_sum {𝔰 : Shape} (a : Fin (𝔰.ϱ + 1)) {y s : ↥𝔰.G₁} (hs : s ∈ besselU) : frameVector y a = ∑ b, frameMatrix s b a • frameVector (s * y) b -- L7
theorem norm_frameVector_le {𝔰 : Shape} (a : Fin (𝔰.ϱ + 1)) {y : ↥𝔰.G₁} : ‖frameVector y a‖ ≤ ‖↑↑y‖ -- L9
theorem norm_sum_le_mul_norm_sum_frameVector.{u_1} {𝔰 : Shape} {y s : ↥𝔰.G₁} {ι : Type u_1} [Fintype ι] (e : ι → Fin (𝔰.ϱ + 1)) (c : ι → ℂ) (i : 𝔰.BesselIndex) : ‖∑ a, c a * ↑↑s i (𝔰.besselFrame (e a))‖ ≤ ‖↑↑(s * y)‖ * ‖∑ a, c a • frameVector y (e a)‖ -- L11
theorem exists_norm_le_of_besselSize_le {𝔰 : Shape} {y : ↥𝔰.G₁} {T : ℝ} (h : besselSize y ≤ T) : ∃ u ∈ besselU, ‖↑↑(u * y)‖ ≤ T -- L14
-- ... (+11 additional declarations in src/New/RealPlace/FrameNorm.lean)
```

### `New.RealPlace.LocalTheorem` (`src/New/RealPlace/LocalTheorem.lean`)
- **Imports (2):** `New.Filling.BesselSystem`, `New.RealPlace.WeightPlancherel`
- **Declarations:** `24` theorems/lemmas, `11` definitions/inductives (`51` reachable kernel constants)
```lean
def Level.headDensity {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {ι : Type} [Fintype ι] {m : ℕ} {𝔰 : Shape} (j : ℕ) {T : 𝔰.Form A} [IsHermUnit T.splitGram] (p q : ℕ → Aˣ) : _root_.Level ι T m → ENNReal -- L7
def translatePairing {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} {I : Type} [Fintype I] (W W' : ↥T.G → EuclideanSpace ℂ I) (d x y : ↥T.G) : ℂ -- L8
inductive Place.IsBessel {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {𝔰 : Shape} {T : 𝔰.Form A} {I : Type} [Fintype I] (W : ↥T.G → EuclideanSpace ℂ I) (η : Aˣ) : Prop -- L9
inductive Level.IsCut {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {ι : Type} [Fintype ι] {m : ℕ} {𝔰 : Shape} {T : 𝔰.Form A} [IsHermUnit T.splitGram] {F : _root_.Level ι T m} {I : Type} [Fintype I] (W : ↥T.G → EuclideanSpace ℂ I) : Prop -- L11
theorem Place.IsBessel.toIsBoundedMeasurable {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {𝔰 : Shape} {T : 𝔰.Form A} {I : Type} [Fintype I] {W : ↥T.G → EuclideanSpace ℂ I} {η : Aˣ} (self : Place.IsBessel W η) : IsBoundedMeasurable W -- L9
theorem Place.IsBessel.law {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {𝔰 : Shape} {T : 𝔰.Form A} {I : Type} [Fintype I] {W : ↥T.G → EuclideanSpace ℂ I} {η : Aˣ} (self : Place.IsBessel W η) (u : ↥T.G) : u ∈ besselU → ∀ (x : ↥T.G), W (u * x) = Place.ψ (↑η * simpleRootSum u) • W x -- L10
theorem Level.IsCut.toIsBessel {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {ι : Type} [Fintype ι] {m : ℕ} {𝔰 : Shape} {T : 𝔰.Form A} [IsHermUnit T.splitGram] {F : _root_.Level ι T m} {I : Type} [Fintype I] {W : ↥T.G → EuclideanSpace ℂ I} (self : Level.IsCut W) : Place.IsBessel W F.g⁻¹ -- L11
theorem Level.IsCut.exists_mul_mem_box {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {ι : Type} [Fintype ι] {m : ℕ} {𝔰 : Shape} {T : 𝔰.Form A} [IsHermUnit T.splitGram] {F : _root_.Level ι T m} {I : Type} [Fintype I] {W : ↥T.G → EuclideanSpace ℂ I} (self : Level.IsCut W) {x : ↥T.G} : W x ≠ 0 → ∃ u ∈ besselU, u * x ∈ F.boxSet -- L12
-- ... (+27 additional declarations in src/New/RealPlace/LocalTheorem.lean)
```

### `New.RealPlace.OpenCellBound` (`src/New/RealPlace/OpenCellBound.lean`)
- **Imports (2):** `New.Filling.StableCells`, `New.RealPlace.BesselOrthonormal`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`5` reachable kernel constants)
```lean
theorem BesselSystem.open_cell {𝔰 : Shape} {B : ℝ} {f : ℕ} {ρ : ℝ} {γ y : ↥𝔰.G₁} (X : BesselSystem 𝔰 B f) (hγ : 0 < gramDiscReal (realFrameGram γ)) (hy : y ∈ frameBox ρ) (hz : γ⁻¹ * y ∈ frameBox ρ) (hρ : B ≤ ρ) : ∃ A n m t, IsCompact A ∧ Measurable t ∧ (IsL2Contraction m (MeasureTheory.volume.restrict A) n fun x x_1 y ↦ match x with | (i, j) => ((X.W Side.full) (γ * t x_1 * y)).ofLp i * (starRingEnd ((fun x ↦ ℂ) j)) (((X.W Side.full) (t x_1 * y)).ofLp j)) ∧ Mea... -- L5
```

### `New.RealPlace.VolumeKernel` (`src/New/RealPlace/VolumeKernel.lean`)
- **Imports (1):** `New.Filling.LinkPairing`
- **Declarations:** `9` theorems/lemmas, `2` definitions/inductives (`16` reachable kernel constants)
```lean
def frameVolume {𝔰 : Shape} (γ : ↥𝔰.G₁) : ℝ -- L47
def frameX₀Part {𝔰 : Shape} (γ : ↥𝔰.G₁) : Matrix 𝔰.κ (Fin (𝔰.ϱ + 1)) ℂ -- L48
theorem Filling.tsum_inv_index_pow_le_of_congr {E : Type} [Field E] [CMType E] [StablyUnram E] {α π σ τ : Type} {x : ENNReal} [Fintype σ] [Fintype τ] [Fintype π] {c : (𝔸f E)ˣ} (hc : ↑c ∈ Ô E) {B : Set α} (Y : α → Matrix σ π (𝔸f E)) (hY : ∀ a ∈ B, IsIntMatrix (Ô E) (Y a)) {m : Matrix π τ (𝔸f E)} (hm : IsPrimitiveMatrix (Ô E) m) {s : ℕ} (e : τ ⊕ Fin s ≃ π) {K : Submodule (↥(Ô E)) (σ → 𝔸f E)} (hK : c • intVectors (Ô E) σ ≤ K) (n : α → ℕ) (hn : ∀ a ∈ B, submoduleIn... -- L7
theorem Filling.HasLevel.jG {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {γ : ↥(S.G E)} {j : Fin (𝔰.ϱ + 1 + 1)} (h : S.HasLevel j γ) (b : Fin (𝔰.ϱ + 1)) (hb : ↑b < ↑j → b = 𝔰.top) : have y := (frameImage ↑↑γ).mulVec ((Filling.paddedLeading j (S.frameProducts γ))⁻¹.col b); (∀ (a : Fin 𝔰.ϱ), y (eStar a) = 0) ∧ ∀ (v : NumberField.InfinitePlace E), 5 * ∑ i, ‖(Φ v) (y (𝔰.indexX₀ i))‖ ^ 2 ≤ 1 -- L19
theorem Filling.col_eq_zero_of_norm_lt_one {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {c : S.Classes} {n : Type} {l : Matrix 𝔰.κ n E} (h : IsIntMatrix (Ô E) (S.classCoordX₀ c * Filling.finAdeleMat l)) {i : n} (a : 𝔰.κ) (H : ∀ (v : NumberField.InfinitePlace E), ∑ a, ‖(Φ v) (l a i)‖ ^ 2 < 1) : l a i = 0 -- L22
theorem Filling.HasLevel.exists_frameImage_toRows₂_eq_add {E : Type} [Field E] [CMType E] {𝔰 : Shape} {S : Filling E 𝔰} {c : S.Classes} [StablyUnram E] {c' c'' : S.Classes} {γ γ' : ↥(S.G E)} {j : Fin (𝔰.ϱ + 1 + 1)} {ι : Type} [Fintype ι] (q : ι ↪ Fin 𝔰.ϱ) (h : S.HasLevel j γ) (H : ∀ a ∉ Set.range ⇑q, ↑j ≤ ↑a) (h' : S.HasLevel j γ') (e : S.frameProducts γ' = S.frameProducts γ) : have ξ := (Filling.xRows (S.frameProducts γ)).submatrix (⇑q) id; have t := (↑S.g)⁻¹ ... -- L27
theorem frameVolume_pos {𝔰 : Shape} (γ : ↥𝔰.G₁) : 0 < frameVolume γ -- L49
theorem frameVolume_mul_left {𝔰 : Shape} (γ : ↥𝔰.G₁) (hu : γ ∈ besselU0) (y : ↥𝔰.G₁) : frameVolume (γ * y) = frameVolume y -- L56
-- ... (+3 additional declarations in src/New/RealPlace/VolumeKernel.lean)
```

### `New.RealPlace.WeightPlancherel` (`src/New/RealPlace/WeightPlancherel.lean`)
- **Imports (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.DiscreteSeries.CuspKernel.CircleMean`
- **Declarations:** `109` theorems/lemmas, `40` definitions/inductives (`187` reachable kernel constants)
```lean
inductive Size {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} (T : 𝔰.Form A) : Type -- L6
def Size.ofSize {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} (self : Size T) : ℕ → Set A -- L7
def weylRatio {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} (j : ℕ) (p q : ℕ → Aˣ) : ↥T.G -- L15
def Size.vecsOfSize {A n : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} {S : Size T} (i : ℕ) : Set (n → A) -- L20
theorem Level.weightedSquareSum.induct_unfolding {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {ι : Type} [Fintype ι] {𝔰 : Shape} {T : 𝔰.Form A} {m : ℕ} [IsHermUnit T.splitGram] (F : _root_.Level ι T m) (k : ↥T.G → ↥T.G → ℂ) (x : ↥T.G) (motive : ℕ → ↥T.G → ENNReal → Prop) (case1 : ∀ (j : ℕ) (g : ↥T.G), j < 𝔰.n → (∀ (σ : ↥T.G), motive (j + 1) (σ * g) (F.weightedSquareSum k x (j + 1) (σ * g))) → motive j g ...
theorem Level.floorMeasure.fun_cases_unfolding {A : Type} [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureTheory.MeasureSpace A] [P : Place A] {ι : Type} [Fintype ι] {𝔰 : Shape} {T : 𝔰.Form A} {m : ℕ} [IsHermUnit T.splitGram] (F : _root_.Level ι T m) (l : ℕ) (motive : MeasureTheory.Measure ↥T.G → Prop) (case1 : l < 𝔰.ϱ → motive ((Place.weylLaw l).mconv (Place.heisenbergMeasure l))) (case2 : ¬l < 𝔰.ϱ → l = 𝔰.ϱ → motive F.θ) (case3 : ¬l < 𝔰.ϱ → ¬l = 𝔰.ϱ → ...
theorem Size.mul_mem_ofSize {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} (self : Size T) {i j : ℕ} {x y : A} : x ∈ self.ofSize i → y ∈ self.ofSize j → x * y ∈ self.ofSize (i + j) -- L8
theorem Size.sum_mem_ofSize {A : Type} [CommRing A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} (self : Size T) {i : ℕ} {n : Type} [Fintype n] {f : n → A} : Fintype.card n ≤ 𝔰.r + 1 → (∀ (a : n), f a ∈ self.ofSize i) → ∑ a, f a ∈ self.ofSize (i + 1) -- L9
-- ... (+141 additional declarations in src/New/RealPlace/WeightPlancherel.lean)
```

## New.Rows

### `New.Rows.Carrier` (`src/New/Rows/Carrier.lean`)
- **Imports (2):** `New.Exchange.ExchangeTheorem`, `New.Rows.StackedDeterminants`
- **Declarations:** `10` theorems/lemmas, `3` definitions/inductives (`20` reachable kernel constants)
```lean
def blockSigns {b p l : Type} (f : p ⊕ l ≃ b) : b → ℤˣ -- L8
def posBlockEmb {E n m l : Type} [Field E] [Fintype n] [Fintype m] [Fintype l] (j : m ⊕ l ≃ n) : GInf E 1 →* GInf E (blockSigns j) -- L9
def matchedPoly {E n m b p l : Type} [Field E] [NumberField E] [Fintype n] [Fintype m] [Fintype p] [Fintype l] (f : p ⊕ l ≃ b) (j : m ⊕ l ≃ n) {ι : NumberField.InfinitePlace E → Type} [(τ : NumberField.InfinitePlace E) → Fintype (ι τ)] (η : (τ : NumberField.InfinitePlace E) → ι τ → Matrix p m ℂ) : MvPolynomial (NumberField.InfinitePlace E × n × b) ℂ -- L16
theorem val_posBlockEmb_apply_coe {E n m l : Type} [Field E] [Fintype n] [Fintype m] [Fintype l] (j : m ⊕ l ≃ n) (h : NumberField.InfinitePlace E → ↥(U (signMatrix 1))) (a✝ : NumberField.InfinitePlace E) : ↑↑((posBlockEmb j) h a✝) = (Matrix.fromBlocks (↑↑(h a✝)) 0 0 1).submatrix ⇑j.symm ⇑j.symm -- L9
theorem card_neg_blockSigns {b p l : Type} [Fintype b] [Fintype p] [Fintype l] (f : p ⊕ l ≃ b) : Fintype.card { i // blockSigns f i = -1 } = Fintype.card l -- L14
theorem realPairWeil_stackedDetProd {E n m a p l : Type} [Field E] [NumberField E] [Fintype n] [Fintype m] [Fintype a] [Fintype p] [Fintype l] (j : m ⊕ l ≃ n) (e : p ⊕ a ≃ m) {ι : NumberField.InfinitePlace E → Type} [(τ : NumberField.InfinitePlace E) → Fintype (ι τ)] {γ : NumberField.InfinitePlace E → ℤ} (hγ : γ = fun τ ↦ ↑(Fintype.card l) - ↑(Fintype.card (ι τ))) (η : (τ : NumberField.InfinitePlace E) → ι τ → Matrix p m ℂ) (k : GInf E 1) (u : GInf E 1) : ((rea... -- L20
theorem real_matching {E n m a b p l : Type} [Field E] [NumberField E] [Fintype n] [Fintype m] [Fintype a] [Fintype b] [Fintype p] [Fintype l] (f : p ⊕ l ≃ b) (j : m ⊕ l ≃ n) (e : p ⊕ a ≃ m) {ι : NumberField.InfinitePlace E → Type} [(τ : NumberField.InfinitePlace E) → Fintype (ι τ)] {γ : NumberField.InfinitePlace E → ℤ} (hγ : γ = fun τ ↦ ↑(Fintype.card l) - ↑(Fintype.card (ι τ))) : ∃ Q₀, ∀ (v : PairFock E (blockSigns j) 1), ∃ κ, ∀ (ℓ : GInf E (blockSigns j) → P... -- L22
theorem isRapid_modKernel {E n b : Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype b] {𝔪 : Modulus E} {s : n → ℤˣ} {t : b → ℤˣ} (S : Space E n s) (V : Space E b t) (a β : AutChar E) (h𝔪 : Nonempty ↑𝔪.places) {Ψ : Matrix b n 𝔪.ResRing → ℂ} (hΨ : ∀ (y : Matrix b n 𝔪.ResRing), Ψ y ≠ 0 → HasLeftInv y) (P : MvPolynomial (NumberField.InfinitePlace E × b × n) ℂ) (h : G E t) : S.IsRapid fun x ↦ modKernel S V a β 𝔪 Ψ P x h -- L63
-- ... (+5 additional declarations in src/New/Rows/Carrier.lean)
```

### `New.Rows.ComparisonForms` (`src/New/Rows/ComparisonForms.lean`)
- **Imports (2):** `New.Filling.FillingTheorem`, `New.Rows.RowVolume`
- **Declarations:** `6` theorems/lemmas, `6` definitions/inductives (`18` reachable kernel constants)
```lean
def DividedSplitting.loss {E r n N m a : Type} [Field E] [CMType E] [Fintype r] [Fintype n] [Fintype N] [Fintype m] [Fintype a] {O : AuxPair E r n} {z : r ↪ m} (V : DividedSplitting N m a O z) : ℕ -- L9
def smallHookNumber {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : ℤ -- L31
def SmallFormValues {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type -- L32
def Data.Tables {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Type -- L36
theorem DividedSplitting.q2 {E r n N m a l : Type} [Field E] [CMType E] [Fintype r] [Fintype n] [Fintype N] [Fintype m] [Fintype l] {O : AuxPair E r n} {z : r ↪ m} (V : DividedSplitting N m a O z) {p : ℕ} [Fact (Nat.Prime p)] [ι : PadicPlace p] {M : ℕ} [NeZero M] (hM : ↑M ∈ (O.levelModulus 1 false).ideal) (L : DividedLattice O) {κ : NumberField.InfinitePlace E → ℕ → ℕ} {h : Gf E l} {v : WeylIndexFam (fun τ ↦ l) κ → ℂ} {g : Gf E n} {S : Finset l} {f : l → n} (hl... -- L12
theorem DividedSplitting.kO {E r n N m a : Type} [Field E] [CMType E] [Fintype r] [Fintype n] [Fintype N] [Fintype m] [Fintype a] {O : AuxPair E r n} {z : r ↪ m} (V : DividedSplitting N m a O z) {p : ℕ} [Fact (Nat.Prime p)] [ι : PadicPlace p] {M : ℕ} [NeZero M] (hM : ↑M ∈ (O.levelModulus 1 false).ideal) {s : Matrix a N O.chosenModulusSq.ResRing} {L : DividedLattice O} (H : V.IsGlued s L) (h : ↥(U 1) × ↥(U 1)) (y : WeylIndexFam (fun x ↦ N) O.colsPlus → ℂ) (η : W... -- L17
theorem zS {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ϑ : D.Twist) (s : Matrix D.CarrierIndex (Data.BigIndex j) (D.auxPair ϑ.toTameChar ↑j).chosenModulusSq.ResRing) (g : Gf D.E (Data.BigIndex j)) : classAut (stdSpace D.E (Data.BigIndex j)).embFin.range (rowFixingLevel (D.auxPair ϑ.toTameChar ↑j).toLevelPlaces ((zV j ϑ).zD s) (zV j ϑ).fixedEmb) g = ⊥ -- L41
theorem comparisonForm_apply {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ϑ : D.Twist) (ζ : Data.Tables j) : (comparisonForm j ϑ) ζ = ↑D.gProd ^ (zV j ϑ).loss • ∑ b, stdClassSum (rowFixingLevel (D.auxPair ϑ.toTameChar ↑j).toLevelPlaces ((zV j ϑ).zD b.1.1) (zV j ϑ).fixedEmb) fun h ↦ ((zV j ϑ).productForm ↑(cf_v9✝ j ϑ b.1) (h, Quotient.out b.2) (star (↑(v5✝ j) • Data.lineMultiplier ϑ.toTameChar j b.1 h))) (ζ.ofLp b) -- L49
-- ... (+4 additional declarations in src/New/Rows/ComparisonForms.lean)
```

### `New.Rows.GluedFormTheta` (`src/New/Rows/GluedFormTheta.lean`)
- **Imports (2):** `New.Columns.SizeEstimates`, `New.Rows.MemberKernels`
- **Declarations:** `11` theorems/lemmas, `8` definitions/inductives (`30` reachable kernel constants)
```lean
inductive DividedLattice {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] (O : AuxPair E r n) : Type -- L73
def DividedLattice.γ {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} (self : DividedLattice O) : Gf E n -- L74
def DividedLattice.reducedInverse {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} (L : DividedLattice O) : Matrix n n O.chosenModulusSq.ResRing -- L78
def DividedLattice.weilScalar {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] [WeilData E] {O : AuxPair E r n} (L : DividedLattice O) : ℂ -- L79
theorem Data.depth_indicator_jet {P : Parameters} (D : Data P) (m : D.Φ → ℕ) (hm : ∀ (σ : D.Φ), D.nominalWeight σ ≤ ↑(m σ) ∧ ↑(m σ) ≤ D.nominalWeight σ + D.x ^ 42) : ∃ t, t ≠ 0 ∧ (∀ (σ : ℂ ≃+* ℂ), ‖σ t‖ ≤ Real.exp (↑D.f * ↑D.m / ↑D.k * D.b)) ∧ ∀ (𝔪 : Modulus D.E), 𝔪.ideal = Ideal.span {D.piGBar} → ∀ (p : ℕ) [inst : Fact (Nat.Prime p)] [inst_1 : PadicPlace p], ∃ α x₀, (∀ (σ : D.Φ), ∑ i, α (σ, i, ()) = m σ) ∧ ↑p ^ (-D.forcedPart p) ≤ ‖ιₚ (P.vacuumScale D.s ^ 12 /... -- L5
theorem DividedLattice.mem_supportedOn {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} (self : DividedLattice O) : self.γ ∈ Gf.supportedOn n (Set.range O.chosenPlace) -- L75
theorem DividedLattice.integral {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} (self : DividedLattice O) (a b : n) : ↑O.genIdele * ↑↑self.γ⁻¹ a b ∈ Ô E -- L76
theorem DividedLattice.reduceAt_conj_eq_one {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} (L : DividedLattice O) (j : ↥(Kf E n)) (t : O.chosenModulusSq.reductionK₀ j = 1) : ∃ (h : L.γ⁻¹ * ↑j * L.γ ∈ Kf E n), ∀ (i : O.ChosenIndex), (Kf.reduceAt (O.chosenPlace i)) ⟨L.γ⁻¹ * ↑j * L.γ, h⟩ = 1 -- L83
-- ... (+11 additional declarations in src/New/Rows/GluedFormTheta.lean)
```

### `New.Rows.LiftVolumeHeight` (`src/New/Rows/LiftVolumeHeight.lean`)
- **Imports (1):** `New.Rows.ComparisonForms`
- **Declarations:** `12` theorems/lemmas, `2` definitions/inductives (`22` reachable kernel constants)
```lean
def Data.Pair.xiSum {P : Parameters} {D : Data P} {n : Type} [Fintype n] {X : LValueData D.E n} {m : ℕ} {q : D.Pair} (H : q.IsFlat (Fin m)) (ϑ : D.TameChar) (F : Gf D.E (Fin m) → X.auxPair.FormV) : X.auxPair.FormV -- L32
def Data.compressedGramOp.{u_1, u_2} {T : Type u_1} {V : Type u_2} [NormedAddCommGroup T] [InnerProductSpace ℂ T] [Module.Finite ℂ T] [NormedAddCommGroup V] [InnerProductSpace ℂ V] [Module.Finite ℂ V] (k : ℂ) (L : Submodule ℂ V) (gl : T →ₗ[ℂ] V) : Module.End ℂ (SubmoduleElem L) -- L168
theorem exists_twisted_classSum_ge {l : ℕ} [Fact (Nat.Prime l)] {E κ : Type} [Field E] [CMType E] (w : κ → FinPlace E) (S : Finset (FinPlace E)) (hS : ∀ (i : κ), w i ∈ S) (ι : ℂ →+* ℂ_[l]) (s : Gf E Unit → ℂ) {Γ K : Subgroup (Gf E Unit)} (hΓ : stdRatPoints ≤ Γ) (hK : levelOf w ⊥ ≤ K) [HasFiniteType Γ K] (a : ∀ (g : Gf E Unit), classAut Γ K g = ⊥) : ∃ z χ, ‖ι (s 1)‖ ≤ ‖ι ((classSum Γ K fun g ↦ ↑(↑(↑χ).1 (detFin 1 (g * z))) * s (g * z)) / classSum Γ K 1)‖ -- L8
theorem Data.exists_factorisation_le.{u_1, u_2} {G : Type u_1} {F : Type u_2} [Group G] [Fintype G] [NormedField F] (ι : ℂ →+* F) {a b : G → ℂ} {V : ℂ} (e : V ^ Fintype.card G = ∏ χ, a χ * b χ) (ψ : G) : ∃ φ χ, φ * χ = ψ ∧ ‖ι V‖ ≤ ‖ι (a φ * b χ)‖ -- L29
theorem Data.Pair.xiSum_mem {P : Parameters} {D : Data P} {l : ℕ} [Fact (Nat.Prime l)] {n : Type} [Fintype n] {X : LValueData D.E n} {m : ℕ} {q : D.Pair} {ϑ : D.TameChar} {F : Gf D.E (Fin m) → X.auxPair.FormV} (H : q.IsFlat (Fin m)) [PadicPlace l] (hl : l.Coprime ϑ.levelNorm) {N : Submodule (↥embValRing) X.auxPair.FormV} (h : ∀ (h : Gf D.E (Fin m)), F h ∈ N) : Data.Pair.xiSum H ϑ F ∈ N -- L33
theorem Data.Pair.smul_apply_xiSum {P : Parameters} {D : Data P} {n : Type} [Fintype n] {X : LValueData D.E n} {m : ℕ} {q : D.Pair} {ϑ : D.TameChar} {F : Gf D.E (Fin m) → X.auxPair.FormV} (H : q.IsFlat (Fin m)) (g : Gf D.E Unit) {A B : ℂ} {L : X.auxPair.FormV →L⋆[ℂ] ℂ} (e : ∀ (h : Gf D.E (Fin m)) (i : WeylIndex (Fin m) (Data.Pair.lValueData ⋯ ϑ).auxPair.κ), L (F h) = B * (A * ↑↑((Data.Pair.lValueData ⋯ ϑ).kernelForm g) h i)) : ((stdClassSum (Data.Pair.lValueDat... -- L37
theorem Data.exists_test_form_inner_kernelForm {P : Parameters} {D : Data P} {l : ℕ} [Fact (Nat.Prime l)] {q p q₂ q₃ : D.Pair} (H : q.IsFlat (Fin (2 * p.z - 20))) (H₂ : q₂.IsFlat (Fin 4)) (H₃ : q₃.IsFlat (Fin 4)) {j : ℕ} {α : NumberField.InfinitePlace D.E × Fin 12 × Unit →₀ ℕ} {b : AutChar D.E} [PadicPlace l] (hE : p.IsRankOne j) (ϑ : D.Twist) (hl : l.Coprime ϑ.levelNorm) (x₀ : Matrix (Fin 12) Unit ((Data.Pair.lValueData ⋯ ϑ.toTameChar).levelModulus 1 false).Re... -- L44
theorem Data.heightLe_inv_ratio {P : Parameters} {D : Data P} {θ : PrimePadicIso → D.MFoldTwist} (o : D.IsFitFamily θ) (j : ↑D.LiftIndex) (p : D.Pair) (hE : p.IsRankOne ↑j) : HeightLe (6 * D.B₀ - D.dirCost) fun ι ↦ (p.ratio ((θ ι).powTwist j).toTameChar)⁻¹ -- L86
-- ... (+6 additional declarations in src/New/Rows/LiftVolumeHeight.lean)
```

### `New.Rows.LineCoordinates` (`src/New/Rows/LineCoordinates.lean`)
- **Imports (4):** `Lib.Adelic.Hecke.ClassSumBounds`, `Lib.LocalGL.TraceFormula.TraceComparison`, `New.Rows.MemberKernels`, `New.Trace.GoodIdempotent`
- **Declarations:** `5` theorems/lemmas, `30` definitions/inductives (`36` reachable kernel constants)
```lean
def Data.untwistedModulus {P : Parameters} (D : Data P) : ℕ → Modulus D.E -- L9
def Data.CarrierIndex {P : Parameters} (D : Data P) : Type -- L13
def Data.Q3 {P : Parameters} (D : Data P) : Type -- L14
def Data.SmallIndex {P : Parameters} (D : Data P) : Type -- L15
theorem Data.ideal_untwistedModulus_eq_span {P : Parameters} (D : Data P) {c : ℕ} : (D.untwistedModulus c).ideal = Ideal.span {D.piGBar ^ c} -- L10
theorem Data.twistedChi_hasWeight {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ↑D.LiftIndex) : (Data.twistedChi ϑ j).HasWeight 0 (D.liftTamePart ϑ ↑j) -- L24
theorem Data.s22_p9 {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : (Data.g4 j).HasWeight (fun x ↦ ↑(D.m + Data.bigCharExp j) - ↑(D.w (↑j) x)) 1 -- L35
theorem Data.card_detIndex_add_bigCharExp {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) : Fintype.card (Data.DetIndex j τ) + Data.bigCharExp j = D.w (↑j) τ -- L40
-- ... (+27 additional declarations in src/New/Rows/LineCoordinates.lean)
```

### `New.Rows.MemberKernels` (`src/New/Rows/MemberKernels.lean`)
- **Imports (2):** `New.Columns.ColumnDefs`, `New.Forms.AuxiliaryPair`
- **Declarations:** `20` theorems/lemmas, `18` definitions/inductives (`44` reachable kernel constants)
```lean
def Data.homX {P : Parameters} {D : Data P} (j : ℕ) : Space D.E (D.X (j + 1) × D.X j) (homSigns 1 1) -- L11
def Data.liftKernel {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ℕ) : Kernel (D.X j) (D.X (j + 1)) D.κ (D.lastEntry j) (D.lastEntry (j + 1)) (D.columnLevel j) (SubmoduleElem (Data.homX j).finitePart) -- L12
def Data.Translations {P : Parameters} {D : Data P} : Type -- L17
def Data.translateDatum {P : Parameters} {D : Data P} (x : Data.Translations) (j : ℕ) : SubmoduleElem (Data.homX j).finitePart -- L18
theorem Data.isLiftWeight_kappa {P : Parameters} {D : Data P} (j : ℕ) : IsLiftWeight (D.X j) (D.X (j + 1)) D.κ (fun x ↦ ↑(Fintype.card (D.X (j + 1)) / 2) - ↑(D.w (j + 1) x)) (D.lastEntry j) -- L8
theorem Data.liftKernel_ω {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ℕ) : (Data.liftKernel ϑ j).ω = pairWeilFinite (stdSpace D.E (D.X j)) (stdSpace D.E (D.X (j + 1))) (rankTwist (D.chainChar ϑ (j + 1)) (D.X j)) (rankTwist (D.chainChar ϑ (j + 1)) (D.X (j + 1))) -- L12
theorem span_piGBar {P : Parameters} (D : Data P) : Ideal.span {D.piGBar} = ∏ i, (D.chosen i).asIdeal -- L21
theorem Data.IsMarked.star_notMem {P : Parameters} {D : Data P} {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] {Λ : Finset (FinPlace D.E)} (self : Data.IsMarked Λ) (l : FinPlace D.E) : l ∈ Λ → star l ∉ Λ -- L25
-- ... (+30 additional declarations in src/New/Rows/MemberKernels.lean)
```

### `New.Rows.MemberOrthogonality` (`src/New/Rows/MemberOrthogonality.lean`)
- **Imports (5):** `Lib.Shimura.ComplexTheta.PeriodVanishing`, `New.Exchange.RowLadder`, `New.Rows.GluedFormTheta`, `New.Seesaw.BesselGeneric`, `New.Selmer.LevelPlacesChosen`
- **Declarations:** `11` theorems/lemmas, `2` definitions/inductives (`21` reachable kernel constants)
```lean
def LValueData.centralRep {P : Parameters} {D : Data P} {n : Type} [Fintype n] (Y : LValueData D.E n) : Representation ℂ (Gf D.E Unit) Y.auxPair.FormV -- L8
def LValueData.twistedCentralOp {P : Parameters} {D : Data P} {n : Type} [Fintype n] (Y : LValueData D.E n) (z : Gf D.E Unit) : Y.auxPair.FormV →ₗ[ℂ] Y.auxPair.FormV -- L9
theorem LValueData.inner_twistedCentralOp {P : Parameters} {D : Data P} {n : Type} [Fintype n] (Y : LValueData D.E n) (z : Gf D.E Unit) (x y : Y.auxPair.FormV) : inner ℂ x ((Y.twistedCentralOp z) y) = inner ℂ ((Y.twistedCentralOp z⁻¹) x) y -- L10
theorem LValueData.twistedCentralOp_kernelForm {P : Parameters} {D : Data P} {n : Type} [Fintype n] (Y : LValueData D.E n) (z g : Gf D.E Unit) : (Y.twistedCentralOp z⁻¹) (Y.kernelForm g) = Y.kernelForm (g * z) -- L11
theorem LValueData.twistedCentralOp_trivialLift {P : Parameters} {D : Data P} {n : Type} [Fintype n] (Y : LValueData D.E n) (z : Gf D.E Unit) : (Y.twistedCentralOp z) Y.trivialLift = Y.trivialLift -- L13
theorem DenominatorLe.rank_one_bound {P : Parameters} {D : Data P} {n : Type} [Fintype n] (Y : LValueData D.E n) {l : PrimePadicIso} {β : ℝ} (h : DenominatorLe l.snd Y.auxPair (tupleIdem Unit fun x ↦ Polynomial.X - 1) (ℂ ∙ Y.trivialLift) β) (hA : ∀ (g : Gf D.E Unit), classAut stdRatPoints Y.chosenLevel g = ⊥) {Ξ Ξ' : Y.auxPair.LevelForm (auxLevel Y.auxPair.toLevelPlaces Y.auxPair.incl) Y.auxPair.auxLevelChar Y.auxPair.κ Y.auxPair.detExp} (hΞ : Y.auxPair.IsTestF... -- L15
theorem Data.Pair.g9 {P : Parameters} {D : Data P} {p : D.Pair} {n : Type} [Fintype n] (H : p.IsFlat n) (σ : ℂ ≃+* ℂ) : ‖σ (Data.Pair.intAlgPart ⋯ Data.TameChar.one)‖ ≤ Real.exp (D.x ^ 34) -- L25
theorem Data.v5 {P : Parameters} {D : Data P} (ϑ : D.TameChar) (s : D.G) (z : SubmoduleElem (D.principalForms (D.spaceY 0))) (g : Gf D.E (D.Y D.m)) : ↑((Data.ι ϑ) ↑((D.goodProjTranslate s) z)) g = ∑ t, (↑(Nat.card D.G) * D.e₀.coeff t) • ↑((Data.ι ϑ) z) (g * ↑(Data.d1 ϑ (t * s))) -- L35
-- ... (+5 additional declarations in src/New/Rows/MemberOrthogonality.lean)
```

### `New.Rows.RowVolume` (`src/New/Rows/RowVolume.lean`)
- **Imports (1):** `New.Trace.GoodFormTransfer`
- **Declarations:** `4` theorems/lemmas, `3` definitions/inductives (`10` reachable kernel constants)
```lean
def Data.liftVolume {P : Parameters} (D : Data P) (ϑ : D.MFoldTwist) (j : ℕ) : ℂ -- L8
def Data.Θ {P : Parameters} (D : Data P) (ϑ : D.MFoldTwist) : ↥D.rows →ₗ[ℂ] (D.levelPlaces ϑ.toTameChar).LevelForm (Data.lastResLevel ϑ.toTameChar) (Data.b9 ϑ.toTameChar) D.columnsY (D.lastEntry D.m) -- L9
def Data.𝔷 {P : Parameters} (D : Data P) (ϑ : D.MFoldTwist) : ℂ -- L10
theorem Data.volume_iota_eq_prod_liftVolume {P : Parameters} (D : Data P) : ∃ c, D.CostsSquares (D.m * D.m) c ∧ ∀ (ϑ : D.MFoldTwist), D.𝔷 ϑ ≠ 0 ∧ D.𝔷 ϑ = ↑‖c ϑ‖ ^ D.rowDim * ∏ j ∈ Finset.Icc 1 D.m, D.liftVolume ϑ j -- L11
theorem Data.range_tupleIdem_le.{u_1} {U : Type u_1} [NormedAddCommGroup U] [InnerProductSpace ℂ U] {P : Parameters} (D : Data P) {f : MonoidAlgebra ℂ ((i : (i : Fin 2) × D.ChosenPlace i) → GL D.RowIndex (ResField (D.chosen ⟨i.fst, i.snd⟩))) →ₐ[ℂ] Module.End ℂ U} {c : (x : (i : Fin 2) × D.ChosenPlace i) → Polynomial (ResField (D.chosen ⟨x.fst, x.snd⟩))} (h : c ∈ D.goodTupleFamilies) : LinearMap.range (f (tupleIdem D.RowIndex c)) ≤ LinearMap.range (f D.e₀) -- L24
theorem Data.groupAlgAction_auxLift {P : Parameters} (D : Data P) {ϑ : D.TameChar} {j : ↑D.LiftIndex} {x : MonoidAlgebra ℂ D.G} (y : SubmoduleElem (D.principalForms (D.spaceW ↑j))) : (D.auxLift ϑ ↑j) (((D.principalRep (D.spaceW ↑j)).asAlgebraHom x) y) = ((D.auxPair ϑ ↑j).groupAlgAction x) ((D.auxLift ϑ ↑j) y) -- L28
theorem Data.range_goodLift_le {P : Parameters} (D : Data P) {ϑ : D.TameChar} {j : ↑D.LiftIndex} {N : Submodule ℂ (D.auxPair ϑ ↑j).FormV} (h : ∀ (p : FinPlace D.E × ℕ → ℂ), ∀ y ∈ D.goodForms (D.spaceW ↑j) ⊓ D.eigenPart (D.spaceW ↑j) p, ∀ c ∈ D.goodTupleFamilies, (D.auxLift ϑ ↑j) y ∈ LinearMap.range ((D.auxPair ϑ ↑j).groupAlgAction (tupleIdem D.RowIndex c)) → (D.auxLift ϑ ↑j) y ∈ N) : (D.goodLift ϑ ↑j).range ≤ N -- L30
```

### `New.Rows.Separation` (`src/New/Rows/Separation.lean`)
- **Imports (6):** `Lib.DiscreteSeries.Holomorphic.NearMaximum`, `Lib.Weil.Fock.ReproducingFormula`, `New.Filling.DegreeBounds`, `New.Rows.Carrier`, `New.Rows.MemberOrthogonality`, `New.Selmer.HeckeStableSubspaces`
- **Declarations:** `12` theorems/lemmas, `5` definitions/inductives (`27` reachable kernel constants)
```lean
def Data.eSign {P : Parameters} (D : Data P) (s : ℤˣ) : ℕ -- L246
def Data.y8 {P : Parameters} (D : Data P) : ℕ -- L247
def Data.n9 {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : Option ℤˣ → D.Pair -- L248
def Data.heckeValueProd {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (ϑ : D.Twist) : ℂ -- L255
theorem LValueData.map_trivialLift {P : Parameters} {s : ℕ} (n : Type) [Fintype n] (S : LevelPlaces (P.E s)) (hψ : IsEmpty S.TwistIndex) (σ : Gal(ℂ/↥P.K)) : ∃ t l u, ‖t‖ = (√(P.bigOmega s))⁻¹ ∧ l ≠ 0 ∧ ∀ {X : LValueData (P.E s) n} {e : Equiv.Perm (NumberField.InfinitePlace (P.E s))} {μ : AutChar (P.E s)} {ψ : (w : FinPlace (P.E s)) → MulChar (ResField w) ℂ} {m : ℕ} (is : μ.HasWeight (fun τ ↦ -↑(X.jetDeg ((Equiv.symm e) τ) + Fintype.card n / 2)) ψ) (unr : ∀ w ∉ ... -- L9
theorem Data.Pair.log_norm_map_norm_sq_trivialLift {P : Parameters} (D : Data P) (n : Type) [Fintype n] (σ : Gal(ℂ/↥P.K)) : ∃ c, ∀ (p : D.Pair) (H : p.HasLiftRank n), ∃ r, -(4 * ↑D.f) ≤ r ∧ (p.IsFlat n → r ≤ 4 * ↑D.f) ∧ Real.log ‖σ (↑‖Data.Pair.trivialLift H Data.TameChar.one‖ ^ 2)‖ = c + r + ∑ τ, D.jetSize (p.c τ - p.z) -- L42
theorem o9 {E n : Type} [Field E] [NumberField E] [Fintype n] [Nonempty n] {s : n → ℤˣ} (h : GInf E s) : 1 ≤ maxOpNorm h -- L79
theorem isolation {E n : Type} [Field E] [NumberField E] [Fintype n] [Nonempty n] {s : n → ℤˣ} {m : ℕ} {B : ℝ} (hn : numInfPlaces E * (2 * Fintype.card n ^ 3) ≤ m) (hm : ↑m ≤ B) (hB : 10 ^ 13 ≤ B) {o : n → ℤ} {k w : NumberField.InfinitePlace E → n → ℤ} (ho : IsPosFirstOrder s o) (hu : ∀ (τ : NumberField.InfinitePlace E), IsKDominant s o (w τ)) (hd : ∀ (τ : NumberField.InfinitePlace E), IsKDominant s o (k τ)) (hw : ∀ (τ : NumberField.InfinitePlace E), HasHolGap ... -- L101
-- ... (+9 additional declarations in src/New/Rows/Separation.lean)
```

### `New.Rows.StackedDeterminants` (`src/New/Rows/StackedDeterminants.lean`)
- **Imports (1):** `Lib.ClassField.HeckeCharacter.LevelModulus`
- **Declarations:** `17` theorems/lemmas, `56` definitions/inductives (`81` reachable kernel constants)
```lean
def FixesColsOff {R r N : Type} [CommRing R] [Fintype r] [Fintype N] (e : r ↪ N) (z : Matrix N N R) : Prop -- L15
def rowStabilizer {R S r c N : Type} [CommRing R] [CommRing S] [Fintype r] [Fintype N] (φ : R →+* S) (w : Matrix c N S) (e : r ↪ N) : Subgroup (GL N R) -- L16
def columnDatum {R S r c N : Type} [CommRing R] [CommRing S] [Fintype r] [Fintype N] (χ : MulChar R ℂ) (φ : R →+* S) (w : Matrix c N S) (e : r ↪ N) (σ : Matrix N r R) : ℂ -- L17
def LevelPlaces.ChosenGL {E : Type} [Field E] [NumberField E] [NumberField.IsCMField E] (S : LevelPlaces E) (r : Type) [Fintype r] : Type -- L29
theorem columnDatum_mul_ite_eq {R S r a c N : Type} [CommRing R] [CommRing S] [Fintype r] [Fintype N] (χ : MulChar R ℂ) (φ : R →+* S) (w : Matrix c N S) (e : r ↪ N) {F : Matrix N a R → ℂ} (hF : ∀ A ∈ rowStabilizer φ w e, ∀ (y : Matrix N a R), F (↑A * y) = F y) (y : Matrix N a R) (z : Matrix N N R) : (columnDatum χ φ w e (z.submatrix id ⇑e) * if FixesColsOff e z then F y else 0) = if ∃ Z ∈ rowStabilizer φ w e, ↑Z = z then χ z.det * F (z⁻¹ * y) else 0 -- L18
theorem AuxPair.hasWeight {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] (self : AuxPair E r n) : self.μ.HasWeight self.weight self.ψ -- L41
theorem AuxPair.tame_eq_one {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] (self : AuxPair E r n) (w : FinPlace E) : w ∉ self.places → self.ψ w = 1 -- L42
theorem AuxPair.rank_lt {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] (self : AuxPair E r n) : Fintype.card r < Fintype.card n -- L43
-- ... (+65 additional declarations in src/New/Rows/StackedDeterminants.lean)
```

## New.Seesaw

### `New.Seesaw.AdmissibleComb` (`src/New/Seesaw/AdmissibleComb.lean`)
- **Imports (3):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.ClassField.HeckeCharacter.SplittingCharOnU1`, `Lib.Weil.DualPair.TwoEdgesOnePair`
- **Declarations:** `33` theorems/lemmas, `24` definitions/inductives (`66` reachable kernel constants)
```lean
def gradedLatticeBasis.{u_1, u_2, u_3} {R : Type u_1} {X' : Type u_2} {ι : Type u_3} {s : ℕ} [CommRing R] [StarRing R] (e : (X' ⊕ Unit) ⊕ Fin s ≃ ι) (a π : Rˣ) (u : ↥(unitary R)) : Matrix ι ι R -- L6
def Grading.Q0.{u_1, u_2, u_3} {E : Type u_1} {X' : Type u_2} {ι : Type u_3} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {s : ℕ} {N : E} {V : Space E ι ε} (Y : Grading V N (X' ⊕ Unit) s) (a π : (𝔸f E)ˣ) (u : ↥(unitary (𝔸f E))) : Prop -- L8
def integralAway (n : ℕ) : Subring ℂ -- L9
inductive IsAdmissibleCoeffs.{u_4} {X : Type u_4} (A : Set X) (n d : ℕ) (p : Prop) (B : ℝ) (r : X →₀ ℂ) : Prop -- L10
theorem IsAdmissibleCoeffs.support_subset.{u_4} {X : Type u_4} {A : Set X} {n d : ℕ} {p : Prop} {B : ℝ} {r : X →₀ ℂ} (self : IsAdmissibleCoeffs A n d p B r) (x : X) : x ∈ r.support → x ∈ A -- L11
theorem IsAdmissibleCoeffs.integral.{u_4} {X : Type u_4} {A : Set X} {n d : ℕ} {p : Prop} {B : ℝ} {r : X →₀ ℂ} (self : IsAdmissibleCoeffs A n d p B r) (x : X) : ↑d * r x ∈ integralAway n -- L12
theorem IsAdmissibleCoeffs.size_le.{u_4} {X : Type u_4} {A : Set X} {n d : ℕ} {p : Prop} {B : ℝ} {r : X →₀ ℂ} (self : IsAdmissibleCoeffs A n d p B r) : p → ∀ (σ : ℂ ≃+* ℂ), (r.sum fun x x_1 ↦ ‖σ x_1‖) ≤ B -- L13
theorem div_mem_integralAway {q c d k : ℕ} (h : c ∣ d * q ^ k) : ↑d / ↑c ∈ integralAway q -- L24
-- ... (+49 additional declarations in src/New/Seesaw/AdmissibleComb.lean)
```

### `New.Seesaw.BesselGeneric` (`src/New/Seesaw/BesselGeneric.lean`)
- **Imports (5):** `New.Exchange.SteepParameters`, `New.Filling.PoincareSeries`, `New.RealPlace.BandLimits`, `New.RealPlace.BesselCut`, `New.Seesaw.PairTensorData`
- **Declarations:** `15` theorems/lemmas, `8` definitions/inductives (`29` reachable kernel constants)
```lean
def Filling.Fits.weylBesselEquiv {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} {ε : 𝔰.BesselIndex → ℤˣ} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {V : Space E 𝔰.BesselIndex ε} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} [Frame 𝔰 ε] (h : S.Fits V l kw Y η) : { A // ∀ (g : NumberField.InfinitePlace E → ↥(U 1)) (y : NumberField.InfinitePlace E → ↥𝔰.G₁) (v : WeylIndexFam (fun x ↦ 𝔰.κ) kw... -- L22
def Filling.Fits.columnCoords {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} {ε : 𝔰.BesselIndex → ℤˣ} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {V : Space E 𝔰.BesselIndex ε} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} [Frame 𝔰 ε] (h : S.Fits V l kw Y η) : SubmoduleElem (levelSpace (algFormRep kw 0) S.columnLevel) ≃ₗ[ℂ] EuclideanSpace ℂ (S.Classes × S.BesselCoord) -- L28
def Data.unitarySignFrameY {P : Parameters} (D : Data P) : Frame D.shape fun x ↦ D.signsY 0 x -- L40
def Data.filling {P : Parameters} (D : Data P) : Filling D.E D.shape -- L80
theorem Filling.Fits.mem_unipotent_iff {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} {ε : 𝔰.BesselIndex → ℤˣ} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {V : Space E 𝔰.BesselIndex ε} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} [Frame 𝔰 ε] (h : S.Fits V l kw Y η) {g : G E ε} : (g ∈ Y.unipotent ↔ h.adelicEquiv g ∈ besselU) ∧ (g ∈ Y.besselGroup ↔ h.adelicEquiv g ∈ besselS) -- L13
theorem Filling.Fits.adelicToFin_adelicEquiv_inclX {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} {ε : 𝔰.BesselIndex → ℤˣ} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {V : Space E 𝔰.BesselIndex ε} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} [Frame 𝔰 ε] (h : S.Fits V l kw Y η) (a : G E 1) : S.adelicToFin (h.adelicEquiv (Y.inclX a)) = S.inclHFin a.2 -- L14
theorem Filling.Fits.finiteEquiv_inclX {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} {ε : 𝔰.BesselIndex → ℤˣ} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {V : Space E 𝔰.BesselIndex ε} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} [Frame 𝔰 ε] (h : S.Fits V l kw Y η) (a : G E 1) : h.finiteEquiv (Y.inclX a).2 = S.inclHFin a.2 -- L16
theorem Filling.Fits.adelicToInf_inclX {E : Type} {𝔰 : Shape} [Field E] [CMType E] {S : Filling E 𝔰} {ε : 𝔰.BesselIndex → ℤˣ} {l : NumberField.InfinitePlace E → HCParam ε} {kw : NumberField.InfinitePlace E → ℕ → ℕ} {V : Space E 𝔰.BesselIndex ε} {Y : Grading V (↑S.N) 𝔰.κ (2 * 𝔰.ϱ + 1)} {η : Gf E 𝔰.κ} [Frame 𝔰 ε] (h : S.Fits V l kw Y η) (a : G E 1) : S.adelicToInf (h.adelicEquiv (Y.inclX a)) = fun x ↦ (toBesselH 𝔰 1) ⟨↑(a.1 x), ⋯⟩ -- L18
-- ... (+15 additional declarations in src/New/Seesaw/BesselGeneric.lean)
```

### `New.Seesaw.GradingsOfY` (`src/New/Seesaw/GradingsOfY.lean`)
- **Imports (3):** `Lib.SiegelWeil.RallisInner.SharpData`, `Lib.Weil.Periods.UnfoldingStep`, `New.Exchange.AlgebraicPartDefs`
- **Declarations:** `16` theorems/lemmas, `22` definitions/inductives (`55` reachable kernel constants)
```lean
def q3.{u_1} {H : Type u_1} [Group H] (S A : Subgroup H) {J : Subgroup H} (T : Finset (H ⧸ J)) (t : H ⧸ J) : ℕ -- L8
def Data.inclY {P : Parameters} {D : Data P} (j : ℕ) : D.Y j ↪ D.Y (j + 1) -- L117
def Data.levelY {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ℕ) : Subgroup (Gf D.E (D.Y j)) -- L120
def Data.f2 {P : Parameters} {D : Data P} (ϑ : D.TameChar) (j : ℕ) : ↥((D.spaceY j).hom (D.spaceY (j + 1))).finitePart -- L122
theorem s22_v1.{u_1} {H : Type u_1} [Group H] {S A J : Subgroup H} (T : Finset (H ⧸ J)) (p : ↥S) (t : H ⧸ J) : q3 S A T (p • t) = q3 S A T t -- L9
theorem s22_y0.{u_1, u_2} {E : Type u_2} {ι : Type u_1} [Field E] [CMType E] [Fintype ι] {S A J : Subgroup (Gf E ι)} [k : IsLevel A] [o : IsLevel J] (l : J ≤ A) {D : Set (Gf E ι)} {q : ℕ} {B : Subgroup (Gf E ι)} (cD : IsCompact D) {W : Gf E ι → Prop} (b : A ≤ B) (hD : ∀ x ∈ D, x ∈ B ∧ ∃ n, ∀ u ∈ J, (x * u * x⁻¹) ^ q ^ n ∈ A) (hW : ∀ (x : Gf E ι), W x → ∃ r ∈ S, r * x ∈ D) : ∃ T, (∀ (p : ↥S), ↑p ∈ A → ∀ (t : Gf E ι ⧸ J), t ∈ T ↔ p • t ∈ T) ∧ (∀ ⦃x : Gf E ι⦄, ↑x ... -- L11
theorem Grading.p5 {E ι X : Type} [Field E] [CMType E] [Fintype ι] [Fintype X] {s : ℕ} {ε : ι → ℤˣ} {N : E} {V : Space E ι ε} {Y : Grading V N X s} [WeilData E] (A : Subgroup (Gf E ι)) [k : IsLevel A] (a : GInf E ε → ℂ) : ∃ κ, ∀ {P y : G E ε → ℂ} {J : Subgroup (Gf E ι)} {T : Finset (Gf E ι ⧸ J)} [IsLevel J] (b : Gf E ι ⧸ J → ℂ), Y.IsGeneric P → V.IsAutomorphic y → have f := P * y; MeasureTheory.Integrable f (Y.ratBessel.qms MeasureTheory.volume) → (∀ (p : ↥Y.be... -- L33
theorem h6.{u_1} {E X X' X₀ : Type} [Field E] [CMType E] [WeilData E] [Fintype X] [Fintype X'] [Fintype X₀] {κ : NumberField.InfinitePlace E → ℕ → ℕ} {e e' e'' : NumberField.InfinitePlace E → ℤ} {O : Type u_1} {k : O → SubmoduleElem ((stdSpace E X).hom (stdSpace E X')).finitePart →ₗ[ℂ] SubmoduleElem (AlgForm X κ e) →ₗ[ℂ] SubmoduleElem (AlgForm X' κ e')} {k' : O → SubmoduleElem ((stdSpace E X').hom (stdSpace E X₀)).finitePart →ₗ[ℂ] SubmoduleElem (AlgForm X' κ e'... -- L60
-- ... (+30 additional declarations in src/New/Seesaw/GradingsOfY.lean)
```

### `New.Seesaw.IndexTypes` (`src/New/Seesaw/IndexTypes.lean`)
- **Imports (2):** `Lib.General.Groups.CentralConvolution`, `New.Data.Weights`
- **Declarations:** `38` theorems/lemmas, `46` definitions/inductives (`115` reachable kernel constants)
```lean
def IsPrimitiveLabel.{u_1} {k : Type u_1} [Field k] (r : ℕ) (c : Polynomial k) : Prop -- L6
def goodTuples.{u_1, u_2} {ι : Type u_1} [Fintype ι] {k : ι → Type u_2} [(w : ι) → Field (k w)] [∀ (w : ι), Finite (k w)] (M r : ℕ) : Finset ((a : ι) → Polynomial (k a)) -- L11
def Data.piGBar {P : Parameters} (D : Data P) : NumberField.RingOfIntegers D.E -- L46
def Data.IsChosen {P : Parameters} (D : Data P) (w : FinPlace D.E) : Prop -- L47
theorem IsPrimitiveLabel.scaleRoots.{u_1} {k : Type u_1} [Field k] [Finite k] {c : Polynomial k} (a : kˣ) {r M : ℕ} (ha : ↑a ^ M = 1) (hM : M ^ 2 ∣ Nat.card k - 1) : IsPrimitiveLabel r c → IsPrimitiveLabel r (c.scaleRoots ↑a) -- L7
theorem IsPrimitiveLabel.isPrimitiveRoot_prod_roots.{u_1} {k : Type u_1} [Field k] [Finite k] {c : Polynomial k} {r : ℕ} (hc : IsPrimitiveLabel r c) : IsPrimitiveRoot (c.aroots (AlgebraicClosure k)).prod (Nat.card k - 1) ∧ ∃ e, ∀ ξ ∈ c.aroots (AlgebraicClosure k), ξ ^ e = (c.aroots (AlgebraicClosure k)).prod -- L8
theorem s23_p8.{u_1, u_2} {k : Type u_1} {n : Type u_2} {a : ℕ} [Field k] [Finite k] [Fintype n] (hr : Fintype.card n = 3 ^ (a + 1)) (hq : 9 ∣ Nat.card k - 1) (c : Polynomial k) {S T : Set (Polynomial k)} (hS : S.Subsingleton) (hT : T.Subsingleton) : ∃ P, (IsPrimitiveLabel (Fintype.card n) c → IsPrimitiveLabel (Fintype.card n) P ∧ P ∉ S ∪ T) ∧ ∀ (g : GL n k), ¬Irreducible (↑g).charpoly → (labelIdem n c).coeff g = (labelIdem n P).coeff g -- L12
theorem bad_share_le.{u_1, u_2, u_3} {n : Type u_1} {ι : Type u_2} [Fintype n] [Fintype ι] {k : ι → Type u_3} [(w : ι) → Field (k w)] [∀ (w : ι), Finite (k w)] {q M r f : ℕ} [NeZero M] (ε L : ℝ) (hq : ∀ (w : ι), Nat.card (k w) = q) (hr : Fintype.card n = r) (hf : Fintype.card ι = f) (hn : 1 < r) (h2 : r < q) (hε : ε ≤ 1) (hs : (1 + ↑M + 2 * ↑r) / ↑q ≤ ε) (hL : 2 * ↑r * (2 * (↑r * Real.log ↑q) + 1) * L ≤ ↑f) : ((1 - ∑ c ∈ goodTuples M r, tupleIdem n c).coeff 1).... -- L21
-- ... (+76 additional declarations in src/New/Seesaw/IndexTypes.lean)
```

### `New.Seesaw.LiftCharacters` (`src/New/Seesaw/LiftCharacters.lean`)
- **Imports (1):** `New.Columns.ChainValuation`
- **Declarations:** `12` theorems/lemmas, `4` definitions/inductives (`20` reachable kernel constants)
```lean
def Data.nonInducedPlaces {P : Parameters} (D : Data P) {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] : Finset (FinPlace D.E) -- L24
def Data.diagPointN {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (j : ℕ) : Gf D.E (D.InitIndex j ⊕ Unit) -- L29
def Data.conjEmbedGL {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (j : ℕ) : GL (D.InitIndex j ⊕ Unit) (LocProd D.nonInducedPlaces) →* Gf D.E (D.InitIndex j ⊕ Unit) -- L30
def Data.nonInducedRep {P : Parameters} (D : Data P) [PadicPlace D.N] [l : IsSplitLevel D.nonInducedPlaces D.N] (j : ℕ) : Rep.{0, 0, 0} ℂ (GL (D.InitIndex j ⊕ Unit) (LocProd D.nonInducedPlaces)) -- L31
theorem Data.GaugeLe.restrictToY_of_diag {P : Parameters} (D : Data P) {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] {d : Gf D.E (D.InitIndex D.m ⊕ Unit)} (hs : ∀ (τ : D.Φ), (Matrix.GeneralLinearGroup.map (adeleExtension (weightEmbedding ιₚ τ))) ↑d = diagGL fun x ↦ if x.isLeft = true then 1 else if star (Data.inducedPlace τ) ∈ D.piPlaces then Units.mk0 ↑D.N ⋯ else 1) {c : ℝ} {φ : SubmoduleElem (AlgForm (D.InitIndex D.m ⊕ Unit) D.κ (D.lastEntry D.m))} (h : GaugeLe... -- L6
theorem Data.GaugeLe.restrictToY {P : Parameters} (D : Data P) {p : ℕ} [Fact (Nat.Prime p)] [PadicPlace p] (hp : p ≠ D.N) {c : ℝ} {φ : SubmoduleElem (AlgForm (D.InitIndex D.m ⊕ Unit) D.κ (D.lastEntry D.m))} : GaugeLe 1 c φ → GaugeLe 1 c (D.restrictToY φ) -- L14
theorem Data.weylNormSq_restrictToY_le {P : Parameters} (D : Data P) (σ : ℂ →+* ℂ) (φ : ↥(AlgForm (D.InitIndex D.m ⊕ Unit) D.κ (D.lastEntry D.m))) (h : ↥(U 1)) : weylNormSq (⇑σ ∘ ↑(D.restrictToY φ) h) ≤ Real.exp (D.x ^ 70 - (∑ τ, ↑(D.branchExp τ)) * Real.log ↑D.N) * weylNormSq (⇑σ ∘ ↑φ (D.borderU h)) -- L16
theorem Data.isSplitLevel_nonInducedPlaces {P : Parameters} (D : Data P) [PadicPlace D.N] : IsSplitLevel D.nonInducedPlaces D.N -- L25
-- ... (+8 additional declarations in src/New/Seesaw/LiftCharacters.lean)
```

### `New.Seesaw.NamesAtSplitLevel` (`src/New/Seesaw/NamesAtSplitLevel.lean`)
- **Imports (1):** `Lib.Weil.Lift.Staircase`
- **Declarations:** `39` theorems/lemmas, `28` definitions/inductives (`80` reachable kernel constants)
```lean
inductive IsSplitLevel {E : Type} [Field E] [CMType E] (P : Finset (FinPlace E)) (N : outParam ℕ) : Prop -- L7
def s22_q2 {E : Type} [Field E] [NumberField E] {P : Finset (FinPlace E)} {N : ℕ} (y : ↥P → ZMod N) : 𝔸f E -- L12
def IsSplitLevel.diagN {E : Type} (n : Type) [Field E] [CMType E] {P : Finset (FinPlace E)} (S : Finset (FinPlace E)) {N : ℕ} [Fact (Nat.Prime N)] [Fintype n] [Λ : IsSplitLevel P N] : GL (n ⊕ Unit) (LocProd P) -- L19
def IsSplitLevel.m8 {E : Type} [Field E] [CMType E] {P : Finset (FinPlace E)} {N : ℕ} [Fact (Nat.Prime N)] [Λ : IsSplitLevel P N] (w : ↥P) : ResField ↑w ≃+* ZMod N -- L21
theorem IsSplitLevel.star_notMem {E : Type} {inst✝ : Field E} {inst✝¹ : CMType E} {P : Finset (FinPlace E)} {N : outParam ℕ} [self : IsSplitLevel P N] (w : FinPlace E) : w ∈ P → star w ∉ P -- L8
theorem IsSplitLevel.q_eq {E : Type} {inst✝ : Field E} {inst✝¹ : CMType E} {P : Finset (FinPlace E)} {N : outParam ℕ} [self : IsSplitLevel P N] (w : FinPlace E) : w ∈ P → w.q = N -- L9
theorem IsSplitLevel.v_natCast {E : Type} {inst✝ : Field E} {inst✝¹ : CMType E} {P : Finset (FinPlace E)} {N : outParam ℕ} [self : IsSplitLevel P N] (w : FinPlace E) : w ∈ P → Valued.v ↑N = WithZero.exp (-1) -- L10
theorem IsSplitLevel.natCast_mem_iff {E : Type} {inst✝ : Field E} {inst✝¹ : CMType E} {P : Finset (FinPlace E)} {N : outParam ℕ} [self : IsSplitLevel P N] (w : FinPlace E) : ↑N ∈ w.asIdeal ↔ w ∈ P ∨ star w ∈ P -- L11
-- ... (+59 additional declarations in src/New/Seesaw/NamesAtSplitLevel.lean)
```

### `New.Seesaw.PairTensorData` (`src/New/Seesaw/PairTensorData.lean`)
- **Imports (6):** `Lib.GLn.Dual.DualWeights`, `New.Columns.ChainValuation`, `New.Exchange.SquareLawFourier`, `New.Rows.LineCoordinates`, `New.Seesaw.GradingsOfY`, `New.Selmer.FitTwists`
- **Declarations:** `26` theorems/lemmas, `24` definitions/inductives (`58` reachable kernel constants)
```lean
def Data.nStar {P : Parameters} (D : Data P) : ℕ -- L15
def Data.orderW {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (c : D.RowIndex) : ℤ -- L18
def Data.conjHolWeight {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : D.Φ) : HCParam (D.signsW ↑j) -- L19
def Data.kernelWeight {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) (τ : NumberField.InfinitePlace D.E) (c : D.RowIndex) : ℤ -- L20
theorem LValueData.fitsParams_auxPair {E n : Type} [Field E] [CMType E] [Fintype n] (X : LValueData E n) : X.auxPair.FitsParams 0 -- L9
theorem AuxPair.heckePolyOnForms_testValue_eq_zero {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} {w : FinPlace E} (hw : star w ≠ w) (hS : w ∉ O.places.conjClosure) [WeilData E] {y : O.FormV} {z : FinPlace E → ℕ → ℂ} (h : O.Lifts y z) : (O.heckePolyOnForms hw hS (O.testValue w)) y = 0 -- L11
theorem Data.nStar_bounds {P : Parameters} (D : Data P) : 2 * ↑D.r ≤ D.b ∧ 300 * D.nStar + D.t ≤ D.h₂ ∧ 0 < D.nStar -- L16
theorem Data.rank_bounds_card_bigIndex {P : Parameters} {D : Data P} (j : ↑D.LiftIndex) : 6 * D.r ≤ D.n D.m ∧ 100 * D.m + 9 < D.k ∧ D.r + 1 = D.k + D.m ∧ D.t = 5 * D.r ∧ Fintype.card D.RowIndex = D.r ∧ Fintype.card (Data.BigIndex j) = D.r + 9 * D.m + 1 -- L23
-- ... (+42 additional declarations in src/New/Seesaw/PairTensorData.lean)
```

### `New.Seesaw.SeesawTheorem` (`src/New/Seesaw/SeesawTheorem.lean`)
- **Imports (1):** `New.Filling.FillingTheorem`
- **Declarations:** `3` theorems/lemmas, `0` definitions/inductives (`8` reachable kernel constants)
```lean
theorem Data.d3 {P : Parameters} (D : Data P) (k : ℕ) (hk : k ≤ 2 * D.ϱ + 1) : have Y := Data.q6 k hk; ∃ A, IsLevel A ∧ D.columnLevel k ≤ Subgroup.comap Y.inclXFin A ∧ ∀ (ϑ : D.TameChar), ∃ T, (∀ (p : ↥Y.besselFin), ↑p ∈ A → ∀ (t : Gf D.E (D.Y k) ⧸ Data.levelY ϑ k), t ∈ T ↔ p • t ∈ T) ∧ (∀ ⦃x : Gf D.E (D.Y k)⦄, ⟦x⟧ ∈ T → x ∈ localLevel (D.Y k) {w | ↑ϑ.levelNorm ∉ w.asIdeal} ∧ (k = 0 → x ∈ Data.chosenLevel)) ∧ ∀ (x : Gf D.E (D.Y k)), (⟦x⟧ ∈ T ∨ ∃ φ ∈ D.ramifiedC... -- L7
theorem Data.k8.{u_1} {P : Parameters} (D : Data P) (k : ℕ) (l : k ≤ 2 * D.ϱ + 2) {X : Type} {s : ℕ} [Fintype X] (Y : Grading (D.spaceY k) (↑D.N) X s) (hs : s = 2 * D.ϱ + 1 - k) (a : ((k : ℕ) → GInf D.E (D.signsY k)) → ℂ) : ∃ κ, ∀ {ϑ : D.TameChar} {M : ModuleCat ℂ} (S : ((i : ℕ) → Gf D.E (D.Y i) ⧸ Data.levelY ϑ i) → ↑M), ∃ w, IsAdmissibleComb (fun y ↦ S fun x ↦ ⟦↑(y x)⟧) Set.univ ϑ.levelNorm 1 (ϑ.Q = ∅) (↑Data.f8 ^ k) w ∧ (∀ (b : (i : ℕ) → ↥(D.columnLevel i)) (... -- L32
theorem Data.seesaw {P : Parameters} (D : Data P) : ∃ c, ∀ (ϑ : D.Twist), ∃ Ψ, Data.IsGoodDatum ϑ Ψ ∧ ∀ (φ : ↥D.ramifiedColumns), (Data.ι ϑ.toTameChar) (D.poincare ((↑c • D.ramifiedColumns.subtype) φ)) = (Data.Bμ ϑ.toTameChar Ψ) ↑φ -- L54
```

### `New.Seesaw.UnfoldingStages` (`src/New/Seesaw/UnfoldingStages.lean`)
- **Imports (3):** `New.Columns.TwistedHeckeType`, `New.Filling.FillingAdmissible`, `New.Trace.LabelRigidity`
- **Declarations:** `18` theorems/lemmas, `4` definitions/inductives (`30` reachable kernel constants)
```lean
inductive Grading.IsAdaptedBasis {E X ι : Type} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {s : ℕ} {N : E} {V : Space E ι ε} (Y : Grading V N X s) (x b : GL ι (𝔸f E)) (β : Fin s → (𝔸f E)ˣ) : Prop -- L11
def Grading.IsAdaptedAt {E X ι : Type} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {s : ℕ} {N : E} {V : Space E ι ε} (Y : Grading V N X s) (y : Gf E ι) (b : GL ι (𝔸f E)) (β : Fin s → (𝔸f E)ˣ) : Prop -- L15
def Grading.HasNearLines {E X ι : Type} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {s : ℕ} {N : E} {V : Space E ι ε} (Y : Grading V N X s) (a : (𝔸f E)ˣ) (Q : Finset (IsDedekindDomain.HeightOneSpectrum (NumberField.RingOfIntegers E))) (n k : ℕ) (x : Gf E ι) : Prop -- L16
def Data.s22_z2 {P : Parameters} {D : Data P} (ϑ : D.TameChar) (φ : SubmoduleElem D.Column) (ξ : (k : ℕ) → GInf D.E (D.signsY k)) (y : (k : ℕ) → Gf D.E (D.Y k)) (k : ℕ) : k ≤ 2 * D.ϱ + 2 → {X : Type} → {s : ℕ} → [Fintype X] → Grading (D.spaceY k) (↑D.N) X s → G D.E (D.signsY k) → ℂ -- L123
theorem Grading.IsAdaptedBasis.triangular {E X ι : Type} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {s : ℕ} {N : E} {V : Space E ι ε} {Y : Grading V N X s} {x b : GL ι (𝔸f E)} {β : Fin s → (𝔸f E)ˣ} (self : Y.IsAdaptedBasis x b β) : (↑b).BlockTriangular (k7✝ Y.indexEquiv) -- L12
theorem Grading.IsAdaptedBasis.integral {E X ι : Type} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {s : ℕ} {N : E} {V : Space E ι ε} {Y : Grading V N X s} {x b : GL ι (𝔸f E)} {β : Fin s → (𝔸f E)ˣ} (self : Y.IsAdaptedBasis x b β) : b⁻¹ * x ∈ intGL ι (Ô E) -- L13
theorem Grading.IsAdaptedBasis.diag_eq {E X ι : Type} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {s : ℕ} {N : E} {V : Space E ι ε} {Y : Grading V N X s} {x b : GL ι (𝔸f E)} {β : Fin s → (𝔸f E)ˣ} (self : Y.IsAdaptedBasis x b β) (i : Fin s) : ↑b (Y.indexEquiv (Sum.inr i)) (Y.indexEquiv (Sum.inr i)) = ↑(β i) -- L14
theorem Grading.k4 {E X ι : Type} [Field E] [CMType E] [Fintype ι] {ε : ι → ℤˣ} {s : ℕ} {N : E} {V : Space E ι ε} (Y : Grading V N X s) (y : Gf E ι) : ∃ b β, Y.IsAdaptedAt y b β -- L18
-- ... (+14 additional declarations in src/New/Seesaw/UnfoldingStages.lean)
```

## New.Selmer

### `New.Selmer.BaseLevelOfLabel` (`src/New/Selmer/BaseLevelOfLabel.lean`)
- **Imports (3):** `Lib.LocalGL.TaylorWiles.HeckeAlgebra`, `New.Selmer.LabelledColumns`, `New.Trace.LabelRigidity`
- **Declarations:** `1` theorems/lemmas, `0` definitions/inductives (`2` reachable kernel constants)
```lean
theorem exists_baseLevel {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {P : Parameters} {D : Data P} {r n : Type} [Fintype r] [Fintype n] {O : AuxPair D.E r n} [Nonempty n] {ϑ : D.Twist} {c : (i : O.ChosenIndex) → Polynomial (ResField (O.chosenPlace i))} (h : IsApt O c ϑ) (hQ : IsAuxiliary (badPlaces D ℓ) ϑ.Q) : ∃ J B, (∀ y ∈ LinearMap.range (tupleProj O c), LevelPlaces.LevelForm.toSmoothForm y ∈ BaseLevel.formsOfLevel ![]) ∧ (∀ (y : O.FormV), LevelPlaces.LevelForm.toSmoot... -- L8
```

### `New.Selmer.BlocksAndCocycles` (`src/New/Selmer/BlocksAndCocycles.lean`)
- **Imports (1):** `Lib.ClassField.Places.SelmerDefs`
- **Declarations:** `1` theorems/lemmas, `3` definitions/inductives (`11` reachable kernel constants)
```lean
def obeyingCocycles.{u_1, u_2, u_3, u_4, u_5} {O : Type u_1} {X : Type u_2} {G : Type u_3} {σ : Type u_4} {d : Type u_5} [CommRing O] [Group G] [Fintype σ] [Fintype d] (u : X → G →* Matrix σ σ O) (ρ : G →* Matrix d d O) (a : O) : Submodule O (G → d → QuotSpan a) -- L5
def RowBlockIndex (r : Type) {t : ℕ} : Option (Fin t) → Type -- L16
def blockRep {d : Type} [Fintype d] {t ℓ : ℕ} [ThePrime ℓ] {E : Type} [Field E] [EmbeddedNumberField E] {O : CoeffRing ℓ} (T : Gal(Ω/E) →* Matrix d d ↥↑O) (i : Option (Fin t)) : Gal(Ω/E) →* Matrix (RowBlockIndex d i) (RowBlockIndex d i) ↥↑O -- L19
theorem obeyingCocycles.exists_graph_subrepresentation.{u_1, u_2, u_3, u_4, u_5} {O : Type u_1} {X : Type u_4} {G : Type u_2} {σ : Type u_5} {d : Type u_3} [CommRing O] [Group G] [Fintype σ] [Fintype d] (u : X → G →* Matrix σ σ O) (ρ : G →* Matrix d d O) [Finite X] [IsNoetherianRing O] {a : O} {c : G → d → QuotSpan a} (h : c ∈ obeyingCocycles u ρ a) : ∃ k Y, (Function.Injective fun x ↦ (↑x).1) ∧ ∀ (g : G) (v : X → Matrix σ σ O), ((fun x ↦ (u x) g - 1) + a ^ k •... -- L6
```

### `New.Selmer.FitTwists` (`src/New/Selmer/FitTwists.lean`)
- **Imports (2):** `Lib.LocalGL.TraceFormula.ChangingSigns`, `New.Exchange.AlgebraicPartDefs`
- **Declarations:** `25` theorems/lemmas, `19` definitions/inductives (`52` reachable kernel constants)
```lean
def PrimePadicIso : Type -- L5
def HeightLe (c : ℝ) (y : PrimePadicIso → ℂ) : Prop -- L6
def AuxPair.groupAlgAction {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] (O : AuxPair E r n) (e₀ : MonoidAlgebra ℂ (O.ChosenGL r)) : Module.End ℂ O.FormV -- L29
def AuxPair.IsTested {E r n : Type} [Field E] [CMType E] [WeilData E] [Fintype r] [Fintype n] (O : AuxPair E r n) (e₀ : MonoidAlgebra ℂ (O.ChosenGL r)) (Z : Submodule ℂ O.FormV) (y : O.FormV) : Prop -- L30
theorem HeightLe.mono {c c' : ℝ} {y y' : PrimePadicIso → ℂ} (h : HeightLe c y) (hc : c ≤ c') (hy : ∀ (ι : PrimePadicIso), ‖ι.snd (y' ι)‖ ≤ ‖ι.snd (y ι)‖) : HeightLe c' y' -- L8
theorem HeightLe.of_le {c : ℝ} {y : PrimePadicIso → ℂ} {e : ℕ → ℝ} (he : ∀ (T : Finset ℕ), (∀ l ∈ T, Nat.Prime l) → ∑ l ∈ T, e l ≤ c) (h : ∀ (ι : PrimePadicIso), ‖ι.snd (y ι)‖ ≤ Real.exp (e ↑ι.fst)) : HeightLe c y -- L9
theorem HeightLe.mul {c c' : ℝ} {y y' : PrimePadicIso → ℂ} : HeightLe c y → HeightLe c' y' → HeightLe (c + c') (y * y') -- L10
theorem HeightLe.prod.{u_1} {ι : Type u_1} {s : Finset ι} {c : ι → ℝ} {y : ι → PrimePadicIso → ℂ} (h : ∀ i ∈ s, HeightLe (c i) (y i)) : HeightLe (∑ i ∈ s, c i) (∏ i ∈ s, y i) -- L11
-- ... (+36 additional declarations in src/New/Selmer/FitTwists.lean)
```

### `New.Selmer.FitTwistsExist` (`src/New/Selmer/FitTwistsExist.lean`)
- **Imports (7):** `Lib.ClassField.LocalDuality.CrystallineDuality`, `Lib.Cyclotomic.OddSha.OddShaBound`, `New.Filling.RowDimension`, `New.Lift.ExponentTheorems`, `New.Patching.OnePrimeTie`, `New.Rows.RowVolume`, `New.Selmer.BaseLevelOfLabel`
- **Declarations:** `18` theorems/lemmas, `2` definitions/inductives (`68` reachable kernel constants)
```lean
def s23_d1 {ℓ : ℕ} [ThePrime ℓ] {Γ n : Type} [Group Γ] [Fintype n] {R : Type} [CommRing R] [Algebra ℤ_[ℓ] R] (ρ : Γ →* Matrix n n R) : Lift.GalLattice R Γ -- L41
def t2 {P : Parameters} (D : Data P) (ℓ : ℕ) : NNReal -- L400
theorem f2.{u_1, u_2, u_3, u_4} {O : Type u_1} {G : Type u_2} {n : Type u_3} [CommRing O] [Group G] [Fintype n] {I : Ideal O} [Finite (O ⧸ I)] {ρ : G →* Matrix n n O} (hρ : Submodule.span O (Set.range ⇑ρ) = ⊤) (χ : G →* O) {c : G →* G} (H U : Subgroup G) [hN : H.Normal] (γ : G) {g₀ z : G} {s : O} {y : G → n → O ⧸ I} {W : Type u_4} (x : W → G → (n → O ⧸ I) →+ QZ) (hi : ∀ (w v : W), (∀ g ∈ U, x w g = x v g) → w = v) (hU : ∀ g ∈ U, ∀ (m : n → O ⧸ I), ρ g • m = m) ... -- L112
theorem IsPencil.r2 {ℓ : ℕ} {E ι O : Type} [Field E] [UnramCMField E] [CommRing O] {V : ι → Gal(Ω/E) → Prop} {W : Set Gal(Ω/E)} {S₀ : Finset (FinPlace E)} {N : ℕ} {P₀ : FinPlace E} {J : Finset (FinPlace E)} {x : FinPlace E → AuxPrimeData E (ℓ ^ N) × (ι → O)} (hp : IsPencil ℓ S₀ V W N P₀ J x) {v : FinPlace E} (hv : v ∈ J) (w : FinPlace E) (hw : w ∈ J) : (x w).1.h (x v).1.γ = if w = v then Multiplicative.ofAdd 1 else 1 -- L147
theorem IsPencil.v8 {ℓ : ℕ} {E ι O : Type} [ThePrime ℓ] [Field E] [UnramCMField E] [CommRing O] {V : ι → Gal(Ω/E) → Prop} {W : Set Gal(Ω/E)} {S₀ : Finset (FinPlace E)} {N : ℕ} {P₀ : FinPlace E} {J : Finset (FinPlace E)} {x : FinPlace E → AuxPrimeData E (ℓ ^ N) × (ι → O)} (hp : IsPencil ℓ S₀ V W N P₀ J x) {R : Type} [CommRing R] {y : ↥J → R} (hy : ∀ (j : ↥J), y j ^ ℓ ^ N = 1) (v : ↥J) (b : Bool) : have χ := pointChar (fun x_1 ↦ (x ↑x_1).1.h) y hy; χ (idOrConjInv... -- L148
theorem IsPencil.j8 {ℓ : ℕ} {E ι O : Type} [ThePrime ℓ] [Field E] [UnramCMField E] [CommRing O] {V : ι → Gal(Ω/E) → Prop} {W : Set Gal(Ω/E)} {S₀ : Finset (FinPlace E)} {M N : ℕ} {P₀ : FinPlace E} {J : Finset (FinPlace E)} {x : FinPlace E → AuxPrimeData E (ℓ ^ N) × (ι → O)} (hp : IsPencil ℓ S₀ V W N P₀ J x) {n : Type} [Fintype n] {ρ : Gal(Ω/E) →* Matrix n n O} (i : ι) (hu : ∀ g ∈ inertiaAbove (↑S₀)ᶜ, (s23_z5 ℓ M ρ) g = 1) (k : ℕ) (hk : k + M + M ≤ N) (hU : ∀ (g ... -- L152
theorem IsPencil.g8 {ℓ : ℕ} {E ι O : Type} [ThePrime ℓ] [Field E] [UnramCMField E] [CommRing O] {V : ι → Gal(Ω/E) → Prop} {W : Set Gal(Ω/E)} {S₀ : Finset (FinPlace E)} {M N : ℕ} {P₀ : FinPlace E} {J : Finset (FinPlace E)} {x : FinPlace E → AuxPrimeData E (ℓ ^ N) × (ι → O)} (hp : IsPencil ℓ S₀ V W N P₀ J x) {n : Type} [Fintype n] {ρ : Gal(Ω/E) →* Matrix n n O} [PadicIntegerRing O ℓ] {i : ι} {S : Finset (FinPlace E)} {L : Set (Gal(Ω/E) →₀ Matrix n n O)} {γ : Gal(... -- L175
theorem s1 {ℓ : ℕ} [ThePrime ℓ] {E ι : Type} [Field E] [UnramCMField E] [Finite ι] {n : ι → Type} [(i : ι) → Fintype (n i)] {S₀ S : Finset (FinPlace E)} {z : Gal(Ω/E)} {M : ℕ} {γ : ι → Gal(Ω/E)} {β : ι → ℕ∞} (hS : S ⊆ S₀) (hz : z ∈ inertiaAbove (↑S₀ \ placesDividing E ℓ)) {O : Type} {W : Set Gal(Ω/E)} [CommRing O] [PadicIntegerRing O ℓ] {ρ : (i : ι) → Gal(Ω/E) →* Matrix (n i) (n i) O} {L : (x : ι) → Set (Gal(Ω/E) →₀ Matrix (n x) (n x) O)} (h : ∀ (i : ι), IsBala... -- L246
-- ... (+12 additional declarations in src/New/Selmer/FitTwistsExist.lean)
```

### `New.Selmer.HeckeStableSubspaces` (`src/New/Selmer/HeckeStableSubspaces.lean`)
- **Imports (3):** `Lib.Adelic.CuspForms.BaseLevel`, `New.Selmer.BlocksAndCocycles`, `New.Selmer.LevelPlacesChosen`
- **Declarations:** `45` theorems/lemmas, `22` definitions/inductives (`81` reachable kernel constants)
```lean
def localChart (ℓ : ℕ) [ThePrime ℓ] (E : Type) [Field E] [UnramCMField E] (v : ↑(placesDividing E ℓ)) : PadicPlaceEmbedding E (placeOver ↑v) ℓ -- L8
def t0 {ℓ : ℕ} [ThePrime ℓ] (O' : CoeffRing ℓ) (g : Gp ℓ) : ↥↑O' →ₐ[ℤ_[ℓ]] ℂ_[ℓ] -- L11
def ZfAt.{u_1} {ℓ : ℕ} [ThePrime ℓ] {n : Type u_1} [Fintype n] {E : Type} [Field E] [UnramCMField E] (v : ↑(placesDividing E ℓ)) {O : CoeffRing ℓ} (u : Gal(Ω/E) →* Matrix n n ↥↑O) : Submodule (↥↑O) (↥(decompGroup Gal(Ω/E) (placeOver ↑v)) → n → ↥↑O) -- L12
def crysRels.{u_1} {ℓ : ℕ} [ThePrime ℓ] {n : Type u_1} [Fintype n] {E : Type} [Field E] [UnramCMField E] {O : CoeffRing ℓ} (u : Gal(Ω/E) →* Matrix n n ↥↑O) : Set (Gal(Ω/E) →₀ Matrix n n ↥↑O) -- L13
theorem s23_c6.{u_1} {ℓ : ℕ} [ThePrime ℓ] {n : Type u_1} [Fintype n] {E : Type} [Field E] [UnramCMField E] {O : CoeffRing ℓ} (u : Gal(Ω/E) →* Matrix n n ↥↑O) {a : ↥↑O} : obeying (crysRels u) (QuotSpan a) = ⨅ v, Submodule.comap (LinearMap.funLeft (↥↑O) (n → QuotSpan a) Subtype.val) (obeying (relationsOn (ZfAt v u)) (QuotSpan a)) -- L15
theorem IsRowType.rank_mem {P : Parameters} {D : Data P} {r t : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ} (self : IsRowType D r t J) : r ∈ Set.Icc 1 D.r -- L19
theorem IsRowType.t_le {P : Parameters} {D : Data P} {r t : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ} (self : IsRowType D r t J) : t ≤ D.t -- L20
theorem IsRowType.card_neg_le {P : Parameters} {D : Data P} {r t : ℕ} {J : (D.E →+* ℂ) → Multiset ℤ} (self : IsRowType D r t J) (σ : D.E →+* ℂ) : Multiset.countP (fun x ↦ x < 0) (J σ) + Multiset.countP (fun x ↦ x < 0) (J (star σ)) ≤ r -- L24
-- ... (+59 additional declarations in src/New/Selmer/HeckeStableSubspaces.lean)
```

### `New.Selmer.LabelledColumns` (`src/New/Selmer/LabelledColumns.lean`)
- **Imports (4):** `Lib.ClassField.GaloisCohomology.TameCocycles`, `Lib.GaloisRep.LocalGlobal.LabelCompatibility`, `New.Rows.Carrier`, `New.Selmer.HeckeStableSubspaces`
- **Declarations:** `39` theorems/lemmas, `21` definitions/inductives (`78` reachable kernel constants)
```lean
inductive AuxPrimeData.{u_1} (E : Type u_1) [Field E] [UnramCMField E] (q : ℕ) : Type -- L8
def AuxPrimeData.place.{u_1} {E : Type u_1} [Field E] [UnramCMField E] {q : ℕ} (self : AuxPrimeData E q) : ClosurePlace -- L9
def AuxPrimeData.h.{u_1} {E : Type u_1} [Field E] [UnramCMField E] {q : ℕ} (self : AuxPrimeData E q) : Gal(Ω/E) →* Multiplicative (ZMod q) -- L10
def AuxPrimeData.φ.{u_1} {E : Type u_1} [Field E] [UnramCMField E] {q : ℕ} (self : AuxPrimeData E q) : Gal(Ω/E) -- L10
theorem IsAnticyclotomicAt.toIsFromU1 {E : Type} [Field E] [UnramCMField E] {T : Set (FinPlace E)} {P : FinPlace E} {q : ℕ} {l : AuxPrimeData E q} (self : IsAnticyclotomicAt T P l) : IsFromU1 T {P} l.h -- L12
theorem IsAnticyclotomicAt.isPlaceOver {E : Type} [Field E] [UnramCMField E] {T : Set (FinPlace E)} {P : FinPlace E} {q : ℕ} {l : AuxPrimeData E q} (self : IsAnticyclotomicAt T P l) : IsPlaceOver l.place P -- L14
theorem IsAnticyclotomicAt.isFrob {E : Type} [Field E] [UnramCMField E] {T : Set (FinPlace E)} {P : FinPlace E} {q : ℕ} {l : AuxPrimeData E q} (self : IsAnticyclotomicAt T P l) : IsFrob l.place P.q l.φ -- L15
theorem IsAnticyclotomicAt.notMem {E : Type} [Field E] [UnramCMField E] {T : Set (FinPlace E)} {P : FinPlace E} {q : ℕ} {l : AuxPrimeData E q} (self : IsAnticyclotomicAt T P l) : P ∉ T -- L16
-- ... (+52 additional declarations in src/New/Selmer/LabelledColumns.lean)
```

### `New.Selmer.LevelPlacesChosen` (`src/New/Selmer/LevelPlacesChosen.lean`)
- **Imports (2):** `Lib.GaloisRep.Main.AvatarCompatibility`, `New.Exchange.TriangleLevelExponent`
- **Declarations:** `8` theorems/lemmas, `4` definitions/inductives (`14` reachable kernel constants)
```lean
def AbsGal {P : Parameters} (D : Data P) : Type -- L7
def placesAboveG {P : Parameters} (D : Data P) : Set (FinPlace D.E) -- L8
def badPlaces {P : Parameters} (D : Data P) (ℓ : ℕ) [ThePrime ℓ] : Finset (FinPlace D.E) -- L9
def Data.TameChar.invAvatar {P : Parameters} {D : Data P} {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] (ϑ : D.TameChar) : AbsGal D →* PadicAlgCl ℓ -- L17
theorem Data.z9 {P : Parameters} (D : Data P) (x : D.E) : (algebraMap D.E Ω) x ∈ cycloField D.cycloConductor -- L6
theorem placesDividing_union_subset_badPlaces {P : Parameters} (D : Data P) (ℓ : ℕ) [ThePrime ℓ] (w : FinPlace D.E) : w ∈ placesDividing D.E ℓ ∪ placesAboveG D → w ∈ badPlaces D ℓ -- L10
theorem s23_z8 {ℓ : ℕ} [ThePrime ℓ] {x y : PadicAlgCl ℓ} {N : ℕ} : x ^ N = 1 → y ^ N = 1 → x ≠ y → ‖↑N‖ ≤ ‖x - y‖ -- L13
theorem continuous_cycInv {P : Parameters} {D : Data P} {ℓ : ℕ} [ThePrime ℓ] : Continuous ⇑(cycInv ℓ D.E (PadicAlgCl ℓ)) -- L14
-- ... (+4 additional declarations in src/New/Selmer/LevelPlacesChosen.lean)
```

### `New.Selmer.RibetFirstOrder` (`src/New/Selmer/RibetFirstOrder.lean`)
- **Imports (2):** `Lib.General.Algebra.BlockFittingBound`, `New.Selmer.BlocksAndCocycles`
- **Declarations:** `4` theorems/lemmas, `5` definitions/inductives (`13` reachable kernel constants)
```lean
def blockFlattenAlgEquiv.{u_3, u_5, u_6, u_9} {σ : Type u_3} {L : Type u_5} {R : Type u_6} [Fintype σ] [CommRing L] [CommRing R] [Algebra R L] (N : Type u_9) [Fintype N] : Matrix N N (Matrix σ σ L) ≃ₐ[R] Matrix (N × σ) (N × σ) L -- L7
def s23_q7.{u_4, u_6} {G : Type u_4} {R : Type u_6} [Group G] [CommRing R] (γ a : G) (y p : R) (θ : G →₀ ℕ) : G →₀ R -- L28
def s23_f3.{u_1} {O G J : Type} [CommRing O] [LinearOrder J] {B : Type u_1} [AddCommGroup B] [_root_.Module O B] (Z : Submodule O (G → B)) (τ φ : J × Bool → G) (I : Finset J) (C : O) (b : ℕ∞) : Prop -- L32
def IsTraceIdeal.{u_1, u_2} {O L Y G J σ : Type} [CommRing O] [CommRing L] [Algebra O L] [Fintype σ] {S : Subalgebra O (Y → MvPolynomial J L)} (𝒥 : Submodule (↥S) (Y → MvPolynomial J L)) {A : Type u_1} {K : Sort u_2} [CommRing A] [Algebra O A] [Algebra A L] (u : Y → G → Matrix σ σ A) (p : O) (τ φ : K → G) (k : K → J) (ε : J → Polynomial O) : Prop -- L51
theorem blockFlattenAlgEquiv_apply.{u_3, u_5, u_6, u_9} {σ : Type u_3} {L : Type u_5} {R : Type u_6} [Fintype σ] [CommRing L] [CommRing R] [Algebra R L] (N : Type u_9) [Fintype N] (m : Matrix N N (Matrix σ σ L)) (ik jl : N × σ) : (blockFlattenAlgEquiv N) m ik jl = m ik.1 jl.1 ik.2 jl.2 -- L7
theorem g1.{u_3, u_5, u_6, u_7, u_8} {σ : Type u_3} {L : Type u_5} {R : Type u_6} {N : Type u_7} {Λ : Type u_8} [Fintype σ] [CommRing L] [CommRing R] [Algebra R L] [Fintype N] [Ring Λ] [Algebra R Λ] (ρ : Λ →ₐ[R] Matrix σ σ L) (c : ∀ (w : Λ) (k : ℕ), (ρ w).charpoly.coeff k ∈ (algebraMap R L).range) (P : Matrix N N Λ) (k : ℕ) : ((Matrix.comp N N σ σ L) (P.map ⇑ρ)).charpoly.coeff k ∈ (algebraMap R L).range -- L9
theorem f9.{u_1, u_2, u_3, u_4, u_5, u_6, u_7} {O : Type u_1} {Y : Type u_2} {σ : Type u_3} {G : Type u_4} {L : Type u_5} {R : Type u_6} {N : Type u_7} [CommRing O] [Fintype σ] [Group G] [CommRing L] [Algebra O L] [CommRing R] [Algebra R L] {S : Subalgebra R (Y → L)} [Fintype N] [Nonempty σ] (u : Y → MonoidAlgebra O G →ₐ[O] Matrix σ σ O) (κ : O →+* ↥S) (h₁ : (algebraMap (↥S) (Y → L)).comp κ = algebraMap O (Y → L)) (h₂ : ∀ (g : G) (k : ℕ), (fun x ↦ (((u x) (Mono... -- L15
theorem r5 {O L Y G J σ W : Type} [CommRing O] [CommRing L] [Algebra O L] [Fintype σ] [Group G] (u : Y → G →* Matrix σ σ O) {S : Subalgebra O (Y → MvPolynomial J L)} (𝒥 : Submodule (↥S) (Y → MvPolynomial J L)) [DVR O] [Fintype Y] [Fintype J] [LinearOrder J] {r : Type} [Fintype r] {t : ℕ} [NeZero t] (ϵ : r ⊕ Fin t ≃ σ) {𝓧 : Set Y} (π : ↑𝓧) (ρ : ↑𝓧 → G →* Matrix r r O) {ξ : Fin t → G →* O} (ξ₀ : ξ 0 = 1) (hu : ∀ (x : ↑𝓧) (g : G), (u ↑x) g = (Matrix.reindex ϵ ϵ) (... -- L55
-- ... (+1 additional declarations in src/New/Selmer/RibetFirstOrder.lean)
```

## New.SiegelWeil

### `New.SiegelWeil.DescentsVanishPlanes` (`src/New/SiegelWeil/DescentsVanishPlanes.lean`)
- **Imports (1):** `New.Exchange.AlgebraicPartDefs`
- **Declarations:** `7` theorems/lemmas, `0` definitions/inductives (`11` reachable kernel constants)
```lean
theorem AuxPair.h7.{u_1} {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} {m : Type u_1} [Fintype m] (g : (i : O.ChosenIndex ⊕ O.TwistIndex) → GL m (LocField (O.placeAt i))) : g ∈ Subgroup.map (MonoidHom.pi fun i ↦ Gf.atPlace (O.placeAt i)) (Gf.supportedOn m O.places) -- L5
theorem AuxPair.m4 {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {ι : r ↪ n} {w : FinPlace E} (x : Matrix n r (LocField w)) (h : HasLeftInv x) : ∃ l, l.map ⇑(LocInt w).subtype * x = 0 ∧ ((∀ (c : n), ⇑(IsLocalRing.residue ↥(LocInt w)) ∘ l c ∘ ⇑ι = 0) → ∃ a, ∀ (i : n) (j : r), Valued.v ((x * ↑a) i j - ↑(inclMatrix (↥(LocInt w)) (⇑ι) i j)) < 1) -- L7
theorem AuxPair.smul_chosenGLRep_eq.{u_1} {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} {V : Type u_1} [AddCommGroup V] [_root_.Module ℂ V] {π : Representation ℂ (Gf E n) V} (y : SubmoduleElem (levelSpace π (levelOf O.placeAt (auxLevel O.toLevelPlaces O.incl)) O.levelChar)) {k : ↥(Kf E n)} {τ : (i : O.ChosenIndex ⊕ O.TwistIndex) → GL n (ResField (O.placeAt i))} (s : (x : O.ChosenIndex ⊕ O.TwistIndex) → GL r (ResField (O.placeAt... -- L12
theorem AuxPair.isAutomorphic_star_algFormCoeff {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} (u : (WeylIndex n O.κ → ℂ) →ₗ[ℂ] ℂ) (y : O.FormV) : (stdSpace E n).IsAutomorphic (star ((algFormCoeff 1 u) ↑y)) -- L17
theorem AuxPair.descentsVanish_of_reflectionSum {E r n : Type} [Field E] [CMType E] [Fintype r] [Fintype n] {O : AuxPair E r n} [WeilData E] {y : O.FormV} (u : (WeylIndex n O.κ → ℂ) →ₗ[ℂ] ℂ) (hQ : ∀ (i : O.TwistIndex), O.ψ (O.twistPlace i) ≠ 1) (hM : ∀ (i : O.ChosenIndex) (v : (x : O.ChosenIndex) → r → ResField (O.chosenPlace x)), v i ≠ 0 → (O.formAction.asAlgebraHom (piTensorElem fun i ↦ reflectionSum (O.ψ (O.chosenPlace i)) (v i))) y = 0) (h0 : ∀ (P : MvPolyn... -- L19
theorem DescentsVanish.k8 {E r n m p : Type} [Field E] [CMType E] [WeilData E] [Fintype r] [Fintype n] [Fintype m] [Fintype p] {s : r → ℤˣ} {t : m → ℤˣ} {W : Space E r s} {W' : Space E m t} {V : Space E n 1} {a : AutChar E} {S : Set (FinPlace E)} {Y : G E 1 → ℂ} (h0 : DescentsVanish W V a S Y) (D : W'.Splitting W p) [IsBaseAdapted D] {f : 𝒮 (W'.hom V)} (hf : ((W'.hom V).projOn S) f = f) (g : G E t) : ∫ (h : G E 1), (W.hom V).θ ((D.sourceTerm V 0) (((pairWeil W'... -- L64
-- ... (+1 additional declarations in src/New/SiegelWeil/DescentsVanishPlanes.lean)
```

## New.Trace

### `New.Trace.GoodFormTransfer` (`src/New/Trace/GoodFormTransfer.lean`)
- **Imports (1):** `New.Trace.LabelRigidity`
- **Declarations:** `5` theorems/lemmas, `0` definitions/inductives (`7` reachable kernel constants)
```lean
theorem Data.exists_common_hecke_rallis {P : Parameters} (D : Data P) {s s' : D.RowIndex → ℤˣ} {V : Space D.E D.RowIndex s} {V' : Space D.E D.RowIndex s'} [∀ (v : D.Φ), (toHCParam s (D.paramW v)).HasGap ↑D.h] [∀ (v : D.Φ), (toHCParam s' (D.paramW v)).HasGap ↑D.h] (ϑ : D.TameChar) (j : ℕ) {a a' : ℂ} {B : SubmoduleElem (D.principalForms V) → SubmoduleElem (D.principalForms V) → ℂ} {B' : SubmoduleElem (D.principalForms V') → SubmoduleElem (D.principalForms V') → ℂ... -- L8
theorem Data.d2 {P : Parameters} (D : Data P) {s s' : D.RowIndex → ℤˣ} {V : Space D.E D.RowIndex s} {V' : Space D.E D.RowIndex s'} [∀ (v : D.Φ), (toHCParam s (D.paramW v)).HasGap ↑D.h] [∀ (v : D.Φ), (toHCParam s' (D.paramW v)).HasGap ↑D.h] (o : D.HasRigidLabels V) (o' : D.HasRigidLabels V') (p : ↥D.heckeAlgebra) : (LinearMap.trace ℂ (SubmoduleElem (D.goodForms V))) ((D.heckeOnGood V) p) = (LinearMap.trace ℂ (SubmoduleElem (D.goodForms V'))) ((D.heckeOnGood V') p) -- L15
theorem Data.det_heckeOnGood_eq {P : Parameters} (D : Data P) {s s' : D.RowIndex → ℤˣ} {V : Space D.E D.RowIndex s} {V' : Space D.E D.RowIndex s'} [∀ (v : D.Φ), (toHCParam s (D.paramW v)).HasGap ↑D.h] [∀ (v : D.Φ), (toHCParam s' (D.paramW v)).HasGap ↑D.h] (o : D.HasRigidLabels V) (o' : D.HasRigidLabels V') (p : ↥D.heckeAlgebra) : LinearMap.det ((D.heckeOnGood V) p) = LinearMap.det ((D.heckeOnGood V') p) -- L25
theorem Data.s23_c7 {P : Parameters} (D : Data P) {s s' : D.RowIndex → ℤˣ} {V : Space D.E D.RowIndex s} {V' : Space D.E D.RowIndex s'} [∀ (v : D.Φ), (toHCParam s (D.paramW v)).HasGap ↑D.h] [∀ (v : D.Φ), (toHCParam s' (D.paramW v)).HasGap ↑D.h] (o : D.HasRigidLabels V) (o' : D.HasRigidLabels V') {q : FinPlace D.E × ℕ → ℂ} (e : D.goodForms V' ⊓ D.eigenPart V' q = ⊥) : D.goodForms V ⊓ D.eigenPart V q = ⊥ -- L26
theorem Data.finrank_rows_eq_finrank_goodForms {P : Parameters} (D : Data P) (j : ↑D.LiftIndex) : D.rowDim = Module.finrank ℂ (SubmoduleElem (D.goodForms (D.spaceW ↑j))) -- L29
```

### `New.Trace.GoodIdempotent` (`src/New/Trace/GoodIdempotent.lean`)
- **Imports (1):** `New.Columns.ColumnDefs`
- **Declarations:** `28` theorems/lemmas, `26` definitions/inductives (`74` reachable kernel constants)
```lean
def Data.GridIndex {P : Parameters} (D : Data P) (z : Bool) (i j : ℕ) : Type -- L7
def Data.gridNumber {P : Parameters} (D : Data P) (z : Bool) : BlockIndex D.RowIndex Unit z.toNat ≃ Fin (D.r + z.toNat) -- L8
def Data.gridBlockEquiv {j : ℕ} {P : Parameters} (D : Data P) {z : Bool} {i : ℕ} : D.GridIndex z i j ≃ (Fin (D.r + z.toNat) ⊕ Fin i × Fin (D.t + z.toNat)) ⊕ Fin j × Fin (D.t - z.toNat) -- L9
def Data.gridSigns {P : Parameters} (D : Data P) (z : Bool) (o i j : ℕ) (x : D.GridIndex z i j) : ℤˣ -- L12
theorem Data.entrySign.induct_unfolding (motive : ℕ → ℕ → ℕ → ℤˣ → Prop) (case1 : ∀ (o a : ℕ), motive o 0 a (Data.entrySign o 0 a) → motive o.succ 0 a (-Data.entrySign o 0 a)) (case2 : ∀ (o j a : ℕ), (∀ (o_1 : ℕ), o = o_1.succ → j = 0 → False) → motive o j a ((-1) ^ (o + a + min (a - o) j))) (a✝ a✝¹ a✝² : ℕ) : motive a✝ a✝¹ a✝² (Data.entrySign a✝ a✝¹ a✝²)
theorem Data.entrySign_eq (o j a : ℕ) : Data.entrySign o j a = if (o + a + min (a - o) j) % 2 = 1 then -1 else 1 -- L10
theorem Data.card_gridIndex {j : ℕ} {P : Parameters} (D : Data P) {z : Bool} {i : ℕ} : Fintype.card (D.GridIndex z i j) = D.r + z.toNat + i * (D.t + z.toNat) + j * (D.t - z.toNat) -- L21
theorem Data.card_neg_gridSigns_eq_sum {j : ℕ} {P : Parameters} (D : Data P) {z : Bool} {o i : ℕ} : negCount (D.gridSigns z o i j) = ∑ n ∈ Finset.range (D.r + z.toNat), if Data.entrySign o j (n + 1 - D.k) = -1 then 1 else 0 -- L22
-- ... (+46 additional declarations in src/New/Trace/GoodIdempotent.lean)
```

### `New.Trace.LabelRigidity` (`src/New/Trace/LabelRigidity.lean`)
- **Imports (3):** `Lib.GaloisRep.LocalGlobal.LabelCompatibility`, `New.Exchange.ChainNorms`, `New.Selmer.LevelPlacesChosen`
- **Declarations:** `5` theorems/lemmas, `1` definitions/inductives (`7` reachable kernel constants)
```lean
def Data.HasRigidLabels {P : Parameters} (D : Data P) {s : D.RowIndex → ℤˣ} (V : Space D.E D.RowIndex s) : Prop -- L34
theorem Data.isEigenform_of_hasHeckePolyAt {P : Parameters} {n : Type} (D : Data P) [Fintype n] {M : Type} {f : Gf D.E n → M → ℂ} (h0 : f ≠ 0) {Q : FinPlace D.E → Polynomial ℂ} (h : ∀ (w : FinPlace D.E) (h : D.IsSplitOffLevel w), HasHeckePolyAt f w ⋯ (Q w)) : IsEigenform f Q -- L7
theorem Data.occurringLabels_subsingleton {P : Parameters} {n : Type} (D : Data P) {s : D.RowIndex → ℤˣ} (V : Space D.E D.RowIndex s) [Fintype n] {v : D.RowIndex ↪ n} {S : LevelPlaces D.E} {J : Subgroup ((i : S.ChosenIndex ⊕ S.TwistIndex) → GL n (ResField (S.placeAt i)))} {χ' : ↥J →* ℂ} {κ : NumberField.InfinitePlace D.E → ℕ → ℕ} {ν : NumberField.InfinitePlace D.E → ℤ} {L : SubmoduleElem (D.principalForms V) →ₗ[ℂ] S.LevelForm J χ' κ ν} [Nonempty n] (hL : Functi... -- L8
theorem Data.hasParahoricType_chosenGLRep {P : Parameters} (D : Data P) {n : Type} [Fintype n] {r : Type} [Fintype r] {O : AuxPair D.E r n} {S : Submodule ℂ (Gf D.E n → WeylIndex n O.κ → ℂ)} {π : Representation ℂ (Gf D.E n) (SubmoduleElem S)} {u : SubmoduleElem (levelSpace π (levelOf O.placeAt (auxLevel O.toLevelPlaces O.incl)) O.levelChar)} {i : O.ChosenIndex} {v : (O.chosenPlace i).IsSplit} {f : Gf D.E n → WeylIndex n O.κ → ℂ} (e : ∀ (k : GL n (LocField (O.ch... -- L30
theorem Data.hasRigidLabels_spaceW {P : Parameters} (D : Data P) (j : ↑D.LiftIndex) : D.HasRigidLabels (D.spaceW ↑j) -- L35
theorem Data.hasRigidLabels_spaceY_zero {P : Parameters} (D : Data P) : D.HasRigidLabels (D.spaceY 0) -- L38
```

## New.TwistedHecke

### `New.TwistedHecke.ElementaryDivisors` (`src/New/TwistedHecke/ElementaryDivisors.lean`)
- **Imports (4):** `Lib.General.Algebra.ZerosCostDegree`, `Lib.General.LinearAlgebra.HaarUnique`, `Lib.LocalGL.Green.CuspidalAtScalars`, `New.Core.ModuleIndex`
- **Declarations:** `59` theorems/lemmas, `33` definitions/inductives (`131` reachable kernel constants)
```lean
def permStep {k : ℕ} {T : Type} [Add T] [One T] (v : T → Bool) (P : ℝ) (σ : T → Equiv.Perm (Fin k)) : Module.End ℝ (Fin k × T → ℝ) -- L8
def slab {T : Type} (k' : ℕ) (D : T → ℝ) : Set (Fin k' × T → ℝ) -- L10
def pieriCone {k : ℕ} {T : Type} [Add T] [One T] (v : T → Bool) (P : ℝ) : Set (Fin k × T → ℝ) -- L11
def twoBlock (k r : ℕ) (b : Fin k) : ℕ -- L118
theorem permStep_apply {k : ℕ} {T : Type} [Add T] [One T] (v : T → Bool) (P : ℝ) (σ : T → Equiv.Perm (Fin k)) (c : Fin k × T → ℝ) (i : Fin k × T) : (permStep v P σ) c i = if v i.2 = true then P * c (i.1, i.2 + 1) - c ((σ i.2) i.1, i.2) else c ((σ i.2) i.1, i.2) - P * c (i.1, i.2 + 1) -- L8
theorem det_interlacing_indicator {k : ℕ} {x y : Fin k → ℝ} (hx : Antitone x) (hy : Antitone y) : (Matrix.of fun b c ↦ if y c < x b then 1 else 0).det = if (∀ (b : Fin k), y b < x b) ∧ ∀ (b c : Fin k), ↑b + 1 = ↑c → x c ≤ y b then 1 else 0 -- L13
theorem isBounded_inter_slab {k : ℕ} {T : Type} [Fintype T] (D : T → ℝ) (Y : Set (Fin k × T → ℝ)) : Bornology.IsBounded (Y ∩ slab k D) -- L24
theorem volume_inter_slab_eq_signed_sum {k m : ℕ} (P : ℝ) {v : Fin (m + 1) → Bool} (hP : 1 < P) (D : Fin (m + 1) → ℝ) {Ω : Set (Fin k × Fin (m + 1) → ℝ)} (hΩ : ∀ (ν : Fin k × Fin (m + 1) → ℝ), (permStep v P 1) ν ∈ Ω ↔ ν ∈ pieriCone v P) : have Δ := fun τ ↦ |LinearMap.det (1 - (P ^ (m + 1))⁻¹ • LinearMap.funLeft ℝ ℝ τ)|; MeasureTheory.volume.real (Ω ∩ slab k D) = (Δ id / ↑k.factorial * ∑ τ, ↑↑(Equiv.Perm.sign τ) / Δ ⇑τ) * MeasureTheory.volume.real (slab k D) -- L27
-- ... (+84 additional declarations in src/New/TwistedHecke/ElementaryDivisors.lean)
```

## Statements

### `Statements` (`src/Statements.lean`)
- **Imports (0):** _Mathlib only (leaf)_
- **Declarations:** `0` theorems/lemmas, `4` definitions/inductives (`4` reachable kernel constants)
```lean
def RiemannZetaZerosOnLine : Prop -- L3
def DirichletLNonvanishingRightOfHalf : Prop -- L6
def DirichletLZerosOnLine : Prop -- L10
def PrimitiveDirichletLZerosOnLine : Prop -- L14
```

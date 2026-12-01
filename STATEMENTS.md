# rh-compact — Statements-Preserved Compact Lean 4 Formalization — Module & Statement Catalog

- **Root Module:** `Main`
- **Compiled Modules in `Main` Import Cone:** `401` / `401`
- **Extracted Human-Authored Declarations (`src/`):** `10,093`
- **Kernel Constants in `Main` Cone:** `15,855`

## Pillar Overview

| Pillar | Modules | Source Declarations | Kernel Constants |
|---|---:|---:|---:|
| `Lib.Adelic` | 42 | 870 | 1341 |
| `Lib.Analytic` | 2 | 41 | 64 |
| `Lib.CM` | 7 | 180 | 321 |
| `Lib.ClassField` | 36 | 673 | 1068 |
| `Lib.Cohomology` | 16 | 826 | 1297 |
| `Lib.Cyclotomic` | 2 | 40 | 64 |
| `Lib.DiscreteSeries` | 25 | 658 | 1028 |
| `Lib.GLn` | 6 | 161 | 200 |
| `Lib.GaloisRep` | 17 | 228 | 344 |
| `Lib.General` | 51 | 946 | 1399 |
| `Lib.LocalGL` | 10 | 291 | 403 |
| `Lib.PadicComparison` | 7 | 218 | 348 |
| `Lib.PadicHodge` | 17 | 626 | 1021 |
| `Lib.Shimura` | 27 | 662 | 1270 |
| `Lib.SiegelWeil` | 9 | 168 | 257 |
| `Lib.Weil` | 41 | 1046 | 1408 |
| `Main` | 1 | 5 | 5 |
| `New.Columns` | 4 | 117 | 180 |
| `New.Core` | 1 | 10 | 11 |
| `New.Curve` | 2 | 50 | 69 |
| `New.Data` | 1 | 196 | 340 |
| `New.DiscreteSeries` | 2 | 33 | 82 |
| `New.Endgame` | 1 | 30 | 38 |
| `New.Exchange` | 8 | 220 | 363 |
| `New.Filling` | 18 | 477 | 785 |
| `New.Forms` | 1 | 15 | 24 |
| `New.Lift` | 4 | 140 | 218 |
| `New.Main` | 1 | 11 | 24 |
| `New.Patching` | 1 | 10 | 18 |
| `New.RealPlace` | 8 | 237 | 396 |
| `New.Rows` | 10 | 232 | 338 |
| `New.Seesaw` | 9 | 326 | 508 |
| `New.Selmer` | 8 | 202 | 376 |
| `New.SiegelWeil` | 1 | 8 | 9 |
| `New.Trace` | 3 | 62 | 96 |
| `New.TwistedHecke` | 1 | 74 | 138 |
| `Statements` | 1 | 4 | 4 |

## Lib.Adelic

### `Lib.Adelic.Adeles.AdditiveCharBasic`
- **Imports (2):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.General.NumberTheory.Embeddings`
- **Declarations:** `13` theorems/lemmas, `0` definitions/structures
```lean
lemma isOfFinOrder_ψf x:IsOfFinOrder (ψf E x:ℂ)
lemma continuous_ψf:Continuous (ψf E)
lemma continuous_stdAddChar:Continuous (stdAddChar E)
lemma forall_ψf_mul_eq_one {x} : (∀ u∈Ô E, ψf E (u*x)=1)↔∀ d∈differentIdeal ℤ (𝓞 E),algebraMap E _ d*x∈Ô E
lemma eq_zero_of_forall_mul_integral {a} (H:∀ x,x*a∈Ô E):a=0
lemma eq_of_ψf {a b} (h:∀ t, ψf E (t*a) = ψf E (t*b)):a=b
-- ... (+7 more declarations in src/Lib/Adelic/Adeles/AdditiveCharBasic.lean)
```

### `Lib.Adelic.Adeles.AdditiveCharDefs`
- **Imports (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.Groups.ValuationPair`
- **Declarations:** `4` theorems/lemmas, `2` definitions/structures
```lean
def volÔ
def stdAddChar:AddChar (𝔸 E) Circle
lemma fourierChar_eq_one {t} : 𝐞 t=1↔∃ n:ℤ,t=n
lemma volume_LocInt : @volume (LocField w) _ (LocInt w)=1
lemma volÔ_ne_zero:volÔ E≠0
lemma volume_Ô : volume (SetLike.coe (Ô E))=volÔ E
```

### `Lib.Adelic.Adeles.AdeleIdempotent`
- **Imports (2):** `Lib.Adelic.Adeles.CoprimeValuation`, `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `53` theorems/lemmas, `1` definitions/structures
```lean
def idem : 𝔸f E
lemma residue_eq_iff_valuation_sub_lt_one {F Γ} [Field F] [LinearOrderedCommGroupWithZero Γ] {v:Valuation F Γ} {a b:v.valuationSubring}:residue _ a=residue _ b↔v (a - b) < 1
lemma algebraMap_ResField_eq_zero {w x}:algebraMap (𝓞 E) (ResField w) x=0↔x∈w.1
lemma isOpen_v_lt γ : IsOpen {x:LocField w | v x < γ}
private lemma approx (x:LocInt w) n:∃ a : 𝓞 E,v (algebraMap E _ a - x.1) < exp n
lemma algebraMap_ResField_surjective:(⇑(algebraMap (𝓞 E) (ResField w))).Surjective
lemma card_ResField : .card (ResField w)=w.q
-- ... (+47 more declarations in src/Lib/Adelic/Adeles/AdeleIdempotent.lean)
```

### `Lib.Adelic.Adeles.AdeleSelfDual`
- **Imports (1):** `Lib.Adelic.Adeles.AdditiveCharBasic`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma stdAddChar_half {E:Type _} [Field E] [CMType E] x:stdAddChar E (toAdele 2⁻¹*(x+star x))=stdAddChar E x
```

### `Lib.Adelic.Adeles.AdelicModulus`
- **Imports (5):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.Adelic.Unitary.SpaceGram`, `Lib.ClassField.HeckeL.EulerProduct`, `Lib.General.Algebra.GeneralisedIndex`, `Lib.Weil.DualPair.Kronecker`
- **Declarations:** `23` theorems/lemmas, `2` definitions/structures
```lean
def ideleAbs:(𝔸 E)ˣ→* ℝ
def finIdeleAbs
lemma eq_one_of_orbits {X} [AddCommGroup X] [Fintype X] (f:X→ X) (F:X→ ℂ) r {a b c} (hr:r≡1 [ZMOD 4]) (h₀:F 0=1) (h:∀ x,IsOfFinOrder (F x)∧F (f x)=F x∧f (f x) = -x∧(-x=x↔x=0)) (hc : ‖c‖ = 1) (re:IsSelfAdjoint (Finset.univ.sum F)) (e:c*r^a=Finset.univ.sum F*r^b):c=1
lemma card_selfAdjoint {k} [Field k] [StarRing k] [Finite k] {i:k} (a:i*i = -1) (h:star i≠i) : .card (selfAdjoint k)^2=Nat.card k∧.card (selfAdjoint k) % 4=3
lemma StablyUnram.exists_sq_eq_q_of_inert (h:star w=w):∃ r,r^2=w.q∧r % 4=3
lemma isSplit_of_q_prime (h:w.q.Prime):w.IsSplit
lemma ideleAbs_nonneg_and_ne_zero:0≤ ideleAbs x∧ideleAbs x≠0
lemma ideleAbs_pos:0 < ideleAbs x
-- ... (+17 more declarations in src/Lib/Adelic/Adeles/AdelicModulus.lean)
```

### `Lib.Adelic.Adeles.CoprimeValuation`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `34` theorems/lemmas, `21` definitions/structures
```lean
class PlaceEmbedding (E:Type*) [Field E]
class CMType (E:Type*) [Field E] extends NumberField E,IsCMField E,PlaceEmbedding E
abbrev FinPlace (E:Type*) [Field E]
def toAdele [PlaceEmbedding E]:E→+* 𝔸 E
lemma FinPlace.one_lt_q:1 < w.q
lemma FinPlace.q_bounds:0 < w.q - 1∧w.q≠0∧1≤ w.q∧0 < w.q
lemma v_uniformizer:v (uniformizer w).1=exp (-1)
lemma evalAt_apply x:evalAt w x=x w
-- ... (+47 more declarations in src/Lib/Adelic/Adeles/CoprimeValuation.lean)
```

### `Lib.Adelic.Adeles.ExtensionByZero`
- **Imports (2):** `Lib.General.NumberTheory.LocalProduct`, `Lib.Weil.MixedModel.AdelicSum`
- **Declarations:** `4` theorems/lemmas, `2` definitions/structures
```lean
def evalPlaces : 𝔸f E→+* LocProd P
def adeleOfLocal:LocProd P→ₙ+* 𝔸f E
lemma continuous_adeleOfLocal:Continuous (adeleOfLocal P)
lemma continuous_evalPlaces:Continuous (evalPlaces P)
lemma evalPlaces_adeleOfLocal x:evalPlaces P (adeleOfLocal P x)=x
lemma adeleOfLocal_evalPlaces x:adeleOfLocal P (evalPlaces P x)=idem P*x
```

### `Lib.Adelic.Adeles.FinitePlaceDensity`
- **Imports (3):** `Lib.Adelic.Adeles.ExtensionByZero`, `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.SiegelWeil.Mass.TorusMajorant`
- **Declarations:** `34` theorems/lemmas, `8` definitions/structures
```lean
def integralOff
abbrev ratToPlaces
abbrev Filling.ratIntegralOff
abbrev Finset.StarStable [NumberField.IsCMField E]
lemma mem_integralOff {x}:x∈integralOff S↔∀ w∉S,v (x w)≤ 1
lemma isOpen_integralOff : @IsOpen (𝔸f E) _ (integralOff S)
private lemma eAol {w} (h:w∉S) x:evalAt w (adeleOfLocal S x)=0
lemma adeleOfLocal_mem_integralOff x:adeleOfLocal S x∈integralOff S
-- ... (+34 more declarations in src/Lib/Adelic/Adeles/FinitePlaceDensity.lean)
```

### `Lib.Adelic.Adeles.IdeleHilbert90`
- **Imports (1):** `Lib.GaloisRep.Hilbert90.TameDescent`
- **Declarations:** `20` theorems/lemmas, `5` definitions/structures
```lean
def letterMinor
abbrev trivialHecke (q m : ℕ) (X : ℂ)
abbrev heckePolyCoeff {n k} [Field k] (X : ℂ) (U : Submodule k (n → k))
private abbrev ac
lemma letterMinor_ne_zero (hi : i.Injective) (hc : j.Injective) : letterMinor τ i j ≠ 0
lemma q_binomial_submodule n k [Finite n] [Field k] [Finite k] (W : Submodule k (n → k)) X : ∑ U with U ≤ W, heckePolyCoeff X U = trivialHecke (.card k) (finrank k W) X
lemma exists_ideal_pow_eq_span_singleton {F} [Field F] [NumberField F] (I : Ideal (𝓞 F)) : ∃ n ≠ 0, ∃ y, I ^ n = .span {y}
lemma exists_pow_eq_span_inv_lt {w r} (h : 1 < absNorm w) (r0 : 0 < r) : ∃ a : 𝓞 K, (∃ k, w ^ k = Ideal.span {a}) ∧ ¬IsUnit a ∧ ∀ σ : K →+* ℂ, ‖σ a‖⁻¹ < r
-- ... (+17 more declarations in src/Lib/Adelic/Adeles/IdeleHilbert90.lean)
```

### `Lib.Adelic.Adeles.LocalComponents`
- **Imports (1):** `Lib.Adelic.Unitary.SpaceDefs`
- **Declarations:** `35` theorems/lemmas, `4` definitions/structures
```lean
abbrev Set.conjClosure
abbrev Set.IsConjDisjoint
def componentOn:Gf E n→* Gf E n
def atSplits
lemma exists_congruenceGL_subset {s} (h:s∈nhds 1):∃ M≠0,∀ g∈congruenceGL (Ô E ∙ M.cast) (@_root_.id n),g∈s
lemma map_evalAt_cutGL S [Decidable (w∈S)] (g:GL n _):(cutGL (idem_mul_self S) g).map (evalAt w)=ite (w∈S) (g.map (evalAt w)) 1
lemma mem_intGL_Ô {g}:g∈intGL n (Ô E)↔∀ w,g.map (evalAt w)∈Kw ..
lemma isOpen_Kw:(Kw n w).IsOpen
-- ... (+31 more declarations in src/Lib/Adelic/Adeles/LocalComponents.lean)
```

### `Lib.Adelic.Adeles.MatrixApprox`
- **Imports (2):** `Lib.Adelic.Adeles.AdeleSelfDual`, `Lib.Adelic.Adeles.IdeleHilbert90`
- **Declarations:** `3` theorems/lemmas, `1` definitions/structures
```lean
noncomputable abbrev idemAdele S
private lemma sa {S} (h:S.Nonempty) x:x∈(toAdele (E:=E).toAddMonoidHom.coprod (.mul (idemAdele S))).range.topologicalClosure
lemma denseRange_Φ : DenseRange (.pi Φ : E→+* _)
lemma denseRange_rat_matrix_add {E m n:Type*} [Field E] [CMType E] [Fintype n] {S} (h:S.Nonempty) (x:GL n (𝔸 E)):DenseRange fun p:Matrix n m E×_↦x⁻¹.1*p.1.map toAdele+idemAdele (E:=E) S•p.2
```

### `Lib.Adelic.Adeles.NormAbsValue`
- **Imports (2):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.ClassField.Places.AdeleNorm`
- **Declarations:** `3` theorems/lemmas, `0` definitions/structures
```lean
lemma finIdeleAbs_adeleNorm y:finIdeleAbs (.map (adeleNorm K L) y)=finIdeleAbs y
lemma norm_localNorm y : ‖(localNorm K w y).1‖ = ‖y.1‖
lemma v_localNorm {f} (hf:(w.below K).q^f=w.q) y:v (localNorm K w y).1=v y.1^f
```

### `Lib.Adelic.Adeles.OneSidedPoisson`
- **Imports (1):** `Lib.Adelic.Adeles.AdeleSelfDual`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma IsDualFamily.sum_le_of_fourier {E} [Field E] [NumberField E] [IsTotallyComplex E] [PlaceEmbedding E] {S} {F : 𝔸 E→ ℝ} (hF:Integrable F) (h₀:0≤ F) (T:Finset (ratAdeles E)) (hT:∀ t∈T,LowerSemicontinuousAt F t) (hS:∀ Y,∑ i∈Y, ‖∫ x,stdAddChar E (toAdele i * -x)*ofReal (F x)‖≤ S):∑ t∈T,F t≤ S
```

### `Lib.Adelic.Adeles.RationalPoints`
- **Imports (2):** `Lib.Adelic.Unitary.SpaceDefs`, `Lib.General.Analysis.FundamentalDomain`
- **Declarations:** `22` theorems/lemmas, `6` definitions/structures
```lean
def ratAdeles
def ratVectors (n:Type*)
def ratMatrices
def HasFundDomain
lemma mem_ratVectors {x}:x∈ratVectors E n↔∀ i,x i∈ratAdeles E
lemma mem_ratMatrices {m n:Type*} {x}:x∈ratMatrices E m n↔∀ i j,x i j∈ratAdeles E
lemma toAdele_half_add_half:toAdele (2⁻¹:E)+toAdele 2⁻¹=1
lemma toAdele_inv_mul_cancel {x}:x≠0→ x⁻¹*toAdele (x:E)=1
-- ... (+20 more declarations in src/Lib/Adelic/Adeles/RationalPoints.lean)
```

### `Lib.Adelic.Cartan.ProjectiveModules`
- **Imports (1):** `Lib.ClassField.GaloisCohomology.DiscreteUnits`
- **Declarations:** `7` theorems/lemmas, `4` definitions/structures
```lean
def IsHigmanProjective
abbrev TrivialOn
def FiniteKilledFixedInj
private abbrev pMod {Δ} [Group Δ] [TopologicalSpace Δ] [DiscreteTopology Δ] Y [Finite Y] [MulAction Δ Y]
lemma FiniteKilledFixedInj.of_isShortExact {B M ι π} (s:A.IsShortExact ι (π : Hom B M)):B.FiniteKilledFixedInj n Q z m→ A.FiniteKilledFixedInj n Q z m∧M.FiniteKilledFixedInj n Q z m
lemma FiniteKilledFixedInj.isHigmanProjective_of_coprime (c : A.FiniteKilledFixedInj n Q z m) (h : n.Coprime Q.index) : A.IsHigmanProjective Q
lemma devissage_induction (e:l^j=n) (P Q:Subgroup G) [P.Normal] {p:∀ A:DiscreteModule R G,FiniteKilledFixedInj n Q z m A→ Prop} (H:∀ g∈P,∃ i,g^l^i∈Q) (h:∀ A c,FiniteKilledFixedInj l P z m A→ p A c) (k:∀ {A B C ι π} (s:IsShortExact ι π) c,p A (c.of_isShortExact s).1→ p C (c.of_isShortExact s).2→ p B c):∀ B c,p B c
lemma exists_open_sylow:∃ P:OpenSubgroup G,U.1.1≤ P∧l.Coprime P.1.index∧∀ g∈P,∃ k,g^l^k∈U
-- ... (+3 more declarations in src/Lib/Adelic/Cartan/ProjectiveModules.lean)
```

### `Lib.Adelic.CuspForms.AlgebraicForms`
- **Imports (2):** `Lib.Adelic.CuspForms.WeightParameter`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `11` theorems/lemmas, `2` definitions/structures
```lean
def toAlgForm (V : Space E n s) [i : V.IsStd] (h : IsHCParam κ e l) : V.Form (typeKernel l s)≃ₗ[ℂ] AlgForm n κ e
def algFormEquiv K:levelSpace (algFormRep κ e) K≃ₗ[ℂ] levelSpace (V.formRep (typeKernel l s)) K
lemma eval_heckePoly {E n} [Field E] [NumberField E] [Fintype n] (w:FinPlace E) t {x} (h:x≠0):(heckePoly w.q (Fintype.card n) t).eval x=x^Fintype.card n*heckePolyEval n w t x⁻¹
lemma isStd_signedSpace [StablyUnram E] (hs:s=1):(signedSpace E s).IsStd
lemma algFormCoeff_algFormRep L a g:algFormCoeff s L (algFormRep κ e a φ) g=algFormCoeff s L φ (g*(1,a))
lemma integral_eq_classIntegral_of_isLevel {F} (hF:V.IsAutomorphic F) {K} (o:IsLevel K):∫ g,F g ∂V.quotMeasure=(stdLevelIndex K:ℂ)⁻¹*classIntegral stdRatPoints K (∫ x,F ⟨x,·⟩)
lemma isAutomorphic_algFormCoeff {L}:V.IsAutomorphic (algFormCoeff s L ψ)
lemma star_ofAlgForm (h:s=1) x g:star (ofAlgForm l s φ (x,g))=gramForm (φ.1 g) (conjWeylRep κ e x (highestVector κ l))
-- ... (+5 more declarations in src/Lib/Adelic/CuspForms/AlgebraicForms.lean)
```

### `Lib.Adelic.CuspForms.BaseLevel`
- **Imports (1):** `Lib.GaloisRep.Main.SphericalAllRanks`
- **Declarations:** `13` theorems/lemmas, `18` definitions/structures
```lean
def EllAdicIntegers:Type
def endPreserving {W} [AddCommGroup W] [Module ℂ W] [Module EllAdicIntegers W] [IsScalarTower EllAdicIntegers ℂ W] (M:Submodule EllAdicIntegers W):Subalgebra EllAdicIntegers (Module.End ℂ W)
def localGroupAlgebra (w:FinPlace E)
def eigenformsAt w (t:ℕ→ ℂ)
lemma iota_ell_algebraMap a : ιℓ (algebraMap EllAdicIntegers _ a)=algebraMap EllAdicIntegers _ a
lemma commute_of_mem_localGroupAlgebra (ha:a∈localGroupAlgebra w) {y} (h:y∈trivialOn n {w}):Commute (V.formTranslation κ y) a
lemma heckeFun_mem_localGroupAlgebra {G} [Group G] hw (θ : G→* _) {K s}:heckeFun (((V.formTranslation κ).comp (atSplit (w:=w) hw)).comp θ) K (indicator s 1)∈localGroupAlgebra w
lemma hasHeckePolyAt_of_mem_eigenformsAt (h:f∈eigenformsAt V κ w t) hw:HasHeckePolyAt f.1 w hw (heckePoly w.q (card n) t)
-- ... (+23 more declarations in src/Lib/Adelic/CuspForms/BaseLevel.lean)
```

### `Lib.Adelic.CuspForms.ClassReps`
- **Imports (2):** `Lib.Adelic.Landherr.WeakApprox`, `Lib.GLn.SchurModule.WeightRepBasic`
- **Declarations:** `14` theorems/lemmas, `4` definitions/structures
```lean
def GaugeLe
abbrev embValRing
def integralFormsAt (S:Submodule ℂ (AlgForm n κ e)) d
abbrev StdClasses (K:Subgroup (Gf E n))
lemma adeleExtension_mem_intGL (hk:k∈integralAbove n p) : .map (adeleExtension σ) k.1∈intGL n valuation.integer
lemma exists_mul_mem_integralAbove (V:=stdSpace E n):∃ γ,V.embFin γ * g∈integralAbove n p∧d*(V.embFin γ * g)*d⁻¹∈integralAbove n p
lemma weylGauge_embFin:weylGauge κ e ((stdSpace ..).embFin γ * g) (weightRep κ e _ γ ξ)=weylGauge κ e g ξ
lemma weylGauge_mul (hk:k∈integralAbove n p):weylGauge κ e (g*k) ξ = weylGauge κ e g ξ
-- ... (+10 more declarations in src/Lib/Adelic/CuspForms/ClassReps.lean)
```

### `Lib.Adelic.CuspForms.CuspStep`
- **Imports (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.Weil.MixedModel.AdaptedSplitting`
- **Declarations:** `6` theorems/lemmas, `3` definitions/structures
```lean
private def rad
def IsIntBounded
def _root_.cuspConst
private lemma rad_spec {u:U J} (hu:(u,1)∈dilationGroup a) (hJ:Jᴴ = J) (hJ':IsUnit J) b s (r:_→ _) (ha:aᴴ * (J*a)=0) (hy:aᴴ * (J*y)=0) (h:y*e+2*b*s*aᴴ * J=1):∃ c d,let x
lemma IsIntBounded.star (h:IsIntBounded r a):IsIntBounded r aᴴ
lemma IsIntBounded.nsmul (h:IsIntBounded r a) (M:ℕ):IsIntBounded (M*r) (M•a)
private lemma IsIntBounded.ms {b t} (h:IsIntBounded r a):IsIntBounded t b→ IsIntBounded (r*t) (a*b)∧IsIntBounded (r+t) (a - b)
lemma _root_.one_le_cuspConst:1≤ cuspConst E n N
-- ... (+1 more declarations in src/Lib/Adelic/CuspForms/CuspStep.lean)
```

### `Lib.Adelic.CuspForms.DeltaForms`
- **Imports (2):** `Lib.Adelic.Hecke.ClassMean`, `Lib.GLn.Branching.BranchingVector`
- **Declarations:** `7` theorems/lemmas, `4` definitions/structures
```lean
def SmoothForm (e : Γ→* G) (ρ : Representation ℂ Γ W)
def smoothFormRep (e : Γ→* G) (ρ : Representation ℂ Γ W)
def deltaForm (x:G):W→ₗ[ℂ] levelSpace (smoothFormRep e ρ) K χ
def freeLevelEquiv (h:∀ g,classAut e.range K g = ⊥) {r:_→ G} (hr:∀ c,DoubleCoset.mk e.range K (r c)=c:=by exact (·.out_eq)):levelSpace (smoothFormRep e ρ) K χ≃ₗ[ℂ] DoubleCosets e.range K→ W
lemma PolyRep.schur_conjTranspose_weylGram_schur (hF:FitsRanks n n' κ) (w z:∀ τ,Matrix (n' τ) (n τ) ℂ):(schur κ w)ᴴ * ((weylGram n' κ).map (@Int.cast ℂ _)*schur κ z)=(∏ τ,((w τ)ᴴ * z τ).det^schurDetExp n n' κ τ)•(weylGramOver*schur κ fun τ↦(w τ)ᴴ * z τ)
lemma weylNormSq_schur_le (hF:FitsRanks n n' κ) (z:∀ τ,Matrix (n' τ) (n τ) ℂ):∃ ρ : Φ→ ℕ→ NNReal,(∀ τ,(range (rankAt n τ)).sum (ρ τ)≤ ∑ a,∑ b, ‖z τ a b‖ ^ 2)∧∀ ξ,weylNormSq (schur κ z *ᵥ ξ)≤ (∏ τ,∏ i∈range (rankAt n τ), ρ τ i^diagramWeight (rankAt n') κ (τ,i))*weylNormSq ξ
lemma levelSpace_smoothFormRep_apply {φ} (h : φ∈levelSpace (smoothFormRep e ρ) K χ) γ g (k : K) : φ.1 (e γ * g*k) = χ k•ρ γ (φ.1 g)
lemma eq_of_eq_on_class_reps {r:_→ G} (hr:∀ c,DoubleCoset.mk e.range K (r c)=c):Injective (((LinearMap.funLeft ℂ W r).domRestrict _).domRestrict (levelSpace (smoothFormRep e ρ) K χ))
-- ... (+3 more declarations in src/Lib/Adelic/CuspForms/DeltaForms.lean)
```

### `Lib.Adelic.CuspForms.LevelForms`
- **Imports (5):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.Adelic.CuspForms.SmoothFormPairing`, `Lib.DiscreteSeries.FlenstedJensen.TailBounds`, `Lib.General.LinearAlgebra.BlockMatrices`, `Lib.Weil.Unramified.UniformiserScalar`
- **Declarations:** `39` theorems/lemmas, `19` definitions/structures
```lean
abbrev mixedWeight τ i
structure PolyRep.MixedCartanEmbedding
noncomputable def mixedCartan:MixedCartanEmbedding n kp km (mixedWeight n kp km)
abbrev HasColumnsBelow n N [Fintype n] [Fintype N] (kp : Φ→ _)
lemma map_intCast_mul_mulVec (A:Matrix n m ℤ) (B:Matrix m N ℤ) (v:N→ R):(A*B).map (↑) *ᵥ v=A.map (↑) *ᵥ B.map (↑) *ᵥ v
lemma lIMC {η}:(mixedCartan ..).2.choose.map (@Int.cast R _) *ᵥ (mixedCartan n kp km).1.map (↑) *ᵥ η = η
lemma norm_schur_mulVec_le (F : FitsRanks N n kp) {A : _→ Matrix n N L} (h : ∀ τ i j, ‖A τ i j‖≤ 1) v : ‖schur kp A *ᵥ v‖≤ ‖v‖
lemma HasColumnsBelow.schur_mul_schur (hN:HasColumnsBelow n N kp) (A : Φ→ Matrix n N R) (B : Φ→ Matrix N N R):schur kp A*schur kp B=schur _ fun τ↦A τ * B τ
-- ... (+50 more declarations in src/Lib/Adelic/CuspForms/LevelForms.lean)
```

### `Lib.Adelic.CuspForms.Petersson`
- **Imports (1):** `Lib.Adelic.CuspForms.RealConvolution`
- **Declarations:** `13` theorems/lemmas, `0` definitions/structures
```lean
private lemma ex_dil {n m:Type} [Fintype n] {J} {A:Matrix n m ℂ} [H:IsHermInvolution J] (hA:Aᴴ * (J*A)=0) x {c} (hc:0 < c):∃ y:U J,dist y.1.1 1≤ c∧(x*y*x⁻¹, .mk0 (1+c) (mod_cast by positivity))∈dilationGroup A
lemma exists_norm_le_of_isCompact {K} (hK:IsCompact K):∃ C,∀ k∈K, ‖Θ.ω k‖≤ C
lemma exists_rat_norm_le_height g₀:∀ᶠ a in .atTop,∀ g,∃ γ∈V.Γ, ‖Θ.ω (g₀, γ * g)‖≤ 2^a*V.height g^a
lemma Space.IsForm.norm_le_dist {E n s} [Field E] [CMType E] [Fintype n] [Nonempty n] {V:Space E n s} {F B e a K g D} (he:IsCuspKernel B e) (hA:aᴴ * (stdForm E s*a)=0) (z:∀ w,a.map (evalInf w)≠0) (hK:IsCompact K) (d:∀ x∈K,dist (F (g*x)) (F g)≤ D) (k:V.IsForm e F):let N
lemma integral_comp_mul_right x (a:V.Γ.FixesLeft F) (c:Continuous F:=by fun_prop):∫ g,F (g*x) ∂V.quotMeasure=∫ g,F g ∂V.quotMeasure∧(Integrable (F <| · * x) V.quotMeasure↔Integrable F V.quotMeasure)
lemma inner_eq_petersson (y y':V.Form e) : ⟪y,y'⟫_ℂ = V.petersson y y'
-- ... (+7 more declarations in src/Lib/Adelic/CuspForms/Petersson.lean)
```

### `Lib.Adelic.CuspForms.RealConvolution`
- **Imports (3):** `Lib.Adelic.Reduction.Defs`, `Lib.Adelic.Transference.MassBasic`, `Lib.DiscreteSeries.Rigidity.KernelFixes`
- **Declarations:** `23` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def rapidFunctions:Subrepresentation (finRightRep E s)
noncomputable def bumpProduct (α : _→ Bumps s)
structure IsCuspKernel B (e:GInf E s→ ℂ) extends IsIdempotentKernel e
lemma inf_le_firstMinimum_sum {E n n'} [Field E] [CMType E] [Fintype n] [Fintype n'] {s s' g h} {V:Space E n s} {W:Space E n' s'}:(V.move g).firstMinimum ⊓ (W.move h).firstMinimum≤ ((V.sum W).move (.sum (g,h))).firstMinimum
lemma one_le_height g:1≤ V.height g
lemma height_pos g:0 < V.height g
lemma exists_height_le_mul (h:IsCompact K) : ∃ C≥ 1,∀ γ g k,g⁻¹*V.ratEmbed γ * k∈K→ V.height k≤ C*V.height g
lemma exists_mul_height_pow_le (h:IsCompact K) C:∃ D,∀ᵉ (g) (γ∈V.Γ), γ * g∈K→ C*V.height g^B≤ D
-- ... (+18 more declarations in src/Lib/Adelic/CuspForms/RealConvolution.lean)
```

### `Lib.Adelic.CuspForms.ReproducingKernel`
- **Imports (1):** `Lib.Adelic.CuspForms.CuspStep`
- **Declarations:** `6` theorems/lemmas, `0` definitions/structures
```lean
lemma Space.exists_norm_mul_height_pow_le {B:ℕ} (he:IsCuspKernel B e) (K:OpenSubgroup (Gf E n)) A:∃ R,∀ {F c},V.IsForm e F→ HasLevel F K→ (∀ g, ‖F g‖≤ c)→ ∀ g, ‖F g‖ * V.height g^A≤ c*R
lemma Space.IsForm.mem_rapidFunctions (h:V.IsForm e F):F∈V.rapidFunctions
lemma Space.finite_levelSpace : Module.Finite ℂ (levelSpace (V.formRep e) K)
lemma Space.isForm_realConv:V.IsAutomorphic F→ (∀ g,Integrable fun x↦e x*F (g*(x,1)))→ V.IsForm e (realConv e F) | ⟨c,r,K,l⟩,ht => have
lemma Space.exists_form_eq_tsum {s} {V:Space E n s} {e} (he:IsIdempotentKernel e) (K:OpenSubgroup _) {ι} [Countable ι] {W : ι→ _} (hc:∀ i,Measurable (W i)) {c} (hK:HasLevel c K) (hP:∀ g,∑' γ : V.Γ,c (↑γ * g)=∑' i,W i g) {M} (hM:M≠⊤) (h:∀ g,∑' i, ‖W i g‖ₑ≤ M):∃ y:levelSpace (V.formRep e) K,y.1.1=fun g↦∑' i,realConv e (W i) g
lemma Space.exists_kernel_form {s} (V:Space E n s) {e B} (he:IsCuspKernel B e) x (K:Subgroup (Gf E n)) [l:IsLevel K]:∃ k:levelSpace (V.formRep e) K,∀ g,starRingEnd ℂ (k.1 g)=∑' γ : V.Γ,e (x * γ * g).1*indicator K 1 (x * γ * g).2
```

### `Lib.Adelic.CuspForms.SmoothFormPairing`
- **Imports (3):** `Lib.Adelic.CuspForms.RealConvolution`, `Lib.GLn.SchurModule.WeightRepBasic`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `4` theorems/lemmas, `2` definitions/structures
```lean
def Space.forms
def Space.formTranslation
lemma sub_one_mem_span_iff_atPlace {g i j} (hg:g∈Kf E n):(g.1.1 - 1) i j∈Ô E ∙ algebraMap _ _ a↔∀ u,a∈u.1→ v (((g.atPlace u).1 - 1) i j)≤ u.intValuation a
lemma inf_supportedOn_le_principalLevel {S} (h:∀ w∈S,a∉w.1∧a∉(star w).1):Kf .. ⊓ Gf.supportedOn n S≤ principalLevel n a
lemma block_embFin {E:Type} [Field E] [CMType E] (ε : _⊕Unit≃n') γ : U.block ε ((stdSpace E n).embFin γ,1)=stdEmbFin (U.block ε (γ,1))
lemma smoothPairing_formTranslation a φ φ':smoothPairing B hB (V.formTranslation κ a φ) (V.formTranslation κ a φ')=smoothPairing B hB φ φ'
```

### `Lib.Adelic.CuspForms.WeightParameter`
- **Imports (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.GLn.SchurModule.SchurOrthogonality`
- **Declarations:** `10` theorems/lemmas, `0` definitions/structures
```lean
lemma hcParameter_strictAnti {w}:StrictAnti (hcParameter κ e N w)
lemma isHCParam_hcParameter n [Fintype n] κ e:IsHCParam κ e fun (w : Φ) i↦hcParameter κ e (card n) w (equivFin n i)
lemma hcParameter_eq_of_steps (L:ℕ→ ℤ) (hs:∀ p,p+1 < N→ L p=L (p+1)+2 * κ w (p+1)+2) {q} (h₀:q < N) (h:L q=hcParameter κ e N w q):∀ p < N,hcParameter κ e N w p=L p
lemma highestVector_cyclic (h:∀ w,(l w).Injective) e (f:_→ₗ[ℂ] ℂ) u:(∀ x,gramForm (highestVector κ l) (conjWeylRep κ e (s:=1) x u)=0)∨(∀ x,f (conjWeylRep κ e (s:=1) x (highestVector κ l))=0)→ f u=0
lemma IsHCParam.eq_hcParameter i:l w i=hcParameter κ e (card n) w (decrPosition (l w) i)
lemma IsHCParam.exists_decrPosition_eq {q} (hq:q < card n):∃ i,decrPosition (l w) i=q∧l w i=hcParameter κ e (card n) w q∧∀ x < l w i,q < #{k | x < l w k}
-- ... (+4 more declarations in src/Lib/Adelic/CuspForms/WeightParameter.lean)
```

### `Lib.Adelic.Hecke.ClassMean`
- **Imports (1):** `Lib.General.Measure.SubgroupIntegral`
- **Declarations:** `14` theorems/lemmas, `5` definitions/structures
```lean
def rightStab (f:G→ W):Subgroup G
def classIntegral
class HasFiniteType
def smoothInvariants
lemma mem_rightStab {f:G→ W} {k}:k∈rightStab f↔∀ g,f (g*k)=f g
lemma exists_transporter {Δ} {u : Δ→ G} (i:Injective u:=by exact injective_id) (E : ↑Γ⊆ Set.range u:=by simp) K [HasFiniteType Γ K] g h:∃ s,(∀ γ, γ∈s↔u γ∈Γ∧ g⁻¹*u γ * h∈K)∧#s=if mk Γ K g=mk Γ K h then .card (classAut Γ K g) else 0
lemma card_classAut_out g:Nat.card (classAut Γ K g) = .card (classAut Γ K (mk Γ K g).out)
lemma classIntegral_const_mul (β : ℂ) f:classIntegral Γ K (β * f ·) = β * classIntegral Γ K f
-- ... (+11 more declarations in src/Lib/Adelic/Hecke/ClassMean.lean)
```

### `Lib.Adelic.Hecke.ClassSumBounds`
- **Imports (6):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.Cohomology.Etale.TestRings`, `Lib.LocalGL.Green.LabelIdempotents`, `Lib.SiegelWeil.Formula.ZeroTermHeight`, `Lib.Weil.Construction.FockThetaFunctions`
- **Declarations:** `2` theorems/lemmas, `0` definitions/structures
```lean
lemma weylGauge_classSum_le_one g {e A} [PadicPlace p] (hA:∀ x,Nat.card (classAut Γ K x)∣A) {c:ℂ} (h:∀ x,weylGauge κ e g (c•f x)≤ 1):weylGauge κ e g ((A*c)•classSum Γ K f)≤ 1
lemma sqrt_weylNormSq_classSum_le (σ : ℂ≃+* ℂ) (h:∀ x, √(weylNormSq (σ∘f x))≤ B) : √(weylNormSq (σ∘classSum Γ K f))≤ Nat.card (DoubleCosets Γ K)*B
```

### `Lib.Adelic.Landherr.Landherr`
- **Imports (1):** `Lib.ClassField.Global.CMNorms`
- **Declarations:** `5` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_sq_add_sq_quadraticAlgebra {E} [Field.{0} E] [CMType E] [StablyUnram E] (p q B:maximalRealSubfield E) {S:Set (FinPlace E)} (t:IsTotallyPositive p) (a:∀ w∉S,w.valuation E p=1) (c:∀ w∈S.conjClosure,w.valuation E q=1):∃ z:QuadraticAlgebra (QuadraticAlgebra _ (q*p - B^2) 0) (-1) 0,z.norm=⟨p,0⟩
lemma exists_form_eq_one (K:Matrix n n E) (j:Kᴴ = K) (z:Matrix n Unit (𝔸 E)) (k:zᴴ * K.map toAdele*z=1):∃ w:Matrix n Unit E,wᴴ * K*w=1
lemma exists_rat_frame_of_adelic t:∀ ⦃J X:Matrix n n _⦄,Jᴴ = J∧Xᴴ * J.map toAdele*X=∑ i∈t, .single i i (s i : 𝔸 E)→ ∃ A,Aᴴ * J*A=∑ i∈t, .single i i (s i)
lemma Space.landherr:∃ a:GL n E,a.1ᴴ * V.J*a=W.J
lemma Space.exists_eq_move:∃ (a:GL n E) (g:G E s) (h:a.1ᴴ * V.J*a=W.J),W.x=(a.map toAdele)⁻¹*V.x*g.toUnitary∧∀ γ,V.ratEmbed (U.conj a h γ)=g*W.ratEmbed γ * g⁻¹
```

### `Lib.Adelic.Landherr.WeakApprox`
- **Imports (2):** `Lib.Adelic.Adeles.MatrixApprox`, `Lib.Adelic.Unitary.SpaceBasic`
- **Declarations:** `2` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def cayleyMap (c:unitary E) A
lemma eventually_tendsto_cayleyMap g e {K} [NormedField K] (f:_→+* K) (t:Continuous f) (h:f e=0∧f (star e)=0):∀ᶠ c in cofinite,Tendsto (V.cayleyMap c ·.1 |>.mat.map f) (comap (fun p↦p.1.map toAdele+e•Prod.snd p) (𝓝 (V.toRatCoords g))) (𝓝 (g.mat.map f))
lemma weak_approximation {S} (hS:S.Finite):DenseRange fun p:V.Γ×trivialOn n S↦p.1.1*(1,p.2.1)
```

### `Lib.Adelic.QuotientMeasure.PeriodicMean`
- **Imports (2):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.Weil.Construction.SubmoduleNormedSpace`
- **Declarations:** `7` theorems/lemmas, `2` definitions/structures
```lean
def IsContPeriodic
noncomputable def quotMean
lemma norm_quotMean_le {F C} (h:∀ x, ‖F x‖≤ C) : ‖quotMean B₀ F‖≤ C
lemma quotMean_const_mul c F:quotMean B₀ (c*F ·)=c*quotMean B₀ F
lemma quotMean_const c:quotMean B₀ (fun _↦c)=c
lemma IsContPeriodic.integrable_out:Integrable (F ·.out:B ⧸ B₀→ ℂ) (.addHaarMeasure ⊤)
lemma quotMean_translate a:quotMean B₀ (F <| · + a)=quotMean B₀ F
lemma quotMean_quotMean [SecondCountableTopology A] {A'} [AddCommGroup A'] [TopologicalSpace A'] [IsTopologicalAddGroup A'] A₁ [CompactSpace (_ ⧸ A₁)] (φ : A×A'→+ B) (hφ : Continuous φ) (h₀:∀ a∈A₀,∀ b∈A₁, φ (a,b)∈B₀) (hs:Surjective φ):quotMean A₀ (fun a↦quotMean A₁ (F <| φ ⟨a,·⟩))=quotMean B₀ F
-- ... (+1 more declarations in src/Lib/Adelic/QuotientMeasure/PeriodicMean.lean)
```

### `Lib.Adelic.QuotientMeasure.Unimodular`
- **Imports (2):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.General.Measure.SubgroupIntegral`
- **Declarations:** `23` theorems/lemmas, `1` definitions/structures
```lean
noncomputable abbrev cosetProdEquiv:(G ⧸ N)×N≃G
lemma identDistrib_orbitMeasure_of_unfold [SMul H X] [MeasurableSMul₂ H X] {ν μ Z L} [MeasurableSpace Z] [MeasurableSpace L] {ρ} [SFinite ρ] [c:HasCutoff ν X] {σ : L→ H} (s:MeasurePreserving σ ρ ν) {T m} [@SFinite Z _ m] (h:MeasurePreserving (fun p↦σ p.2•T p.1) (m.prod ρ) μ) (hF:Measurable F) (hT:Measurable T) (hi:∀ (h:H) x,F (h•x)=F x...
lemma measurePreserving_smul_prod {ν : MeasureTheory.Measure H} [@SFinite H _ ν] {μ : Measure X} [SFinite μ] [SMulInvariantMeasure H X μ] {β : X→ ENNReal} (m:Measurable β):MeasurePreserving (fun p↦p.2•p.1) ((μ.withDensity β).prod ν) (μ.withDensity fun x↦∫⁻ h, β (h•x) ∂ν.inv)
lemma IsCutoff.measurePreserving:IsCutoff ν β→ MeasurePreserving (fun p↦p.2•p.1) ((μ.withDensity β).prod ν) μ | ⟨m,_⟩ => by convert measurePreserving_smul_prod m <;> simp_all
lemma identDistrib_orbitMeasure (hβ : IsCutoff ν β):Measurable F→ (∀ (h:H) x,F (h•x)=F x)→ IdentDistrib F F (orbitMeasure ν μ) (μ.withDensity β)
lemma IsCutoff.ae_lt_top:IsCutoff ν β→ ∀ᵐ x ∂μ, β x < ⊤ | h@⟨_,_⟩ => by simp (disch:=measurability) [← h.measurePreserving.hasLaw.ae_iff,ae_prod_iff_ae_ae,MeasureTheory.ae_lt_top]
lemma IsCutoff.integral_orbitMeasure (h:IsCutoff ν β) (i:∀ (h:H) y,f (h•y)=f y) (m:Measurable f:=by fun_prop):(orbitMeasure ν μ)[f]=∫ y,(β y).toReal•f y ∂μ
-- ... (+17 more declarations in src/Lib/Adelic/QuotientMeasure/Unimodular.lean)
```

### `Lib.Adelic.Reduction.Defs`
- **Imports (2):** `Lib.Adelic.Reduction.MahlerForms`, `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Declarations:** `11` theorems/lemmas, `8` definitions/structures
```lean
abbrev _root_.typeKernel (l:_→ n→ ℤ) (s:n→ _) (x:GInf E s)
def _root_.realConv (k F:_→ ℂ) (g:G E s)
structure _root_.ThetaKernel {n'} [Fintype.{0} n'] {t} (X) [NormedAddCommGroup X] [NormedSpace ℂ X] (S:Space E n s) (T:Space E n' t)
structure IsAutomorphic (F:G E s→ ℂ)
lemma encard_hermitian_le [Field E'] [CMType E'] [Fintype n'] {B} (hB:IsCompact B):∃ C≠∞,∀ x:n'→ ℤ,{T | Tᴴ = T∧(of fun i j↦↑(twoAtInfinity E'^(-(x i+x j)))*toAdele (T i j:E'))∈B}.encard≤ C * .ofReal ((2^numInfPlaces E')^∑ i,∑ j,(x i+x j).toNat)
lemma ideleAbs_det_x [Field n'] [CMType n'] [Fintype E'] {s} (V : Space n' E' s) : ideleAbs V.x.det=1
lemma lintegral_encard_ne_top {t} [Fintype t] {Ω} (hΩ : IsCompact Ω) (z:Nonempty n→ 2*card t < card n):∫⁻ g,{ξ : Matrix n t E | (V.toRatCoords g).1⁻¹.1 * ξ.map toAdele∈Ω}.encard ∂V.quotMeasure≠⊤
lemma isAutomorphic_const c:V.IsAutomorphic fun _↦c
-- ... (+11 more declarations in src/Lib/Adelic/Reduction/Defs.lean)
```

### `Lib.Adelic.Reduction.FirstMinimum`
- **Imports (1):** `Lib.Adelic.Unitary.SpaceBasic`
- **Declarations:** `13` theorems/lemmas, `0` definitions/structures
```lean
lemma stdForm_dotProduct_fst a b w:(star a ⬝ᵥ stdForm E s *ᵥ b).1 w=star (a · |>.1 w) ⬝ᵥ signMatrix s *ᵥ (b · |>.1 w)
lemma eq_zero_of_vecAtPoint_fst {a w} (h:(V.vecAtPoint a · |>.1 w)=0):a=0
lemma move_vecAtPoint g ξ : (V.move g).vecAtPoint ξ = g⁻¹.mat *ᵥ V.vecAtPoint ξ
lemma exists_smul_mem_baseLattice ξ : ∃ N≠0,N•ξ∈V.baseLattice
lemma le_firstMinimum_iff {l}:l≤ V.firstMinimum↔l≤ 1∧∀ y∈V.baseLattice,y≠0→ l≤ ‖V.archCoords y‖
lemma firstMinimum_le {y}:y∈V.baseLattice→ y≠0→ V.firstMinimum≤ ‖V.archCoords y‖
-- ... (+7 more declarations in src/Lib/Adelic/Reduction/FirstMinimum.lean)
```

### `Lib.Adelic.Reduction.MahlerForms`
- **Imports (1):** `Lib.Adelic.Unitary.SpaceBasic`
- **Declarations:** `4` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_eq_zero_of_zpow_mul_mem {B} (hB:IsCompact B):∃ c:ℤ,∀ e < c,∀ {a:E},(twoAtInfinity E^(-e)).1*a∈B→ a=0
lemma isCompact_setOf_le_ideleAbs_det {M} (hM:IsCompact M) {c} (hc:0 < c):IsCompact {A:GL n (𝔸 E) | A.1∈M∧c≤ ideleAbs A.det}
lemma exists_compact_gram_entry {M K} (hM:IsCompact M) (hK:IsCompact K):∃ B,IsCompact B∧∀ {J:Matrix n n E} {y x Y},y.1ᴴ * J.map toAdele*y.1∈K→ Y∈profileBases M x y→ ∀ i j,(twoAtInfinity E^(-(x i+x j))).1*(Y.1ᴴ * J*Y) i j∈B
lemma exists_finite_gram {K} (hK:IsCompact K):∃ F C,Set.Finite F∧IsCompact C∧∀ J y,star y*J.map toAdele*y∈K→ ∃ (Y:GL n E) (d:n→ E),let W
```

### `Lib.Adelic.Transference.MassBasic`
- **Imports (3):** `Lib.Adelic.Adeles.AdditiveCharBasic`, `Lib.Adelic.Reduction.FirstMinimum`, `Lib.Adelic.Reduction.MahlerForms`
- **Declarations:** `13` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_norm_sub_archCoords_le {d} (hd:d≠0) (h:d∈differentIdeal ℤ (𝓞 E)) u:∃ a∈V.baseLattice, ‖u - V.archCoords ((2 / d.val)•a)‖≤ (2*(numInfPlaces E*card n))^2 / V.firstMinimum
lemma exists_short_basis {N} [NeZero N] (h : ↑N∈differentIdeal ℤ (𝓞 E)):∃ Y:GL n E,∀ j,Y.1.col j∈V.latticeBall (shortBasisConst E n N / V.firstMinimum)
lemma exists_short_basis_stdSpace {N:ℕ} [NeZero N] (h : ↑N∈differentIdeal ℤ (𝓞 E)) (g:Gf E n):∃ Y:GL n E,IsIntMatrix (Ô E) (↑↑g⁻¹*Y.1.map (↑))∧∀ (φ : _→+* ℂ) i j, ‖φ (Y i j)‖≤ shortBasisConst E n N
lemma exists_rat_near_of_mem_differentIdeal {E} [Field.{0} E] [CMType E] {d} (hd:d≠0) (hN':d∈differentIdeal ℤ (𝓞 E)) (z:_→ ℂ) y:∃ a,y - algebraMap E _ a∈Ô E∧∀ w, ‖z w - Φ w a‖≤ (2*numInfPlaces E)^2 * ‖Φ w d‖
lemma Space.exists_short_basis_matrix:∃ c:ℕ,∀ g,∃ Y:GL n E,∀ j,Y.1.col j∈(V.move g).latticeBall (c*V.height g)
lemma Space.exists_isCompact_of_bounded_frame {C} (c:IsCompact C) (H:Subgroup _):∃ K,IsCompact K∧∀ g (r:H),(V.toRatCoords g⁻¹).1.1*r.1.1.map toAdele∈C→ ∃ γ,V.ratEmbed γ * g∈K∧γ.1∈H
-- ... (+7 more declarations in src/Lib/Adelic/Transference/MassBasic.lean)
```

### `Lib.Adelic.Unitary.CongruenceLevel`
- **Imports (3):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.Adelic.Hecke.ClassMean`, `Lib.General.LinearAlgebra.ColumnLattices`
- **Declarations:** `52` theorems/lemmas, `18` definitions/structures
```lean
class IsSmoothRep (ρ : Representation ℂ G V)
def IsUnitary (B:V→ₗ⋆[ℂ] V→ₗ[ℂ] ℂ)
def compactMean:End ℂ V
def reduceGL
private lemma o x:(fun p:H×H↦ρ (p.1⁻¹*p.2) x)∈smoothInvariants ⊥
lemma apply_compactMean {h} (hh:h∈H) x : ρ h (compactMean ρ H x)=compactMean ρ H x
lemma compactMean_apply {h} (hh:h∈H) x:compactMean ρ H (ρ h x)=compactMean ρ H x
lemma map_compactMean_of_const {c} (h:∀ h∈H, φ (ρ h x)=c) : φ (compactMean ρ H x)=c
-- ... (+62 more declarations in src/Lib/Adelic/Unitary/CongruenceLevel.lean)
```

### `Lib.Adelic.Unitary.SpaceBasic`
- **Imports (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.GaloisRep.BaseChange.OrbitClassSum`
- **Declarations:** `32` theorems/lemmas, `10` definitions/structures
```lean
noncomputable def dilationGroup {R:Type*} [CommRing R] [StarRing R] {m:Type*} (A:Matrix n m R) {J}
noncomputable def Space.archCoords
abbrev Space.latticeBall r
noncomputable def Space.firstMinimum
lemma eq_zero_of_norm_Φ {E} [Field E] [NumberField E] [PlaceEmbedding E] {x:E} (h:IsIntegral ℤ x):(∀ v, ‖Φ v x‖ < 1)→ x=0
lemma lintegral_encard_rat_points {S} (hS:MeasurableSet S) : .ofReal (ideleAbs y.det)*volume S=∫⁻ x,{ξ | y⁻¹.1 *ᵥ (toAdele∘ξ + x)∈S}.encard ∂(ratVectors E n).qms
lemma minkowski_first:ENNReal.ofReal (ideleAbs y.det)≤ .ofReal (((2*rootDiscr E)^numInfPlaces E)^card n)*{ξ | ∀ i,(y⁻¹.1 *ᵥ toAdele∘ξ) i∈ball 0 1×ˢ Ô E}.encard
lemma exists_ne_zero_inv_mulVec_mem (h:((2*rootDiscr E)^numInfPlaces E)^card n < ideleAbs y.det):∃ ξ,(∀ i,(y⁻¹.1 *ᵥ toAdele∘ξ) i∈ball 0 1×ˢ Ô E)∧ξ≠0
-- ... (+34 more declarations in src/Lib/Adelic/Unitary/SpaceBasic.lean)
```

### `Lib.Adelic.Unitary.SpaceDefs`
- **Imports (3):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.LinearAlgebra.ValuedMatrix`, `Lib.General.Measure.SubgroupIntegral`
- **Declarations:** `30` theorems/lemmas, `33` definitions/structures
```lean
def evalInf (v:InfinitePlace E) : 𝔸 E→+* ℂ
def locGL:GL n (LocField w)→* GL n (𝔸f E)
abbrev Kw:Subgroup (GL n (LocField w))
def basicDoubleCoset (j:ℕ)
lemma matrix_ext_evalAt {m n} {M N:Matrix m n (𝔸f E)} (h:∀ u,M.map (evalAt u)=N.map (evalAt u)):M=N
lemma matrix_ext_𝔸 {m n} {M N:Matrix m n (𝔸 E)} (h₁:∀ w,M.map (evalInf w)=N.map (evalInf w)) (h₂:M.map (RingHom.snd ..)=N.map (RingHom.snd ..)):M=N
lemma evalAt_locGL g:(locGL w g:GL n _).map (evalAt w)=g
lemma evalAt_locGL_of_ne {u w:FinPlace E} (h:u≠w) (g:GL n _):(locGL w g).map (evalAt u)=1
-- ... (+55 more declarations in src/Lib/Adelic/Unitary/SpaceDefs.lean)
```

### `Lib.Adelic.Unitary.SpaceGram`
- **Imports (2):** `Lib.Adelic.Unitary.SpaceDefs`, `Lib.Weil.GaussSum.LocalHomUnit`
- **Declarations:** `9` theorems/lemmas, `0` definitions/structures
```lean
lemma stdForm_mul_self:stdForm E s*stdForm E s=1
lemma isUnit_stdForm:IsUnit (stdForm E s)
lemma conjTranspose_map_toAdele {m k} (a:Matrix m k E):(a.map toAdele)ᴴ = aᴴ.map toAdele
lemma Space.map_J:V.J.map toAdele=V.x⁻¹.1ᴴ * stdForm E s*V.x⁻¹
lemma Space.isUnit_J:IsUnit V.J
lemma Space.map_J_inv_mul_map_J:V.J⁻¹.map toAdele*V.J.map toAdele=1
-- ... (+3 more declarations in src/Lib/Adelic/Unitary/SpaceGram.lean)
```

### `Lib.Adelic.Witt.FrameAction`
- **Imports (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Declarations:** `24` theorems/lemmas, `4` definitions/structures
```lean
abbrev HasLeftInv
abbrev colSpan [Fintype k]
def IsPrimitiveMatrix
noncomputable def quasiReflection (hJ':IsUnit J) v (σ : Rˣ) (h : σ + star ↑σ = star v ⬝ᵥ J *ᵥ v)
lemma star_form (hJ:Jᴴ = J) u v:star (star u ⬝ᵥ J *ᵥ v)=star v ⬝ᵥ J *ᵥ u
lemma transvectionGL_mem_intGL {i j a} (h:i≠j):a∈R→ transvectionGL h a∈intGL n R
lemma isValuationPair_top [IsDomain A] [ValuationRing A] : @IsValuationPair A _ ⊤
lemma IsValuationPair.hermite y (wt:k→ ℕ := 0):∃ᵉ (U∈intGL n R) (D:Matrix k k A),D.BlockTriangular wt∧y=U.1.submatrix id ι * D∧U⁻¹.1.submatrix ι id*y=D
-- ... (+20 more declarations in src/Lib/Adelic/Witt/FrameAction.lean)
```

### `Lib.Adelic.Witt.SpaceOperations`
- **Imports (3):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.DiscreteSeries.Bruhat.EichlerMaps`, `Lib.GaloisRep.Hilbert90.UnitaryHilbert90`
- **Declarations:** `17` theorems/lemmas, `16` definitions/structures
```lean
def blockGL:GL m R×GL n R→* GL (m⊕n) R
def reindexGL (e:m≃n):GL m R≃* GL n R
def U.sum {J:Matrix m m R} {J' J''} (h:fromBlocks J 0 0 J'=J''):U J×U (n:=n) J'→* U J''
abbrev U.blockSumOne
lemma IsPrimitiveMatrix.exists_map_subtype_eq:IsPrimitiveMatrix O X→ ∃ Y,HasLeftInv Y∧.map Y O.subtype=X | ⟨a,_,b,e⟩ => ⟨(⟨_,a · ·⟩), ⟨(⟨_,b · ·⟩),map_injective O.subtype_injective (Matrix.map_mul.trans (by simpa))⟩,rfl⟩
lemma isPrimitiveMatrix_iff {g}:IsPrimitiveMatrix O g↔∃ x∈intGL n O,x.1=g
lemma exists_isUnit_sub_star_Ohat:∃ z : Ô E,IsUnit (z - star z)
lemma witt_Ô (hX:IsPrimitiveMatrix (Ô E) X) (hY:IsPrimitiveMatrix (Ô E) Y) (h:Xᴴ * X = Yᴴ * Y):∃ g∈Kf E n,g.1.1*X=Y
-- ... (+25 more declarations in src/Lib/Adelic/Witt/SpaceOperations.lean)
```

## Lib.Analytic

### `Lib.Analytic.Landau.PolarLandau`
- **Imports (1):** `Lib.General.NumberTheory.QuadFieldSplitting`
- **Declarations:** `10` theorems/lemmas, `1` definitions/structures
```lean
def IsPolar (E : ℝ → ℝ) (r : ℂ → ℂ)
lemma quadTwist_apply (n : ℤ) : quadTwist χ d n = χ n * legendreSym d n
lemma quadTwist_ne_one (hd : d ≠ 2) (h : N.Coprime d) : quadTwist χ d ≠ 1
lemma integrableOn_laplace_of_abs_le {C} (m : Measurable E) (h : ∀ v ≥ 0, |E v| ≤ C * v.exp) (hs : 2 < s.re) : IntegrableOn (fun v ↦ E v * ((1 - s) * v).exp) (Ioi 0)
lemma laplace_pow (h : (-s).re < 0) k : ∫ t : ℝ in Ioi 0, t ^ k * exp (-s * t) = k ! / s ^ (k + 1)
lemma analyticAt_entireL s : AnalyticAt ℂ (entireL χ) s
lemma entireL_ne_zero (hs : 1 ≤ s.re) : entireL χ s ≠ 0
-- ... (+4 more declarations in src/Lib/Analytic/Landau/PolarLandau.lean)
```

### `Lib.Analytic.QuadraticTwist.ZeroFreeTwist`
- **Imports (2):** `Lib.Analytic.Landau.PolarLandau`, `Lib.General.NumberTheory.ZeroSymmetry`
- **Declarations:** `26` theorems/lemmas, `4` definitions/structures
```lean
noncomputable def gaussianMonomial (j : Fin 2) x
noncomputable def gaussianTheta j (c : ℕ → ℂ) t
noncomputable abbrev thetaTailIntegral j c r
noncomputable def gaussianMellin (j : Fin 2) : ℂ → ℂ
lemma norm_gaussSum_of_isPrimitive (hχ : χ.IsPrimitive) : ‖gaussSum χ stdAddChar‖ = √q
lemma polya_vinogradov (h : χ ≠ 1) (X : ℕ) : ‖∑ v ∈ Ioc 0 X, χ v‖ ≤ 2 * √q * (1 + .log q)
lemma mellin_differentiableOn_and_bounded {D} {f : ℝ → ℂ} (b : ∀ {t}, 0 < t → ‖f t‖ ≤ D * rexp (-t)) (m : AEStronglyMeasurable f := by fun_prop (disch := simp) [gaussianTheta, gaussianMonomial]) : DifferentiableOn ℂ (mellin f) {z | 0 < z.re} ∧ ∃ G, ∀ z, re z ∈ Icc 2⁻¹ 2 → ‖mellin f z‖ ≤ G
lemma norm_gaussianMonomial_le (h : 0 ≤ t) : ‖gaussianMonomial j t‖ ≤ 3 * rexp (-t) ^ 2
-- ... (+22 more declarations in src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean)
```

## Lib.CM

### `Lib.CM.FormalGroup.FormalHeight`
- **Imports (2):** `Lib.CM.Genus.QuadraticZeta`, `Lib.CM.LocalHeight.EulerAdditionFormula`
- **Declarations:** `10` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def galConjugate
lemma conj_isogeny_mem_lattice {C' D':CMLattice d'} {N} (h:C'.a₁ = σ C.a₁) (k:D'.a₁ = σ D.a₁) (ha:C.IsIsogeny D.1 a N):(∀ l∈C'.Λ, σ a*l∈D'.Λ)∧(σ a*C'.t∈D'.Λ→ a*C.t∈D.Λ)∧∀ [PrimeSevenModEight d'],a≠0→ C'.IsIsogeny D'.1 (σ a) N→ rescale (σ a) (thetaQuotient D σ D')=thetaQuotient C σ C'^N
lemma map_eq_self_of_mem_quadInt:a∈quadInt d→ σ a=a
lemma thetaQuotient_eq_one (h:D.a₁ = σ C.a₁):thetaQuotient C σ D=1
lemma exists_galConjugate:∃ C', @a₁ d C' = σ C.a₁
lemma exists_taylorVia_twistedTranslate_theta (e:D.a₁ = σ C.a₁) Ω (H:∀ {z},z∈C.latticeModule↔∃ a∈quadInt d, Ω * a=z) (S:Finset (QuadField d)):∃ v∈D.latticeModule,∀ x∈S,taylorVia σ (C.twistedTranslate 1 (x * Ω) C.θ)=taylorAtZero (D.twistedTranslate 1 (x*v) D.θ)
lemma CMLattice.complex_multiplication_theta {d} [PrimeSevenModEight d] (C : CMLattice d) σ {Ω₀} (h₀:C.latticeModule=scaledIdeal d (Ω₀,1)):let D
-- ... (+4 more declarations in src/Lib/CM/FormalGroup/FormalHeight.lean)
```

### `Lib.CM.Genus.QuadraticZeta`
- **Imports (2):** `Lib.Analytic.Landau.PolarLandau`, `Lib.GaloisRep.Main.LocalEmbedding`
- **Declarations:** `4` theorems/lemmas, `0` definitions/structures
```lean
lemma isAlgebraic_of_padic {x c} (h:∀ ι, ‖complexToCp (p:=2) ι x‖≤ c):IsAlgebraic ℚ x
lemma eq_d_of_span_eq_sq {p:ℕ} (_:Fact p.Prime) C (k:span {(p : 𝓞 (QuadField d))}=C^2) : p=d
lemma classGroup_sq_bijective:(· ^ 2:ClassGroup (𝓞 (QuadField d))→ _).Bijective
lemma eulerProd_one_eq_zeta_mul {s} (h:1 < s):eulerProd (K:=QuadField d) 1 s = riemannZeta s*entireL (@quadTwist 1 1 d _) s
```

### `Lib.CM.LocalHeight.EulerAdditionFormula`
- **Imports (2):** `Lib.CM.LocalHeight.IsogenyIntegrality`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Declarations:** `9` theorems/lemmas, `2` definitions/structures
```lean
def normPairClosure
noncomputable def multiPhiRing
lemma kronecker_limit L k (hk:0 < k):∃ F,F 1 = π * k∧HasDerivWithinAt F (F 1*(2*eulerMascheroniConstant - (PeriodPair.area L / k / π ^ 2).log - ‖L.g₂^3 - 27*L.g₃^2‖.log / 6)) (Ioi 1) 1∧∀ s∈Ioo 1 2,HasSum (fun l:L.lattice↦(s - 1)*(‖l.1‖ ^ 2 / k / L.area)^(-s)) (F s)
lemma map_sqrt_neg_sq : ιₚ (I * √d)^2 = -d
lemma sqrt_neg_mem_quadInt:I * √d∈quadInt d
lemma QuadField.exists_map_eq_and_map_star_eq_pow {k} [Field k] [CharP k p] (φ : 𝓞 (QuadField d)→+* k) z (h:z^primeNorm d p=z) : ∃ a, φ a=z∧φ (star a)=z^p
lemma mem_normPairClosure_of_pow_eq {ζ} (N : ‖ζ‖ = 1) (h : ζ ^ primeNorm d p = ζ) : (ζ, ζ ^ (p+1))∈normPairClosure d
lemma mv_constantCoeff_eq (g:ℂ_[p']⟦X⟧):MvPowerSeries.constantCoeff g=constantCoeff g
-- ... (+3 more declarations in src/Lib/CM/LocalHeight/EulerAdditionFormula.lean)
```

### `Lib.CM.LocalHeight.IsogenyIntegrality`
- **Imports (2):** `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.Algebra.JetChainRule`
- **Declarations:** `44` theorems/lemmas, `6` definitions/structures
```lean
noncomputable abbrev expSubst
noncomputable abbrev CMLattice.naiveHeight
def IsSeriesGenerator (A:Subring ℂ_[p]⟦X⟧) T
noncomputable def CMLattice.phiSeriesRing:Subring ℂ_[p]⟦X⟧
lemma constantCoeff_subst_mv (ha:a.constantCoeff=0) f:(subst a f).constantCoeff = constantCoeff f
lemma expSubst_add {b} (ha:a.constantCoeff=0) (hb:b.constantCoeff=0):expSubst (a+b) = expSubst a*expSubst b
lemma expSubst_sum {I t} {a:I→ _} (h:∀ i,(a i).constantCoeff=0):expSubst (t.sum a)=∏ i∈t, @expSubst p _ σ (a i)
lemma norm_natCast_eq_inv_pow_padicValNat:n≠0→ ‖(n:ℂ_[p])‖ = (↑p)⁻¹^padicValNat p n
-- ... (+42 more declarations in src/Lib/CM/LocalHeight/IsogenyIntegrality.lean)
```

### `Lib.CM.Reciprocity.SemilinearWeilLaw`
- **Imports (1):** `Lib.Weil.Lift.Staircase`
- **Declarations:** `3` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def multiplierRatio
lemma map_finMultiplier_mul_conj : σ (finMultiplier g) * σ (conj (finMultiplier g))=finMultiplier g*conj (finMultiplier g)
lemma multiplierRatio_sq:multiplierRatio σ g^2=upsilonU1.1 (detFin 1 g) / σ (upsilonU1.1 (detFin 1 g))
lemma Space.semilinear_intertwines_weil {σ} {L:_→ₛₗ[σ] V.finitePart} b {R} (hR:R.IsConjDisjoint) (hψ : ∀ z, σ (psi₀ E z)=psi₀ E (b*star b*z)) (hL:∀ᵉ (f∈V.finitePart) (x),L (V.ϱ (finVec x) f)=V.ϱ (finVec (b•x)) (L f)):IsUnit b∧∃ c z,L V.vacElem=(c:ℂ)•V.ω (1,scalarFin n z) V.vacElem∧(∀ᵉ (f∈V.finitePart) (g:Gf E n),L (V.ω g f)=multiplierR...
```

### `Lib.CM.Sigma.PadicSeriesDefs`
- **Imports (3):** `Lib.CM.Sigma.SigmaFunction`, `Lib.General.NumberTheory.QuadFieldSplitting`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`
- **Declarations:** `54` theorems/lemmas, `21` definitions/structures
```lean
def taylorAtZero (f:ℂ→ ℂ)
abbrev taylorVia {K} [Semiring K] (ι : ℂ→+* K) f
def linearSeries {ι R} [Fintype ι] [CommSemiring R] (c : ι→ R):MvPowerSeries ι R
def quadGen
lemma PeriodPair.exists_weierstrassP_eq_of_cubic x y:y^2=4*x^3 - L.g₂*x - L.g₃→ ∃ z∉L.lattice, ℘[L] z=x∧℘'[L] z = y
lemma analyticAt_℘ : AnalyticAt ℂ ℘[L] z
lemma analyticAt_℘':AnalyticAt ℂ ℘'[L] z
lemma sigma_two_mul:L.σ (2*z) = -℘'[L] z*L.σ z^4
-- ... (+67 more declarations in src/Lib/CM/Sigma/PadicSeriesDefs.lean)
```

### `Lib.CM.Sigma.SigmaFunction`
- **Imports (2):** `Lib.General.LinearAlgebra.HuaIntegral`, `Lib.Shimura.ComplexTheta.ThetaDimension`
- **Declarations:** `20` theorems/lemmas, `5` definitions/structures
```lean
def PeriodPair.area
noncomputable def PeriodPair.hermitianForm:LatticeForm L.lattice
def PeriodPair.IsIsogeny M a (N:ℕ)
noncomputable def sigmaSign w
lemma eq_zero_of_entire_mul_eq_zero {f g:V→ ℂ} (a:Differentiable ℂ f) (b:Differentiable ℂ g) (h:f*g=0) (n:f≠0):g=0
lemma IsAppellHumbert.exists_apply_ne_zero {L:Submodule ℤ V} [IsFullRankLattice L] {B:LatticeForm L} {χ : V→ ℂ} (hB:IsAppellHumbert B χ) [IsPosRiemann B] z:∀ n > 1,∃ f∈(n•B).thetaSpace (χ ^ n),f z≠0 | n+2,_ => hB.exists_theta_ne_zero.rec fun _ ⟨k@⟨_,_⟩,hs⟩↦not_subset.1 fun h↦hs ((( add_left_surjective z).comp ((MulAction.surjective₀ (b...
lemma PeriodPair.eq_of_eq_off_lattice t (h:∀ z,z+t∉L.lattice→ f z=g z) (k:Differentiable ℂ fun z↦(f z,g z):=by fun_prop):∀ z,f z=g z
lemma area_pos:0 < L.area
-- ... (+17 more declarations in src/Lib/CM/Sigma/SigmaFunction.lean)
```

## Lib.ClassField

### `Lib.ClassField.Chebotarev.FrobeniusFilter`
- **Imports (2):** `Lib.ClassField.Global.NormTheorems`, `Lib.GaloisRep.Pseudocharacter.FibreSum`
- **Declarations:** `5` theorems/lemmas, `3` definitions/structures
```lean
structure FrobeniusDatum (E:Type) [Field E] [EmbeddedNumberField E]
def mostFrobenii (E:Type) [Field E] [EmbeddedNumberField E]:Filter (FrobeniusDatum E)
noncomputable abbrev mostFrobeniiAt (E:Type) [Field E] [EmbeddedNumberField E] g
lemma chebotarev {K:Type} [Field K] [NumberField K] [Algebra K Ω] {W:Set Gal(Ω/K)} (hW:IsOpen W) (h:W.Nonempty) {S} (hS : @Set.Finite (FinPlace K) S):∃ v∉S,v.q.Prime∧ ∃ A:ClosurePlace,IsPlaceOver A v∧∃ σ∈W,IsFrob A v.q σ∧∀ τ,IsFrob A v.q τ→ τ∈W
lemma tendsto_mostFrobeniiAt {X g} [TopologicalSpace X] (f:_→ X) (h : Continuous f:=by fun_prop):Tendsto (f ·.frob) (mostFrobeniiAt E g) (𝓝 (f g))
lemma eventually_mostFrobenii {p q:_→ _} (h:cofinite.Eventually p) (H:∀ x:FrobeniusDatum E, p x.w→ q x:=by exact fun _↦id):∀ᶠ x in mostFrobenii E,q x
lemma mostFrobenii_push {F} [Field F] [EmbeddedNumberField F] {φ} (hφ : IsOpenEmbedding φ) (π : FinPlace E→ _) {X} (h:X∈mostFrobenii E):∀ᶠ y in mostFrobenii F,∀ x, π x.w=y.w→ φ x.frob=y.frob→ x∈X
lemma dense_of_mostFrobenii {p} (h:∀ᶠ x in mostFrobenii E,p x.frob):Dense (Set.ofPred p)
```

### `Lib.ClassField.GaloisCohomology.CupProduct`
- **Imports (1):** `Lib.ClassField.GaloisCohomology.DiscreteUnits`
- **Declarations:** `2` theorems/lemmas, `6` definitions/structures
```lean
abbrev unitsModule [IsProGalois Γ K Ω]
def pairingAnnihilator L
def cupProduct:Z1 M.ρ→+ Z1 N.ρ→+ W.H2
abbrev DiscreteModule.cartierDual [Finite M]
lemma card_pairingAnnihilator_mul_card (e:QZ≃+ C) L : .card (pairingAnnihilator b L) * .card L = .card B*Nat.card ↥(b.ker ⊓ L)
lemma cupProduct_flip:∀ x y,cupProduct _ _ _ b.flip (swap <| e ·) y x = -cupProduct W M N b e x y | ⟨x,_,_⟩,⟨y,_,_⟩ => eq_iff_sub_mem.2 ⟨fun g↦-b (x g) (y g),by fun_prop,by simp_all;intros;abel⟩
-- ... (+2 more declarations in src/Lib/ClassField/GaloisCohomology/CupProduct.lean)
```

### `Lib.ClassField.GaloisCohomology.CyclicClass`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `15` theorems/lemmas, `29` definitions/structures
```lean
abbrev ClosurePlace
def IsComplexConj {Γ} [SMul Γ Ω] (c : Γ)
abbrev DiscreteUnits
class IsProGalois [TopologicalSpace Γ] extends IsGaloisGroup Γ K Ω,IsGalois K Ω,IsTopologicalGroup Γ,CompactSpace Γ,TotallyDisconnectedSpace Γ
lemma mem_decompGroup_iff : σ∈decompGroup Γ A↔∀ x, σ•x∈A↔x∈A
lemma smul_eq_comap:g•A=A.comap (toRingHom _ _ g⁻¹)
lemma conj_mem_decompGroup_smul : σ∈decompGroup Γ A→ g * σ * g⁻¹∈decompGroup Γ (g•A)
lemma isEquiv_comap:(comap A' j).valuation.IsEquiv (A'.valuation.comap j)
-- ... (+36 more declarations in src/Lib/ClassField/GaloisCohomology/CyclicClass.lean)
```

### `Lib.ClassField.GaloisCohomology.CyclicNorm`
- **Imports (2):** `Lib.ClassField.GaloisCohomology.SylowReduction`, `Lib.ClassField.GreenbergWiles.ExtendCharacter`
- **Declarations:** `6` theorems/lemmas, `0` definitions/structures
```lean
lemma cokerKerIndex_local_units {Γ L Ω : Type} [Group Γ] [TopologicalSpace Γ] [Field L] [Field Ω] [Algebra L Ω] [MulSemiringAction Γ Ω] {A:ValuationSubring Ω} (h:IsLocalGalois Γ L A) (l:ℕ) [NeZero l] {Y} [AddCommGroup Y] (y:Y≃+ Additive Lˣ):cokerKerIndex (l:End ℤ Y)≠0∧ cokerKerIndex (l:End ℤ Y)=l*Nat.card (_ ⧸ Ideal.span {(l:valRingBel...
lemma tate_index_formula_norm {K L} [Field K] [Field L] [Algebra K L] [FiniteDimensional K L] [IsGalois K L] l (hL:finrank K L=l) [Fact l.Prime] (U:Subgroup Lˣ) (V:Subgroup Kˣ) (hV:V=U.comap (Units.map (algebraMap K L))) (hU:∀ g:Gal(L/K),∀ y∈U,g•y∈U) (h:∀ z,(∀ g:Gal(L/K),g•z / z∈U)→ ∃ x:Kˣ,x.map (algebraMap K L) / z∈U) (iV:cokerKerInde...
lemma IsProGalois.of_fixingSubgroup_eq [IsScalarTower K L Ω] {U} (h:fixingSubgroup Γ (.range (algebraMap L Ω))=U) [@IsClosed Γ _ U] : IsProGalois U L Ω
lemma QZChar.cyclicClass_spec χ : let U
lemma corestrictH0_ofBase_eq_norm U [J:IsProGalois U.1 L Ω] (y:Lˣ):(unitsModule Γ).corestrictH0 U (ofBase _ Ω (.ofMul y)) = ofBase Γ Ω (.ofMul (y.map (Algebra.norm K)))
lemma cyclicClass_eq_zero_iff_norm {χ : QZChar Γ} [J:IsProGalois (QZChar.ker χ) L Ω] x : cyclicClass _ χ (ofBase Γ Ω (.ofMul x))=0↔∃ z:Lˣ,z.map (Algebra.norm K)=x
```

### `Lib.ClassField.GaloisCohomology.DiscreteUnits`
- **Imports (2):** `Lib.ClassField.Places.ProfiniteGalois`, `Lib.General.Groups.RatModInt`
- **Declarations:** `16` theorems/lemmas, `20` definitions/structures
```lean
structure DiscreteModule
def subgroupIncl [TopologicalSpace G] (U:Subgroup G)
abbrev Hom
abbrev coboundary
lemma exists_primitive_relation {Y ι} [Fact ℓ.Prime] [AddCommGroup Y] [Fintype ι] (p:Y→+ ι→ ZMod (ℓ ^ r)) (t:Fin k→ ι) (hr:0 < r) (h : .card (Submodule.torsionBy ℕ Y ℓ) * ℓ ^ (k+1)≤ ℓ ^ Fintype.card ι):Finite Y→ ∃ n,(∀ x,p x ⬝ᵥ n=0)∧(∀ j,n (t j)=0)∧∃ i,IsUnit (n i)
lemma IsShortExact.restrictAlong {G} [Group G] [TopologicalSpace G] {ι : M.Hom N} {π : N.Hom P} (φ : G→ₜ* Γ):IsShortExact ι π→ (M.restrictAlong φ).IsShortExact (N:=N.restrictAlong φ) (P:=P.restrictAlong φ) ⟨_,(ι.2 <| φ ·)⟩ ⟨_,(π.2 <| φ ·)⟩
lemma isShortExact_submodule W h:(A.submodule W h).IsShortExact (P:=of (A.ρ.quotient W h) ((IsOpenQuotientMap.id.prodMap W.isOpenQuotientMap_mkQ).continuous_comp_iff.1 (W.mkQL.2.comp A.continuous)) (discrete:=⟨A.discrete.1 ▸ rfl⟩)) ⟨W.subtype,by aesop⟩ ⟨W.mkQ,by aesop⟩
lemma card_eq_mul_of_exact {A B C} [AddGroup A] [AddGroup B] [AddGroup C] (f:A→+ B) (g:B→+ C) (i:Injective f) (h:Exact f g) W : .card W=Nat.card (comap f W) * .card (map g W)
-- ... (+28 more declarations in src/Lib/ClassField/GaloisCohomology/DiscreteUnits.lean)
```

### `Lib.ClassField.GaloisCohomology.SylowReduction`
- **Imports (2):** `Lib.ClassField.GaloisCohomology.CupProduct`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Declarations:** `16` theorems/lemmas, `5` definitions/structures
```lean
noncomputable def QZChar.comap:QZChar Γ→+ QZChar H
abbrev shapiroZ1
abbrev shapiroH2
noncomputable abbrev corestrictH0 (y:(M.restrictTo U).H0)
lemma QZChar.exists_ker_eq_of_isCyclic [U.Normal] (h:IsCyclic (Γ ⧸ U.1)):∃ χ,ker χ = U.1
lemma funModule_apply_one (u:U.1) F:(M.funModule U).ρ u F ⟦1⟧ = (M.restrictTo U).ρ u (F ⟦1⟧)
lemma exists_coset_section:∃ s : Γ ⧸ U.1→ Γ,(∀ g∈U.1,s g=1)∧(∀ x,(s x)⁻¹•x = ⟦1⟧)∧∀ x g, (s x)⁻¹*g*s (g⁻¹•x)∈U.1
lemma shapiro_H0 (F:(M.funModule U).H0):∃ y:(M.restrictTo U).H0,(M.ρ ·.out y)=F.1
-- ... (+13 more declarations in src/Lib/ClassField/GaloisCohomology/SylowReduction.lean)
```

### `Lib.ClassField.GaloisCohomology.TameCocycles`
- **Imports (1):** `Lib.ClassField.GreenbergWiles.SelmerMembership`
- **Declarations:** `4` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def localCocycles
noncomputable def affineAction
lemma cocycle_apply_inv g : c g⁻¹ = -(ρ g⁻¹•c g)
lemma tame_affineAction (hl:IsLocallyConstant c):(c hA.tameGenerator=0→ c γ = 0)∧∀ ⦃k⦄,k≡1 [MOD m * ℓ ^ M]→ ∀ φ,IsFrob A k φ→ Commute (affineAction hc φ) (affineAction hc γ)
lemma length_localCocycles_le:length O (localCocycles ρ L A B)≤ length O (n→ B)+length O (ker ((ρ γ - 1)•1:End O (n→ B)))
lemma exists_conj_side_detects [NumberField.IsCMField E] {γ} (t : ↑hA.tameGenerator = γ) {v} (l:P∉placesDividing E ℓ) (u:∀ g∈inertiaAbove {v}, ρ g=1) (hv:v=P∨v=star P):∃ b A',IsPlaceOver (Ω := Ω) A' v∧∀ {S L},∀ c∈selmerModule ρ S L B,c (idOrConjInv b γ)=0→ (∀ g∈inertiaAbove {v},c g=0)∧∀ φ, IsFrob A P.q φ→ c (idOrConjInv b φ)=0→ ∀ g:dec...
```

### `Lib.ClassField.Global.AlbertBrauerHasseNoether`
- **Imports (3):** `Lib.Adelic.Adeles.NormAbsValue`, `Lib.ClassField.HeckeL.HeckeContinuation`, `Lib.ClassField.Local.ArtinMapAtPlace`
- **Declarations:** `22` theorems/lemmas, `0` definitions/structures
```lean
lemma FinPlace.ncard_above_mul_ef_eq_finrank [Algebra K L] (w:FinPlace L) [IsGalois K L]:{u:FinPlace L | u.below K=w.below K}.ncard*(w.1.ramificationIdx (𝓞 K)*w.1.inertiaDeg (𝓞 K))=finrank K L
lemma exists_mul_prod_eq_one {G ι} [Monoid G] [Fintype ι] (ψ : G→* ℂ) c (h:∀ x,(∀ i,c i x≠-1)→ ψ x=1):∃ T:Finset ι, ψ * T.prod c=1
lemma exists_hasPrimeDensity_ray_char (h:W.IsOpen) (h':∀ x,IsTotallyPositive x.1→ principalIdele (x:Kˣ)∈W) (f:AddChar (Additive (_ ⧸ W)) ℂ):∃ m:ℕ, HasPrimeDensity (fun v↦f (.ofMul ⟦locIdele v (uniformizer v)⟧)) (ite (f=0) 1 0 - m)
lemma second_inequality L [Field L] [NumberField L] [Algebra K L] [IsGalois K L] (h:W.IsOpen) (h':∀ x,IsTotallyPositive x.1→ principalIdele (x:Kˣ)∈W) (h₁:∀ y, .map (adeleNorm K L) y∈W):FiniteIndex W∧W.index≤ finrank K L∧∀ a,∃ᶠ v in .cofinite, v.q.Prime∧locIdele v (uniformizer v) / a∈W
lemma IsPlaceOver.ncard_above_mul_relIndex:{u:FinPlace L | u.below K=v}.ncard*U.relIndex (decompGroup Γ A)=finrank K L
lemma IsPlaceOver.split_completely (H:decompGroup Γ A≤ U) (u:FinPlace L) (k:FinPlace.below K u=v):u.q=v.q∧∀ σ≠(1:Gal(L/K)),u.comap σ≠ u
-- ... (+16 more declarations in src/Lib/ClassField/Global/AlbertBrauerHasseNoether.lean)
```

### `Lib.ClassField.Global.Avatars`
- **Imports (1):** `Lib.ClassField.Chebotarev.FrobeniusFilter`
- **Declarations:** `14` theorems/lemmas, `2` definitions/structures
```lean
noncomputable abbrev idelesPowAt
noncomputable def AlgHeckeChar.avatar
lemma adeleNorm_adeleNorm [Algebra K M] [Algebra L M] [IsScalarTower K L M] : ∀ y, adeleNorm K L (adeleNorm L M y) = adeleNorm K M y
lemma index_range_pow_eq {Y} [CommGroup Y] {n t : ℕ} (h : let q := cokerKerIndex (n : Module.End ℤ (Additive Y)); q ≠ 0 ∧ q = t) : let f
lemma index_pow_local_le (v : FinPlace K) : let i
lemma index_pow_at_places_le [Fintype S] : (idelesPowAt S n).index ≠ 0 ∧ (idelesPowAt S n).index ≤ n ^ (2 * S.ncard + Module.finrank ℚ K)
lemma QZChar.sup_le_ker_abelianLift_artinMap n χ (hc : ∀ {c}, IsComplexConj c → χ.1 c = 0) (h : ∀ w ∈ S, ∀ g ∈ decompGroup Γ (placeOver w), n • χ.1 g = 0) (h' : ∀ w ∉ S, ∀ g ∈ inertiaGroup Γ (placeOver w), χ.1 g = 0) : principalIdele.range ⊔ idelesPowAt S n ⊓ idelesUnitOff S ≤ (abelianLift χ).ker.comap (artinMap Γ)
lemma QZChar.eq_zero_of_unramified_off (hd : principalIdele.range ⊔ idelesUnitOff S = ⊤) {V} [AddCommGroup V] [TopologicalSpace V] [DiscreteTopology V] (z : Z1 (.trivial ℤ Γ V)) (hc : ∀ c, IsComplexConj c → z.1 c = 0) (h : ∀ w ∈ S, ∀ g ∈ decompGroup Γ (placeOver w), z.1 g = 0) (h' : ∀ w ∉ S, ∀ g ∈ inertiaGroup Γ (placeOver w), z.1 g = ...
-- ... (+8 more declarations in src/Lib/ClassField/Global/Avatars.lean)
```

### `Lib.ClassField.Global.CMNorms`
- **Imports (3):** `Lib.Adelic.Reduction.FirstMinimum`, `Lib.ClassField.Global.NormTheorems`, `Lib.General.NumberTheory.UpsilonValues`
- **Declarations:** `3` theorems/lemmas, `0` definitions/structures
```lean
lemma finAdeleIncl_adeleNorm_eq_mul_star:∀ y,finAdeleIncl (maximalRealSubfield L) L (adeleNorm _ _ y)=y*star y
lemma bijective_cmType_restrict:(Φ · |>.comp (maximalRealSubfield L).subtype).Bijective
lemma exists_eq_principalIdele_mul_norm:(∀ {t},star t.1 = ↑t→ ∀ s:InfinitePlace L→ ℤˣ,∏ w,s w=1→ ∃ x z,(t=1→ ∀ φ,0 < s (mk φ) * φ x.1)∧t=principalIdele x*(z*star z))∧(∀ a z,star a.1 = ↑a→ principalIdele (a:Lˣ)*(z*star z)=1→ 0 < ∏ w, Φ w a.1)∧ ∀ [SplittingChar L] (w:FinPlace L),star w=w→ υ.atUnif w = -1
```

### `Lib.ClassField.Global.NormTheorems`
- **Imports (1):** `Lib.ClassField.Global.AlbertBrauerHasseNoether`
- **Declarations:** `10` theorems/lemmas, `0` definitions/structures
```lean
lemma artin_reciprocity_cyclotomic {q:ℕ} [P:Fact q.Prime] (hq:Fact (2 < q)):∃ χ,ker χ = (cycCharMod Ω q).ker∧∀ x, abelianLift χ (artinMap Γ (principalIdele x))=1↔0 < Algebra.norm ℚ x.1
lemma artin_reciprocity {ξ x} (U:OpenSubgroup Γ) (c:∀ c,IsComplexConj c→ c∈U) (e:(unitsModule Γ).resH2 U (cyclicClass _ ξ (DiscreteUnits.ofBase Γ Ω (.ofMul x)))=0) : abelianLift ξ (artinMap Γ (principalIdele x))=1
lemma char_artinMap_principalIdele_eq_one χ x (h:∀ c,IsComplexConj c→ χ.1 c=0):abelianLift χ (artinMap Γ (principalIdele x))=1
lemma artinMap_principalIdele {x} (h:IsTotallyPositive x.1):artinMap Γ (principalIdele x)=1
lemma char_artinMap_principalIdele_eq_one_iff {χ} (h:∀ c,IsComplexConj c→ χ.1 c≠0) b:abelianLift χ (artinMap Γ (principalIdele b))=1↔0 < Algebra.norm ℚ b.1
lemma artinMap_surjective:Surjective (artinMap Γ)
-- ... (+4 more declarations in src/Lib/ClassField/Global/NormTheorems.lean)
```

### `Lib.ClassField.GreenbergWiles.ExtendCharacter`
- **Imports (2):** `Lib.ClassField.GaloisCohomology.CupProduct`, `Lib.ClassField.Places.CyclotomicCharacter`
- **Declarations:** `7` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def cokerKerIndex:ℚ
lemma cokerKerIndex_comp:cokerKerIndex (g∘ₗ f)=g.range.cardQuot*((f.range ⊔ g.ker).cardQuot / Nat.card (f.range ⊓ g.ker :)) / Nat.card f.ker∧(cokerKerIndex f≠0∨cokerKerIndex g≠0→ cokerKerIndex (g∘ₗ f)=cokerKerIndex f*cokerKerIndex g)
lemma cokerKerIndex_mul_of_exact (hf:Injective f) (h:Exact f g) (hg:Surjective g):cokerKerIndex (l:End ℤ A)≠0→ cokerKerIndex (l:End ℤ B) = cokerKerIndex (l:End ℤ A)*cokerKerIndex (l:End ℤ C)
lemma cokerKerIndex_natCast_eq_of_ne_zero (h:cokerKerIndex f≠0):cokerKerIndex (l:End ℤ A) = cokerKerIndex (l:End ℤ B)
lemma cokerKerIndex_eq_pow_finrank:cokerKerIndex (l:End ℤ A)≠0∧cokerKerIndex (l:End ℤ A) = l^finrank ℤ A
lemma card_hom_lattice_eq_card_equivariant (l:ℕ) [NeZero l] [Module.Finite ℤ C] {Δ Z:Type} [Group Δ] [Fintype Δ] [Finite B] [MulAction Δ Z] [Fact l.Prime] {σ : Representation ℤ Δ B} {τ : B→+ B} (hτ : ∀ a,∑ g, σ g (τ (σ g⁻¹ a))=a) [Module (ZMod l) B] {ρ} {Λ : Z→ C→ₗ[ℤ] ℝ} (h:∀ g z y, Λ z (ρ g⁻¹ y) = Λ (g•z) y) (hi:LinearIndependent ℝ Λ)...
lemma Tate.index_formula {B C} [AddCommGroup B] [AddCommGroup C] (s:B→ₗ[ℤ] C) (j:C→ₗ[ℤ] B) {l:ℕ} [Fact l.Prime] (σ : End ℤ B) (iV:cokerKerIndex (l:End ℤ C)≠0) (hσ : σ ^ l=1) (hj:Injective j) (h0:Exact j ⇑(σ - 1)) (h1:Exact ⇑(σ - 1) s) (e:s∘ₗ j=l) : s.range.cardQuot^(l - 1)*cokerKerIndex (l:End ℤ B)=cokerKerIndex (l:End ℤ C)^l
-- ... (+1 more declarations in src/Lib/ClassField/GreenbergWiles/ExtendCharacter.lean)
```

### `Lib.ClassField.GreenbergWiles.SelmerMembership`
- **Imports (1):** `Lib.Cyclotomic.Stickelberger.GaussSums`
- **Declarations:** `20` theorems/lemmas, `9` definitions/structures
```lean
def IsTameGeneratorFor (A:ClosurePlace) γ
def PlaceAboveS
def selmerZ1 S (A:_→ ClosurePlace) L P
def sUnits:Submodule ℤ (DiscreteUnits Ω)
lemma exists_isTameGeneratorFor (h : IsPlaceOver B v) : ∃ γ : G,IsTameGeneratorFor m B γ
lemma DiscreteModule.Z1.eq_zero_on_decompGroup {φ} (h:IsPlaceOver B v) (f:IsFrob B v.q φ):(∀ g∈inertiaGroup G B,x.1 g=0)→ x.1 φ = 0→ ∀ g∈decompGroup G B,x.1 g=0
lemma selmerZ1.finite_unramified_cocycles [Finite V] {S} (hS:S.Finite:=by toFinite_tac) : (Z1 V.ρ ⊓ .pi (inertiaAbove Sᶜ) ⊥).1.1.1.Finite
lemma ofBase_mem_sUnits {x}:(DiscreteUnits.ofBase G Ω (.ofMul x)).1∈sUnits N↔x∈unit {w:FinPlace K | ↑N∈w.1} K
-- ... (+21 more declarations in src/Lib/ClassField/GreenbergWiles/SelmerMembership.lean)
```

### `Lib.ClassField.Grunwald.Grunwald`
- **Imports (2):** `Lib.ClassField.Places.Conjugation`, `Lib.GaloisRep.WeightCongruence.WeightCongruence`
- **Declarations:** `2` theorems/lemmas, `2` definitions/structures
```lean
noncomputable abbrev QZChar.symmetrise
noncomputable abbrev QZChar.ideleChar
lemma grunwald [NumberField.IsTotallyComplex E] {p S} (hp:p.Prime) (hS:Set.Finite S) (ψ : _→* _) (c : ψ.ker.IsOpen) (t:∀ a, ψ a^p=1):∃ χ,p•χ = 0∧∀ u x,u∈S∨¬u.q.Prime∧Valued.v x.1=1→ QZChar.abelianLift χ (artinMap Gal(Ω/E) (locIdele u x)) = ψ (locIdele u x)
lemma QZChar.abelianLift_symmetrise a:abelianLift (symmetrise χ) (artinMap _ a) = abelianLift χ (artinMap _ a)*abelianLift χ (artinMap _ (star a))
```

### `Lib.ClassField.HeckeCharacter.CharacterDefs`
- **Imports (1):** `Lib.ClassField.HeckeL.EulerProduct`
- **Declarations:** `2` theorems/lemmas, `8` definitions/structures
```lean
def charsTrivialOnRat (f:G→ 𝔸 E):Subgroup (G→ₜ* Circle)
abbrev HeckeChar
abbrev AutChar
def HeckeChar.finPart:HeckeChar E→* (𝔸f E)ˣ→* ℂˣ
lemma circleChar_inv_apply (χ : G→ₜ* Circle) x : χ⁻¹ x=(χ x)⁻¹
lemma coe_divStar (x:Rˣ):(divStar x).1=x*star ↑x⁻¹
-- ... (+4 more declarations in src/Lib/ClassField/HeckeCharacter/CharacterDefs.lean)
```

### `Lib.ClassField.HeckeCharacter.CharacterLevels`
- **Imports (2):** `Lib.ClassField.HeckeCharacter.CharacterDefs`, `Lib.ClassField.Places.AdeleNorm`
- **Declarations:** `3` theorems/lemmas, `3` definitions/structures
```lean
def rationalU1
def integralU1 {E:Type _} [Field E] [NumberField E] [NumberField.IsCMField E] (S:Finset (FinPlace E))
def reduceU1 {E:Type _} [Field E] [NumberField E] [NumberField.IsCMField E] (w:FinPlace E)
lemma isOpen_integralU1:(integralU1 S).IsOpen
lemma mem_integralU1_of_snd_eq_one (u:unitary (𝔸 E)) {S}:u.1.2=1→ u∈integralU1 S
lemma exists_divStar (u:unitary (𝔸 E)):∃ y,(u / divStar (finIdeleIncl y)).1.2=1
```

### `Lib.ClassField.HeckeCharacter.LevelModulus`
- **Imports (3):** `Lib.Adelic.CuspForms.LevelForms`, `Lib.Weil.CompactLift.BranchingPeriod`, `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Declarations:** `14` theorems/lemmas, `7` definitions/structures
```lean
noncomputable def liftMod (g:GL n 𝔪.ResRing)
noncomputable abbrev Modulus.levelOfSubgroup 𝔪 H
noncomputable def Modulus.charOfTamePart 𝔪 (ψ : ∀ w:FinPlace E,MulChar (ResField w) ℂ)
def IsTameFor {E:Type} [Field E] [CMType E] (𝔪 : Modulus E) (ν : AutChar E) e (χ : MulChar 𝔪.ResRing ℂ)
lemma exists_reductionK₀_eq (g:GL n 𝔪.ResRing):∃ k,↑k∈Gf.supportedOn n 𝔪.places∧ 𝔪.reductionK₀ k=g
lemma reductionK₀_liftMod (g:GL n 𝔪.ResRing) : 𝔪.reductionK₀ (liftMod g) = g
lemma reductionK₀_surjective:Function.Surjective (𝔪.reductionK₀ (n:=n))
lemma Modulus.principalLevel_le_levelOfSubgroup {a} {H:Subgroup (GL n 𝔪.ResRing)} (h:a∈𝔪.ideal):principalLevel n a≤ 𝔪.levelOfSubgroup H
-- ... (+13 more declarations in src/Lib/ClassField/HeckeCharacter/LevelModulus.lean)
```

### `Lib.ClassField.HeckeCharacter.LocalCharacters`
- **Imports (5):** `Lib.Adelic.Adeles.ExtensionByZero`, `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.General.LinearAlgebra.PartnerAlgebra`, `Lib.SiegelWeil.SingularForms.AdaptedHom`, `Lib.Weil.DualPair.PairReal`
- **Declarations:** `34` theorems/lemmas, `18` definitions/structures
```lean
def stdColDatum (y:Matrix n b F)
def stdRowDatum x
structure IntegralFrame
def IntegralFrame.stdDatum (G:_→ ℂ) (x:Matrix a m F)
lemma TameLocalChar.invOnUnits_unif_mul_add {s} (hs:s∈SemilocalField.O) x:invOnUnits χ (SemilocalField.ϖ.1*s+x)=invOnUnits χ x
lemma TameLocalChar.norm_eq_one {t} (u:IsIntegralUnit t) : ‖χ t‖ = 1
lemma TameLocalChar.isLocallyConstant_invOnUnits:IsLocallyConstant (invOnUnits χ)
lemma invOnUnits_mul {F} [V:SemilocalField F] {χ x y} (hx:x∈V.O) (hy:y∈V.O):invOnUnits χ (x*y)=invOnUnits χ x*invOnUnits χ y
-- ... (+44 more declarations in src/Lib/ClassField/HeckeCharacter/LocalCharacters.lean)
```

### `Lib.ClassField.HeckeCharacter.SplittingCharExists`
- **Imports (1):** `Lib.ClassField.Global.CMNorms`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma nonempty_splittingChar {E:Type} [Field E] [CMType E] [StablyUnram E] (hE:∀ y,IsOfFinOrder y→ ∃ δ : (𝓞 E)ˣ,∏ w, Φ w (δ : E)=1∧y*star (δ : E) = δ):Nonempty (SplittingChar E)
```

### `Lib.ClassField.HeckeCharacter.SplittingCharOnU1`
- **Imports (4):** `Lib.ClassField.GreenbergWiles.ExtendCharacter`, `Lib.ClassField.HeckeCharacter.CharacterLevels`, `Lib.ClassField.Places.UnramifiedCharacters`, `Lib.Weil.Construction.PairDefs`
- **Declarations:** `22` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def tameChars (S : Finset (FinPlace E))
lemma isUnit_reduceAt_unitary h w : IsUnit (reduceAt w ⟨u.1.2, h⟩)
lemma norm_map_unitary : ‖φ γ‖ = 1
lemma norm_unitary_fst v : ‖u.1.1 v‖ = 1
lemma pow_torsionOrder_eq_one (h : IsIntegral ℤ γ.1) : γ.1 ^ torsionOrder E = 1
lemma finprod_tame_eq_prod_reduceU1 (hS : ∀ w ∉ S, ψ w = 1) h : ∏ᶠ w, ψ w (reduceAt w ⟨_, h⟩) = ∏ w ∈ S, ψ w (reduceU1 w ⟨u, h, nofun⟩)
lemma exists_unitary_of_mem_rationalU1 {u} : u ∈ rationalU1 → ∃ y : unitary E, toAdele (y : E) = u.1
-- ... (+16 more declarations in src/Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean)
```

### `Lib.ClassField.HeckeL.AutCharLFunction`
- **Imports (2):** `Lib.ClassField.HeckeCharacter.SplittingCharOnU1`, `Lib.ClassField.HeckeL.HeckeContinuation`
- **Declarations:** `9` theorems/lemmas, `3` definitions/structures
```lean
def IsHeckeOfType.toAlgebraic:AlgHeckeChar E
def AutChar.L S
def toAlgebraic
lemma IsHeckeOfType.toAlgebraic_locIdele w x:((H.toAlgebraic hk).1.1 (locIdele w x)).1 = ψ (locIdele w x) * √w.q^(k*(Valued.v x.1).log)
lemma HeckeChar.isHeckeOfType_finPart (h:∀ z, χ.1 (.map (.inl ..) z)=∏ w,(z.1 w / ‖z.1 w‖)^n w):IsHeckeOfType χ.finPart n
lemma WeilData.charUnramifiedAt_upsilon [SplittingChar E] (v:FinPlace E):CharUnramifiedAt υ.finPart v
lemma baseChange_apply_inf z : ν.baseChange.1 (.map (.inl ..) z)=∏ w,(z.1 w / ‖z.1 w‖)^(2•e) w
lemma isHeckeOfType:IsHeckeOfType ν.baseChange.finPart (2•e)
-- ... (+4 more declarations in src/Lib/ClassField/HeckeL/AutCharLFunction.lean)
```

### `Lib.ClassField.HeckeL.EulerProduct`
- **Imports (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.ClassField.GaloisCohomology.CyclicClass`
- **Declarations:** `33` theorems/lemmas, `13` definitions/structures
```lean
def unitsMapNonUnital {K R} [Ring K] [Ring R] (f:K→ₙ+* R)
abbrev principalIdele
def locIdele:(LocField v)ˣ→* (𝔸f K)ˣ
abbrev finIdeleIncl:(𝔸f K)ˣ→* (𝔸 K)ˣ
lemma sum_out_mul {G B} [Group G] [AddCommMonoid B] (H:Subgroup G) [Fintype (G ⧸ H)] (f:G→ B) (hf:∀ᵉ (x) (y∈H),f (x*y)=f x) a:∑ q:G ⧸ H,f (a*q.out)=∑ q:G ⧸ H,f q.out
lemma mem_span_fixed {G Γ A V R} [Group G] [Group Γ] [L:Field A] [AddCommGroup V] [Module A V] [MulSemiringAction G A] [Semiring R] [Module R V] (j : Γ→* G) {U:Subgroup G} [Finite (G ⧸ U)] (τ : Representation R Γ V) (s:∀ g (a:A) x, τ g (a•x)=(j g•a)•τ g x) {y} (h:∀ g,j g∈U→ τ g y=y) (h':fixingSubgroup G (MulAction.fixedPoints U A)≤ U):...
lemma exists_GL_col_mem_of_span {K n} [Field K] [Fintype n] s (h : ⊤≤ Submodule.span K s):∃ U:GL n K,∀ i,U.1.col i∈s
lemma locIdele_same x:(locIdele v x).1 v=x
-- ... (+38 more declarations in src/Lib/ClassField/HeckeL/EulerProduct.lean)
```

### `Lib.ClassField.HeckeL.HeckeContinuation`
- **Imports (4):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.Adelic.Adeles.MatrixApprox`, `Lib.ClassField.Places.AdeleNorm`, `Lib.General.Analysis.HolomorphicIntegral`
- **Declarations:** `16` theorems/lemmas, `3` definitions/structures
```lean
def principalIdeles K [Field K] [NumberField K]
def ideleModule
def adelicTent (x:mixedSpace K×_)
lemma ideleModule_pos:0 < ideleModule a
lemma continuous_ideleModule:Continuous (@ideleModule K _ _)
lemma continuous_adelicTent:Continuous (adelicTent r d)
lemma measurePreserving_idele_mul : MeasurePreserving (a.map val val * ·) volume (ENNReal.ofReal (ideleModule a)⁻¹•volume)
lemma ideleModule_principal_eq_one:∀ γ : principalIdeles K, ideleModule γ.1=1
-- ... (+11 more declarations in src/Lib/ClassField/HeckeL/HeckeContinuation.lean)
```

### `Lib.ClassField.Local.ArtinMapAtPlace`
- **Imports (5):** `Lib.Adelic.Cartan.ProjectiveModules`, `Lib.ClassField.GaloisCohomology.CyclicNorm`, `Lib.ClassField.Places.AdeleNorm`, `Lib.ClassField.Places.DecompositionLocal`, `Lib.ClassField.Places.TameInertia`
- **Declarations:** `38` theorems/lemmas, `2` definitions/structures
```lean
def inertiaAbove (S:Set (FinPlace K))
noncomputable def tameGenerator
lemma mem_zmultiples_of_resH2_eq_zero [V.Normal] {β x} (b:(unitsModule Γ).resH2 V β = 0) (H:∀ n, n•β = 0→ V.index∣n) (a:resH2 _ V x=0):x∈AddSubgroup.zmultiples β
lemma isClassOfInv_classOfInv:IsClassOfInv Γ k A (classOfInv Γ k A)
lemma pairMapH2_classOfInv {Γ' k' Ω':Type} [Group Γ'] [TopologicalSpace Γ'] [Field k'] [Field Ω'] [Algebra k' Ω'] [MulSemiringAction Γ' Ω'] {A'} [L':IsLocalGalois Γ' k' A'] (φ : Γ'→ₜ* Γ) (j : Ω→+* Ω') (hA:A'.comap j=A) (H:∀ g x,j (φ g•x)=g•j x) {e f:ℕ} {w:(unitsModule Γ).H0} (he:ordRat k A w=1∧ordRat k' A' ((Units.map j).toAdditive w.1...
lemma _root_.resH2_classOfInv {r}:(unitsModule Γ).resH2 V (classOfInv Γ k A r)=classOfInv _ (fixedFieldOf V.1) A (V.index•r)
lemma resH2_classOfInv_eq_zero {r} (h:V.index•r=0):(unitsModule Γ).resH2 V (classOfInv Γ k A r)=0
lemma classOfInv_bijective:Bijective (classOfInv Γ k A)
-- ... (+32 more declarations in src/Lib/ClassField/Local/ArtinMapAtPlace.lean)
```

### `Lib.ClassField.LocalDuality.CrystallineDuality`
- **Imports (3):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.PadicHodge.BlochKato.BlochKato`, `Lib.Weil.Construction.FockThetaFunctions`
- **Declarations:** `3` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_perfect_pairing:∃ f:Dual _ R,Bijective ((restrictScalarsₗ ℤ_[ℓ] R L R ℤ_[ℓ]).compr₂ f)
lemma IsPotCrys.index_mul_index_dual m:(pPowMultiples (crysCocycles L.ρ) m).index*(pPowMultiples (crysCocycles L'.ρ) m).index=((ℓ ^ m)^finrank ℤ_[ℓ] L)^(2 + 𝒥.toGp.range.index)
lemma IsPotCrys.relIndex_dvd_of_orthogonal [IsTopologicalGroup Γ] {m} {V:DiscreteModule ℤ_[ℓ] Γ} [Finite V] {q:L→+ V} (l:IsLinearMap ℤ_[ℓ] q) (e₀:∀ g x,q (L.ρ g x)=V.ρ g (q x)) (o:Surjective q) (k:q.ker=pPowMultiples L m) {H S:AddSubgroup (Γ→ _)} (hZ:((crysCocycles L.ρ).toAddSubgroup.map (q.compLeft Γ)).carrier∪S⊆Z1 V.ρ) (hH:∀ s∈((crys...
```

### `Lib.ClassField.Places.AdeleNorm`
- **Imports (3):** `Lib.Adelic.Adeles.IdeleHilbert90`, `Lib.Adelic.Adeles.RationalPoints`, `Lib.General.Groups.ArtinDefs`
- **Declarations:** `18` theorems/lemmas, `2` definitions/structures
```lean
noncomputable abbrev adeleNorm
noncomputable def localNorm
lemma fractionalIdeal_count_ext {I J:_ˣ} (h:∀ v:FinPlace K,count K v I.1=count K v J):I=J
lemma exists_idele_divisor_hom:∃ d:_→* _ˣ,(∀ a w,v (a.1 w)≤ 1↔0≤ count K w (d a))∧ d.ker=idelesUnitOff ∅∧(∀ v,d (locIdele v (uniformizer v))=mk0 K ⟨v.1,by simp [ne_bot]⟩)∧ ∀ x,d (principalIdele x)=toPrincipalIdeal _ K x
lemma exists_idele_classGroup_hom:∃ c:(𝔸f K)ˣ→* ClassGroup (𝓞 K),c.ker=principalIdele.range ⊔ idelesUnitOff ∅
lemma pow_classNumber_mem_principal_sup a:a^classNumber K∈(@principalIdele K ..).range ⊔ idelesUnitOff ∅
lemma exists_valuation_eq_of_mem_sup {a}:a∈principalIdele.range ⊔ idelesUnitOff S→ ∃ x, ∀ w∉S,w.valuation K (Units.val x)=v (a.1 w)
lemma exists_sup_idelesUnitOff_eq_top (hR:R.Finite) (R':_ := ∅) (h:Set.Finite R':=by simp) : ∃ S,S.Finite∧R⊆S∧(∀ v∈R',v∈S→ v∈R)∧principalIdele.range ⊔ idelesUnitOff S = ⊤
-- ... (+12 more declarations in src/Lib/ClassField/Places/AdeleNorm.lean)
```

### `Lib.ClassField.Places.Conjugation`
- **Imports (2):** `Lib.ClassField.Global.Avatars`, `Lib.ClassField.Places.SelmerDefs`
- **Declarations:** `14` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def idOrConjInv
noncomputable def conjPlace (A:ClosurePlace)
lemma star_mem_placesDividing {T}:star v∈placesDividing E T↔ v∈placesDividing E T
lemma conjGal_conjGal:conjGal (conjGal g)=g
lemma cmConj_conjGal_smul x:cmConj.toRingHom (conjGal g•x)=g•cmConj.toRingHom x
lemma continuous_conjGal:Continuous (conjGal (E:=E))
lemma cycChar_conjGal:cycChar Ω ℓ (conjGal g)=cycChar Ω ℓ g
lemma artinMap_star {x} (h:artinMap Gal(Ω/E) x=g):artinMap Gal(Ω/E) (star x)=conjGal g
-- ... (+8 more declarations in src/Lib/ClassField/Places/Conjugation.lean)
```

### `Lib.ClassField.Places.CyclotomicCharacter`
- **Imports (1):** `Lib.ClassField.Places.ProfiniteGalois`
- **Declarations:** `25` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def rootPowHom:{f:ZMod N→+ DiscreteUnits Ω // Injective f∧∀ y,y∈f.range↔N •y=0}
noncomputable abbrev cycloGalGroup:Subgroup Gal(_root_.Ω/ℚ)
noncomputable abbrev cycloField
lemma decompGroup.val_smul (h : σ∈decompGroup Γ A) x:A (σ•x)=A x
lemma eq_of_pow_eq_one_of_val_sub_lt (hx:x^N=1) (hy:y^N=1) (h : A.valuation (x - y) < A.valuation N):x=y
lemma eq_of_val_sub_lt_one (hN:A N=1) (hx:x^N=1) (hy:y^N=1):A (x - y) < 1→ x=y
lemma cycCharMod_spec (g : Γ) (h : ζ ^ N=1):g•ζ = ζ ^ (cycCharMod Ω N g).1.val
lemma cycCharMod_eq_of_isPrimitiveRoot (h:IsPrimitiveRoot ζ N) (e:g•ζ = ζ ^ a):(cycCharMod Ω N g).1=a
-- ... (+20 more declarations in src/Lib/ClassField/Places/CyclotomicCharacter.lean)
```

### `Lib.ClassField.Places.DecompositionLocal`
- **Imports (1):** `Lib.ClassField.Places.FrobeniusOnRoots`
- **Declarations:** `19` theorems/lemmas, `4` definitions/structures
```lean
class EmbeddedNumberField K [Field K] extends NumberField K,Algebra K Ω
structure IsPadicAt
class IsCompletionEmb extends MulSemiringAction (decompGroup Γ A) (PadicAlgCl p),IsLocalGalois (decompGroup Γ A) (LocField v) (intQpBar p),IsPadicAt v p A j
def cocycleKer [Monoid R] [DistribMulAction R M] (a:G→* R) (c:∀ g k,x (g*k)=x g+a g•x k)
lemma isPlaceOver_placeOfEmb:IsPlaceOver ((intQpBar p).comap j) (placeOfEmb (j.comp (algebraMap K Ω)))
lemma exists_comap_intQpBar_eq (h:A p < 1):∃ e,(intQpBar p).comap e=A
lemma nonempty_isCompletionEmb_of_isPadicAt (H:IsPadicAt v p A j):Nonempty (IsCompletionEmb v p Γ A j)
lemma IsPadicAt.residueCard_eq (H:IsPadicAt v p A j):_root_.residueCard (LocField v) (intQpBar p)=v.q
-- ... (+15 more declarations in src/Lib/ClassField/Places/DecompositionLocal.lean)
```

### `Lib.ClassField.Places.FrobeniusOnRoots`
- **Imports (1):** `Lib.ClassField.Places.PadicDecomposition`
- **Declarations:** `4` theorems/lemmas, `0` definitions/structures
```lean
lemma isUniformiser_ell:IsUniformiser (intQpBar ℓ) (Units.mk0 (ℓ : ℚ_[ℓ]) NeZero.out).1
lemma valuation_natCast_eq_one : ¬ℓ∣M→ intQpBar ℓ M=1
lemma apply_eq_pow_of_isFrob (hφ : IsFrob (intQpBar ℓ) q φ) (hM : ¬ℓ∣M):z^M=1→ φ z=z^q
lemma exists_apply_eq_pow (hM : ¬ℓ∣M) (hz:z^M=1) (g:Gp ℓ):∃ n,g z=z ^ ℓ ^ n
```

### `Lib.ClassField.Places.LocalDefs`
- **Imports (2):** `Lib.ClassField.GaloisCohomology.CyclicClass`, `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `0` theorems/lemmas, `14` definitions/structures
```lean
def IsUniformiser π
abbrev fixedFieldOf [IsProGalois Γ K Ω] (H:Subgroup Γ):IntermediateField K Ω
def cycCharMod N [NeZero N] [HasEnoughRootsOfUnity Ω N]
def QZChar.toHom
-- ... (+10 more declarations in src/Lib/ClassField/Places/LocalDefs.lean)
```

### `Lib.ClassField.Places.PadicDecomposition`
- **Imports (2):** `Lib.ClassField.Places.UnramifiedCharacters`, `Lib.PadicHodge.PeriodRings.CpIntegers`
- **Declarations:** `11` theorems/lemmas, `2` definitions/structures
```lean
def IsCompletionGroup
def InducesPlace [MulSemiringAction Γ Ω] K [Field K] [Algebra K Ω] (A:ClosurePlace) e (j:decompGroup Γ A→* Gp p)
lemma norm_pow_sub_one_le_norm_sub_one (h : ‖ζ‖≤ 1) a : ‖ζ ^ a - 1‖≤ ‖ζ - 1‖
lemma norm_zeta_sub_one_pow {m} (h:IsPrimitiveRoot ζ (p^(m+1))) : ‖ζ - 1‖ ^ φ (p^(m+1)) = ‖(p:F)‖
lemma pow_le_norm_aeval {K L} [Field K] [IsAlgClosed K] [NormedField L] [Algebra K L] (f:K[X]) x {r} (hr:0≤ r) (h:∀ w∈f.roots,r≤ ‖x - algebraMap K L w‖) : ‖algebraMap K L f.leadingCoeff‖ * r^f.natDegree≤ ‖aeval x f‖
lemma ax_exists_near_fixed (J:Subgroup (Gp p)) {x:ℂ_[p]} (hx:∀ g∈J,g•x=x):x∈closure (coe' '' fixedField J)
lemma exists_algebraic_of_fixed_near_one {x:ℂ_[p]} (hx:∀ᶠ g:Gp p in nhds 1,g•x=x):∃ y,x=coe' y
lemma valuation_comap_intQpBar_lt_one:((intQpBar p).comap ι) p < 1
-- ... (+5 more declarations in src/Lib/ClassField/Places/PadicDecomposition.lean)
```

### `Lib.ClassField.Places.ProfiniteGalois`
- **Imports (1):** `Lib.ClassField.Places.LocalDefs`
- **Declarations:** `13` theorems/lemmas, `0` definitions/structures
```lean
lemma isLocallyConstant_smul x:IsLocallyConstant (·•x : Γ→ Ω)
lemma isClosed_setOf_smul x (P : Ω→ _):IsClosed {g : Γ | P (g•x)}
lemma continuous_of_equivariant_emb [IsProGalois Γ' L Ω'] {φ : Γ'→ Γ} (e:∀ g x,j (φ g•x)=g•j x:=by tauto):Continuous φ
lemma toAlgAut_surjective:Surjective (toAlgAut Γ K Ω)
lemma DiscreteUnits.ofBase_bijective : Bijective (ofBase Γ Ω (K:=K))
lemma exists_smul_emb_eq j' (h:j.comp (algebraMap K Ω) = .comp j' (algebraMap ..)):∃ g : Γ,∀ x,j (g•x)=j' x
-- ... (+7 more declarations in src/Lib/ClassField/Places/ProfiniteGalois.lean)
```

### `Lib.ClassField.Places.SelmerDefs`
- **Imports (4):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.ClassField.HeckeCharacter.CharacterLevels`, `Lib.ClassField.Local.ArtinMapAtPlace`, `Lib.General.Algebra.FittingDuality`
- **Declarations:** `10` theorems/lemmas, `15` definitions/structures
```lean
abbrev CoeffRing:Type
def IsLatticeIn (u:G→* Matrix n n O)
class UnramCMField E [Field E] extends EmbeddedNumberField E,NumberField.IsCMField E,StablyUnram E
def ellVal (x:PadicAlgCl ℓ)
lemma length_le_of_card_dvd_or_le [CommRing R] [f:PadicIntegerRing R ℓ] [AddCommGroup X] [Module R X] [AddCommGroup Y] [Module R Y] (d:Nat.card X∣.card Y∨Nat.card X≤ .card Y∧Finite X):length R X≤ length R Y
lemma CoeffRing.norm_le_one : ‖x.1‖≤ 1
lemma CoeffRing.dvd_iff_norm_le (y : ↑O):x∣y↔‖y.1‖≤ ‖x.1‖
lemma CoeffRing.exists_mem_of_mem_adjoin (s:Finset (PadicAlgCl ℓ)):∃ O:CoeffRing ℓ,∀ x∈adjoin ℚ_[ℓ] s, ‖x‖≤ 1→ x∈O.1
-- ... (+17 more declarations in src/Lib/ClassField/Places/SelmerDefs.lean)
```

### `Lib.ClassField.Places.TameInertia`
- **Imports (1):** `Lib.ClassField.GaloisCohomology.SylowReduction`
- **Declarations:** `9` theorems/lemmas, `0` definitions/structures
```lean
lemma valuation_smul_div_sub_one_lt_one {w} (v:A w=1):A (s•w / w - 1) < 1
lemma inertia_fixes_root_of_unit {w u} (r:w^n=u) (v:A.valuation u=1) (e:s•u=u):s•w=w
lemma ne_zero_of_tame_root:y≠0∧NeZero n
lemma smul_root_eq_ratio_mul {b} (hb:b^n=algebraMap k Ω π):s•b=s•y / y*b
lemma inertia_pow_smul_div [SMulCommClass Γ k Ω] i:s^i•y / y=(s•y / y)^i
lemma IsLocalGalois.vPowI (_:y≠0):∃ d:ℤ,A y^(stabilizer (inertiaGroup Γ A) y).index=valuationVia k A π ^ d
-- ... (+3 more declarations in src/Lib/ClassField/Places/TameInertia.lean)
```

### `Lib.ClassField.Places.UnramifiedCharacters`
- **Imports (3):** `Lib.ClassField.Places.CyclotomicCharacter`, `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.Groups.ArtinDefs`
- **Declarations:** `48` theorems/lemmas, `6` definitions/structures
```lean
def centrePrime K [Field K] [Algebra K Ω] A
noncomputable def placeOfEmb:FinPlace E
noncomputable abbrev complexToCp (ι : ℂ≃+* PadicAlgCl p)
noncomputable abbrev inducedPrime [PadicIso p] (σ : E→+* ℂ)
lemma algebraMap_ringOfIntegers_mem (x : 𝓞 K):algebraMap K Ω x∈A
lemma mem_centrePrime {x}:x∈centrePrime K A↔valuationVia K A x < 1
lemma uEqv (h:(A.valuation.comap (algebraMap K Ω)).IsEquiv w) (hp:∃ p,w p=exp (-1)) {π}:IsUniformiser A π↔w π = exp (-1)
lemma ofLe (h:v.1≤ centrePrime K A):IsPlaceOver A v
-- ... (+46 more declarations in src/Lib/ClassField/Places/UnramifiedCharacters.lean)
```

## Lib.Cohomology

### `Lib.Cohomology.Duality.Contraction`
- **Imports (2):** `Lib.Cohomology.Etale.ConnectedComponents`, `Lib.Cohomology.Hodge.HodgeSite`
- **Declarations:** `35` theorems/lemmas, `34` definitions/structures
```lean
abbrev pointFunctor C [Category C]
def tensorPoint (ρ : freeAb (pointFunctor C) ⟶ K) : 𝟭 _ ⟶ abTensor.flip K where app _
def lerayHirsch S:(I→₀ TotalH S G)→ₗ[ℤ] TotalH (Φ S) F
abbrev IsLerayHirschBasis S
lemma exists_tensor_class [HasFlatValues N] [HasFlatValues K] ξ : ∃ h:∀ D [Category D] φ S,H _ (abTensor.flip (φ ⋙ K) S) 2,∀ D [Category D] φ S,(∀ S' y,TotalH.comp (TotalH.map (abTensor.flip (φ ⋙ N)) y) (h D φ S').toTotalH = .comp (h D φ S).toTotalH (TotalH.map _ y))∧(∀ [HasFlatValues S],(h D φ S).toTotalH=TotalH.map (abTensor S) (.map...
lemma lerayHirsch_single i x:lerayHirsch θ S (.single i x) = .comp (.map Φ x) (θ i).toTotalH
lemma lerayHirsch_naturality {A' C'} [Category A'] [Category C'] {Φ'} [@IsExactFunctor A' C' _ _ Φ'] {G' T F' θ'} (r:TotalH S G→+ TotalH T G') {r':_→+ TotalH _ F'} (h:∀ i x,mapThenComp Φ' (DirectSum.of _ (d i) (θ' i)) (r x)=r' (mapThenComp Φ (θ i).toTotalH x)) w:lerayHirsch θ' T (w.mapRange r r.map_zero)=r' (lerayHirsch θ S w)
lemma lerayHirsch_mapRange_comp {ξ ζ} (k:TotalH.map Φ ξ = ζ) w:lerayHirsch θ S' (w.mapRange _ (TotalH.comp ξ).map_zero) = .comp ζ (lerayHirsch θ S w)
-- ... (+61 more declarations in src/Lib/Cohomology/Duality/Contraction.lean)
```

### `Lib.Cohomology.Etale.BijectiveComparisons`
- **Imports (2):** `Lib.Cohomology.Hodge.WitnessCocycles`, `Lib.General.Algebra.TangentNakayama`
- **Declarations:** `51` theorems/lemmas, `15` definitions/structures
```lean
structure LongExactSeq.{u}
structure LongExactSeq.Hom (L L':LongExactSeq) (a:∀ n,L.A n→+ L'.A n) (b:∀ n,L.B n→+ L'.B n) (c:∀ n,L.C n→+ L'.C n)
abbrev LongExactSeq.rotate (L:LongExactSeq)
def BijectiveUpTo
lemma LongExactSeq.Hom.rotate {L L' a b c} (h:Hom L L' a b c):L.rotate.Hom L'.rotate (·.casesOn 0 c) a b
lemma forall_bijective_iff_bijectiveUpTo:AllBijective f↔∀ r,BijectiveUpTo f r
lemma BijectiveUpTo.congr {g a b} (ha:AllBijective a) (hb:AllBijective b) (w:∀ n x,b n (f n x)=g n (a n x)):BijectiveUpTo f r↔@BijectiveUpTo A' B' g r
lemma Comparison.bijective_iff_of_comm_sq {A B A' B' f f' g g'} (w:∀ x,f' (g x)=g' (f x)) (h:Bijective g) (h':Bijective g') : @Bijective A B f↔@Bijective A' B' f'
-- ... (+58 more declarations in src/Lib/Cohomology/Etale/BijectiveComparisons.lean)
```

### `Lib.Cohomology.Etale.ClosedClasses`
- **Imports (2):** `Lib.Cohomology.Etale.BijectiveComparisons`, `Lib.General.Geometry.LocalTerms`
- **Declarations:** `21` theorems/lemmas, `1` definitions/structures
```lean
abbrev eKM:Subfunctor (reprBy A)
lemma mono_of_app_injective:(∀ A,Function.Injective (g A))→ Mono g
lemma mvSE:∃ w,ShortExact ⟨lift (freeAb.map ((U ⊓ V).homOfLe inf_le_left)) (-freeAb.map (homOfLe inf_le_right)),desc (freeAb.map (homOfLe le_sup_left)) (freeAb.map (homOfLe le_sup_right)),w⟩
lemma isCohomEquiv_iff_range [hg:Mono g]:range g=U→ (IsCohomEquiv F (freeAb.map g)↔IsCohomEquiv F (freeAb.map U.ι))
lemma isCohomEquiv (h:IsCohomDense F U):IsCohomEquiv F (freeAb.map U.ι)
lemma preimage (h:IsCohomDense F U) p : @IsCohomDense C _ E F (U.preimage p)
lemma of_top_le (h : ⊤≤ U:=by tauto):IsCohomDense F U
-- ... (+15 more declarations in src/Lib/Cohomology/Etale/ClosedClasses.lean)
```

### `Lib.Cohomology.Etale.ConnectedComponents`
- **Imports (3):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Etale.TestRings`, `Lib.PadicHodge.PeriodRings.ThetaKernel`
- **Declarations:** `59` theorems/lemmas, `56` definitions/structures
```lean
def pdIdeal : Ideal S
abbrev pdQuotientMk
abbrev pdQuotientMap
structure IsCompleteTorsionFree [ThePrime p]
lemma IsAICLocal.multivariate_hensel {A} [CommRing A] [IsAICLocal A] {ι} [Fintype.{0} ι] {p : ι→ _} (hp:∀ i m,(p i).coeff m∈maximalIdeal A):∃ x : ι→ A,∀ i,x i=aeval x (p i)
lemma pdIdeal_le_comap : pdIdeal B ≤ comap f (pdIdeal k)
lemma isCompleteTorsionFree_completion (h : IsSMulRegular B p) : IsCompleteTorsionFree (PadicCompletion B p)
lemma exists_compatible_roots [h : IsAIC S] x : ∃ χ : ℚ →+ Additive Sˣ, χ 1 = x
-- ... (+107 more declarations in src/Lib/Cohomology/Etale/ConnectedComponents.lean)
```

### `Lib.Cohomology.Etale.Functoriality`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `19` theorems/lemmas, `45` definitions/structures
```lean
abbrev AbFunctor
def cech m
def cech.proj m (j:Fin (m+1)):cech p m ⟶ E where app _
def sigma
lemma IsLocallyEverything.whisker {ι U} (h : @IsLocallyEverything C _ Y ι U):IsLocallyEverything (φ ⋙ ι) (U.whisker φ)
lemma Cancels.mono {m v v'} (h : @Cancels I V _ m v) (H : FactorsThrough v' v) : @Cancels I V' _ m v'
lemma H.smul_eq_push [CoeffAction R F] (r:R) x:r•x=push N (CoeffAction.act r:End F).asHom n x
lemma H.dimInd {P:∀ {F n},H N F n→ Prop} (h₀:∀ F f, @P F 0 (mk₀ f)) (h:∀ S (hS:ShortExact S) n x, @P _ n x→ P (x.comp hS.extClass rfl)):P x
-- ... (+56 more declarations in src/Lib/Cohomology/Etale/Functoriality.lean)
```

### `Lib.Cohomology.Etale.RelativeChains`
- **Imports (2):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Hodge.CupProduct`
- **Declarations:** `14` theorems/lemmas, `5` definitions/structures
```lean
def relationLocus
def freeAb.prod X Y:freeAb (X⊗Y:C ⥤ _) ⟶ abTensor (freeAb X) (freeAb Y)
def zSec N : @Subfunctor C _ (N ⋙ forget Ab)
def locallyZero (F N:AbFunctor C) A:AddSubgroup (N A)
lemma relationLocus_sum_eq_zero:freeAb.map (relationLocus c f).ι ≫ ∑ i,c i•freeAb.map (f i)=0
lemma H.sum_map_eq_zero_of_relationLocus (h : IsCohomEquiv F (freeAb.map (relationLocus c f).ι)) x : ∑ i,c i•map F (freeAb.map (f i)) n x=0
lemma relFreeAb.shortExact:∃ w,ShortExact ⟨freeAb.map U.ι, π U,w⟩
lemma relFreeAb.isCohomEquiv_iff_subsingleton:IsCohomEquiv F (freeAb.map U.ι)↔∀ n,Subsingleton (H (relFreeAb U) F n)
-- ... (+11 more declarations in src/Lib/Cohomology/Etale/RelativeChains.lean)
```

### `Lib.Cohomology.Etale.TestRings`
- **Imports (2):** `Lib.Cohomology.Etale.Functoriality`, `Lib.General.Algebra.AdicRingHomExt`
- **Declarations:** `11` theorems/lemmas, `16` definitions/structures
```lean
class IsAICLocal extends IsDomain A,IsLocalRing A,IsAIC A
structure IsTest extends IsAIC A
abbrev TestRing
abbrev testIncl:TestRing ⥤ CommRingCat
lemma baseRingMap_map {B'} f x:baseRingMap s (@X.map B B' f x)=baseRingMap s x ≫ f
lemma locallyConstant_mem_of_indicator {Λ} [AddCommGroup Λ] {S:AddSubgroup (LocallyConstant _ Λ)} (h:∀ a (e:A) i,indicator (const _ a) (PrimeSpectrum.isClopen_iff.2 ⟨e,i,rfl⟩)∈S) y:y∈S
lemma exists_map_dvd_of_mem_map [PreValuationRing A] {J x}:x∈Ideal.map f J→ ∃ i∈J,f i∣x
lemma isTest_of_preValuationRing [IsDomain A] [PreValuationRing A] [IsAIC A]:IsTest A
-- ... (+19 more declarations in src/Lib/Cohomology/Etale/TestRings.lean)
```

### `Lib.Cohomology.Hodge.CupProduct`
- **Imports (1):** `Lib.Cohomology.Etale.BijectiveComparisons`
- **Declarations:** `35` theorems/lemmas, `14` definitions/structures
```lean
abbrev abTensorMap {A B A' B':Ab} (f:A ⟶ A') (g:B ⟶ B')
def abTensor:AbFunctor C ⥤ AbFunctor C ⥤ AbFunctor C
class HasFlatValues (F:AbFunctor C)
def H.add (x y:H N F a)
lemma addCommGrp_tensor_hom_ext {A B X:Ab} {f g : .of (A⊗[ℤ] B) ⟶ X} (h:∀ a b,f (a⊗ₜ b)=g (a⊗ₜ b)):f=g
lemma abTensor_hom_ext {f g:abTensor F G ⟶ G'} (h:∀ c a b,f c (a⊗ₜ b)=g c (a⊗ₜ b):=by tauto):f=g
lemma TotalH.comp_of x y h:comp (of (H M N) a x) (of (H N F) b y) = .of _ n (x.comp y h)
lemma map_map Θ [@IsExactFunctor _ A _ _ Θ] (x:TotalH N F):map Θ (map Φ x)=map (Φ ⋙ Θ) x
-- ... (+41 more declarations in src/Lib/Cohomology/Hodge/CupProduct.lean)
```

### `Lib.Cohomology.Hodge.HodgeSite`
- **Imports (2):** `Lib.Cohomology.Etale.RelativeChains`, `Lib.General.Geometry.OpenSubfunctors`
- **Declarations:** `29` theorems/lemmas, `30` definitions/structures
```lean
abbrev relFreeAb.restrict:relFreeAb (U.preimage A.ι) ⟶ relFreeAb (U.preimage B.ι)
def relFreeAb.prod W:relFreeAb (U.preimage (fst _ X) ⊔ preimage W (snd ..)) ⟶ abTensor (relFreeAb U) (relFreeAb W)
abbrev CommAlg.toAway (g:A)
abbrev polyEval
lemma relFreeAb.exists_glued_class {r F d} S (hS:InfClosed S) (h:∀ A∈S,∀ n < d,Subsingleton (H (relFreeAb (U.preimage A.ι)) F n)) (W:Fin r→ _) (hW:∀ i,W i∈S) (hd:IsCohomDense F (iSup W ⊔ U)) (x:∀ _,_) (hx:∀ i j, .map F (restrict U inf_le_left) d (x i)=H.map F (restrict U inf_le_right) d (x j)):∃ y,∀ i, .map F (map (W i).ι le_rfl) d y=x i
lemma CommAlg.exists_toAway_comp_iff g (φ : A ⟶ B):(∃ χ,toAway g ≫ χ = φ)↔IsUnit (φ g)
lemma EtaleChart.point_mem_locus:a.point∈a.locus _
lemma etale_polyEval_iff [FiniteType k R]:(polyEval x).Etale↔∀ ⦃A B⦄ (π : B ⟶ A),IsSquareZero π→ ∀ ζ (b:_→ B),(∀ i, π (b i) = ζ (x i))→ ∃! s,s ≫ π = ζ∧∀ i,s (x i)=b i
-- ... (+51 more declarations in src/Lib/Cohomology/Hodge/HodgeSite.lean)
```

### `Lib.Cohomology.Hodge.WitnessCocycles`
- **Imports (1):** `Lib.Cohomology.Etale.Functoriality`
- **Declarations:** `12` theorems/lemmas, `16` definitions/structures
```lean
def freeAb.desc (s:∀ A,_→ F A) (h:∀ A B f y,s B (Y.map f y)=F.map f (s A y)) : freeAb Y ⟶ F
abbrev freeAb.homEquiv
def homReprEquiv F:(freeAb (reprBy A) ⟶ F)≃+ F A
def abCoker:C ⥤ Ab
lemma freeAb.desc_of s h A y : @desc C _ F Y s h A (of y)=s A y
lemma freeAb.hom_ext {z z':freeAb Y ⟶ F} (h:∀ A y,z A (of y)=z' A (of y):=by tauto) : z=z'
lemma freeAb.map_of {E} (u:E ⟶ Y) A y:freeAb.map u A (of y)=of (u A y)
lemma sum_app_apply {ι A x} [Fintype ι] {g : ι→ (N ⟶ F)}:(∑ i,g i) A x=∑ i,g i A x
-- ... (+20 more declarations in src/Lib/Cohomology/Hodge/WitnessCocycles.lean)
```

### `Lib.Cohomology.PointClass.GaloisRep`
- **Imports (3):** `Lib.General.Geometry.Lefschetz`, `Lib.PadicComparison.HodgeTate.HodgeTateVectors`, `Lib.Shimura.Eigenspace.EigenQuotient`
- **Declarations:** `38` theorems/lemmas, `18` definitions/structures
```lean
def someUnitLocus (f : ι→ c.baseAlg):Subfunctor (reprBy c)
def jouanolouRel:Subfunctor (V⊗.mk (·.baseAlg) (·.1) ⋙ affineSpace k d)
def detCochain
def detCocycle
lemma depth_vanishing (H:ℕ→ _→ ModuleCat k) {I l} (hI:∀ n M x,I≤ (torsionOf k (H n M) x).radical) (hδ : ∀ n (M:ModuleCat k) (r:k),IsSMulRegular M r→ (∀ m < n,Subsingleton (H m (.of k (QuotSMulTop r M))))→ IsSMulRegular (H n M) r) (hl:ofList l≤ I) (hn:n < l.length) (M:ModuleCat k) (h:IsWeaklyRegular M l):Subsingleton (H n M)
lemma DepthVanishing.subsingleton_of_isWeaklyRegular l (hl:ofList l≤ span (.range f)) (hn:n < l.length) (h:IsWeaklyRegular c.baseAlg l) : Subsingleton (H (relFreeAb (someUnitLocus f)) hodgeCoeff n)
lemma isCohomEquiv_someUnitLocus (h:span (.range f) = ⊤):IsCohomEquiv hodgeCoeff (freeAb.map (someUnitLocus f).ι)
lemma hodge_vanishing_along_diagonal {x:_→ c.baseAlg} (hx:(polyEval x).Etale) (hn:n < d):Subsingleton (H (relFreeAb (someUnitLocus (x∘castAdd d - x∘natAdd d))) hodgeCoeff n)
-- ... (+48 more declarations in src/Lib/Cohomology/PointClass/GaloisRep.lean)
```

### `Lib.Cohomology.ProjectiveLine.LineChernClass`
- **Imports (1):** `Lib.Cohomology.Duality.Contraction`
- **Declarations:** `24` theorems/lemmas, `25` definitions/structures
```lean
abbrev kummerSeq
abbrev tateModule
def cyclotomicRootSystem:{χ : Multiplicative ℚ→* Aˣ // χ (.ofAdd 1)=1∧(cyclotomic ℓ A).IsRoot (χ (.ofAdd (1 / ℓ)))}
def tateGen:freeAb (pointFunctor C) ⟶ tateModule g
lemma shortExact_kummerSeq (g:C ⥤ TestOver A):(kummerSeq g).ShortExact
lemma isCohomEquiv_tateGen (hS:∀ c (x:S' c), ℓ•x=0) (hF:HasZariskiDescent (ringOf g) F) : IsCohomEquiv F (tensorPoint (tateGen g) S')
lemma TorsionCoeff.tateGen_comp_tateAction y:pullbackAlong (tensorPoint (tateGen g) S') (.comp (.map _ y) K.tateAction.toTotalH)=y
lemma TorsionCoeff.tateAction_comm:mapThenComp (restrictAlong φ) T K.tateAction.toTotalH = .comp (.map _ T) M'.tateAction.toTotalH
-- ... (+41 more declarations in src/Lib/Cohomology/ProjectiveLine/LineChernClass.lean)
```

### `Lib.Cohomology.ProjectiveLine.NormalizationPullback`
- **Imports (3):** `Lib.General.Geometry.ProperAtlas`, `Lib.PadicComparison.Duality.IntegrationOverLine`, `Lib.PadicComparison.Primitive.TiltedTheory`
- **Declarations:** `69` theorems/lemmas, `36` definitions/structures
```lean
def residueTest (c:TestOver A) (P:PrimeSpectrum c.1):Under c
def IsDetectedAtPoints F
def IdealFamily.pullToTests : IdealFamily (ringOf (testOfPoint A X))
noncomputable def IdealFamily.ofMaximalIdeal {A} [CommRing A] [IsLocalRing A]:IdealFamily (ringOf (𝟭 (TestOver A)))
lemma HV.map_eq_zero_of_factors {Λ X Z v v' x w} (e:w ≫ v=v') : @map Λ W X v n x=0→ @map _ Z _ v' n x=0
lemma IsProperOver.injective_map_residue {A} [CommRing A] [IsAICLocal A] [PreValuationRing A] {a}:(⇑(map ⟨ZMod ℓ⟩ (baseChangeTransition s (ofHom (residue A)) (a:=a) rfl) n)).Injective
lemma IsProperOver.isCohomEquiv_field_extension {a b} {φ : S ⟶ T} (e:a ≫ φ = b) (hS:IsField S) (hT:IsField T) (iS:IsAIC S) (iT:IsAIC T) : Components ⟨ZMod ℓ⟩ (baseChangeTransition s _ e)
lemma IsProperOver.isOpen_zero_set_and_eq_zero (T : TestRing) {a x}:let z
-- ... (+97 more declarations in src/Lib/Cohomology/ProjectiveLine/NormalizationPullback.lean)
```

### `Lib.Cohomology.ProperBaseChange.ProperBaseChange`
- **Imports (1):** `Lib.Cohomology.ProperBaseChange.ValuativeDensity`
- **Declarations:** `13` theorems/lemmas, `3` definitions/structures
```lean
def aicSubrings
abbrev aicSubrings.extendedIdeal (B:aicSubrings γ)
def aicSubrings.quotientFunctor:aicSubrings γ ⥤ CommRingCat
lemma raP y : @IsRelAffine (reprBy T) Z (pointMap y)
lemma of_isPullback {V W b v q p u} (hb : @IsProperOver W T b) (H : @IsPullback _ _ V Z Y W q v u p) (ht:IsProperOver (p ≫ b)) ψ (w:u ≫ b=s ≫ reprMap ψ):IsProperOver (q ≫ s)
lemma baseChange φ : IsProperOver (fibreProd.snd s (@reprMap _ _ D T φ))
lemma hasCohomDenseImage_of_surjective (h' : @IsProperOver Y D (c ≫ s)) (H : ∀ k [Field k] [IsAlgClosed k],(⇑(c ⟨k⟩)).Surjective) : HasCohomDenseImage Λ c
lemma exists_placeSpace_cover:∃ P ξ z,HasCohomDenseImage Λ (@placeSpaceMap Z D P s ξ z)
-- ... (+8 more declarations in src/Lib/Cohomology/ProperBaseChange/ProperBaseChange.lean)
```

### `Lib.Cohomology.ProperBaseChange.ValuativeDensity`
- **Imports (1):** `Lib.Cohomology.Etale.ConnectedComponents`
- **Declarations:** `33` theorems/lemmas, `30` definitions/structures
```lean
structure IsProperOver (s:Z ⟶ reprBy D)
structure ResiduePlace
abbrev prodValRing
abbrev projRing:prodValRing α ⟶ of j.valSubring
lemma IsProperOver.ext_of_jointly_injective (h:IsProperOver s) {J} {K:J→ _} (π : ∀ j,C ⟶ K j) (hπ : ∀ c,(∀ j, π j c=0)→ c=0) {x y} (e:∀ j,Z.map (π j) x=Z.map (π j) y):x=y
lemma IsProperOver.injective_map_valuationSubring (h:IsProperOver s) (U:ValuationSubring F):(Z.map (ofHom U.subtype) ·).Injective
lemma isCoprime_denominator_numerator:IsCoprime (f (denominator t)) (f (numerator t))
lemma mem_fractionGraph {c}:(t,c)∈fractionGraph f↔f (numerator t)=f (denominator t)*c
-- ... (+55 more declarations in src/Lib/Cohomology/ProperBaseChange/ValuativeDensity.lean)
```

### `Lib.Cohomology.SmoothBaseChange.SmoothBaseChange`
- **Imports (2):** `Lib.ClassField.Places.DecompositionLocal`, `Lib.Cohomology.ProjectiveLine.NormalizationPullback`
- **Declarations:** `11` theorems/lemmas, `8` definitions/structures
```lean
abbrev ellAdicCoeff
def ellAdicPull n {M N}
def geomPoints : Over (Spec R) ⥤ PointFunctor
def ellAdicCohom n
lemma ellAdicPull.comp {M N K} α β x : @ellAdicPull ℓ _ n M N α (@ellAdicPull ℓ _ n N K β x)=ellAdicPull n (α ≫ β) x
lemma ellAdicCohom.map_galoisAction {X Y} (f:X ⟶ Y) (g : Γ) x:(ellAdicCohom R Ω n).map f.op ((galoisAction ..) g x)=(galoisAction ..) g ((ellAdicCohom ..).map f.op x)
lemma exists_ellAdicCoeff_modShortExact_pow k:∃ q:ellAdicCoeff ⟶ locConstCoeff ⟨TruncatedWittVector ℓ k (ZMod ℓ)⟩,ModShortExact ↑(ℓ ^ k) q
lemma ellMod:∃ q:ellAdicCoeff ⟶ locConstCoeff ⟨ZMod ℓ⟩,ModShortExact ↑ℓ q∧∀ N n,IsDerivedComplete (ℓ : ℤ_[ℓ]) (H N ellAdicCoeff n)
-- ... (+11 more declarations in src/Lib/Cohomology/SmoothBaseChange/SmoothBaseChange.lean)
```

## Lib.Cyclotomic

### `Lib.Cyclotomic.OddSha.OddShaBound`
- **Imports (2):** `Lib.ClassField.GaloisCohomology.TameCocycles`, `Lib.PadicHodge.Crystalline.RegularityFrobenius`
- **Declarations:** `18` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def zeroSubgroup
lemma IsFrob.sub_nsmul_mem_principalUnits (hg:IsFrob B a g) (hu:B (m•u).toMul=1):galUnitsRep g u - a•u∈_root_.principalUnits B
lemma eq_of_mem_principalUnits {a b} (h:B m=1) (H:(rootPowHom Ω m).1 (a - b)∈principalUnits B):a=b
lemma mem_cycloGalGroup_of_inertia (i:g∈inertiaGroup _ B) (h:B a=1) (d:m*a=N) (e:g∈cycloGalGroup m):g∈cycloGalGroup N
lemma exists_inertia_cycChar_eq (h:B l < 1) (c:l.Coprime a):∃ γ∈inertiaGroup Gal(Ω/ℚ) B,(cycChar Ω l γ).1=a
lemma cycPowDirichlet_smul (H:(cycCharMod Ω (N*m) g).1=a) {M} [AddCommGroup M] [Module O M] {x:M} (hx:m•x=0):(cycPowDirichlet l e ψ g).1•x=(a^e * ψ a)•x
lemma exists_kolyvagin_cocycles e c γ {P:Finset Nat.Primes} (hP:∀ q∈P,q≡1 [MOD c*(N*l^n)]) {p:Nat.Primes} (h2:p≡1 [MOD N*l^n*∏ q∈P,↑q]) (h3:B.valuation p < 1):∃ κ : _→ _→ QuotSpan (l^n:O),((∀ τ∈inertiaGroup _ B, κ ∅ τ = 0)→ (cycPowDirichlet l (e+1) ψ γ - 1:O)•↑(∑ a:(ZMod (N*l^n))ˣ,floorDiff c (ofZMod _ a.1)*(a.1.val^e * ψ a.1.val))=(0:...
-- ... (+12 more declarations in src/Lib/Cyclotomic/OddSha/OddShaBound.lean)
```

### `Lib.Cyclotomic.Stickelberger.GaussSums`
- **Imports (2):** `Lib.ClassField.Places.Conjugation`, `Lib.General.NumberTheory.ZeroSymmetry`
- **Declarations:** `13` theorems/lemmas, `8` definitions/structures
```lean
def IsStickelbergerBound X
noncomputable def cycPowDirichlet
noncomputable def vanishingCocycles (χ : Gal(Ω/ℚ)→* Oˣ) B [AddCommGroup B] [Module O B] (s:Set _)
def inertiaOff (N l:ℕ) [NeZero N] (T:Finset Nat.Primes)
lemma Nat.ModEq.coprime_of_modEq_one {a b} (h:a≡1 [MOD b]):a.Coprime b
lemma smul_bernoulli_mem_lifts n:((n+1)! * N^n)•Polynomial.bernoulli n∈ (liftsRing (algebraMap ℤ ℚ)).comap (C N.cast⁻¹*X).compRingHom
lemma LFunction_neg_nat_eq_zero_iff (χ : DirichletCharacter ℂ N) (he:e≠0) : χ.LFunction (-e)=0↔χ (-1)=(-1)^e
lemma voronoi_congruence {O} [CommRing O] (χ : DirichletCharacter O N) {f m c} [NeZero f] (h:f=N*m) (hc:m.Coprime c) (h₁:c≡1 [MOD N]):(f:O)^2∣(c^(e+1) - 1)*∑ t, χ (@val f t) * t.val^(e+1) - (e+1)*c^e*f*∑ t,↑(c * @val f t / f)*(χ t.val*t.val^e)
-- ... (+13 more declarations in src/Lib/Cyclotomic/Stickelberger/GaussSums.lean)
```

## Lib.DiscreteSeries

### `Lib.DiscreteSeries.Bessel.BesselNormInvariance`
- **Imports (1):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`
- **Declarations:** `2` theorems/lemmas, `0` definitions/structures
```lean
lemma enorm_integral_besselS_mul (β : _→ ℂ) g {μ : Measure _} : ‖∫ y, β y•W (s*g*y) ∂μ‖ₑ = ‖∫ y, β y•W (g*y) ∂μ‖ₑ
lemma enorm_besselS_mul y : ‖W (s*y)‖ₑ = ‖W y‖ₑ
```

### `Lib.DiscreteSeries.Bessel.RealMeasures`
- **Imports (2):** `Lib.DiscreteSeries.Bessel.UnipotentCoords`, `Lib.DiscreteSeries.Haar.RegularRepL2`
- **Declarations:** `12` theorems/lemmas, `1` definitions/structures
```lean
class IsUnimodularHaar (ν : Measure S):Prop extends ν.IsHaarMeasure, ν.IsMulRightInvariant, ν.IsInvInvariant,SigmaFinite ν,HasCutoff ν 𝔰.G₁
lemma mem_besselU0_iff_apply {u : 𝔰.G₁}:u∈besselU0↔∀ i j,level j≤ level i∨j∈Set.range 𝔰.besselFrame→ u.1.1 i j=(1:Matrix ..) i j
lemma continuous_embedH : Continuous (@embedH 𝔰)
lemma exists_dilation (hT:1≤ T):∃ d : 𝔰.G₁, ‖d.1.1‖≤ T ^ 𝔰.ϱ∧(∀ u i j,(d⁻¹*u*d).1.1 i j=T^(level i - level j:ℤ)*u.1.1 i j) ∧∀ u∈besselU, ‖(d⁻¹*u*d).1.1‖≤ 1 + 𝔰.r^2*(‖u.1.1‖ / T)
lemma measurePreserving_conj_bessel {μ s} [IsHaarMeasure μ] (n:besselS≤ normalizer S) (h : s∈besselS):MeasurePreserving (fun u:S↦⟨s*u.1*s⁻¹,(n h u).1 u.2⟩) μ μ
lemma exists_measurePreserving_freeEntries (hp:∀ a i,p (a,i)↔¬P (.inl a) i∧level i < 2 * 𝔰.ϱ - a) {g : 𝔰.G₁} (hg:g∈besselU):∃ T,MeasurePreserving T∧∀ u∈S,freeEntries p (u * g)=T (freeEntries p u)
lemma IsUnimodularHaar.of_freeEntries (hp:∀ a i,p (a,i)↔¬P (.inl a) i∧level i < 2 * 𝔰.ϱ - a) (n:besselS≤ normalizer S.carrier) (l:S≤ besselU) {ν : Measure S} (hi:Injective fun u : S↦freeEntries p u) (v:MeasurePreserving (freeEntries p ·.1) ν):IsUnimodularHaar ν
-- ... (+6 more declarations in src/Lib/DiscreteSeries/Bessel/RealMeasures.lean)
```

### `Lib.DiscreteSeries.Bessel.UnipotentCoords`
- **Imports (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.DiscreteSeries.Haar.HaarMass`
- **Declarations:** `20` theorems/lemmas, `25` definitions/structures
```lean
noncomputable def toBesselH {A} [CommRing A] [StarRing A] (𝔰 : Shape) (N:A)
abbrev Shape.G₁
abbrev Shape.FrameMat
abbrev Shape.J₁
lemma toBesselH_mem u:toBesselH 𝔰 N u∈besselH
lemma exists_toBesselH_eq {h} (hh:h∈besselH) (hN:IsUnit N:=by simp):∃ u,h = toBesselH 𝔰 N u
lemma exists_besselU_mul_toBesselH [TraceOne A] [IsHermUnit (𝔰.middleGram N).splitGram] {s} (h:s∈besselS) (hN:IsUnit N:=by simp) : ∃ u∈besselU,∃ g,s=u*toBesselH 𝔰 N g
lemma continuous_unitriMatrix : Continuous (@unitriMatrix j)
-- ... (+37 more declarations in src/Lib/DiscreteSeries/Bessel/UnipotentCoords.lean)
```

### `Lib.DiscreteSeries.Bruhat.BigCell`
- **Imports (4):** `Lib.DiscreteSeries.Bruhat.EichlerMaps`, `Lib.DiscreteSeries.Bruhat.FloorGroups`, `Lib.General.Measure.HaarModulus`, `Lib.General.Measure.SubgroupIntegral`
- **Declarations:** `93` theorems/lemmas, `25` definitions/structures
```lean
class TraceOne A [CommRing A] [StarRing A]
class Place extends IsTopologicalRing A,ContinuousStar A,LocallyCompactSpace A,PolishSpace A, BorelSpace A,(@volume A _).IsAddHaarMeasure,TraceOne A
abbrev skewPart (x:A):skewAdjoint A
abbrev planeSumGram
lemma measurableEmbedding_units_val:MeasurableEmbedding (@val A _)
private lemma b8:Measurable (@inverse A _)
lemma lintegral_eq_mul_lintegral_map {f c g} (h : ζ.map f=c⁻¹•ζ) (n:c≠0∧c≠∞):lintegral ζ g=c*lintegral (ζ.map f) g
lemma lintegral_congr_of_ae_imp {p:Z→ _} {f g} (h:∀ᵐ x ∂ζ,p x) (k:∀ x,p x→ f x=g x):lintegral ζ f=lintegral ζ g
-- ... (+110 more declarations in src/Lib/DiscreteSeries/Bruhat/BigCell.lean)
```

### `Lib.DiscreteSeries.Bruhat.ComplexFloorMeasure`
- **Imports (1):** `Lib.DiscreteSeries.Bessel.RealMeasures`
- **Declarations:** `11` theorems/lemmas, `5` definitions/structures
```lean
def complexBasis:HyperbolicBasis {i // i≠𝔰.k₀} (𝔰.middleGram (1:ℂ)) 0
def cellChart : 𝔰.G₁
def cellDensity
abbrev cellLaw l
lemma eum ω {v : κ→ ℂ} (h:star ω ⬝ᵥ ω = star v ⬝ᵥ v):∃ u:U 1,u.1.1 *ᵥ ω = v
lemma measurePreserving_normSq_sphereDensity [Nonempty κ]:MeasurePreserving (fun ω : κ→ ℂ↦‖star ω ⬝ᵥ ω‖) volume ((volume.restrict (Ioi 0)).withDensity fun r↦.ofReal (sphereDensity (card κ) r / 2))
lemma cellChart_mem:cellChart 𝔰 l c∈GT l
lemma embedH_mem_floorGroup k : @embedH 𝔰 k∈GT 𝔰.ϱ
-- ... (+8 more declarations in src/Lib/DiscreteSeries/Bruhat/ComplexFloorMeasure.lean)
```

### `Lib.DiscreteSeries.Bruhat.EichlerMaps`
- **Imports (1):** `Lib.Adelic.Witt.FrameAction`
- **Declarations:** `6` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def eichlerMap
lemma eichlerMap_mulVec v:eichlerMap J x u ς *ᵥ v=v+(star u ⬝ᵥ J *ᵥ v)•x - (star x ⬝ᵥ J *ᵥ v)•(u + ς•x)
lemma exists_unitary_eq_eichlerMap:Jᴴ = J→ star x ⬝ᵥ J *ᵥ x=0→ star u ⬝ᵥ J *ᵥ x=0→ ς + star ς = star u ⬝ᵥ J *ᵥ u→ ∃ e:U J,e=eichlerMap J x u ς
lemma Filling.leadingMinor_frameGram_besselU_mul {u u'} (hu:u∈besselU) (hu':u'∈besselU) l:leadingMinor (T.frameGram (u⁻¹ * γ * u').1) l=leadingMinor (T.frameGram γ) l
lemma Filling.frameGram_eq_frameImage γ : T.frameGram γ = (@frameImage A 𝔰 1)ᴴ * (T.splitGram*frameImage γ)
lemma Filling.frameGram_inv [h:IsHermUnit T.splitGram]:T.frameGram ↑γ⁻¹=(T.frameGram γ)ᴴ
lemma exists_mulVec_eq_single_det Z : ∃ y,Z *ᵥ y=Pi.single 𝔰.top (Z.det : A)∧y 𝔰.top=leadingMinor Z 𝔰.top.castSucc
```

### `Lib.DiscreteSeries.Bruhat.FloorGroups`
- **Imports (1):** `Lib.Adelic.Witt.FrameAction`
- **Declarations:** `47` theorems/lemmas, `10` definitions/structures
```lean
def floorOf : 𝔰.BesselIndex→ ℕ | inl a | eStar a => a | inr (inl (inl _)) => 𝔰.n | _ => 𝔰.ϱ
def oppositeIndex : 𝔰.BesselIndex→ 𝔰.BesselIndex | inl a => eStar a | eStar a => inl a | i => i
def orbitPoint b (g:T.G)
def weylOn (P:ℕ→ Prop) (p:ℕ→ A):T.G
lemma floorOf_level_cases:∀ i : 𝔰.BesselIndex,(floorOf i=level i∨level i+floorOf i=2 * 𝔰.ϱ)∧floorOf i < 𝔰.ϱ∨level i = 𝔰.ϱ∧𝔰.ϱ≤ floorOf i∧floorOf i≤ 𝔰.n
lemma oppositeIndex_spec:∀ i : 𝔰.BesselIndex,oppositeIndex (oppositeIndex i)=i∧floorOf (oppositeIndex i)=floorOf i∧level (oppositeIndex i)+level i=2 * 𝔰.ϱ
lemma splitGram_eq_ite_oppositeIndex:∀ i j,floorOf i < 𝔰.ϱ∨floorOf j < 𝔰.ϱ→ T.splitGram i j=ite (oppositeIndex i=j) 1 0
lemma inverse_star_unit (u:Aˣ):(star ↑u)⁻¹ʳ = star u⁻¹.1
-- ... (+49 more declarations in src/Lib/DiscreteSeries/Bruhat/FloorGroups.lean)
```

### `Lib.DiscreteSeries.Character.FormalDegree`
- **Imports (1):** `Lib.GLn.SchurModule.SchurOrthogonality`
- **Declarations:** `33` theorems/lemmas, `12` definitions/structures
```lean
def tE (x : n → Circle) : ℂ[n → ℤ] →ₐ[ℂ] ℂ
def oppositePairs
def alternant : ℂ[n → ℤ]
def WA (t : (n → ℤ) → ℂ)
lemma rLM o (h : ∀ a b, l b < l a → o b < o a := by simp_all) : (.ofAdd (l.lC r), l.rP r) ∈ lM o
lemma tRN {x} : Injective x → tE x (l.rP r) ≠ 0
lemma aAp γ : (alternant ε ν).1 γ = ∑ w : Perm n, ite (ε ∘ w = ε ∧ ν ∘ w = γ) ↑w.sign 0
lemma tAl x : tE x (alternant ε ν) = det (of fun a b ↦ ite (ε a = ε b) ((x a).1 ^ ν b) 0)
-- ... (+37 more declarations in src/Lib/DiscreteSeries/Character/FormalDegree.lean)
```

### `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`
- **Imports (1):** `Lib.DiscreteSeries.Bessel.UnipotentCoords`
- **Declarations:** `10` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def convolve {G E} [Group G] [MeasureSpace G] [NormedAddCommGroup E] [NormedSpace ℂ E] (F:G→ E) (x:G→ ℂ) y
structure IsBesselFunction (F : 𝔰.G₁→ EuclideanSpace ℂ I) extends IsBoundedMeasurable F
noncomputable def besselValueRep
lemma lintegral_enorm_sq (t:MemLp F ∞ ν):∫⁻ y, ‖F y‖ₑ ^ 2 ∂ν = .ofReal (∫ y, ‖F y‖ ^ 2 ∂ν)
lemma IsIdempotentKernel.integral_inv_mul_translate [(@volume G _).IsMulRightInvariant] [LocallyCompactSpace G] [PolishSpace G] (K:IsIdempotentKernel ψ) g y:∫ a, ψ a⁻¹ * ψ (g*(a*y)) = ψ g / ψ 1 * ψ y
lemma cSt (K:IsIdempotentKernel ψ) (ex:convolve ψ x=x):convolve (⟪x ·⁻¹,1⟫_ℂ) ψ = (⟪x ·⁻¹,1⟫_ℂ)
lemma integrable_convolve (hx:Integrable x) (j:Integrable z):Integrable (convolve x z)
lemma continuous_convolve:Continuous (convolve F x)
-- ... (+5 more declarations in src/Lib/DiscreteSeries/CuspKernel/BesselSchurBound.lean)
```

### `Lib.DiscreteSeries.CuspKernel.CircleMean`
- **Imports (1):** `Lib.General.Analysis.ZpowSum`
- **Declarations:** `13` theorems/lemmas, `2` definitions/structures
```lean
structure IsBoundedMeasurable (F:Z→ X)
structure IsIdempotentKernel (e:G→ ℂ)
lemma IsBoundedMeasurable.of [TopologicalSpace Z] [BorelSpace Z] [SecondCountableTopology Z] (h:∃ C,∀ y, ‖F y‖≤ C) (c:Continuous F:=by fun_prop):IsBoundedMeasurable F
lemma IsBoundedMeasurable.comp (h:IsBoundedMeasurable F) (j:W→ Z) (m:Measurable j:=by fun_prop):IsBoundedMeasurable (F <| j ·)
lemma IsBoundedMeasurable.memLp_top (h:IsBoundedMeasurable F):MemLp F ∞ μ
lemma IsBoundedMeasurable.integrable_mul_comp {F:Z→ ℂ} (h:IsBoundedMeasurable F) {c} (i:Integrable c ν) j (m:Measurable j:=by fun_prop):Integrable (fun a↦c a*F (j a)) ν
lemma sq_lintegral_le {f g h} (hf:AEMeasurable f μ) (hg:AEMeasurable g μ) (e:∀ x,h x^2≤ f x*g x):lintegral μ h^2≤ lintegral μ f*lintegral μ g
lemma MeasureTheory.MeasurePreserving.fubini {Y} [MeasurableSpace Y] [NormedSpace ℝ X] {ρ T f} (m:MeasurePreserving T (ν.prod μ) ρ) (h:Integrable f ρ):Integrable (f∘T) (ν.prod μ)∧∫ k,∫ g,f (T (k,g):Y) ∂μ ∂ν = (integral ρ f:X)
-- ... (+7 more declarations in src/Lib/DiscreteSeries/CuspKernel/CircleMean.lean)
```

### `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality`
- **Imports (4):** `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance`, `Lib.DiscreteSeries.Haar.RegularRepL2`, `Lib.DiscreteSeries.Rigidity.AnalyticVectors`, `Lib.General.LinearAlgebra.SmoothMatrices`
- **Declarations:** `46` theorems/lemmas, `10` definitions/structures
```lean
noncomputable abbrev lowerMask
noncomputable def lowerLiePart (c:ℂ := 2⁻¹)
noncomputable def HCParam.dsCoeffSmooth:SmoothU ε ℂ
abbrev Bumps:Submodule ℂ (SmoothU ε ℂ)
lemma lowerLiePart_mem_unitaryLie c Z:lowerLiePart ε ε' o c Z∈unitaryLie (signMatrix ε)
lemma exists_borel_chart (L:_→L[ℝ] _) {E} (hE:HasStrictFDerivAt E (.id ℝ _) 0) (m:∀ Z,E (L Z)∈blockDiagAlg ε∧lowerMask ε o (L Z)=lowerMask ε o Z) (z:E 0=1:=by simp):∃ ψ,(HasFDerivAt ψ (.id ℝ _) 1∧ψ 1=0) ∧∀ᶠ y in 𝓝 1,y∈blockDiagAlg ε→ letI a
lemma hFR {E} [NormedAddCommGroup E] [NormedSpace ℂ E] f (D:E→ E→L[ℂ] X) (hD:Continuous D) (h:∀ Y t,HasDerivAt (fun t:ℝ↦f (t•Y)) (D (t•Y) Y) t):HasFDerivAt f (D 0) 0
lemma continuous_weightMinors {X w} [TopologicalSpace X] {f:X→ Matrix n n ℂ} (hf:Continuous f) (h:∀ a,(f a).det≠0):Continuous (weightMinors w <| f ·)
-- ... (+48 more declarations in src/Lib/DiscreteSeries/CuspKernel/SchurOrthogonality.lean)
```

### `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance`
- **Imports (2):** `Lib.DiscreteSeries.Holomorphic.MinorEquivariance`, `Lib.DiscreteSeries.Rigidity.CasimirBound`
- **Declarations:** `10` theorems/lemmas, `0` definitions/structures
```lean
lemma twoRho_lt_twoRho {l} {a b:n} (o:l a < l b):twoRho l ⊤ a < twoRho l ⊤ b
lemma aMI (h:s.det≠0):AnalyticAt ℂ (·⁻¹) s
lemma fBE {f o w D i j} (hf:HasFDerivAt (𝕜 := ℂ) f D s) (hY:o j≤ o i) (m : ε i = ε j) (c:_→ _) (h:∀ᶠ x in nhds s,∀ b∈blockDiagAlg ε,IsBorelMatrix (-o) b→ x=c b→ f x=diagChar w b*f s) (e:∀ t:ℂ,s+t•v=c (1+t•single i j 1):=by simp [mul_add,add_mul, -smul_single]) : D v=ite (i=j) (w i:ℂ) 0*f s
lemma iAF (l:HCParam ε) {a} (h:AnalyticAt ℂ a g.1.1) (e:a g=blockDiagPart ε g):IsAnalyticFamily (fun x (k:maxCompactU ε)↦weightMinors l.lowestKType (a x*k)*conj (weightMinors l.lowestKType k) / weightMinors (-paramAddRho l) (k.1.1.1ᴴ * ((a x)⁻¹*x)*k)) g
lemma HCParam.aDC:AnalyticAt ℂ l.dsCoeff g
lemma HCParam.HasGap.paramAddRho_lt_iff {i j}:paramAddRho l i < paramAddRho l j↔l i < l j
-- ... (+4 more declarations in src/Lib/DiscreteSeries/FlenstedJensen/FlenstedJensenInvariance.lean)
```

### `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Imports (2):** `Lib.DiscreteSeries.Haar.UnitaryNorm`, `Lib.General.LinearAlgebra.PartialDerivComm`
- **Declarations:** `32` theorems/lemmas, `55` definitions/structures
```lean
abbrev DifferentiableAtU
noncomputable def logDerivU
noncomputable def circleScalar (t:ℝ):U J
def cayleyDenom
lemma det_mulLeft_mulRight_real {m} [Fintype m] P Q:(mulRightLinearMap m ℝ Q∘ₗ mulLeftLinearMap n ℝ P).det = ‖det P‖ ^ (2*card n) * ‖(det Q:ℂ)‖ ^ (2*card m)
lemma exists_U_coe_eq:xᴴ * J*x=J→ ∃ g:U J,g=x
lemma isClosedEmbedding_U:IsClosedEmbedding (·.1.1:U J→ _)
lemma continuous_U_iff_matrix {X} [TopologicalSpace X] {f:X→ U J}:Continuous f↔Continuous (f · |>.1.1)
-- ... (+79 more declarations in src/Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean)
```

### `Lib.DiscreteSeries.FlenstedJensen.TailBounds`
- **Imports (1):** `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality`
- **Declarations:** `4` theorems/lemmas, `0` definitions/structures
```lean
lemma norm_dsCoeff_sub_le : ‖l.dsCoeff (x*g :) - l.dsCoeff x‖≤ 100*(card n+L+1)^5 * ‖g.1.1 - 1‖
lemma half_le_norm_dsCoeff {β : ℝ} (b:card n+L+1≤ β) {g:USign ε} (h : ‖g.1.1 - 1‖≤ (200 * β ^ 5)⁻¹):2⁻¹≤ ‖l.dsCoeff g‖
lemma measure_ball_le_integral_dsCoeff {S} [Group.{0} S] [MeasurableSpace S] [MeasurableMul S] (ν : Measure S) [ν.IsMulRightInvariant] (j:S→* USign ε) (i:Integrable (‖l.dsCoeff <| j ·‖ ^ 2) ν) r (hr:r≥ 1) : ν {s | ‖(j s).1.1‖≤ r}≤ .ofReal ((2000*(card n+L+1)^6*r^2)^(2*card n^2)) * .ofReal (∫ s,4 * ‖l.dsCoeff (j s)‖ ^ 2 ∂ν)
lemma integral_tail_le c (hc:8*card n^2 < c):let f (g:USign ε)
```

### `Lib.DiscreteSeries.Haar.HaarMass`
- **Imports (2):** `Lib.Adelic.QuotientMeasure.Unimodular`, `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Declarations:** `26` theorems/lemmas, `7` definitions/structures
```lean
def SmoothMat:Submodule ℂ (Matrix n n ℂ→ E)
abbrev SmoothU
def GlModule.onRange {N} [AddCommGroup N] [Module ℂ N] (ι : M→ₗ[ℂ] N) (h:∀ X x, ι x=0→ ι (ρ X x)=0):{σ : GlModule n _ // ∀ X x, σ X (ι.rangeRestrict x) = ι.rangeRestrict (ρ X x)}
def unitaryLiePart:unitaryLie (signMatrix ε)
lemma integral_orbitMeasure_iwasawa (j:∀ a,i a∈N→ a=1) {D} [Countable D] {δ : D→ M} (hd:Injective δ) α [SFinite α] (hα : ∀ f,Measurable f→ ∫⁻ m,f m ∂ν = ∫⁻ m,∑' d,f (δ d*m) ∂α) (hΔ : ∀ d,i (δ d)∈Γ) (hΓ : ∀ g∈Γ,∃ d,g*i (δ d)∈N) [DiscreteTopology Γ] (hv:(Γ.subgroupOf N).Cocpt):∃ c≠(0:ℝ),∀ F:G→ ℂ,Measurable F→ N.FixesLeft F→ Γ.FixesLeft F...
lemma exists_integral_quotMeasure_push [μ.IsMulRightInvariant] [ν.IsMulRightInvariant] {π : H→* G} (hπ : Continuous π) (hs:Surjective π) (hΛ : Λ≤ Γ.comap π):∃ c:ℝ,∀ F,Measurable F→ Γ.FixesLeft F→ ∫ r,F (π r) ∂Λ.qms ν = (c•(Γ.qms μ)[F]:V)
lemma integral_quotMeasure_stages {Z} [MeasurableSpace Z] {m μ} [@SFinite Z _ m] (T:Z→ G) {i:H→* G} (hi:Injective i) (h:MeasurePreserving (fun p↦i p.2*T p.1) (m.prod ν) μ) (hΓ : Λ.map i = Γ) {F:G→ V} (hF:Measurable F) (hi' : Γ.FixesLeft F) (hI:Integrable F (Γ.qms μ)):let f x
lemma exists_integral_stages_eq_mul {L} [Group L] [TopologicalSpace L] [IsTopologicalGroup L] [PolishSpace L] [LocallyCompactSpace L] [MeasurableSpace L] [BorelSpace L] κ [IsHaarMeasure κ] [κ.IsMulRightInvariant] [ν.IsMulRightInvariant] (i:L×H→* G) (hi:IsClosedEmbedding i) {g₀} (ρ : _→ ℂ) (h₀:∀ g,0≤ (ρ g).re) (h₁:∀ᶠ g in 𝓝 g₀,(ρ g).re≠...
-- ... (+25 more declarations in src/Lib/DiscreteSeries/Haar/HaarMass.lean)
```

### `Lib.DiscreteSeries.Haar.RegularRepL2`
- **Imports (1):** `Lib.DiscreteSeries.Haar.HaarMass`
- **Declarations:** `8` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def rightRegularL2 {n} [Fintype n] {ε : n→ _}:USign ε→* (USign ε→₂[volume] ℂ)→L[ℂ] USign ε→₂[volume] ℂ
lemma IsProperMap.monoidHom_id:IsProperMap (MonoidHom.id (U J))
lemma isCompact_U_norm_le T:IsCompact {y:U J | ‖y.1.1‖≤ T}
lemma measure_sublevel_ne_zero [TopologicalSpace S] [ν.IsOpenPosMeasure] {f:S→ ℝ} {r} (h:f 1 < r:=by simp) (c:Continuous f:=by fun_prop) : ν {s | f s≤ r}≠0
lemma measure_ball_le_covering y {D R K} (h:1≤ D) (hR:1≤ R) (hK:3*D*R^2≤ K) : ν {s | ‖(j s*y).1.1‖≤ R}≤ .ofReal (K^(2*card n^2)) * ν {s | ‖(j s).1.1 - 1‖≤ D⁻¹}
lemma measure_ball_ne_top_of_isProperMap (hj:IsProperMap j) R : ν {s | ‖(j s).1.1 - 1‖≤ R}≠⊤
lemma integral_decay_le y:letI f s
-- ... (+2 more declarations in src/Lib/DiscreteSeries/Haar/RegularRepL2.lean)
```

### `Lib.DiscreteSeries.Haar.UnitaryNorm`
- **Imports (1):** `Lib.General.LinearAlgebra.HuaIntegral`
- **Declarations:** `6` theorems/lemmas, `3` definitions/structures
```lean
class IsHermInvolution {n} [Fintype n] (J:Matrix n n ℂ)
noncomputable def skewOfReal:Matrix n n ℝ→ₗ[ℝ] Matrix n n ℂ
noncomputable def skewCoords:Matrix n n ℂ→ₗ[ℝ] Matrix n n ℝ
lemma IsHermInvolution.det_ne_zero (J:Matrix n n ℂ) [IsHermInvolution J]:J.det≠0
lemma IsHermInvolution.isUnit:IsUnit J
lemma IsHermInvolution.mem_unitary:J∈_root_.unitary _
lemma U.norm_det : ‖g.1.1.det‖ = 1
lemma U.norm_inv : ‖g⁻¹.1.1‖ = ‖g.1.1‖
-- ... (+1 more declarations in src/Lib/DiscreteSeries/Haar/UnitaryNorm.lean)
```

### `Lib.DiscreteSeries.Holomorphic.MinorEquivariance`
- **Imports (1):** `Lib.General.LinearAlgebra.ExpSurjective`
- **Declarations:** `4` theorems/lemmas, `0` definitions/structures
```lean
lemma IsHolOfWeight.sum {ι T} {f : ι→ _} (c : ι→ ℂ) (h:∀ i,IsHolOfWeight ε o u (f i)):IsHolOfWeight ε o u (∑ i∈T,c i*f i ·)
lemma IsHolOfWeight.mul {v F G} (ho:o.Injective):IsHolOfWeight ε o u F→ IsHolOfWeight ε o v G→ IsHolOfWeight ε o (u+v) (F*G)
lemma IsKDominant.weightMinors_mul_borel (h:IsBorelMatrix o b):weightMinors w (x*b)=weightMinors w x*diagChar w b
lemma IsKDominant.weightMinors_oppBorel_mul (h:IsBorelMatrix (-o) b):weightMinors w (b*x)=diagChar w b*weightMinors w x
```

### `Lib.DiscreteSeries.Holomorphic.NearMaximum`
- **Imports (1):** `Lib.Weil.Lift.Staircase`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_near_max {E n} [Field E] [CMType E] [Fintype n] {s:n→ _} [Nonempty n] {V:Space E n s} {o u F} (B c) {ς : 𝓞 E} (ho:IsPosFirstOrder s o) (hu:∀ w,HasHolGap s (u w) 1) (hu':∀ w i, |↑(u w i)|≤ B) (h2:2≤ B) (c1:1≤ c) (hς : star ς = -ς) (hc:∀ w,(Φ w ς.val).im∈Set.Ioc 0 c) (hF:F∈rapidOfLevel V ς) (hH:IsAdelicHol o u F) (h0:F≠0):∃ ...
```

### `Lib.DiscreteSeries.Rigidity.AnalyticVectors`
- **Imports (2):** `Lib.DiscreteSeries.Rigidity.CasimirBound`, `Lib.General.LinearAlgebra.ExpSurjective`
- **Declarations:** `9` theorems/lemmas, `1` definitions/structures
```lean
def KInv
lemma KInv.mul_E (h:IsUnitaryCasimirGe l ρ):KInv ε ρ J→ KInv ε ρ fun (p,q,i)↦J i * ρ.E q p
lemma KInv.sICK (h:IsUnitaryCasimirGe l ρ):KInv ε ρ J→ ∀ u v,∑ i, ⟪J i u,J i (ρ.casimirK ε v)⟫_ℂ = ∑ i,∑ c,∑ d with ε c = ε d, ⟪J i (ρ.E d c u),J i (ρ.E d c v)⟫_ℂ
lemma HCParam.IsKHighest.cKBH {J:I→ End ℂ H} (hx:l.IsKHighest ρ ν x) (h:IsUnitaryCasimirGe l ρ) [hg:l.HasGap A] (α β : ℝ) {U} (hs:U≤ ρ.filtration ε x s) [Module.Finite ℂ U] (hU:∀ a b, ε a = ε b→ U∈(ρ.E a b).invtSubmodule) (hJ:KInv ε ρ J) (hy:y∈U) (H:∀ w,(∃ z∈U,l.IsKHighest ρ (wWt ν w) z∧⟪ρ.word w x,z⟫_ℂ≠0)→ w.length≤ s→ β≤ α * l.casimi...
lemma HCParam.IsKHighest.norm_apply_le_of_mem_filtration {L:ℕ} (hx:l.IsKHighest ρ ν x) (h:IsUnitaryCasimirGe l ρ) [hg:l.HasGap A] (hR:∀ a, |ν a|≤ L) (hy:y∈ρ.filtration ε x s) X : ρ X y∈ρ.filtration ε x (s+1)∧‖ρ X y‖≤ (card n+1)^4*(L+1+s) * ‖X‖ * ‖y‖
lemma mem_orthogonal_filtration_of_casimirK {n} [Fintype n] {H} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {ε A} {l:HCParam ε} {ρ : GlModule n H} {x θ} (s:ℕ) [hg:l.HasLargeGap A] (h:IsUnitaryCasimirGe l ρ) (hx:l.IsKHighest ρ l.lowestKType x) a (ha : ρ.casimirK ε a=ofReal θ•a) (hs : θ - l.casimirKValue l.lowestKType≤ s) (h0:a∈(ρ.fil...
lemma HCParam.IsKHighest.coeffMap_eq_zero [InnerProductSpace ℂ H] {ρ ν} {x:H} {D h} [l.HasGap h] (hx:l.IsKHighest ρ ν x) (i:IsUnitaryCasimirGe l ρ) {c:USign ε→ _→ₗ[ℂ] ℂ} (hd : ρ.IsCoeffMap c) (hb:∀ g v, ‖c g v‖≤ D * ‖v‖) (hy:∀ s,∀ v∈ρ.filtration ε x s,c 1 v=0) g:c g x=0
-- ... (+3 more declarations in src/Lib/DiscreteSeries/Rigidity/AnalyticVectors.lean)
```

### `Lib.DiscreteSeries.Rigidity.CasimirBound`
- **Imports (2):** `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`, `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Declarations:** `31` theorems/lemmas, `7` definitions/structures
```lean
def IsUnitaryCasimirGe (ρ : GlModule n H)
def HCParam.casimirKValue
def adTwist (g:GL n ℂ)
def word w
lemma mSMS c d : ρ (single a b 1*single c d 1)=ite (b=c) (ρ.E a d) 0
lemma apply_eq_sum X : ρ X=∑ a,∑ b,X a b•ρ.E a b
lemma aaB X Y : ρ X (ρ Y x) = ρ Y (ρ X x) + ρ (X*Y - Y*X) x
lemma cES (f:_→ _→ ℂ) {D} : ε a = ε b→ Commute (ρ.E a b) D→ Commute (ρ.E a b) (∑ c,∑ d,f (ε c) (ε d)•(ρ.E c d*D * ρ.E d c))
-- ... (+30 more declarations in src/Lib/DiscreteSeries/Rigidity/CasimirBound.lean)
```

### `Lib.DiscreteSeries.Rigidity.KernelFixes`
- **Imports (1):** `Lib.DiscreteSeries.CuspKernel.SchurOrthogonality`
- **Declarations:** `13` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def integratedRep
lemma continuous_dsKernel:Continuous l.dsKernel
lemma conj_dsKernel_neg {h} (hg:l.HasGap h) x:conj ((-l).dsKernel x)=l.dsKernel x
lemma rIP [NeZero ν] {f} (i:Integrable f ν) (h:∀ w,0 < re (f w)):0 < (integral ν f).re
lemma HCParam.IsKHighest.integral_conj_weightMinors_smul {h} {ν : HCParam ε} (hx:l.IsKHighest ρ ν v) [hg:l.HasGap h] (hν : IsKDominant ε (-l) ν) (φ : _→L[ℂ] ℂ):∫ k,conj (weightMinors ν k) * φ (π k (ι v)) ∂haarK ε = ν.kTypeNormSq * φ (ι v)
lemma integrable_smul_rep x:Integrable fun g↦f g•π g x
lemma HCParam.HasLargeGap.isIdempotentKernel_dsKernel : IsIdempotentKernel l.dsKernel
-- ... (+7 more declarations in src/Lib/DiscreteSeries/Rigidity/KernelFixes.lean)
```

### `Lib.DiscreteSeries.Theta.JointHarmonicExists`
- **Imports (3):** `Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance`, `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.GLn.SchurModule.Nabla`
- **Declarations:** `23` theorems/lemmas, `3` definitions/structures
```lean
def pDeg (j:ℤ)
abbrev pInD j G
structure IsLayering
lemma IsMatch.swap:IsMatch T l l'→ IsMatch T.swap l' l
lemma IsJointHarmonic.swap (h:IsJointHarmonic T l l' P):IsJointHarmonic T.swap l' l P
lemma oEpS (q : ε a = ε b):T.oscRows.E a b P=T.polR P a b 1 - T.polR P b a (-1)+ite (a=b) (T.vacuumWeight (ε a):ℂ) 0•P
lemma inner_X_mul : ⟪X b*P,Q⟫_ℂ = ⟪P,pderiv b Q⟫_ℂ∧⟪P,X b*Q⟫_ℂ = ⟪pderiv b P,Q⟫_ℂ
lemma gMP:P∈pDeg j→ j + η a≤ i + η b→ glOp η a b P∈pDeg i
-- ... (+18 more declarations in src/Lib/DiscreteSeries/Theta/JointHarmonicExists.lean)
```

### `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence`
- **Imports (3):** `Lib.DiscreteSeries.Rigidity.KernelFixes`, `Lib.DiscreteSeries.Theta.JointHarmonicExists`, `Lib.Weil.Fock.OscillatorPair`
- **Declarations:** `5` theorems/lemmas, `0` definitions/structures
```lean
lemma swap:OscillatorPair T.swap π' π
lemma re_inner_integratedRep_pos:0 < (realInner Φ (integratedRep π l.dsKernel Φ)).re
lemma iDA:IsDerivedAction π' ((integratedRep π l.dsKernel).1∘ₗ polyVector η) T.swap.oscRows
lemma integratedRep_fix {f:_→ ℂ} (hf:Integrable fun g↦f g * ‖g.1.1‖ ^ card I) (hr:∀ g,∫ y,f y*l'.dsKernel (y⁻¹*g)=l'.dsKernel g):letI v
lemma exists_bump_integratedRep_eq P:∃ α : Bumps ε',integratedRep π l.dsKernel (polyVector η P)=integratedRep π' (α.1.1 ·⁻¹) (integratedRep π l.dsKernel Φ)
```

### `Lib.DiscreteSeries.Theta.OscillatorDefs`
- **Imports (1):** `Lib.DiscreteSeries.FlenstedJensen.RepresentationDefs`
- **Declarations:** `3` theorems/lemmas, `18` definitions/structures
```lean
def pairSign i
structure FockDualPair (ε : R→ ℤˣ) (ε':C→ ℤˣ) ι
abbrev FockDualPair.std γ γ'
abbrev swap:FockDualPair ε' ε ι
lemma canonical_commutation η (a b:R) P:raiseOp η a (raiseOp η b P)=raiseOp η b (raiseOp η a P)∧lowerOp η a (lowerOp η b P)=lowerOp η b (lowerOp η a P)∧lowerOp η a (raiseOp η b P)=raiseOp η b (lowerOp η a P)+ite (a=b) P 0
lemma sw2:T.swap.swap=T
lemma swap_oscRows_E a b:T.swap.oscRows.E a b=(ite (ε' a = ε' b) 1 T.σ : ℂ)•-∑ r,lowerOp T.η (T.varEquiv (r,a))*raiseOp T.η (T.varEquiv (r,b))+ite (a=b) ↑T.γ' 0
-- ... (+14 more declarations in src/Lib/DiscreteSeries/Theta/OscillatorDefs.lean)
```

## Lib.GLn

### `Lib.GLn.Branching.BranchingVector`
- **Imports (4):** `Lib.Adelic.Witt.FrameAction`, `Lib.GLn.SchurModule.RationalRep`, `Lib.General.LinearAlgebra.ExpSurjective`, `Lib.General.LinearAlgebra.SubmersionZero`
- **Declarations:** `57` theorems/lemmas, `6` definitions/structures
```lean
def squarePart τ
noncomputable def blockScalar τ
noncomputable def weylNormSq
noncomputable def nRO (i:∀ _,_) τ
lemma tableau_col_injective τ h j:((i τ).1 h j).Injective
lemma sum_tableauWeight τ : ∑ a,tableauWeight i τ a=∑ h∈range (rankAt n τ),h * κ τ h
lemma sum_tableauWeight_le τ A:A.sum (tableauWeight i τ ·)≤ (range #A).sum (diagramWeight (rankAt n) κ ⟨τ,·⟩)∧(∑ x∈range #A,(diagramWeight (rankAt n) κ) (τ,x)≤ A.sum (tableauWeight i τ ·)→ ∀ h j s,h.1≤ #A→ (i τ).1 h j s∈A)
lemma PolyRep.eRS z y f:eval y (@rowSubst Φ R _ n n' _ z f)=eval (fun x↦∑ a,z _ x.1.2 a*y (⟨_,a⟩,x.2)) f
-- ... (+55 more declarations in src/Lib/GLn/Branching/BranchingVector.lean)
```

### `Lib.GLn.Dual.DualWeights`
- **Imports (2):** `Lib.Cohomology.Etale.TestRings`, `Lib.Weil.CompactLift.RallisFormula`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_dual_pairing_of_isHCParam {E n} [Field E] [CMType E] [Fintype n] {κ κ':InfinitePlace E→ _} {e e' l} [Nonempty n] (h:IsHCParam κ e l) (h':IsHCParam κ' e' (-l)):∃ A:Matrix _ _ ℤ,(∀ R [Field R] [CharZero R] g v' (v:_→ R),weylRep _ e' g *ᵥ v' ⬝ᵥ A.map (↑) *ᵥ weylRep κ e g *ᵥ v=v' ⬝ᵥ A.map (↑) *ᵥ v)∧(∀ s (η : AlgForm n κ' e') x...
```

### `Lib.GLn.SchurModule.Nabla`
- **Imports (1):** `Lib.General.Algebra.ZerosCostDegree`
- **Declarations:** `16` theorems/lemmas, `0` definitions/structures
```lean
lemma mem_nabla : f∈nabla R c l↔∀ S [CommRing S] [Algebra R S] b y,aeval (borelMul c b y) f=(l.prod fun p k↦(b (p.1,p.2,p.2) : S)^k)*aeval y f
lemma minor_mem_nabla {h τ} {I:Fin h→ m} (hI:∀ s,c (I s) = τ):minor R I∈nabla R c (∑ i∈range h, .single (τ,i) 1)
lemma rowSubst_mem_nabla {f} (h:f∈nabla R fst l):rowSubst z f∈nabla R fst l
lemma rowSubst_rowSubst z' f:rowSubst z (rowSubst (n':=n'') z' f)=rowSubst (fun τ↦z' τ * z τ) f
lemma rowSubst_one (f:MatrixPoly (Sigma n) R):rowSubst (fun _↦1) f=f
lemma fPC:fockPairing R p q=fockPairing R q p
-- ... (+10 more declarations in src/Lib/GLn/SchurModule/Nabla.lean)
```

### `Lib.GLn.SchurModule.RationalRep`
- **Imports (1):** `Lib.GLn.SchurModule.Nabla`
- **Declarations:** `39` theorems/lemmas, `8` definitions/structures
```lean
def columnOrder:MonomialOrder ℕ
abbrev HasLeadingTerm F γ (G:R)
def rExp:MatrixPoly m R≃ₐ[R] MvPolynomial ℕ (MatrixPoly {a // a≠x} R)
def iLac
lemma cOLt i δ : (∀ j > i, γ j = δ j)→ γ i < δ i→ γ ≺[columnOrder] δ
lemma HasLeadingTerm.mul {F F' γ' a'}:HasLeadingTerm F γ a→ HasLeadingTerm F' γ' a'→ HasLeadingTerm (F*F') (γ + γ') (a*a')
lemma HasLeadingTerm.of_monomial:HasLeadingTerm (monomial γ a) γ a
lemma HasLeadingTerm.prod (h:∀ i,HasLeadingTerm (F i) (δ i) (G i:R)):HasLeadingTerm (t.prod F) (t.sum δ) (t.prod G)
-- ... (+39 more declarations in src/Lib/GLn/SchurModule/RationalRep.lean)
```

### `Lib.GLn.SchurModule.SchurOrthogonality`
- **Imports (3):** `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence`, `Lib.GLn.SchurModule.WeightRepBasic`, `Lib.Weil.Construction.DataProduct`
- **Declarations:** `11` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def algFormCoeff (s:n→ _) (L:(WeylIndex n κ→ ℂ)→ₗ[ℂ] ℂ):AlgForm (E:=E) n κ e→ₗ[ℂ] G E s→ ℂ
noncomputable abbrev ofAlgForm s
lemma continuous_schur {Φ n κ R} [Fintype Φ] [∀ τ,Fintype (n τ)] [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]:Continuous (@schur Φ R _ _ n n _ _ κ)
lemma Space.IsStd.eq_stdSpace V [IsStd V]:V=stdSpace E n
lemma Space.IsStd.std_induction {p:∀ _ V,V.IsStd→ Prop} (h:p 1 (stdSpace E n) ⟨rfl,rfl⟩) {s V} i:p s V i
lemma star_highestVector:star (highestVector κ l)=highestVector κ l
lemma conj_gramForm (ξ η : WeylIndex n κ→ ℂ):conj (gramForm ξ η)=gramForm η ξ
lemma exists_equiv_decrPosition {l} (h:l.Injective):∃ e:n≃Fin (card n),∀ a,decrPosition l a=e a∧decrPosition (-l) a=(e a).rev
-- ... (+5 more declarations in src/Lib/GLn/SchurModule/SchurOrthogonality.lean)
```

### `Lib.GLn.SchurModule.WeightRepBasic`
- **Imports (3):** `Lib.Adelic.Adeles.RationalPoints`, `Lib.Adelic.CuspForms.DeltaForms`, `Lib.ClassField.Places.UnramifiedCharacters`
- **Declarations:** `9` theorems/lemmas, `12` definitions/structures
```lean
abbrev conjWeylMatrix
def conjWeylRep:Representation ℂ (Φ→ USign s) (WeylIndex n κ→ ℂ)
def decrPosition (l:n→ ℤ) i
def highestVector:WeylIndex n κ→ ℂ
lemma gramForm_apply (ξ η : WeylIndex n κ→ ℂ):gramForm ξ η = star ξ ⬝ᵥ weylGramOver *ᵥ η
lemma nablaBasis_eq_one j:nablaBasis R n κ j=1
lemma schur_eq_one:schur κ z=1
lemma weylRep_map (f:R→+* S) (g:T→ GL n R):weylRep κ e (.map f <| g ·)=(weylRep κ e g).map f
-- ... (+13 more declarations in src/Lib/GLn/SchurModule/WeightRepBasic.lean)
```

## Lib.GaloisRep

### `Lib.GaloisRep.BaseChange.BaseChangeEigenchar`
- **Imports (3):** `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.BaseChange.ParahoricColumns`, `Lib.GaloisRep.BaseChange.WeilDataExtension`
- **Declarations:** `5` theorems/lemmas, `2` definitions/structures
```lean
def IsWeakBaseChange [Fintype n] μ {M M'} Z (f:Gf E n→ M→ ℂ) (f':Gf E' n→ M'→ ℂ)
def IsLocalMatching μ Z {G G' J} [Group G] [Group G'] a a' L L' P (F:J→ G→ ℂ) (F':J→ G'→ ℂ)
lemma tTI [Fintype n] {σ : Gal(E'/E)} (hσ : σ≠1) [IsStep (E:=E) E' μ] κ {K L} (hK:K≤ Kf _ n) (hL:L≤ K) (oL:L.IsOpen) (σL:L.comap (galoisGf σ)=L) (coh:∀ s∈K,twistedNorm (galoisGf σ) (finrank E E') s=1→ ∃ t∈K,galoisGf σ t=s⁻¹*t):∃ c≠0,∃ t:End ℂ _,(∀ g ψ,t (formTranslation _ _ g ψ)=formTranslation _ _ (galoisGf σ g) (t ψ))∧∃ h,∀ f φ,IsMat...
lemma isLocalMatching_empty:IsLocalMatching (G:=Unit) μ ∅ 1 (1:Unit→* Gf E' n') ⊤ ⊤ {()} 1 1
lemma exists_isWeakBaseChange_of_matching [Fintype n] {μ} [hμ : IsStep (E:=E) E' μ] [StablyUnram E'] {κ} f {Z G G'} [Group G] [Group G'] {a:G→* _} {a':G'→* _} {L L'} {ι J:Type} {P F F'} (hM:IsLocalMatching μ Z a a' L L' P F F') (o : ι→ J) (θ : ι→ ℂ) j₀ (h₀:j₀∈P) : let ρ
lemma iLMp (h:∀ u', .below E u'=u.below E↔u'=u) (hD:∀ x, μ (locIdele (u.below E) x)=1):IsLocalMatching (n':=n') μ {u.below E} (embedAtSplit hw) (embedAtSplit hu) proIwahori proIwahori {t:dominantTorus | StrictMono (v <| t.1 · |>.1)} (fun t↦(iwahoriDoubleCoset (localNorm E u∘t)).indicator 1) fun t↦(iwahoriDoubleCoset t.1).indicator 1
lemma exists_baseChange_isIwahoriEigen (h:∀ u', .below E u'=u.below E↔u'=u) (hD:∀ x, μ (locIdele (u.below E) x)=1) {m} [Fintype m] [StablyUnram E'] {κ f θ} (H:IsIwahoriEigen (localFormRep (stdSpace E m) κ hw) (torusChar θ) f):∃ f':(stdSpace ..).forms κ.baseChange,∃ P,IsEigenform f'.1 P∧IsWeakBaseChange μ {u.below E} f.1 f'.1∧IsIwahoriE...
```

### `Lib.GaloisRep.BaseChange.BaseChangeLevel`
- **Imports (4):** `Lib.Adelic.CuspForms.SmoothFormPairing`, `Lib.GLn.SchurModule.SchurOrthogonality`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`, `Lib.LocalGL.Iwahori.SortedExponents`
- **Declarations:** `21` theorems/lemmas, `7` definitions/structures
```lean
noncomputable def s08_v8 (H:OpenSubgroup (Gf E n))
noncomputable abbrev embedAtSplit {E:_} {n:_} [Field E] [NumberField E] [NumberField.IsCMField E] [Fintype n] {w:FinPlace E} (hw:_≠w)
noncomputable abbrev localFormRep
def IsLocalRetraction S
lemma exists_isUnitary_formTranslation:∃ B,IsUnitary (V.formTranslation κ) B
lemma finite_formTranslation_levelSpace {K:Subgroup _} (hK:K.IsOpen) (χ : K→* ℂ := 1):Module.Finite ℂ (levelSpace (V.formTranslation κ) K χ)
lemma exists_inf_trivialOn_le {H} (hH:H.IsOpen):∃ S:Finset _,(∀ w,maxCompactAt n w≤ H→ w∉S∧star w∉S)∧Kf E n ⊓ Gf.trivialOn n S≤ H
lemma hasHeckePolyAt_iff {f w} hw {P}:HasHeckePolyAt f.1 w hw P↔f∈sphericalAt (V.formTranslation κ) w∧∃ t,P=heckePoly w.q (Fintype.card n) t∧∀ j,heckeSplit (V.formTranslation κ) hw j f=t j•f
-- ... (+20 more declarations in src/Lib/GaloisRep/BaseChange/BaseChangeLevel.lean)
```

### `Lib.GaloisRep.BaseChange.BaseChangePlaces`
- **Imports (2):** `Lib.ClassField.Places.AdeleNorm`, `Lib.GaloisRep.BaseChange.OrbitClassSum`
- **Declarations:** `18` theorems/lemmas, `8` definitions/structures
```lean
class IsStep extends StablyUnram E,NumberField E',IsCMField E',IsGalois E E',Fact (Module.finrank E E').Prime
class CMOver K L [Field K] [Field L] [Algebra K L] [PlaceEmbedding K] extends CMType L
noncomputable abbrev normKer
def IsMatched w
lemma s08_z7 E {L} [Field E] [IsTotallyComplex E] [Field L] [Algebra E L] [NumberField L] (H:∀ x,∃ y,∀ φ : L→+* ℂ, φ y=star (φ x)):IsCMField L
lemma adjoinRoot_cm_presentation (hm:P.Monic) (ν : ℚ) (hν : ∀ᵉ (σ) (r∈(P.map σ).roots),r*star r=(ν : ℂ)) {ε} (hε : ε = aeval (root P : 𝔸f (AdjoinRoot P))) {j} (hj:j=algebraMap E (𝔸f E)):∃ _:IsCMField (AdjoinRoot P),root P*star (root P) = ν∧(⇑ε).Surjective∧(∀ q, ε q=0↔P.map j∣q)∧(∀ q, ε (q.map j)=AdjoinRoot.mk P q)∧∀ c q,AdjoinRoot.mk P...
lemma below_comap (u : FinPlace E') : (u.comap σ : FinPlace E').below E=u.below E
lemma bijective_pow_gal [IsGalois E E'] [h:Fact (Module.finrank E E').Prime] {σ} : σ≠1→ Function.Bijective (σ ^ ·.1:Fin (Module.finrank E E')→ Gal(E'/E))
-- ... (+18 more declarations in src/Lib/GaloisRep/BaseChange/BaseChangePlaces.lean)
```

### `Lib.GaloisRep.BaseChange.OrbitClassSum`
- **Imports (3):** `Lib.Adelic.Adeles.LocalComponents`, `Lib.Adelic.Hecke.ClassMean`, `Lib.GaloisRep.Hilbert90.UnitaryHilbert90`
- **Declarations:** `3` theorems/lemmas, `4` definitions/structures
```lean
abbrev IsRootQuotient a
def IsNormRoot
def IsMatchingPair f (φ : _→ ℂ)
def CocyclesSplit τ
lemma s08_y6 {O R n:Type} [CommRing O] [CommRing R] [Algebra O R] [StarRing O] {τ p m c} u (hO:IsProfiniteRing O) (he:IsTameAtLevel τ p 0) (hc : τ c=c) (uc:IsUnit (c - star c)) (sM:star m=m) (t:IsTameAtLevel τ p m) (hτ : ∀ x, τ (star x)=star (τ x)) [Fintype n] [StarRing R] (_:StarModule O R) (ic:IsIntegrallyClosedIn O R) {σ} hσ {v M L ...
lemma exists_isUnit_sub_star [h:NumberField.IsCMField E]:∃ z:E,IsUnit (z - star z)
lemma classSum_card_orbit G H {X} [Group G] [Group H] [MulAction G X] [TopologicalSpace G] [TopologicalSpace H] {Γ K Δ L} [HasFiniteType Γ K] [HasFiniteType Δ L] e (ι : H→* G) {f} (S:G→ Set X) (hι : Injective ι) (he:stabilizer G e = ι.range) (hΔ : Δ = Γ.comap ι) (hL:L=K.comap ι) (hf:∀ g,((S g).ncard:ℝ)=f g) (hS:∀ g y,y∈S g↔y∈orbit Γ e∧...
```

### `Lib.GaloisRep.BaseChange.ParahoricColumns`
- **Imports (1):** `Lib.LocalGL.Iwahori.HeckeCounts`
- **Declarations:** `7` theorems/lemmas, `0` definitions/structures
```lean
lemma map_mem_proIwahori_iff_of_isometry {g:GL (Fin N) F}:g.map σ∈proIwahori↔g∈proIwahori
private lemma y7 i x:v ((σ ^ i) x)=v x
lemma exists_coboundary_proIwahori (hσ : σ ^ p=1) {c} (vc:v c≤ 1) (hc:∑ i∈range p,(σ ^ i) c=1) {s:GL (Fin N) F} (hs:s∈proIwahori) (e:twistedNorm (.map σ) p s=1):∃ t∈proIwahori,s*t.map σ = t
lemma proIwahori_doubleCoset_match [CompactSpace 𝒪[F]] (hσ : σ ^ p=1) (hp:0 < p) (cont:Continuous σ) {ι : F'→+* F} (fix:∀ x, σ x=x→ x∈ι.range) (he:(v.comap ι).IsEquiv v) (hn:∀ x,v (ι x - 1) < 1→ ∃ y:Fˣ,v (y.1 - 1) < 1∧∏ i∈range p,(σ ^ i) y = ι x) {t s:Fin N→ _} (ht:StrictMono (v <| t · |>.1)) (ht':StrictMono (v <| s · |>.1)) (hs:(diagG...
lemma exists_v_entry_eq_one_of_mem_intGL {k} (hk:k∈intGL (Fin N) 𝒪[F]) m:∃ r,v (k⁻¹ m r)=1∧v (k r m)=1
private lemma y8 (a:_→ ℂ) I:letI q:ℂ
-- ... (+1 more declarations in src/Lib/GaloisRep/BaseChange/ParahoricColumns.lean)
```

### `Lib.GaloisRep.BaseChange.WeilDataExtension`
- **Imports (3):** `Lib.Adelic.Landherr.Landherr`, `Lib.ClassField.Global.Avatars`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`
- **Declarations:** `14` theorems/lemmas, `0` definitions/structures
```lean
private lemma y9 (x : L) {w : 𝔸f L} (h : w=x*star w) : ∃ y,IsSelfAdjoint ((principalIdele y).1*w)
lemma IsStep.q3 [NumberField E] [IsCMField E] [Algebra E E'] [Algebra E' L] [IsScalarTower E E' L] {μ} (hμ : IsStep (E:=E) E' μ) {g:Gal(L/E)} {x} (hx:g x=x) (hL : E'[x] = ⊤) u (hu:u∈normKer L μ) (hN:let N:=(u.1*adeleMap g ·)^[orderOf g] 1;N=x•star N) : ∃ z c,IsUnit c∧IsSelfAdjoint (star c*((principalIdele z*u).1*adeleMap g c))
private lemma q4 [IsCMField E] {M:Matrix n n E} [IsStarNormal M]:aeval M (radical M.charpoly)=0
lemma galois_descent_prime ⦃x⦄ (h : σ x=x):x∈(algebraMap E _).range
lemma adeleMap_galois_descent ⦃x⦄ (h:adeleMap σ x=x):x∈(finAdeleIncl E E').range
lemma U.hasse_principle_coboundary [IsCMField E'] {E:Type} [Field E] [CMType E] [Algebra E E'] [IsGalois E E'] {σ : Gal(E'/E)} (hσ : σ≠1) [Fact (finrank E E').Prime] [StablyUnram E] {s} (u:Gf _ n) (hs:(map (algebraMap E' _)) s=u*(galoisGf σ u)⁻¹) (hN:twistedNorm (mapEnd (map_star_CM σ)) (finrank E E') s=1):∃ g,mapEnd (map_star_CM σ) g=...
-- ... (+8 more declarations in src/Lib/GaloisRep/BaseChange/WeilDataExtension.lean)
```

### `Lib.GaloisRep.EvenRank.ThetaLift`
- **Imports (3):** `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.BaseChange.ParahoricColumns`, `Lib.Weil.CompactLift.RallisFormula`
- **Declarations:** `6` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def parahoricEigenspace f (c:_→ ℂ)
def HasRootString (P e:ℂ[X]) q d t
private lemma exists_clear_first_row (hg:g∈blockParahoric (min 1)):∃ u∈proIwahori,∀ j≠0,(u*g :) 0 j=0
lemma heckeCoset_mem_parahoricEigenspace {ϖ : (LocField w)ˣ} (hϖ : v ϖ.1=exp (-1)) {χ}:let t
lemma IsExponent.eq_zero_of_eq_zero_on_spherical {F} [Field F] [Valued F _] [CompactSpace 𝒪[F]] {N} {ρ : Rep ℂ (GL (Fin N) F)} [IsSmoothRep ρ.ρ] {ϖ θ l x} (hϖ : v ϖ.1=WithZero.exp (-1)) (hl:IsExponent ρ (torusChar θ) l) (hu:∀ y,v y.1=1→ ∀ i,(θ i y).1=1) (hs:Antitone fun i↦‖(θ i ϖ).1‖) (H:∀ y∈levelSpace ρ.ρ (intGL _ 𝒪[F]),l y=0):l x=0
lemma chain_lemma {ϖ} (hϖ : v ϖ.1 = .exp (-1)):(∀ c,P.IsRoot c→ ¬P.IsRoot (w.q*c)→ w.q^N / w.q^2≤ ‖c‖ ^ 2)∧∀ d≠0,∀ k R,HasRootString P R w.q d⁻¹ (k+1)→ ∀ y∈levelSpace ρ.ρ proIwahori,B x (aeval (heckeCoset ρ.ρ proIwahori (diagGL (mulSingle 0 ϖ))) (((X - C (w.q^k:ℂ))*R).comp (C d*X)) y)=0
lemma isRoot_string_of_norm {c k} (hc:P.IsRoot c) (h : ‖c‖ ^ 2*w.q^k=w.q^N) {i} (hi:i < k):P.IsRoot (c*w.q^i)
lemma j2 {E n} [Field E] [CMType E] [WeilData E] [Fintype n] [Nonempty n] {κ κ' e s c} {b:AutChar E} (hb:b.HasWeight c 1) (hc:c≤ e) (hκ : κ'=fun v h↦ite (h < card n) (κ v h) (ite (h=card n) (e v - c v).toNat 0)) (f:AlgForm n κ e) (h₀:f.1≠0) (hs:card n < s):∃ F∈(stdSpace E (Fin (card n+s))).forms (κ',0),F≠0∧∀ {w},f.1∈sphericalAt (rightR...
```

### `Lib.GaloisRep.Hilbert90.TameDescent`
- **Imports (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Declarations:** `16` theorems/lemmas, `0` definitions/structures
```lean
lemma s08_j3 {M} [CommMonoid M] (τ : M →* M) (a : ℕ → M) (hp : a p = a 0) (ha : ∀ i, a (i + 1) = τ (a i) := by simp [↓iterate_succ']) : τ ((range p).prod a) = (range p).prod a
lemma iterate_mul_apply : ∀ x, (m * σ ·)^[p] x = (range p).prod (σ ^ · <| m) * (σ ^ p) x
lemma isTameAtLevel_gal {K L} [Field K] [Field L] [Algebra K L] (σ : Gal(L/K)) [Finite Gal(L/K)] : @IsTameAtLevel L _ σ (orderOf σ) 1
lemma isTameAtLevel_one : IsTameAtLevel 1 1 m
lemma IsTameAtLevel.of_skew (h : σ ^ 2 = 1) (u : IsUnit (x - σ x)) : σ m = m → IsTameAtLevel σ 2 m
lemma s08_j4 (e : σ ^ p = 1) : IsFixedPt σ (∏ i ∈ range p, (σ ^ i) x)
-- ... (+10 more declarations in src/Lib/GaloisRep/Hilbert90/TameDescent.lean)
```

### `Lib.GaloisRep.Hilbert90.UnitaryHilbert90`
- **Imports (1):** `Lib.GaloisRep.Hilbert90.TameDescent`
- **Declarations:** `3` theorems/lemmas, `0` definitions/structures
```lean
lemma j9 (sM:star m=m) (t : τ m=m) {Q} (hQ:Y.charpoly=Q) (h:Q.map τ = Q) {k} (hk:k≤ 1) (hr:Yᴴ * (1+m•Y)^k=(-1)^k*Y) (hY:IsUnit (1+m•Y)):∃ y z z',∀ ⦃A:Type max u_1 u_2⦄ [Ring A] [StarRing A] [Algebra O A] [StarModule O A] ⦃B:A⦄,Q.aeval B=0→ (y.map τ).aeval B=aeval B y∧let T
lemma exists_fixed_orthonormal_frame (u:IsUnit Y) (h₁:Yᴴ = Y) (h₂:Y.map τ = Y):∃ g W,g=1+W*(Y - 1)∧g.map τ = g∧gᴴ * Y*g=1
lemma uh_v2 (s:U 1) (sM:star m=m) (t:IsTameAtLevel τ p m) (hs:s.1.1=1+m•Y) (hN:(twistedNorm (mapEnd hτ) p s).1.1=1):∃ g W,s*mapEnd hτ g=g∧g.1.1=1+m•W
```

### `Lib.GaloisRep.LocalGlobal.LabelCompatibility`
- **Imports (1):** `Lib.GaloisRep.Main.SphericalAllRanks`
- **Declarations:** `6` theorems/lemmas, `3` definitions/structures
```lean
def HasParahoricType f hw (e : ρ ↪ n) b (ψ : MulChar (ResField w) ℂ) (χ : Fin s→ MulChar (ResField w) ℂ) (F:GL ρ (ResField w)→ _)
def HasProductLabel (f:Gf E n→ M→ ℂ) hw T [IsFaithfulMulChar K T] d (c:(ResField w)[X]) (χ : _→ _) (t:Fin s→ ℕ)
private noncomputable def z1 g
lemma HasParahoricType.hasProductLabel {f hw e y b c ψ} {χ : Fin s→ _} (L:V→ₗ[ℂ] Gf E n→ M→ ℂ) (hL:Injective L) (h₂ : σ.asAlgebraHom (labelIdem ρ c) y≠0) (h:HasParahoricType f hw e b ψ χ (L <| σ · y)) (hχ : Injective χ):let T
private lemma lc_z2 hw {κ}:let π
private lemma z3 [CMType E'] {u:FinPlace _} {ι} (e:u.comap ι = w) ψ (hψ : ∀ x, ψ (algebraMap _ _ x) = ↑(.mapRingHom ι x : 𝓞 E')) g a:reduceGL ⟨.map (n:=n) _ g,a⟩=(reduceGL ⟨g,(y3 e).1 a⟩).map ψ
private lemma lc_z4 {S:GalSemidirect (ResField w) _ n→ ℂ} (c:IsClassFunction S) (L:DescendsTo S Ξ):∃ φ,IsLocalMatching μ {w} (atSplit hw) (atSplit hu) (localCongruence n w 0) (localCongruence n u 0) {()} (fun _↦z1 Ξ.evalGL) fun _↦z1 (S ⟨·, φ⟩)
private lemma z5 [StablyUnram E'] {κ f} (hf:f∈(stdSpace E n).forms κ) (hΞ : IsChar (Ξ.evalGL (n:=n))) {Ξ'} (hsh:Lift ℕ Ξ Ξ') (hl:HasLabel f hw Ξ.evalGL) : ∃ f'∈(stdSpace E' n).forms κ.baseChange,∃ P,IsEigenform f' P∧IsWeakBaseChange μ {w} f f'∧HasLabel f' hu Ξ'.evalGL
-- ... (+1 more declarations in src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean)
```

### `Lib.GaloisRep.LocalGlobal.TypeFrobenius`
- **Imports (1):** `Lib.Adelic.CuspForms.BaseLevel`
- **Declarations:** `2` theorems/lemmas, `0` definitions/structures
```lean
lemma galRep_of_parahoric_type (h0:y≠0) f {c}:let ρ
lemma hecke_eq_frob_on_parahoricEigenspace χ (o : χ u.1≠(0:ℂ)) (hζ : χ u^(card n)!≠1) (G:ℂ[X]) {M}:let ρ
```

### `Lib.GaloisRep.Main.AvatarCompatibility`
- **Imports (7):** `Lib.ClassField.Grunwald.Grunwald`, `Lib.Cohomology.PointClass.GaloisRep`, `Lib.GaloisRep.BaseChange.BaseChangeEigenchar`, `Lib.PadicHodge.Characters.LocalCharacters`, `Lib.Shimura.IntegralModel.ModelExistence`, `Lib.Shimura.Transfer.PELDataExistence`, `Lib.Weil.DualPair.PairSumNegation`
- **Declarations:** `22` theorems/lemmas, `5` definitions/structures
```lean
noncomputable abbrev q6 m a
noncomputable def AlgHeckeChar.baseChange [Algebra K₀ E] (ω : AlgHeckeChar K₀):AlgHeckeChar E
def IsTameExponent
def IsLabelledAt {ℓ} [ThePrime ℓ] [PadicIso ℓ] A T f (P:_→ _→ Prop) (c:(ResField w)[X])
private lemma nodup_jumps {E:Type} [Field E] [CMType E] (κ : Weight E) N σ : (jumps κ N σ).Nodup
private lemma ac_q7 a (φ : R→ₐ[A] S) : φ (q6 y m a)=q6 (φ.mapMatrix y) m a
lemma FreeInts.q8 {c} (he:FreeInts e) (hc:Surjective c) {x:GL N k} (hm:m≤ n+1) (h:∀ a,q6 (diagonal (T∘e∘c)*x.1.map .C) m a=0):n < m∧∀ {a b},c a=c b→ a≠b→ x⁻¹ a b=0∧x⁻¹ a a=x⁻¹ b b
private lemma ac_q9 [NeZero n] {E} [Field E] [NumberField E] [Algebra E Ω] (r:Gal(Ω/E)→* GL N K) (c:Continuous r) (d:∀ v,diagonal v∈span K (.range (r · |>.1))) {P:_→ K[X]} (h₁:∀ᶠ y in mostFrobenii E,(P y).aeval (r y.frob).1=0∧(P y).IsMonicOfDegree n) (Q:GL N k) κ (he:FreeInts e) (l:∀ i,e i∈Set.range κ) (t:∀ h:MvPolynomial _ k,(∀ᶠ g in ...
-- ... (+19 more declarations in src/Lib/GaloisRep/Main/AvatarCompatibility.lean)
```

### `Lib.GaloisRep.Main.LocalEmbedding`
- **Imports (3):** `Lib.ClassField.Places.PadicDecomposition`, `Lib.PadicHodge.Crystalline.Defs`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `3` theorems/lemmas, `10` definitions/structures
```lean
abbrev GalRep
class PadicPlaceEmbedding (A:ClosurePlace) (ℓ : outParam ℕ) [ThePrime ℓ] extends OverGp (decompGroup Gal(Ω/E) A) ℓ
noncomputable abbrev decompRep
def IsGoodAt
lemma PadicPlaceEmbedding.isFrob_iff {q s}:IsFrob (intQpBar ℓ) q (h.toGp s)↔IsFrob A q s.1
lemma PadicPlaceEmbedding.isWeilPair_zero_iff {s}:IsWeilPair (h.toGp s) 0↔s∈inertiaGroup _ A
lemma PadicPlaceEmbedding.cyclotomicGp_eq_cycChar g:cyclotomicGp (h.toGp g)=cycChar Ω ℓ g.1
-- ... (+6 more declarations in src/Lib/GaloisRep/Main/LocalEmbedding.lean)
```

### `Lib.GaloisRep.Main.SphericalAllRanks`
- **Imports (2):** `Lib.GaloisRep.EvenRank.ThetaLift`, `Lib.GaloisRep.Main.AvatarCompatibility`
- **Declarations:** `4` theorems/lemmas, `0` definitions/structures
```lean
lemma sphericalCompat_std {ℓ E n} [ThePrime ℓ] [PadicIso ℓ] [Field E] [EmbeddedNumberField E] [CMType E] [Fintype n] [Nonempty n] [WeilData E] w:SphericalCompat E n (card n) w
lemma IsIwahoriEigen.v5 {y} (h:v (y.1 - 1) < 1):normAbsChar.prod (.pi ξ) y=1
lemma IsIwahoriEigen.v6 y (h:v y.1=1):normAbsChar.prod (.pi ξ) (y^(w.q - 1))=1
lemma Attached.v7 [Nonempty n] [WeilData E] [EmbeddedNumberField E] {r:GalRep ℓ E n} {A:ClosurePlace} (he:IsEigenform f.1 P) (hr:Attached P r) (hs:Antitone (‖ξ · (uniformizer w) |>.1‖)) (hA:IsPlaceOver A w) (s:decompGroup _ A) x (k:ℕ) (hQ:IsFrob A (w.q^k) s.1⁻¹) (hx:localArtin Gal(Ω/E) A w x=s) (hv:v x.1 = .exp (-k)):IsFiniteTypeAt r A...
```

### `Lib.GaloisRep.Main.SplitPlaceCount`
- **Imports (4):** `Lib.ClassField.Chebotarev.FrobeniusFilter`, `Lib.GaloisRep.BaseChange.BaseChangeLevel`, `Lib.GaloisRep.Main.LocalEmbedding`, `Lib.Shimura.HeckeTower.WildType`
- **Declarations:** `4` theorems/lemmas, `2` definitions/structures
```lean
def Attached {H} [Group H] [TopologicalSpace H] (ρ : H→* GL n (PadicAlgCl ℓ)) (j:H→ Gal(Ω/E):=by exact id)
def SphericalCompat N w
lemma isRoot_of_isRoot_charpoly {K} [Field K] {M:Matrix n n K} {P x} (h:Polynomial.aeval M P=0):M.charpoly.IsRoot x→ P.IsRoot x
lemma IsSplitPrimeToDisc.star_ne (h:IsSplitPrimeToDisc (w.below (QuadField d))):w.IsSplit
lemma eventually_notMem_star_notMem (ℓ : ℕ) [NeZero ℓ] (S:Finset (FinPlace E)):∀ᶠ w in cofinite,w∉S∧star w∉S∧↑ℓ∉w.1
lemma IsSplitPrimeToDisc.exists_place_above_ne [U:StablyUnram E] {u} (h:IsSplitPrimeToDisc u) (a b:FinPlace E):∃ v, .below (QuadField d) v=u∧v≠a∧star v≠a∧v≠b∧star v≠b
```

### `Lib.GaloisRep.Pseudocharacter.FibreSum`
- **Imports (1):** `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Declarations:** `26` theorems/lemmas, `9` definitions/structures
```lean
private abbrev m9 k (d:Fin m→ ℕ)
noncomputable def blockDiagonalAlgHom {R o} {m:o→ Type} [CommRing R] [DecidableEq o] [Fintype o] [∀ i,Fintype (m i)]:(∀ i,Matrix (m i) (m i) R)→ₐ[R] Matrix (Σ i,m i) (Σ i,m i) R
noncomputable abbrev n1 i (a b:Fin (d i):=0):m9 k d
noncomputable def intertwiner (U:_→ Matrix N n k)
lemma n3:∑ i,∑ a,(n1 i a a:m9 k d)=1
lemma n4 (e:IsIdempotentElem p):p.trace=p.rank∧(p=0↔p.trace=0)
lemma n5 (f:m9 k d→ₐ[k] B) i:IsIdempotentElem (f (n1 i))
lemma IsTraceNondeg.n6 {s} (u:span k (.range s) = ⊤) (e:∀ g,f' (s g)=r g):IsTraceNondeg r
-- ... (+27 more declarations in src/Lib/GaloisRep/Pseudocharacter/FibreSum.lean)
```

### `Lib.GaloisRep.WeightCongruence.WeightCongruence`
- **Imports (2):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.GaloisRep.Main.SplitPlaceCount`
- **Declarations:** `13` theorems/lemmas, `3` definitions/structures
```lean
def k8
def s08_k9 M
def p5 v
private lemma k6 (N:Submodule k C(X,k)) φ (h:∀ a,∃ d∈N,∀ x,(∀ u∈N / N,u x=u a)→ φ x=d x):∀ ε > 0,∃ g∈N, ‖φ - g‖≤ ε
private lemma k7 {l N Φ} [Fact l.Prime] [Algebra ℚ_[l] k] [a:IsAlgClosed k] [Fintype Φ] (z:C(X, Φ→ GL _ k)) (L:IntermediateField ℚ_[l] k) [Module.Finite ℚ_[l] L] (hL:∀ γ τ i j,z γ τ i j∈L) {φ} (hφ : Continuous φ) (hi : φ.FactorsThrough z) : φ∈t7 {ψ | ∃ κ e,∃ β ξ : WeylIndex (Fin N) κ→ k,(∀ τ,FreeInts fun j:Fin N↦-∑ h∈Ioo ↑j N,(κ τ h+1)...
private lemma p3 γ x : ιℓ∘(stdSpace E n).weightRep κ.1 κ.2 γ x=weylRep _ κ.2 (k8 (stdEmbFin γ)) *ᵥ ιℓ∘x
lemma p4 {κ f} (hf:f∈(stdSpace E n).forms κ):∃ L:IntermediateField ℚ_[l] _,Module.Finite ℚ_[l] L∧∀ g i, ιℓ (f g i)∈L
lemma norm_eq_one_of_continuous [CompactSpace H] {ψ : H→* (PadicAlgCl ℓ)ˣ} (h:Continuous ψ) g : ‖(ψ g).1‖ = 1
-- ... (+8 more declarations in src/Lib/GaloisRep/WeightCongruence/WeightCongruence.lean)
```

## Lib.General

### `Lib.General.Algebra.AdicRingHomExt`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `20` theorems/lemmas, `7` definitions/structures
```lean
def frobPow {p B} [Fact (Nat.Prime p)] [CommRing B] (h:(p:B)=0) (f:ℕ):B→+* B
class IsAIC A [CommRing A]
class ThePrime (p:outParam ℕ) extends Fact p.Prime
class PadicField F (p:outParam ℕ) [Fact p.Prime] [NormedField F] extends NormedAlgebra ℚ_[p] F
lemma isAlgClosed (h:IsAIC K):IsAlgClosed K
lemma exists_eval₂_eq_zero (f:B→+* A) (hP:Monic P):0 < P.natDegree→ ∃ x,P.eval₂ f x=0
lemma of_isIntegrallyClosedIn A [CommRing A] [h:IsAIC A] [Algebra B A] [i:IsIntegrallyClosedIn B A]:IsAIC B
lemma exists_root_of_coeffs_subset_range : ↑P.coeffs⊆Set.range f→ P.Monic→ 0 < P.natDegree→ ∃ x,P.IsRoot x
-- ... (+19 more declarations in src/Lib/General/Algebra/AdicRingHomExt.lean)
```

### `Lib.General.Algebra.BlockFittingBound`
- **Imports (3):** `Lib.CM.LocalHeight.IsogenyIntegrality`, `Lib.General.Algebra.FittingDuality`, `Lib.General.Algebra.GeneralisedIndex`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_rows_addVal_det_le {O ι A d:Type} [CommRing O] [DVR O] [Fintype ι] [Ring A] [Algebra O A] [Fintype d] (ψ : A→ₐ[O] Matrix d d O) (hψ : (⇑ψ).Surjective) (N:Submodule A _) {p} (hp:p≠0) {b} (hb:b < addVal O p) {Z:Submodule O (ι→ d→ QuotSpan p)} (hZ:length O Z≤ b) (h:∀ w,(∀ t∈N,∑ j, ψ (t j)•w j=0)→ w∈Z):∃ B:Matrix ..,(∀ i,B i∈N...
```

### `Lib.General.Algebra.DepthBounds`
- **Imports (1):** `Lib.General.Algebra.JetChainRule`
- **Declarations:** `7` theorems/lemmas, `2` definitions/structures
```lean
def IsCarriedBy N k H
def IsLowestTerm f m (c:R)
lemma HasLargeSplit.mono:HasLargeSplit N k D r→ r'≤ r→ HasLargeSplit N k D r'
lemma HasLargeSplit.mul:HasLargeSplit N k D r→ HasLargeSplit N k' D' r'→ (_:0≤ r':=by bound)→ HasLargeSplit N (k+k') (D+D') (r*r')
lemma IsCarriedBy.mul (h:IsCarriedBy N k H) (h':IsCarriedBy N k' H'):IsCarriedBy N (k+k') (H*H')
lemma exists_monomial_max_norm_coeff [Fintype X] [Fintype I] {f} {h : @HasSubst I X ℂ_[p] _ f} S (e:S=((substAlgHom h).1.comp (@seriesToCp p ..)).range) s α : ∃ e:_→₀ _,e.degree≤ α.degree∧∀ g∈S, ‖coeff α (g*s)‖≤ ‖coeff α (e.prod (f · ^ ·)*s)‖
lemma IsLowestTerm.mul {w f g c d} : @IsLowestTerm X R _ w f D c→ IsLowestTerm w g D' d→ IsLowestTerm w (f*g) (D+D') (c*d)
private lemma g4:(g.subst (linearSeries c)).coeff D=(∏ x,c x^D x)*(D.degree ! * g.coeff D.degree) / ∏ x,↑(D x)!
-- ... (+1 more declarations in src/Lib/General/Algebra/DepthBounds.lean)
```

### `Lib.General.Algebra.FittingDuality`
- **Imports (1):** `Lib.Adelic.Witt.FrameAction`
- **Declarations:** `30` theorems/lemmas, `11` definitions/structures
```lean
class DVR O [CommRing O] extends IsDomain O,IsDiscreteValuationRing O
abbrev QuotSpan (a:O)
class PadicIntegerRing O (ℓ : outParam ℕ) [Fact ℓ.Prime] [CommRing O] extends Algebra ℤ_[ℓ] O,DVR O,CharZero O,Free ℤ_[ℓ] O,Module.Finite ℤ_[ℓ] O,Ring.HasFiniteQuotients O
def relEval
lemma relLength_ker:relLength S f.ker=length A (S.map f)
lemma relLength_eq_length_map_mkQ:relLength S T=length A (S.map T.mkQ)
lemma relLength_comap:relLength S (comap f T')=relLength (S.map f) T'
lemma relLength_iInf_le (T:m→ _):relLength S (⨅ i,T i)≤ ∑ i,relLength S (T i)
-- ... (+33 more declarations in src/Lib/General/Algebra/FittingDuality.lean)
```

### `Lib.General.Algebra.GeneralisedIndex`
- **Imports (1):** `Lib.General.Measure.HaarModulus`
- **Declarations:** `6` theorems/lemmas, `0` definitions/structures
```lean
lemma IsIntMatrix.det_mem (h:IsIntMatrix R M):M.det∈R
lemma IsIntMatrix.adjugate (h:IsIntMatrix R M):IsIntMatrix R M.adjugate
lemma one_le_genIndex {u} (h:u∈R) (i:IsUnit u):1≤ genIndex u
lemma genIndex_star:genIndex (star a)=genIndex a
lemma submoduleIndex_colLattice_div:submoduleIndex (colLattice R M.1) (intVectors R n) / submoduleIndex (intVectors R n) (colLattice R M.1)=genIndex M.1.det
lemma submoduleIndex_colLattice_intVectors (h:IsIntMatrix R M.1):submoduleIndex (colLattice R M.1) (intVectors R n)=genIndex M.1.det
```

### `Lib.General.Algebra.JetChainRule`
- **Imports (2):** `Lib.CM.Sigma.PadicSeriesDefs`, `Lib.General.Algebra.ZerosCostDegree`
- **Declarations:** `6` theorems/lemmas, `0` definitions/structures
```lean
lemma mem_range_seriesToCp {f:ℂ_[p]⟦X⟧}:f∈seriesToCp.range↔∀ n, ‖f.coeff n‖≤ 1
lemma map_pderiv (Ψ : R→+* S) (i : σ) f:MvPowerSeries.map Ψ (pderiv i f)=pderiv i (MvPowerSeries.map Ψ f)
lemma isUnit_integer_iff_norm_eq_one {c:valRingCp p}:IsUnit c↔‖c.1‖ = 1
lemma constantCoeff_linearSeries [Fintype σ] (c : σ→ R):constantCoeff (linearSeries c)=0
lemma pderiv_subst {a} (ha : @HasSubst ι σ R _ a) k (F:MvPowerSeries ι R):pderiv k (subst a F)=∑ i,(pderiv i F).subst a*pderiv k (a i)
lemma jet_subst_linearSeries [Fintype κ] (M:Matrix ι κ R) P:∀ F,jet R P (subst (linearSeries <| M ·) F)=jet R (linSubst M P) F
```

### `Lib.General.Algebra.LatticeComplement`
- **Imports (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.General.LinearAlgebra.ExpSurjective`
- **Declarations:** `8` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def U.inl {n m} [Fintype n] [Fintype m] (ε : n→ _) (η : m→ _)
noncomputable def maxCompact:Subgroup (G E s)
lemma isCompact_maxCompact:IsCompact (maxCompact E s:Set (G E s))
lemma genIndex_algebraMap (x:E):genIndex (x : 𝔸f E) = |↑(Algebra.norm ℚ x)|
lemma genIndex_natCast [NumberField.IsCMField E] (k:ℕ):genIndex (k : 𝔸f E)=(k^numInfPlaces E)^2
lemma Filling.submoduleIndex_dvd_of_le (h:D≤ K.comap P) (h':K'≤ M.map P ⊔ K):submoduleIndex K K'∣submoduleIndex D M
lemma ne_zero_and_le_of_dvd {a b}:b≠0→ a∣b→ a≠0∧a≤ b
lemma exists_isPrimitiveMatrix_mul_fromBlocks (m:Matrix π (σ⊕τ) A):HasLeftInv m→ ∃ᵉ (a:GL σ A) (e:GL τ A) (z),IsPrimitiveMatrix R (m*fromBlocks a.1 z 0 e.1)
-- ... (+2 more declarations in src/Lib/General/Algebra/LatticeComplement.lean)
```

### `Lib.General.Algebra.TangentNakayama`
- **Imports (1):** `Lib.General.Analysis.ZpowSum`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_mem_colon_of_tangent {V S k} [CommRing V] [CommRing S] [Algebra V S] [FiniteType V S] [Field k] [Algebra V k] {x:S→ₐ[V] V} {o} (e:(ofId V k).comp x=o) {I} (hI:I≤ ker x) (h:∀ w:S→ₐ[V] k[ε],(∀ s,(w s).fst=o s)→ I≤ ker w→ ∀ s,(w s).snd=0):∃ b∈I.colon (ker x),o b≠0
```

### `Lib.General.Algebra.ZerosCostDegree`
- **Imports (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Declarations:** `16` theorems/lemmas, `39` definitions/structures
```lean
def borelMul (b y:_→ R) (x:m×ℕ)
def diagramWeight
abbrev MatrixPoly
abbrev Tableau N (k:ℕ→ ℕ)
lemma jet_eq_sum:jet R f F=∑ m∈f.support,f.coeff m*(m.prod fun _↦(↑·!))*F.coeff m
lemma jet_monomial:jet R (monomial α a) F=a*(α.prod fun _ : σ↦(↑·!))*F.coeff α
lemma jet_mul_X:jet R (f*X i) F=jet R f (F.pderiv i)
lemma fockPairing_monomial:fockPairing R (monomial α a) g = α.prod (fun _↦(·!))*(a*g.coeff α)
-- ... (+47 more declarations in src/Lib/General/Algebra/ZerosCostDegree.lean)
```

### `Lib.General.Analysis.FundamentalDomain`
- **Imports (2):** `Lib.Adelic.QuotientMeasure.PeriodicMean`, `Lib.Adelic.QuotientMeasure.Unimodular`
- **Declarations:** `11` theorems/lemmas, `1` definitions/structures
```lean
class IsDualFamily (B₀:AddSubgroup B) (χ : outParam (I→ B→ ℂ))
lemma stone_weierstrass_span {K} [TopologicalSpace K] [CompactSpace K] (M:Submonoid C(K,ℂ)) (hs:∀ f∈M,star f∈M) (h:∀ x y,(∀ f∈M,f x=f y)→ x=y):Dense (span ℂ (M:Set C(K,ℂ)):Set C(K,ℂ))
lemma zero_apply [hχ : IsDualFamily B₀ χ] x : χ 0 x=1
lemma conj_apply [hχ : IsDualFamily B₀ χ] i x:starRingEnd _ (χ i x) = χ (-i) x
lemma quotMean_eq_ite i:quotMean B₀ (χ i)=ite (i=0) 1 0
lemma tsum_coeff_eq_quotMean {ι c} [Countable ι] (ξ : ι→ I) {S:Set ι} (h:∀ i, ξ i=0↔i∈S) (s:Summable c):∑' i:S,c i=quotMean B₀ (∑' i, χ (ξ i) · * c i)
lemma mul_quotMean_translate (hF:IsContPeriodic B₀ F) i a : χ i a*quotMean B₀ (fun x↦χ i x*F (x+a))=quotMean B₀ fun x↦χ i x*F x
-- ... (+5 more declarations in src/Lib/General/Analysis/FundamentalDomain.lean)
```

### `Lib.General.Analysis.HolomorphicIntegral`
- **Imports (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `8` theorems/lemmas, `1` definitions/structures
```lean
def IsAnalyticFamily (f:E→ K→ ℂ) a
lemma strongIntegral_eval (f:C(K,ℂ)):strongIntegral μ (evalCLM ℂ) f=∫ k,f k ∂μ
lemma IsAnalyticFamily.of_analyticAt {ι : K→ F} (c:Continuous ι) Θ (h:∀ k,AnalyticAt ℂ Θ (p, ι k)):IsAnalyticFamily (Θ ⟨·, ι ·⟩) p
lemma analyticAt_of_eventually_differentiable [FiniteDimensional ℂ F] {f:E→ F} (h:∀ᶠ z in nhds p,DifferentiableAt ℂ f z):AnalyticAt ℂ f p
lemma hasFDerivAt_mvPolynomial_eval {ι} [Fintype ι] (P:MvPolynomial ι ℂ) x:HasFDerivAt (𝕜 := ℂ) (P.eval ·) (∑ i,(P.pderiv i).eval x•.proj i) x
lemma eq_fderiv_of_double (P:E→ F) (hP:DifferentiableAt ℂ P 0) (h:∀ w,P (w+w)=P w+P w) w:P w=fderiv ℂ P 0 w
lemma norm_sub_le_of_holomorphic_bdd {f:E→ F} {c r B} (h:∀ w∈ball c r,DifferentiableAt ℂ f w∧‖f w‖≤ B) z (hz:z∈ball c r) : ‖f z - f c‖≤ (B+B) / r * ‖z - c‖
-- ... (+2 more declarations in src/Lib/General/Analysis/HolomorphicIntegral.lean)
```

### `Lib.General.Analysis.OstrowskiTaussky`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `12` theorems/lemmas, `4` definitions/structures
```lean
noncomputable def genericSchur
noncomputable def rootCoeffEval
protected abbrev Subgroup.IsOpen {G} [Group G] [TopologicalSpace G] (U:Subgroup G)
noncomputable def strongIntegral:X→L[ℂ] Z
lemma le_totient_mul_log {n} (h:0 < n):n≤ φ n*(2*Real.log n+1)
lemma rootCoeffEval_map (f:R→+* S) q : @rootCoeffEval a _ _ (s.map f) q=f (rootCoeffEval s q)
lemma rootCoeffEval_genericSchur_mul_det [IsDomain R]:rootCoeffEval (univ.1.map r) (genericSchur l)*(vandermonde r).det=(of (r · ^ l ·)).det
lemma IsCompact.eventually_forall_mem {X Y Z} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z] {K x₀} (hK:IsCompact K) (f:X→ Y→ Z) W (h:∀ y∈K,W∈nhds (f x₀ y)) (hf:Continuous f.uncurry:=by fun_prop):∀ᶠ x in nhds x₀,∀ y∈K,f x y∈W
-- ... (+8 more declarations in src/Lib/General/Analysis/OstrowskiTaussky.lean)
```

### `Lib.General.Analysis.ZpowSum`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `8` theorems/lemmas, `1` definitions/structures
```lean
noncomputable abbrev numInfPlaces
lemma differentIdeal_eq_span_of_dvd K {A} [Field K] [NumberField K] [Algebra K L] [CommRing A] [IsDedekindDomain A] [Algebra A K] [IsFractionRing A K] [Algebra A (𝓞 L)] [IsTorsionFree A (𝓞 L)] [Module.Finite A (𝓞 L)] [CharZero A] [Algebra A L] [IsScalarTower A K L] [IsScalarTower A (𝓞 L) L] {x y : 𝓞 L} (hx:K[x.val] = ⊤) (f:A[X]) (hf:Po...
lemma ne_zero_of_differentIdeal_eq_span:differentIdeal ℤ _=span {x}→ x≠0
lemma finrank_eq_two_mul_card_infinitePlace:finrank ℚ K=2*numInfPlaces K
lemma abs_discr_eq_rootDiscr_pow:(|discr K| : ℝ)=(rootDiscr K^numInfPlaces K)^2
lemma dvd_differentIdeal_of_mem_sq {P:Ideal (𝓞 L)} {p} [Fact (Nat.Prime p)] (h : ↑p∈P^2):P∣differentIdeal ℤ _
lemma sobolev_chain {Ω I L D} [MeasurableSpace Ω] {σ : Measure Ω} [SFinite σ] [Fintype L] [Fintype I] [Fintype D] (f:_→ (D→ ℝ)→ Ω→ EuclideanSpace ℂ I) (hm:∀ i,Measurable ↿(f i)) {ε Λ K} (hε : 0 < ε) (hε' : ε≤ 1) (hd:∀ᵐ ω ∂σ,∀ i d x t,update x d t∈Icc 0 (fun _↦ε)→ ∃ c,HasDerivAt (update x d · |> f i <| ω) c t∧‖c‖≤ ∑ l:L, Λ * ‖f (l :: i)...
-- ... (+2 more declarations in src/Lib/General/Analysis/ZpowSum.lean)
```

### `Lib.General.Combinatorics.Average`
- **Imports (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `9` theorems/lemmas, `6` definitions/structures
```lean
noncomputable def finMean
noncomputable def classInner
noncomputable def groupAlgElem:MonoidAlgebra ℂ G
def IsChar
lemma sum_lagrange_smul_rootCoeffEval (l:Fin a→ ℕ) (r:Fin a ↪ K):∑ i,aeval (X*C (r i)) (Lagrange.basis univ r i)•rootCoeffEval (univ.1.map fun k↦ite (k=i) X 1*C (r k)) (genericSchur l)=C (rootCoeffEval (univ.1.map r) (genericSchur l))*∑ j,X^l j
lemma map_prod_rootCoeffEval_eq_zero {A} {q:S→ MvPolynomial (Fin a) ℤ} (hι : ∀ σ,(q σ).totalDegree≤ card ι) {c : ι×S→ A→ K} (hc:AlgebraicIndependent K c) {J} {x:J→ S→ _} (hx:∀ j σ,(x j σ).card=a) (L:_→ₗ[K] K) (h:∀ α,L (fun j↦∏ i,∏ σ,((x j σ).map (1 - algebraMap K R (c (i, σ) α) * ·)).prod)=0):L (fun j↦∏ σ,rootCoeffEval (x j σ) (q σ))=0
lemma finMean_const_mul c:finMean (c*f ·)=c*finMean f
lemma finMean_sum s (f : ι→ α→ ℂ):finMean (∑ i∈s,f i ·)=∑ i∈s,finMean (f i)
-- ... (+7 more declarations in src/Lib/General/Combinatorics/Average.lean)
```

### `Lib.General.Geometry.ConstantFunctions`
- **Imports (2):** `Lib.General.Algebra.TangentNakayama`, `Lib.Shimura.AbelianScheme.KernelRing`
- **Declarations:** `4` theorems/lemmas, `1` definitions/structures
```lean
def HasConstFunctions {X S:Scheme} (s:X ⟶ S)
lemma le_ker_iff_factors {S B} [CommRing S] [CommRing B] {I} {γ : S→+* B} : I≤ ker γ↔∃ l,l ≫ specMap (mk I)=specMap γ
lemma exists_ideal_le_ker_iff_factors {S} [CommRing S] {X Z} i [@IsClosedImmersion.{0} Z X i] a:∃ I,(LocallyOfFinitePresentation i→ I.FG)∧∀ ⦃B⦄ [CommRing B] (γ : S→+* B),I≤ ker γ↔∃ l,l ≫ i=map (ofHom γ) ≫ a
lemma exists_hom_of_rel {S} {A B W:Over S} [AddObj A] [AddObj B] [AddObj W] (f:W ⟶ B) [IsAdditive f] (R:∀ {T},(T ⟶ W)→ (T ⟶ A)→ _) (nat:∀ {T' T x y} a, @R T x y→ @R T' (a ≫ x) (a ≫ y)) (sub:∀ {T x y x' y'}, @R T x y→ R x' y'→ R (x - x') (y - y')) (ker:∀ {T} x, @R T x 0→ x ≫ f=0) P (hP:P∈AlgebraicGeometry.Scheme.fpqcPrecoverage A.left) ...
lemma hasConstFunctions_of_isPullback {k} [Field k] {A} [@IsAbelianScheme (Spec ⟨k⟩) A] [IsIntegral A.1] {X C p s q} (H:IsPullback p s A.hom (Y:=Spec C) q) : @HasConstFunctions X _ s
```

### `Lib.General.Geometry.Lefschetz`
- **Imports (2):** `Lib.Shimura.Deformation.DrinfeldLifting`, `Lib.Shimura.TraceFormula.MarkedEqDefinite`
- **Declarations:** `8` theorems/lemmas, `4` definitions/structures
```lean
structure ReducedClosure
def ReducedClosure.proj j
def IsNullHecke ν h (b:heckeAlgebra n ℂ 𝔑)
def OccursInWeight a ν (θ : SafePlace 𝔑→ ℕ→ ℂ) h
lemma smooth_of_immersion {d X R b u k} {φ : (Fin d→ ℂ)→ _} {V:ValuationSubring ℂ} {a} [Field k] {ϑ : V→+* k} [IsLocalHom ϑ] (s:X ⟶ Spec R) [LocallyOfFiniteType s] [IsDomain R] [IsIntegrallyClosed R] (h:IsHolImmersionAt φ b) (ha:specMap V.subtype ≫ a = φ b) (hs:∀ w, φ w ≫ s=Spec.map u) (hi:(⇑u).Injective) (hg:∀ᶠ w in nhds b, φ b (close...
lemma ReducedClosure.point_comp_proj a j:C.point a ≫ C.proj j = F j a
lemma ReducedClosure.hom_ext {T} {f g:T ⟶ _} (h:∀ j,f ≫ C.proj j=g ≫ C.proj j):f=g
lemma ReducedClosure.exists_lift (σ : A→ _) (f:∀ _,_ ⟶ _) (h:∀ a j,C'.point a ≫ f j=F j (σ a)):∃ g,(∀ j,g ≫ C.proj j=f j)∧∀ a,C'.point a ≫ g=C.point (σ a)
-- ... (+4 more declarations in src/Lib/General/Geometry/Lefschetz.lean)
```

### `Lib.General.Geometry.LocalTerms`
- **Imports (1):** `Lib.Cohomology.Etale.Functoriality`
- **Declarations:** `2` theorems/lemmas, `14` definitions/structures
```lean
def moduleCoeff
abbrev CommAlg k [CommRing k]
abbrev CommAlg.homOfRingHom {A T:CommAlg k} f e
def restrictAlg:CommAlg k' ⥤ CommAlg k
lemma eq_C_of_toLaurent_eq {k : Type} [CommRing k] (P Q : k[X]) (h : toLaurent P=invert Q.toLaurent) : ∃ c,(P,Q)=(.C c, .C c)
lemma fst_surjective_and_kerIdeal_sq:(@fst k M).Surjective∧kerIdeal k M^2 = ⊥
-- ... (+10 more declarations in src/Lib/General/Geometry/LocalTerms.lean)
```

### `Lib.General.Geometry.OpenSubfunctors`
- **Imports (2):** `Lib.Cohomology.Etale.ClosedClasses`, `Lib.Cohomology.Hodge.CupProduct`
- **Declarations:** `15` theorems/lemmas, `17` definitions/structures
```lean
structure HodgeTest
def affineSpace:CommAlg k ⥤ Type 1
def unimodular {d}:Subfunctor (affineSpace k d)
abbrev structureMap:of k k ⟶ A
lemma EtaleChart.eq_comp_of_map_point_eq {ψ χ} (e:X.map χ a.point=X.map φ (X.map ψ a.point)) : χ = ψ ≫ φ
lemma projSpace.span_eq_top_of_isUnit i:IsUnit (v i)→ span (range v) = ⊤
lemma map_eq_top_iff_fields:I.map φ.hom = ⊤↔∀ K (ψ : B ⟶ K),IsField K→ ¬I≤ ker (φ ≫ ψ).hom
lemma IsOpenSub.fieldLocus_le:IsOpenSub V→ fieldLocus V≤ V
-- ... (+24 more declarations in src/Lib/General/Geometry/OpenSubfunctors.lean)
```

### `Lib.General.Geometry.ProperAtlas`
- **Imports (3):** `Lib.Cohomology.Hodge.HodgeSite`, `Lib.Cohomology.ProperBaseChange.ProperBaseChange`, `Lib.General.Geometry.ConstantFunctions`
- **Declarations:** `5` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_finiteType_atlas [IsProper s]:∃ T a, @LocallyOfFiniteType _ X a∧∀ O,IsComparableRing (@id (carrier O))→ ∀ z,∃ u, @map T O u ≫ a=z
lemma isProperOver_pointsToBase [IsProper s]:IsProperOver (pointsToBase s)
lemma isOpenSub_of_landsIn {Z} (t:∀ {A}, @PointsIn k _ R _ W A→ (Spec ⟨A⟩ ⟶ Z)) (ht:∀ A B φ x, @t B (.map φ x)=specMap φ.hom ≫ @t A x) {V} U (h:∀ A x,x∈U A↔LandsIn (t x) V):IsOpenSub U
lemma hasAtlas_algPoints d [IsProper W.hom] [h:SmoothOfRelativeDimension d (snd W.hom (specMap (algebraMap R k)))]:HasAtlas d (algPointsOf k R W)
lemma isAffinelyCovered_algPoints {C} [Category C] {ι : C ⥤ CommAlg k} (h : ∀ c,IsComparableRing (@id (ι c))) W [IsProper W.hom] : IsAffinelyCovered ι (algPointsOf k R W)
```

### `Lib.General.Geometry.ReducedClosure`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `6` theorems/lemmas, `18` definitions/structures
```lean
noncomputable abbrev specMap [CommRing ι] [CommRing κ] (φ : ι→+* κ)
def LandsIn (t:Y ⟶ X) (U:X.Opens)
abbrev PointFn X
def PointFn.IsRegularOn (f:PointFn X) U
lemma landsIn_inf {V}:LandsIn t (U' ⊓ V)↔LandsIn t U'∧LandsIn t V
lemma landsIn_top:LandsIn t ⊤
lemma landsIn_preimage {s} : @LandsIn _ Z s (t ⁻¹ᵁ U')↔LandsIn (s ≫ t) U'
lemma LandsIn.comp {U:X.Opens}:LandsIn t U→ ∀ a, @LandsIn _ Z (a ≫ t) U
-- ... (+16 more declarations in src/Lib/General/Geometry/ReducedClosure.lean)
```

### `Lib.General.Geometry.SerreSaturation`
- **Imports (2):** `Lib.Shimura.ThetaGroup.ThetaStructure`, `Lib.Shimura.ThetaNormality.NormalGeneration`
- **Declarations:** `2` theorems/lemmas, `0` definitions/structures
```lean
lemma eventually_mem_formSpan_of_mul_pow [CommRing F] [Algebra k F] (x : ι→ F) {r} (hr:x r=1):∀ᶠ D in atTop,∀ f,(∀ i,∃ N,f*x i^N∈formSpan k x (D+N))→ f∈formSpan k x D
lemma eventually_span_coordSection [Field F] {A:Over (Spec ⟨F⟩)} [IsIntegral A.1] {N:LineBundle _ ι} (A':Over (Spec ⟨k⟩)) (hN:N.IsProjEmbedding A.hom) {p b} (Q:IsPullback p A'.hom A.hom b) : ∀ᶠ m in atTop,∀ h:((N.pull p).pow m).IsLinearSystem,span k (range (coordSection h)) = ⊤
```

### `Lib.General.Geometry.TensorPowers`
- **Imports (1):** `Lib.General.Geometry.ReducedClosure`
- **Declarations:** `78` theorems/lemmas, `12` definitions/structures
```lean
def Pic X
def LineBundle.picClass:Pic X
noncomputable def Pic.pull:Pic X→+ Pic Y
noncomputable abbrev ProjSpace ι
lemma LandsIn.mono {t V} : @LandsIn X Y t U→ U≤ V→ LandsIn t V
lemma landsIn_iff_mem:LandsIn z U↔z (closedPoint B)∈U
lemma LineBundle.exists_landsIn t:∃ i, @LandsIn Y (Spec B) t (M.opens i)
lemma landsIn_fromSpec t : @LandsIn X Y (t ≫ hU.fromSpec) U
-- ... (+82 more declarations in src/Lib/General/Geometry/TensorPowers.lean)
```

### `Lib.General.Groups.ArtinDefs`
- **Imports (2):** `Lib.ClassField.HeckeL.EulerProduct`, `Lib.General.Groups.RatModInt`
- **Declarations:** `8` theorems/lemmas, `5` definitions/structures
```lean
noncomputable abbrev ofZModCocycle n [NeZero n]:Z1 (.trivial ℤ G (ZMod n))→+ QZChar G
noncomputable def algHeckeChars:Subgroup (((𝔸f K)ˣ→* ℂˣ)×Multiplicative ((K→+* ℂ)→ ℤ))
abbrev AlgHeckeChar
noncomputable def artinAt (v:FinPlace K)
lemma abelianLift_mk (g:G):abelianLift χ g = .ofAdd (χ.1 g)
lemma continuous_abelianLift:Continuous (abelianLift χ)
lemma exists_apply_ne_zero_of_notMem_ker {G} [Group G] [TopologicalSpace G] [N:NonarchimedeanGroup G] (f:G→* C) σ (h : @IsClosed G _ f.ker) (n : σ∉f.ker):∃ χ : QZChar G,(∀ g∈f.ker, χ.1 g=0)∧χ.1 σ≠0
lemma mem_of_forall_abelianLift {H:Subgroup _} (c:IsClosed H.carrier):∀ σ,(∀ χ : QZChar G,(∀ g∈H,abelianLift χ g=1)→ abelianLift χ σ = 1)→ σ∈H
-- ... (+5 more declarations in src/Lib/General/Groups/ArtinDefs.lean)
```

### `Lib.General.Groups.CentralConvolution`
- **Imports (1):** `Lib.LocalGL.Green.LabelIdempotents`
- **Declarations:** `2` theorems/lemmas, `0` definitions/structures
```lean
lemma IsCentralProj.self_adjoint (ρ : Representation ℂ G V) (he:IsCentralProj e) (σ : ℂ≃+* ℂ) (B:V→ₛₗ[(.comp ↑σ⁻¹ ((starRingEnd ℂ).comp σ):ℂ→+* ℂ)] V→ₗ[ℂ] ℂ) (hρ : ∀ s x y,B (ρ s x) (ρ s y)=B x y) x y:B (ρ.asAlgebraHom e x) y=B x (ρ.asAlgebraHom e y)
lemma IsCentralProj.sum_norm_conv_le (he:IsCentralProj e) {H} [Group H] [Fintype H] (φ : G→* H) (f:H→ V):∑ s, ‖∑ t,e.coeff t•f ((φ t)⁻¹*s)‖ ^ 2≤ ∑ s, ‖f s‖ ^ 2
```

### `Lib.General.Groups.RatModInt`
- **Imports (1):** `Lib.ClassField.Places.LocalDefs`
- **Declarations:** `11` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def QZ.expUnit:Multiplicative QZ→* ℂˣ
noncomputable def QZ.ofZMod (n:ℕ) [NeZero n]
lemma Continuous.of_isOpen_ker (f:G→* H) (h:f.ker.IsOpen):Continuous f
lemma QZ.isAddTorsion:IsAddTorsion QZ
lemma QZ.addOrderOf_mk_inv:0 < n→ addOrderOf (mk n⁻¹)=n
lemma QZ.expUnit_eq_one_iff {a}:expUnit a=1↔a=1
lemma QZ.exists_extend f (u:A→+ W) (h:ker f≤ u.ker):∃ v:B→+ W,∀ a,v (f a)=u a
lemma QZ.eq_zero_of_forall_hom_eq_zero:(∀ u:A→+ QZ,u a=0)→ a=0
-- ... (+5 more declarations in src/Lib/General/Groups/RatModInt.lean)
```

### `Lib.General.Groups.ResidualIrreducibility`
- **Imports (2):** `Lib.ClassField.Places.SelmerDefs`, `Lib.General.NumberTheory.QuadFieldSplitting`
- **Declarations:** `16` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def normLength:ℕ∞→+ ℝ≥0∞
lemma apply_eq_self_of_mem_inertiaGroup [NeZero f] {g:Gp p} (h : ¬p∣f) (m:g∈inertiaGroup _ (intQpBar p)) ζ : ζ ^ f=1→ g ζ = ζ
lemma not_dvd_pow_sub_one [NeZero f] : ¬p∣p^f - 1
lemma ellVal_le_add_iff (hy : ‖y‖≤ 1):ellVal x≤ c+ellVal y↔ℓ ^ (-c.toReal) * ‖y‖≤ ‖x‖
lemma ellVal_le_iff:ellVal x≤ c↔ℓ ^ (-c.toReal)≤ ‖x‖
lemma dvd_iff_ellVal_le {x y:intQpBar ℓ}:x∣y↔ellVal x.1≤ ellVal y.1
lemma ellVal_le_ellVal (h : ‖y‖≤ ‖x‖):ellVal x≤ ellVal y
-- ... (+10 more declarations in src/Lib/General/Groups/ResidualIrreducibility.lean)
```

### `Lib.General.Groups.ValuationPair`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `40` theorems/lemmas, `25` definitions/structures
```lean
def inclMatrix R [Zero R] [One R] (u:m→ n)
def signMatrix (s:n→ ℤˣ)
def diagGL:(n→ Rˣ)→* GL n R
def transposeGL (g:GL n R):GL n R
lemma Finite.int_weight_induction {ι : Type*} [Finite ι] (w : ι→ ℤ) {P : ι→ Prop}:(∀ a,(∀ b,w b < w a→ P b)→ P a)→ ∀ a,P a
lemma reindex_equiv {F α β} [EquivLike F α β] (e:F):(∀ {p : β→ _},(∀ y,p y)↔∀ x,p (e x))∧(∀ {p : β→ _},(∃ y,p y)↔∃ x,p (e x))∧∀ [Fintype α] [Fintype β] {M:Type} (f : β→ M),(∀ [AddCommMonoid M],∑ i,f i=∑ i,f (e i))∧∀ [CommMonoid M],∏ i,f i=∏ i,f (e i)
lemma entrywise.{u} {R} {m:Type u}:(∀ {n:Type u} {A B:Matrix m n R},A=B↔∀ i j,A i j=B i j)∧∀ [Fintype m] [Semiring R],(∀ v w:m→ R,v ⬝ᵥ w=∑ i,v i*w i)∧∀ {l:Type u} (A:Matrix l m R) i,(∀ v,(A *ᵥ v) i=∑ j,A i j*v j)∧∀ {n:Type u} (B:Matrix m n R) k,(A*B) i k=∑ j,A i j*B j k
lemma IsCompact.preimage_val (k:IsCompact K) (h:IsClosed s:=by infer_instance):IsCompact (s ↓∩K)
-- ... (+57 more declarations in src/Lib/General/Groups/ValuationPair.lean)
```

### `Lib.General.LinearAlgebra.AdelicRingDefs`
- **Imports (2):** `Lib.General.Analysis.ZpowSum`, `Lib.General.LinearAlgebra.ExtendColumns`
- **Declarations:** `12` theorems/lemmas, `11` definitions/structures
```lean
def intVectors n:Submodule R' (n→ A)
def IsIntMatrix (R:Subring A) {m n} (M:Matrix m n A)
noncomputable abbrev submoduleIndex (M M':Submodule R (m→ A))
class IsStarStable (R:Subring A) [StarRing A]
lemma exists_generalized_inverse {M N} [AddCommGroup M] [AddCommGroup N] [Module k M] [Module k N] (f : M→ₗ[k] N) : ∃ s : N→ₗ[k] M,∀ x,f (s (f x))=f x
lemma Filling.exists_mul_eq_of_col_mem_range {y} (h:∀ b,y.col b∈x.mulVecLin.range):∃ s:Matrix n l k,x*s=y
lemma exists_mul_add_mul_eq {y:Matrix n l k} (h:x.mulVecLin.ker≤ y.mulVecLin.range):∃ (e:Matrix l n k) (b:Matrix n m k),y*e+b*x=1
lemma exists_mulVec_eq_of_annihilator {F ι α} [Field F] [Fintype ι] [Fintype α] (P P':Matrix ι α F) (s s':Set α) X Y (H:∀ l,(∀ b∈s,(l ᵥ* P) b=0)→ (∀ b∈s',(l ᵥ* P') b=0)→ l ᵥ* P ⬝ᵥ X=l ᵥ* P' ⬝ᵥ Y):∃ x y,P *ᵥ x=P' *ᵥ y∧(∀ b∉s,x b=X b)∧∀ b∉s',y b=Y b
-- ... (+15 more declarations in src/Lib/General/LinearAlgebra/AdelicRingDefs.lean)
```

### `Lib.General.LinearAlgebra.Base`
- **Imports (0):** _Mathlib only (leaf)_
- **Declarations:** `21` theorems/lemmas, `2` definitions/structures
```lean
def IsVoid
abbrev SubmoduleElem (S:Submodule A M)
lemma isEmpty_iff_isVoid α : IsEmpty α↔IsVoid α
lemma diagonal_classical {i} [Zero R] d : @diagonal n R i _ d=diagonal d
lemma one_classical {i} [Zero R] [One R] : @OfNat.ofNat _ 1 (@One.toOfNat1 _ (@one n R i _ _))=1
lemma fromBlocks_one' [Zero R] [One R]:fromBlocks 1 0 0 1=(1:Matrix (m⊕n) (m⊕n) R)
lemma det_classical {i} : @det m i _ R _ A=A.det
lemma det_fromBlocks_zero₁₂' C:(fromBlocks A 0 C D).det=A.det*D.det
-- ... (+15 more declarations in src/Lib/General/LinearAlgebra/Base.lean)
```

### `Lib.General.LinearAlgebra.BlockMatrices`
- **Imports (2):** `Lib.Weil.Construction.PairDefs`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `10` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def residueDatum (w : ι→ FinPlace E) (f:_→ ℂ) x
noncomputable def extendGL:GL r R→* GL n R
noncomputable def rangeParabolic:Subgroup (GL n R)
lemma map_inclMatrix [CommRing ι] (f:R→+* ι) (u:r'→ n'):(inclMatrix R u).map f=inclMatrix ι u
lemma inclMatrix_transpose_mul:(inclMatrix R u)ᵀ * T=T.submatrix u id
lemma inclMatrix_transpose_mul_self:(inclMatrix R u)ᵀ * inclMatrix R u=1
lemma extendGL_mul_inclMatrix:(extendGL u g).1*inclMatrix R u=inclMatrix R u*g.1
lemma extendGL_spec:(extendGL u g).1.submatrix u u=g∧∀ i∉range u,∀ j,extendGL u g i j=(1:Matrix ..) i j
-- ... (+5 more declarations in src/Lib/General/LinearAlgebra/BlockMatrices.lean)
```

### `Lib.General.LinearAlgebra.ColumnLattices`
- **Imports (2):** `Lib.General.LinearAlgebra.AdelicRingDefs`, `Lib.General.LinearAlgebra.PartialDerivComm`
- **Declarations:** `33` theorems/lemmas, `4` definitions/structures
```lean
abbrev HasFiniteCosets
abbrev IsBiInvariant
noncomputable def invTransposeGL
noncomputable def liftIntegralFn {B} (π : R→ B) [Fintype m]
lemma heckeFun_sum v:heckeFun π K f v=∑ q∈h.toFinset,f q.out•π q.out v
lemma levelSpace_anti:K≤ K'→ levelSpace π K'≤ levelSpace π K
lemma isBiInvariant_doubleCoset [TopologicalSpace G] [IsTopologicalGroup G] (hK : @IsOpen G _ K) [CompactSpace K] g:IsBiInvariant K (@indicator _ A _ (doubleCoset g K K) 1)
lemma heckeFun_eq_sum {ι s} {r : ι→ G} (hr:InjOn (@mk _ _ K <| r ·) (SetLike.coe s)) (hs:∀ g,f g≠0→ ∃ i∈s,(r i:G ⧸ K)=g):HasFiniteCosets K f∧heckeFun π K f v=∑ i∈s,f (r i)•π (r i) v
-- ... (+29 more declarations in src/Lib/General/LinearAlgebra/ColumnLattices.lean)
```

### `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Imports (1):** `Lib.General.LinearAlgebra.SubmersionZero`
- **Declarations:** `10` theorems/lemmas, `2` definitions/structures
```lean
def IsTraceNondeg
def FreeInts {n} (e:Fin n→ ℤ)
lemma exists_auerbach {K U A L ι} [Field K] [AddCommGroup U] [Module K U] [Module.Finite K U] [Fintype ι] {_ : TopologicalSpace A} [CompactSpace A] [NormedField L] (b : Basis ι K U) (ℓ : A→ Dual K U) (h : ∀ v,(∀ a, ℓ a v=0)→ v=0) (φ : K→+* L) (hc : ∀ v,Continuous fun a↦φ (ℓ a v)) : ∃ᵉ (S : ι→ A) (z),(∀ k,coord z k = ℓ (S k))∧∀ a k, ‖φ ...
lemma exists_ringEquiv_extend {L K} [Field L] [IsAlgClosed L] [CommRing K] [Countable K] (e : #ℂ = #L) (f:K→+* ℂ) (g:K→+* L) (hf:(⇑f).Injective:=by apply RingHom.injective) (hg:(⇑g).Injective:=by apply RingHom.injective):∃ σ : ℂ≃+* L,∀ a, σ (f a)=g a
lemma exists_ringHom_complex_extend {D K} [CommRing D] [Countable D] [Field K] {f:D→+* K} {φ : D→+* ℂ} (hf:(⇑f).Injective) (hφ : (⇑φ).Injective) (_ : #K≤ #ℂ):∃ ψ, .comp ψ f = φ
lemma minors_eq_zero_iff {X} {v : n→ X→ k} : (∀ x,Matrix.det (of (_root_.flip v∘x))=0)↔¬LinearIndependent k v
lemma exists_homogenization {ι R N} [CommRing R] {F} (c : @MvPolynomial.IsHomogeneous ι R _ F 1) P (h : P.totalDegree≤ N) : ∃ G,MvPolynomial.IsHomogeneous G N∧∀ {A : Type} [CommRing A] [Algebra R A] (φ : _→ₐ[R] A), φ F=1→ φ G = φ P
lemma exists_antitone_of_swap {α N} [LinearOrder α] (f:Fin N→ α) (P:Equiv.Perm _→ _) (h0:∃ σ,P σ) (h:∀ σ i j,i ⋖ j→ f (σ i) < f (σ j)→ P σ→ P (σ * .swap i j)):∃ σ,P σ∧Antitone (f∘σ)
-- ... (+4 more declarations in src/Lib/General/LinearAlgebra/CommonEigenvectors.lean)
```

### `Lib.General.LinearAlgebra.ExpSurjective`
- **Imports (2):** `Lib.DiscreteSeries.Haar.HaarMass`, `Lib.General.Analysis.HolomorphicIntegral`
- **Declarations:** `43` theorems/lemmas, `1` definitions/structures
```lean
noncomputable abbrev diagTorusK t
lemma neg_sum_abs_le_and_le_sum_abs (w:n→ ℤ) i : -∑ j, |w j|≤ w i∧w i≤ ∑ j, |w j|
lemma weightMinors_transpose:weightMinors w xᵀ = weightMinors w x
lemma conj_weightMinors:conj (weightMinors w x)=weightMinors w xᴴ
lemma weightMinors_neg w:weightMinors (-w) x=weightMinors w x⁻¹
lemma weightMinors_eq_det_zpow_mul_prod a b (h:∀ i,a≤ w i∧w i≤ b):weightMinors w x=x.det^a*∏ t∈Ioc a b,principalMinor x (t≤ w ·)
lemma analyticAt_weightMinors:AnalyticAt ℂ (weightMinors w) x
-- ... (+37 more declarations in src/Lib/General/LinearAlgebra/ExpSurjective.lean)
```

### `Lib.General.LinearAlgebra.ExtendColumns`
- **Imports (1):** `Lib.General.Groups.ValuationPair`
- **Declarations:** `9` theorems/lemmas, `33` definitions/structures
```lean
structure Shape
def kroneckerPi
def wave c
abbrev SplitIndex ϱ (μ : Type)
lemma kroneckerPi_mul [∀ s,Fintype (b s)] (B:∀ s,Matrix (b s) (c s) R):kroneckerPi (fun s↦A s*B s)=kroneckerPi A*kroneckerPi B
lemma kroneckerPi_one : @kroneckerPi R _ S _ a a (fun _↦1)=1
lemma kroneckerPi_map:kroneckerPi (A · |>.map φ)=(kroneckerPi A).map φ
lemma norm_wave c : ‖wave c‖ = 1
-- ... (+34 more declarations in src/Lib/General/LinearAlgebra/ExtendColumns.lean)
```

### `Lib.General.LinearAlgebra.FramedCoefficient`
- **Imports (1):** `Lib.DiscreteSeries.Rigidity.KernelFixes`
- **Declarations:** `19` theorems/lemmas, `6` definitions/structures
```lean
abbrev intDiagonal (w:n→ ℤ)
def logOneAdd (X:Matrix n n ℂ)
def coordProj:Matrix n n ℂ
class SignFrame (J ε : outParam _)
lemma frobenius_norm_sq_eq_sum : ‖X‖ ^ 2=∑ i,∑ j, ‖X i j‖ ^ 2
lemma norm_trace_mul_le (a : ‖X‖≤ ρ := by rfl) (b : ‖Y‖≤ σ := by rfl) : ‖(X*Y).trace‖≤ ρ * σ
lemma trace_star_mul_self_eq_norm_sq:(Xᴴ * X).trace = ↑(‖X‖ ^ 2)
lemma frobenius_norm_mul_of_unitary (h:Xᴴ * X=1) Y : ‖X*Y‖ = ‖Y‖
-- ... (+17 more declarations in src/Lib/General/LinearAlgebra/FramedCoefficient.lean)
```

### `Lib.General.LinearAlgebra.HaarUnique`
- **Imports (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `15` theorems/lemmas, `2` definitions/structures
```lean
def Matrix.IsAccretive (A:Matrix ι ι ℂ)
noncomputable def realMeasure ι [Fintype ι]:Measure (ι→ ℂ)
lemma Matrix.PosDef.isAccretive (h:A.PosDef):A.IsAccretive
lemma Matrix.IsAccretive.det_ne_zero (h:A.IsAccretive):A.det≠0
lemma map_mulVec_haar {μ : Measure (ι→ ℂ)} [μ.IsAddHaarMeasure] {u} (h:det u≠0) : μ.map (u *ᵥ ·)=(ENNReal.ofReal (‖u.det‖ ^ 2))⁻¹•μ
lemma lintegral_eq_det_mul u (h:u.det≠0) (g:(ι→ ℂ)→ _):∫⁻ y,g y = .ofReal (‖u.det‖ ^ 2)*∫⁻ y,g (u *ᵥ y)
lemma star_dot_self_eq_sum:star x ⬝ᵥ x=∑ i, ‖x i‖ ^ 2
lemma star_dot_self_eq_norm_sq:star x ⬝ᵥ x = ‖WithLp.toLp 2 x‖ ^ 2
-- ... (+9 more declarations in src/Lib/General/LinearAlgebra/HaarUnique.lean)
```

### `Lib.General.LinearAlgebra.HuaIntegral`
- **Imports (2):** `Lib.General.Groups.ValuationPair`, `Lib.General.LinearAlgebra.HaarUnique`
- **Declarations:** `21` theorems/lemmas, `11` definitions/structures
```lean
def realHeis:Heisenberg (ι→ ℂ)
def realVac
def posProj
def holCoord
lemma holCoord_eq:holCoord ε x=fun i↦ite (ε i=1) (star x i) (x i)
lemma lintegral_inv_add_rpow {s c} (hc:0 < c) (ha:a < s) (h0:∀ x,0≤ q x) (hs:0 < s) (hq:Measurable q:=by fun_prop):∫⁻ x, .ofReal ((c+q x)⁻¹^s) = .ofReal (π ^ a / Real.Gamma s*((1 / c)^(s - a)*Real.Gamma (s - a)))
lemma pow_le_exp_log_factorial_add (l:ℕ) (x:NNReal) v:x^l≤ Real.exp (.log l.factorial+l*v+x / .exp v)
lemma norm_principalMinor_le_pow : ‖principalMinor x p‖≤ ‖x‖ ^ Fintype.card {i // p i}
-- ... (+24 more declarations in src/Lib/General/LinearAlgebra/HuaIntegral.lean)
```

### `Lib.General.LinearAlgebra.PartialDerivComm`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `16` theorems/lemmas, `8` definitions/structures
```lean
def HasLargeSplit {X:Type} (N:(X→₀ ℕ)→ NNReal) k D (r:ℝ)
def rightRegular:Representation A G (G→ W)
def levelSpace (χ : K→* A:=1):Submodule A W
noncomputable def heckeFun (f:G→ A):Module.End A W
lemma exists_adjugate_of_charpoly_mem (ρ : Λ→ₐ[B] Matrix n n A) (c : ∀ w k,(ρ w).charpoly.coeff k∈(algebraMap B A).range) w : ∃ v F,(ρ w).det=algebraMap B A F∧ρ (v*w) = ρ (F•1)∧ρ w * ρ v=F•1
lemma amitsur_charpoly_mem_of_span (ρ : Λ→ₐ[B] Matrix n n A) (hρ : span B {s | ∀ k,(ρ s).charpoly.coeff k∈(algebraMap B A).range} = ⊤) w k:(ρ w).charpoly.coeff k∈(algebraMap B A).range
lemma charpoly_smul_coeff a (M:Matrix n n A) k:(a•M).charpoly.coeff k=a^(card n - k)*M.charpoly.coeff k
lemma herm_represents_one {m} [Fintype m] {β : Matrix m m ℂ} (h : β.IsHermitian) (S:Submodule ℂ _) (n : ¬∀ v∈S,star v ⬝ᵥ β *ᵥ v≤ 0):∃ v∈S,star v ⬝ᵥ β *ᵥ v=1
-- ... (+16 more declarations in src/Lib/General/LinearAlgebra/PartialDerivComm.lean)
```

### `Lib.General.LinearAlgebra.PartnerAlgebra`
- **Imports (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.General.Topology.LocalDefs`
- **Declarations:** `14` theorems/lemmas, `4` definitions/structures
```lean
abbrev invLastRows
abbrev firstCols
structure IsPartner (χ : MulChar R ℂ) (Φ Ψ : _→ ℂ)
abbrev invFirstRows
lemma invFirstRows_mul_firstCols:invFirstRows e k*firstCols e k=1
lemma hasLeftInv_invLastRows_transpose:HasLeftInv (invLastRows e k)ᵀ
lemma IsPrimitiveMatrix.mul_iff {x:Matrix b a R}:IsPrimitiveMatrix O y→ (IsPrimitiveMatrix O (y*x)↔IsPrimitiveMatrix O x)
lemma isPrimitiveMatrix_iff_mem_intGL:IsPrimitiveMatrix O k.1↔k∈intGL n O
-- ... (+10 more declarations in src/Lib/General/LinearAlgebra/PartnerAlgebra.lean)
```

### `Lib.General.LinearAlgebra.SmoothMatrices`
- **Imports (1):** `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Declarations:** `10` theorems/lemmas, `1` definitions/structures
```lean
def IsSampleTotal {P A} (M:P→ P→ Set A) F c a
lemma trace_restrict_ne_zero {c} (hc:c≠0) (h0:p≠⊥) (hW:p≤ maxGenEigenspace b c) h:trace ℂ p (restrict b h)≠0
lemma exists_eigenvector_of_trace_identity {J} {B : J→ End ℂ V} (st : ∀ a,∀ v∈p,B a v∈p) {A} (eA : (fun a↦(B a).restrict (st a))=A) {A' : I'→ End ℂ V'} (k : I→ J) j b i θ {s} (hA : ∀ a b,Commute (A a) (A b)) (hA' : ∀ a b,Commute (A' a) (A' b)) (pos : ∀ h,trace ℂ ↥(p ⊓ ⨅ a,maxGenEigenspace (B (k a)) (θ a)) (restrict (B b) h)≠0) {c} (hc ...
lemma IsSampleTotal.mul_eq_of_double_count {P Q A B c d a b M N F} F' (H : @IsSampleTotal P A M F c a) (H' : @IsSampleTotal Q B N F' d b) (m:_→ _) (S:Set _) (o:∀ x,F x≠0→ x∈S) (v:∀ x∈S,∀ y,∀ g∈N y (m x),F' y=F x) (s:∀ y,F' y≠0→ ∃ z J,∀ x,BijOn J (M x z) {g∈N y (m x) | x∈S}):b*c=d*a
lemma mem_rename_range_mul {ι κ κ'} (p : κ→ ι) (q : κ'→ ι) (h:∀ i,i∈Set.range p∪Set.range q) P:P∈(rename p).range.toSubmodule*(rename (R:=ℂ) q).range.toSubmodule
lemma exists_pow_mul_norm_fourier_le {n T:Type} [Fintype n] [NormedAddCommGroup T] [NormedSpace ℝ T] [ProperSpace T] {K} (hK:IsCompact K) M {c q:T×EuclideanSpace ℂ n→ ℂ} (hc:ContDiff ℝ ∞ c) (hq:ContDiff ℝ ∞ q) (h:∀ p,p.2∉K→ c p=0):∃ C,∀ b s a D, ‖(s,a)‖≤ 1→ a≠0→ (∀ x∈K, ‖(q (s,x) / a).exp‖≤ D)→ (‖a‖ * (1 + ‖b‖))^M * ‖𝓕 (fun x↦c (s,x)*(...
lemma exists_contDiff_eventuallyEq {Y} [FiniteDimensional ℝ X] [NormedAddCommGroup Y] [NormedSpace ℝ Y] {f:X→ Y} {x} (hf:ContDiffAt ℝ ω f x):∃ g,ContDiff ℝ ∞ g∧g =ᶠ[nhds x] f
-- ... (+4 more declarations in src/Lib/General/LinearAlgebra/SmoothMatrices.lean)
```

### `Lib.General.LinearAlgebra.SubmersionZero`
- **Imports (1):** `Lib.General.LinearAlgebra.Base`
- **Declarations:** `3` theorems/lemmas, `0` definitions/structures
```lean
lemma tensor_eq_zero_of_separating {U V} [AddCommGroup U] [AddCommGroup V] {R ι} [CommRing R] [IsDomain R] [IsPrincipalIdealRing R] [Module R U] [Module R V] [Module.IsTorsionFree R V] {f : ι→ Module.Dual R U} (hf:∀ {a},(∀ i,f i a=0)→ a=0) Z (h:∀ i,TensorProduct.lift (.lsmul R V∘ₗ f i) Z=0):Z=0
lemma norm_mulVec_le {K l m} [NormedField K] [IsUltrametricDist K] [Fintype l] [Fintype m] {M:Matrix l m K} {c} (h:∀ i j, ‖M i j‖≤ c) x (o:0≤ c:=by simp) : ‖M.mulVec x‖≤ c * ‖x‖
lemma eq_zero_of_submersion {E F} [NormedAddCommGroup E] [NormedSpace ℂ E] [CompleteSpace E] [NormedAddCommGroup F] [NormedSpace ℂ F] [CompleteSpace F] {G f} {f' : E→L[ℂ] F} {a} (hG : AnalyticOnNhd ℂ G .univ) (hf : HasStrictFDerivAt f f' a) (h : f'.range = ⊤) (h0 : ∀ᶠ x in nhds a,G (f x)=(0 : ℂ)) y : G y=0
```

### `Lib.General.LinearAlgebra.ValuedMatrix`
- **Imports (1):** `Lib.General.Groups.ValuationPair`
- **Declarations:** `13` theorems/lemmas, `0` definitions/structures
```lean
lemma star_aeval {A} [StarRing R] [Ring A] [StarRing A] [Algebra R A] [StarModule R A] (x:A) q:star (aeval x q)=aeval (star x) (q.map (starRingEnd R))
lemma map_aeval_matrix (Y:Matrix n n R) z:(aeval Y z).map ψ = aeval (Y.map ψ) (z.map ψ)
lemma twistedNorm_map_eq_prod p:∀ z:S[X],twistedNorm (.map σ) p z=∏ i∈range p,z.map (σ ^ i)
lemma aeval_semiconj {y:Matrix m m R} (h:c*x=y*c) (q:R[X]):c*aeval x q=aeval y q*c
lemma commute_conjTranspose_aeval [StarRing R] (x:type_of% x) [IsStarNormal x] {w z:R[X]}:Commute (aeval x w)ᴴ (aeval x z)
lemma charpoly_dvd_charpoly_aeval_comp q:Y.charpoly∣(aeval Y q).charpoly.comp q
-- ... (+7 more declarations in src/Lib/General/LinearAlgebra/ValuedMatrix.lean)
```

### `Lib.General.Measure.HaarModulus`
- **Imports (1):** `Lib.General.LinearAlgebra.ColumnLattices`
- **Declarations:** `10` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def genIndex:MulChar R ℝ
lemma measure_le_of_div_mem {ζ} [IsMulRightInvariant ζ] {E K:Set Z} (h:∀ y∈E,∃ g,∀ z∈E,z / g∈K) : ζ E≤ ζ K
lemma map_restrict_haar_eq [MeasurableSpace G] [MeasurableMul₂ G] [MeasurableInv G] μ [SFinite μ] [μ.IsMulLeftInvariant] [μ.IsMulRightInvariant] η [SFinite η] (π : Z→* G) {O K C} [η.IsMulLeftInvariant] (c:Measurable π) (o:MeasurableSet O) (s:∀ h,∃ g,(∀ x,(g*x∈O↔x∈O)∧(x*g∈O↔x∈O))∧π g=h) (k:MeasurableSet K) (e : π ⁻¹' K∩O=C) : η K•(μ.res...
lemma inv_distribHaarChar_eq_relIndex_div (L:AddSubgroup A) (ho : @IsOpen A _ L) (hc : @IsCompact A _ L) (g:G):(distribHaarChar A g).toReal⁻¹=(g•L).relIndex L / L.relIndex (g•L)
lemma map_haar_eq_smul_of_semiconj (e : B≃ₜ+ A) {ψ φ} (h : ∀ x,e (φ x) = ψ (e x)) {c : ℝ≥0∞} (hc : ν.map ψ = c•ν) (hψ : Measurable ψ := by fun_prop) : μ.map φ = c•μ
lemma map_smul_eq_inv_distribHaarChar_smul (a:G) : ν.map (a•·)=ENNReal.ofReal (distribHaarChar A a)⁻¹•ν
lemma genIndex_eq_inv_distribHaarChar (a:Rˣ):(↑(distribHaarChar R a))⁻¹=genIndex a.1
-- ... (+4 more declarations in src/Lib/General/Measure/HaarModulus.lean)
```

### `Lib.General.Measure.SubgroupIntegral`
- **Imports (1):** `Lib.General.LinearAlgebra.PartialDerivComm`
- **Declarations:** `3` theorems/lemmas, `6` definitions/structures
```lean
abbrev Subgroup.Cocpt
abbrev Subgroup.FixesLeft {W} (F:G→ W)
def IsCutoff β
noncomputable abbrev orbitMeasure
lemma setIntegral_add_mem (F:V→ X) {m}:m∈M→ ∫ x in M,F (m+x) ∂ν = ∫ x in M,F x ∂ν
lemma setIntegral_char (ho : @IsOpen V _ M) {χ : V→ ℂ} (h:∀ x y, χ (x+y) = χ x * χ y):∫ x in M, χ x ∂ν = ite (∀ x∈M, χ x=1) ↑(ν.real M) 0
lemma setIntegral_eq_finsum [IsFiniteMeasureOnCompacts ν] [CompleteSpace X] [T2Space V] (hc : @IsCompact V _ M) (hL : @IsOpen V _ L) {F:V→ X} (hF:∀ x y:M, -x.1+y∈L→ F y=F x):∫ x in M,F x ∂ν = ν.real (L∩M)•∑ᶠ q:M ⧸ L.addSubgroupOf M,F q.out
-- ... (+2 more declarations in src/Lib/General/Measure/SubgroupIntegral.lean)
```

### `Lib.General.NumberTheory.Embeddings`
- **Imports (1):** `Lib.Adelic.Adeles.CoprimeValuation`
- **Declarations:** `3` theorems/lemmas, `0` definitions/structures
```lean
lemma s11_d2 σ : @conjugate E _ σ≠σ
lemma prod_embeddings_eq_prod_pairs [NumberField E] [PlaceEmbedding E] {M} [CommMonoid M] (F:(E→+* ℂ)→ M):∏ σ,F σ = ∏ v,F (Φ v)*F (conjugate (Φ v))
lemma s11_p6 (P:E[X]) σ : (P.map (conjugate σ)).roots=(P.map σ).roots.map star
```

### `Lib.General.NumberTheory.FundamentalDomains`
- **Imports (1):** `Lib.Shimura.Uniformisation.PeriodLattice`
- **Declarations:** `3` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_fundamental_domain_classLattice (t:RealVectors E n) (ht:IsUnit t) (m:GL n (𝔸f E)):∃ F,MeasurableSet F∧volume.real F=(∏ w, ‖∏ j,t j w‖ ^ 2) / genIndex m.1.det / volÔ E^Fintype.card n∧∀ x,∃! l:classLattice m⁻¹ ⊥ (.smulLeft ht.unit),l.1+x∈F
lemma Filling.existsUnique_mul_mem_box {G ι} [Group G] [Fintype ι] {V : ι→ AddGrpCat} (deg : ι→ ℕ) (c:G→ ∀ i,V i) (inj:c.Injective) (Γ : Subgroup G) (L:∀ _,AddSubmonoid _) F (hF:∀ i v,∃! l:L i,l.1+v∈F i) (hL':∀ i,∀ l∈L i,∃ γ : Γ,c γ i=l∧∀ j≠i,deg j≤ deg i→ c γ j=c 1 j) (hL:∀ (γ : Γ) i,(∀ j,deg j < deg i→ c γ j=c 1 j)→ c γ i∈L i∧∀ x,c (...
lemma Filling.exists_fundamental_domain_im_skew [StablyUnram E] (t:_→ ℝ) (ht:∀ v,t v≠0):∃ F,MeasurableSet F∧volume.real F=(∏ v, |t v|) * √√|NumberField.discr E|∧∀ x,∃! l:(skewAdjoint (𝓞 E)).map (.mk' (fun s v↦t v*(Φ v s.val).im) (by simp [funext_iff,mul_add])),l.1+x∈F
```

### `Lib.General.NumberTheory.LocalProduct`
- **Imports (2):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.Topology.LocalDefs`
- **Declarations:** `1` theorems/lemmas, `1` definitions/structures
```lean
abbrev LocProd (P:Finset (FinPlace E))
lemma mem_O_locProd {x:LocProd P}:x∈SemilocalField.O↔∀ i,v (x i)≤ 1
```

### `Lib.General.NumberTheory.QuadFieldSplitting`
- **Imports (2):** `Lib.General.Analysis.ZpowSum`, `Lib.General.NumberTheory.Embeddings`
- **Declarations:** `29` theorems/lemmas, `13` definitions/structures
```lean
def chiK:DirichletCharacter ℤ d
def quadTwist
def entireL
def chowlaSelbergConst
lemma chiK_eq_legendreSym (n:ℕ):chiK d n=legendreSym d n
lemma totient_mul_totient_le_finrank [NeZero d] [NumberField M] (c:n.Coprime d) (hx:IsPrimitiveRoot x n) (hy:IsPrimitiveRoot y d):d.totient*n.totient≤ finrank ℚ M
lemma sqrtNegD_sq:sqrtNegD d^2 = -d
lemma y7:IsIntegral ℚ (I * √d)
-- ... (+34 more declarations in src/Lib/General/NumberTheory/QuadFieldSplitting.lean)
```

### `Lib.General.NumberTheory.UpsilonValues`
- **Imports (2):** `Lib.Adelic.Unitary.CongruenceLevel`, `Lib.ClassField.HeckeCharacter.CharacterDefs`
- **Declarations:** `6` theorems/lemmas, `4` definitions/structures
```lean
class SplittingChar
class WeilData extends StablyUnram E,SplittingChar E
noncomputable def scaleIdele:(𝔸 E)ˣ
def traceOne:E
lemma j_ne_zero:(j:E)≠0
lemma _root_.exists_reduction_and_idele_generator {E:Type*} [Field E] [NumberField E] {I} (hI:I≠⊥):∃ ρ : Ô E→+* _ ⧸ I,(∀ a, ρ (algebraMap (𝓞 E) _ a)=a)∧(∀ {x}, ρ x=0↔x∈I.map (algebraMap ..))∧∃ t:_ˣ,(t.1∈Ô E∧(∀ w,¬I≤ ↑w→ t.1 w=1)∧∀ x, ρ x=0↔t⁻¹.1*x∈Ô E)∧(∀ w,v (t.1 w) = .exp (-multiplicity w.1 I))∧∀ y,(∀ c∈I,c•y∈Ô E)↔t.1*y∈Ô E
lemma _root_.upsilon_toAdele : υ.1 (x.map (toAdele (E:=E)):(𝔸 E)ˣ)=1
lemma _root_.upsilon_eq_prod_mul_of_v_eq {x:(𝔸 E)ˣ} y (h:∀ w,v (x.1.2 w)=v (y.1 w)) : υ.1 x=(∏ w,x.1.1 w / ‖x.1.1 w‖) * υ.1 (finIdeleIncl y)
-- ... (+2 more declarations in src/Lib/General/NumberTheory/UpsilonValues.lean)
```

### `Lib.General.NumberTheory.ZeroSymmetry`
- **Imports (1):** `Lib.General.Analysis.OstrowskiTaussky`
- **Declarations:** `6` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_procyclic_generator {ℓ Γ} [Fact (Prime ℓ)] [Group Γ] [TopologicalSpace Γ] [CompactSpace Γ] [ContinuousMul Γ] (κ : Γ→* ℤ_[ℓ]ˣ) (hκ : Continuous κ) (h₂:∀ g,4∣(κ g).1 - 1):∃ γ,∀ S≥ κ.ker,S.IsOpen→ γ∈S→ ∀ g,g∈S
lemma classNumber_le F [Field F] [NumberField F]:classNumber F≤ (2^finrank ℚ F*(discr F).natAbs)^(finrank ℚ F+1)
lemma sum_eq_add_sum_units {N} [Fact N.Prime] {V} [AddCommMonoid V] (f:ZMod N→ V):∑ c,f c=f 0+∑ c:_ˣ,f c.1
lemma prod_euler_factor_ne_zero {M:ℕ} {s:ℂ} (h0:s.re≠0):∏ p∈M.primeFactors,(1 - χ p*p^(-s))≠0
lemma exists_isPrimitive_changeLevel_eq:∃ M f ψ,NeZero M∧IsPrimitive ψ∧changeLevel (f:M∣N) ψ = χ
lemma LFunction_one_sub_eq_zero s (h0:s.re≠0) (h1:s≠1) (hs:LFunction χ s=0) : χ.gammaFactor s=0∨LFunction χ⁻¹ (1 - s)=0
```

### `Lib.General.Topology.LocalDefs`
- **Imports (2):** `Lib.Adelic.Witt.FrameAction`, `Lib.Weil.GaussSum.LocalHomUnit`
- **Declarations:** `4` theorems/lemmas, `6` definitions/structures
```lean
def schwartzBruhat s
class SemilocalField F extends CommRing F,TopologicalSpace F,MeasureSpace F,IsTopologicalRing F, PolishSpace F,LocallyCompactSpace F,BorelSpace F,volume.IsAddHaarMeasure
abbrev IsIntegralUnit (x:F)
noncomputable def invOnUnits x
lemma schwartzBruhat.comp [T2Space X] {t:Set Y} (h : φ∈schwartzBruhat s) {f} g (hs:s.MapsTo g t) (hf:Continuous f:=by fun_prop) (hg:Continuous g:=by fun_prop) (hi:g.LeftInverse f:=by intro;aesop) : φ∘f∈schwartzBruhat t
lemma schwartzBruhat.isLocallyConstant_curry (h : φ∈schwartzBruhat s) (f : Γ→ Y→ X) (g : Γ→ X→ Y) (hi:∀ γ y,g γ (f γ y)=y:=by simp) (hf:Continuous ↿f:=by fun_prop) (hg:Continuous ↿g:=by fun_prop):IsLocallyConstant fun γ y↦φ (f γ y)
lemma integral_mem_of_isLocallyConstant [MeasurableSpace Y] [BorelSpace Y] [CompactSpace Y] (μ : Measure Y) [IsFiniteMeasure μ] {f:Y→ Z→ ℂ} (l:IsLocallyConstant f) {P:Submodule ℂ _} (h:∀ g,f g∈P):(∫ g,f g · ∂μ)∈P
lemma isIntegralUnit_iff_isUnit {u:V.O}:IsIntegralUnit u.1↔IsUnit u
-- ... (+2 more declarations in src/Lib/General/Topology/LocalDefs.lean)
```

## Lib.LocalGL

### `Lib.LocalGL.Green.CuspidalAtScalars`
- **Imports (2):** `Lib.General.Combinatorics.Average`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Declarations:** `85` theorems/lemmas, `34` definitions/structures
```lean
def virtualChars
def IsCentralProj (e:ℂ[H])
noncomputable def piTensorElem:(∀ i,ℂ[G i])→* ℂ[∀ i,G i]
def SimClass
lemma IsChar.mul:IsChar χ→ IsChar ψ→ IsChar (χ * ψ)
lemma isChar_monoidHom (l:G→* ℂ):IsChar l
lemma isChar_of_mem_virtualChars (h:f∈virtualChars ℕ G):IsChar f
lemma IsChar.comp (p:H→* G):IsChar (χ∘p)
-- ... (+111 more declarations in src/Lib/LocalGL/Green/CuspidalAtScalars.lean)
```

### `Lib.LocalGL.Green.GreenTau`
- **Imports (1):** `Lib.LocalGL.Green.CuspidalAtScalars`
- **Declarations:** `15` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def charName:MulChar k ℂ≃* kˣ
private lemma v6:∃ e,thetaChar T Q x=T^e∧T x=exp (2*Real.pi*I / (Q - 1 :))^e
lemma thetaChar_apply_pow {m a N} (hN:N≠0) (hm:N=(Q - 1)*m) (h:T z=exp (2*Real.pi*I / N)^a):thetaChar T Q x (z^m)=(T^a) x
lemma r4:y^(Q - 1)=1→ z^(Q - 1)=1→ thetaChar T Q (x*y) z=thetaChar T Q x z*thetaChar T Q y z
lemma s11_j8 {m r a} (h:2≤ m) (e:m=Q^r) (o:x^a=y):z^(m - 1)=1→ thetaChar T m y z=thetaChar T Q x (z^∑ i∈.range r,Q^i)^a
lemma thetaChar_charName χ y : thetaChar T (.card k) (algebraMap k K (charName T χ)) (algebraMap k K y) = χ y
lemma charName_pow_eq_one {T} [IsFaithfulMulChar K T] {χ M} (h : χ ^ M=1):(charName T χ).1^M=(1:k)
-- ... (+9 more declarations in src/Lib/LocalGL/Green/GreenTau.lean)
```

### `Lib.LocalGL.Green.LabelIdempotents`
- **Imports (2):** `Lib.Adelic.Witt.SpaceOperations`, `Lib.LocalGL.Green.GreenTau`
- **Declarations:** `50` theorems/lemmas, `12` definitions/structures
```lean
def DescendsOnCoset (j:G→ E) (h:E→ ℂ) (f:G→ ℂ)
private noncomputable def w8 s t
private noncomputable def j5 (ρ : E'→* E) f s
structure Q0 (j:G→* E) (r:G→ E)
lemma IsLabel.q9 [IsAlgClosed K] {p:ℕ→ _→ Prop} (hc:IsLabel r c) (h1:p 0 1) (h:∀ P r c (ξ : K),P.Monic→ Irreducible P→ P.coeff 0≠0→ P.aeval ξ = 0→ p r c→ p (P.natDegree+r) (P*c)):p r c
lemma IsLabel.map (hc:IsLabel r c):IsLabel r (c.map (algebraMap k K))
lemma labelChar_degree_bounds (hc:IsLabel (card n) c):let d
private lemma x3 {u y} (e : π u = π y) s t:w8 π (y*s*y⁻¹) (u*t*u⁻¹)=w8 π s t
-- ... (+54 more declarations in src/Lib/LocalGL/Green/LabelIdempotents.lean)
```

### `Lib.LocalGL.Iwahori.ExponentOfLabel`
- **Imports (2):** `Lib.LocalGL.Green.LabelIdempotents`, `Lib.LocalGL.Iwahori.SortedExponents`
- **Declarations:** `9` theorems/lemmas, `0` definitions/structures
```lean
lemma sum_evalGL_prod_eq_zero_iff [LinearOrder ι] (b:n→ ι) [Fintype ι] {F : ι→ _} (hF:∀ a,Lift ℕ (F a) (F a)) (A:GL n k→ End ℂ V) {v} (h:∀ g x,A g (A x v)=A (g*x) v):∑ᶠ g,star ((∏ a,(F a).rankPart (Fintype.card {i // b i=a})).evalGL g)•A g v=0↔∀ y,∑ᶠ p,star (∏ a,(F a).evalGL (blockHom b a p))•A (p*y) v=0
lemma evalGL_detChar χ (g:GL n k):(detChar χ).evalGL g = χ g.1.det
private lemma r6 [Finite L] (hP:Irreducible P) (hL:IsLabel r P) (hx:aeval x P=0) (hn:finrank k L=r):∃ Φ : GalSemidirect k k' (Fin r)→ ℂ,IsChar Φ∧DescendsTo Φ (greenCuspidal k (thetaChar T (.card k^r) x)).mulMu∧DescendsTo Φ ((-1:ℂ)^r•(labelChar T (P.map (algebraMap k k'))).mulMu)
lemma b1 {c:k'[X]} (hc:IsLabel r c) (g:GL n k'):(labelChar T c).evalGL (g.map σ)=(labelChar T (c.map σ)).evalGL g
lemma lift_detChar {χ χ'} (h:(charName T χ').1=algebraMap k k' (charName T χ).1):Lift ℕ (detChar χ) (detChar χ')
lemma fixed_eq_range_iff_ne_one (hp:(finrank k L).Prime) {σ : Gal(L/k)}:HasFixedField k σ↔σ≠1
-- ... (+3 more declarations in src/Lib/LocalGL/Iwahori/ExponentOfLabel.lean)
```

### `Lib.LocalGL.Iwahori.HeckeCounts`
- **Imports (1):** `Lib.LocalGL.Iwahori.SortedExponents`
- **Declarations:** `12` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def iwahoriDegree:ℂ
private def q2 r j
noncomputable def partialHecke r j
lemma hecke_dominant_eq_iwahoriDegree_smul [IsSmoothRep ρ] {t} (ht:t∈dominantTorus) (hx:x∈levelSpace ρ proIwahori):heckeFun ρ proIwahori ((iwahoriDoubleCoset t).indicator 1) x=iwahoriDegree t•compactMean ρ proIwahori (ρ (diagGL t) x)
lemma coe_normAbsChar_locField (x:(LocField w)ˣ):(normAbsChar x).1 = ‖x.1‖
lemma heckeCoset_mulSingle_zero_eq (hϖ : v ϖ.1=exp (-1)) [IsSmoothRep ρ] [NeZero N] (h:x∈levelSpace ρ proIwahori):let t
private lemma p2:(k∈blockParahoric (· + 1 - m)→ (k*g∈q2 m j↔g∈q2 m j))∧(k∈Kw (Fin N) w→ (g*k∈q2 m j↔g∈q2 m j))
private lemma z9:HasFiniteCosets (A:=ℂ) (Kw (Fin N) w) ((q2 m j).indicator 1)
-- ... (+7 more declarations in src/Lib/LocalGL/Iwahori/HeckeCounts.lean)
```

### `Lib.LocalGL.Iwahori.SortedExponents`
- **Imports (1):** `Lib.Shimura.IntegralModel.NeatLevel`
- **Declarations:** `28` theorems/lemmas, `5` definitions/structures
```lean
def s08_r8:Representation ℂ G (G→ ℂ)
def IsOperatorOf f
abbrev cyclicSpan y
def smoothVectorRep [TopologicalSpace G] [IsTopologicalGroup G]
lemma coeff_heckePoly {R} [CommRing R] q N t j:(@heckePoly R _ q N t).coeff j=(ite (j≤ N) ((-1)^(N - j)*q^(N - j).choose 2) 0:ℤ)*t (N - j)
lemma HasHeckePolyAt.isMonicOfDegree {f:Gf E n→ M→ ℂ} (hf:f≠0) {w hw P}:HasHeckePolyAt f w hw P→ P.IsMonicOfDegree (Fintype.card n)
lemma r9 {k g}:k∈K→ indicator K 1 (k*g)=(indicator K 1 g:ℂ)
lemma IsOperatorOf.t3 {φ a s} (hF:HasFiniteCosets J F) (e : φ = heckeFun (s08_r8.comp a) J F f):IsOperatorOf π K T f→ IsOperatorOf π K ((heckeFun (π.comp a) J F).restrict s*T) φ
-- ... (+25 more declarations in src/Lib/LocalGL/Iwahori/SortedExponents.lean)
```

### `Lib.LocalGL.TaylorWiles.AuxPlaceOperators`
- **Imports (1):** `Lib.LocalGL.TaylorWiles.HeckeAlgebra`
- **Declarations:** `6` theorems/lemmas, `3` definitions/structures
```lean
abbrev s11_x4
def localOps:Subalgebra EllAdicIntegers (D.integralEnd Q.w)
def residueRep:(∀ j,GL (Fin (card n)) (ResField (Q.w j)))→* D.integralEnd Q.w
lemma mem_baseLevel_iff_residueRep_fixed {y} : ↑y∈D.formsOfLevel ![]↔∀ g,(D.residueRep Q g).1 y=y
lemma localOps.commute_heckeAction {a} (ha:a∈D.localOps Q j) t:Commute (BaseLevel.heckeAction t) a
lemma residueRep_mulSingle (k : Kw _ _) y : ((D.residueRep Q (mulSingle j (reduceGL k))).1 y).1=localFormRep V κ (Q.apart.2 j j) k y
lemma residueRep_mem_localOps:∀ g,D.residueRep Q (mulSingle j g)∈D.localOps Q j
lemma exists_localOps_aeval_hecke {a} (ha:a∈D.localOps Q j) g (G:EllAdicIntegers[X]):let ρ
-- ... (+1 more declarations in src/Lib/LocalGL/TaylorWiles/AuxPlaceOperators.lean)
```

### `Lib.LocalGL.TaylorWiles.HeckeAlgebra`
- **Imports (1):** `Lib.Adelic.CuspForms.BaseLevel`
- **Declarations:** `6` theorems/lemmas, `4` definitions/structures
```lean
noncomputable def diagOp:End ℂ (V.forms κ)
noncomputable def systemAction:(D.Eigensystem L→ PadicAlgCl ℓ)→ₐ[EllAdicIntegers] D.FormEnd L
noncomputable def heckeAlgebra L
noncomputable def heckeAction:D.heckeAlgebra L→ₐ[EllAdicIntegers] D.integralEnd L
lemma eventually_isOffLevel:∀ᶠ w in .cofinite,D.IsOffLevel L w
lemma formsOfLevel_le_levelSpace:D.formsOfLevel L≤ levelSpace (V.formTranslation κ) (Kf .. ⊓ trivialOn n ↑((Set.finite_range L).toFinset∪D.S))
lemma diagOp_apply x {f} (m:f∈x.1.1):diagOp t f = ιℓ.symm (t x)•f
lemma formsOfLevel_le_of_eigensystem {N} (H:∀ x:D.Eigensystem L,x.1.1 ⊓ D.formsOfLevel L≤ N):D.formsOfLevel L≤ N
-- ... (+2 more declarations in src/Lib/LocalGL/TaylorWiles/HeckeAlgebra.lean)
```

### `Lib.LocalGL.TraceFormula.ChangingSigns`
- **Imports (3):** `Lib.ClassField.Global.CMNorms`, `Lib.GaloisRep.BaseChange.BaseChangePlaces`, `Lib.Shimura.IntegralModel.NeatLevel`
- **Declarations:** `6` theorems/lemmas, `2` definitions/structures
```lean
def IsEllipticSimilitude (ν : ℚ) (y:GL n E) β
def HasSignType (ε : _→ n→ ℤˣ) ν (y:GL n E) (F:Set _) (x:GL n (𝔸f E))
lemma finite_isSignedFrame_classes {E n} [Field E] [CMBase E] [Fintype n] {V} (hV:V.IsOpen):(DoubleCoset.mk toFinGL.range (GU E n ⊓ V) '' {x | ∃ ℓ,IsSignedFrame x ℓ}).Finite
lemma roots_eq_map_numberedRoots (h:y.1.charpoly.Separable) t:(y.1.charpoly.map t).roots=(@univ n).1.map (numberedRoots t y.1.charpoly)
lemma isRoot_numberedRoots (h:y.1.charpoly.Separable) t (i:n):(y.map t).1.charpoly.IsRoot (numberedRoots t y.1.charpoly i)
lemma eval_interpolate_univ_node (r:n ↪ ℂ) f i:(interpolate univ r f).eval (r i)=f i
lemma exists_eigenbasis_diag_form {ν β} (h:IsEllipticSimilitude ν y β) w (σ : Perm n):let x i
lemma exists_hasSignType_mul_iff (η : Z→ InfinitePlace E→ n→ _) (hη : ∀ μ,∏ w,∏ i, η μ w i=1) K:∃ e:Perm (orbitRel.Quotient (GL n E) (MarkedTriple K Z)),∀ y μ,∃ U,(∀ ν ε F x,HasSignType (ε * η μ) ν y F x↔HasSignType ε ν y F (U*x))∧(∀ z,Commute y z→ Commute (toFinGL z) U)∧∀ q,e ⟦(q,y, μ)⟧ = ⟦(U•q,y, μ)⟧
```

### `Lib.LocalGL.TraceFormula.TraceComparison`
- **Imports (4):** `Lib.Adelic.CuspForms.ReproducingKernel`, `Lib.DiscreteSeries.Character.FormalDegree`, `Lib.LocalGL.TraceFormula.ChangingSigns`, `Lib.Weil.Periods.FiniteBesselGroup`
- **Declarations:** `7` theorems/lemmas, `3` definitions/structures
```lean
def frameClass (a:_×GL n E)
def geometricTerm (k:_→ ℂ) (Ω : Set _) γ x
def orbitalIntegral k Ω c
lemma frameClass_eq_iff {x x':GL n (𝔸f E)} {y y'}:frameClass (x,y)=frameClass (x',y')↔∃ z,x⁻¹*toFinGL z*x'∈U 1∧z*y'*z⁻¹=y
lemma mem_U_one_iff_gram_eq {y z β} (k:y.1ᴴ * .map β (algebraMap ..)*y.1=1):V.xFin⁻¹*toFinGL z*y∈U 1↔z.1ᴴ * V.J*z.1 = β
lemma measurable_geometricTerm (hΩ : IsCompact Ω) (hm:Measurable k) γ : Measurable (V.geometricTerm k Ω γ)
lemma irreducible_charpoly_of_local {γ x}:x⁻¹*V.embFin γ * x∈Ω→ Irreducible γ.1.1.charpoly
lemma orbitalIntegral_unfold [Nonempty n] (j:∃ C,∀ g, ‖k g‖ * (∏ w, ‖(g w).1.1‖)^B≤ C) (hm:Measurable k:=by fun_prop):(∀ γ,let S:=(centralizer {γ}).map V.ratEmbed;let F:=V.geometricTerm k Ω γ;S.FixesLeft F∧ Integrable F S.qms∧V.orbitalIntegral k Ω (frameClass (V.xFin, γ))=S.qms[F])∧HasSum (V.orbitalIntegral k Ω) V.quotMeasure[(∑' γ,V.g...
-- ... (+2 more declarations in src/Lib/LocalGL/TraceFormula/TraceComparison.lean)
```

## Lib.PadicComparison

### `Lib.PadicComparison.Crystalline.PeriodLifting`
- **Imports (2):** `Lib.Cohomology.ProperBaseChange.ValuativeDensity`, `Lib.PadicHodge.PeriodRings.BdR`
- **Declarations:** `35` theorems/lemmas, `17` definitions/structures
```lean
abbrev IsDerivedComplete
abbrev ModShortExact (a:S) (q:moduleCoeff Φ ⟶ G)
abbrev IsBijOnCompletion (p:ℕ) (j:X→ₗ[W] E)
def algCompletion.of : 𝟭 _ ⟶ algCompletion S p
lemma IsDerivedComplete.of_isAdicComplete (_:IsAdicComplete (span {π}) X):IsDerivedComplete π X
lemma IsDerivedComplete.exists_eq_of_approx (hD:IsDerivedComplete π X) (hF:IsDerivedComplete π E) (f:E→ₗ[W] X) (g:F→ X) (h:∀ x,∃ n y,g x=f n + π•g y) x:∃ n,f n=g x
lemma IsDerivedComplete.pi {ι} (h:IsDerivedComplete π X):IsDerivedComplete π (ι→ X)
lemma IsDerivedComplete.of_retract (hF:IsDerivedComplete π E) m (a:E→ₗ[W] X) (b:X→ₗ[W] E) (h:∀ x,a (b x) = π ^ m•x):IsDerivedComplete π X
-- ... (+44 more declarations in src/Lib/PadicComparison/Crystalline/PeriodLifting.lean)
```

### `Lib.PadicComparison.Descent.AlmostAcyclic`
- **Imports (3):** `Lib.Cohomology.Etale.RelativeChains`, `Lib.General.Geometry.OpenSubfunctors`, `Lib.PadicComparison.Crystalline.PeriodLifting`
- **Declarations:** `19` theorems/lemmas, `5` definitions/structures
```lean
def tensorPush
abbrev relFreeAbOfHom
def perfectAlmostCoeff : PerfectAlg S ⥤ ModuleCat S
def perfectAlgAlong : PerfectAlg b.1
lemma exists_cell_over {B} [CommRing.{0} B] {m} (_ : IsPrime m) (h : IsSMulRegular B p) (hp : ↑p ∈ m) : ∃ W, ∃ (_ : CommRing W) (_ : IsCell p W) (y : B →+* W), ∀ z ∈ m, ¬IsUnit (y z)
lemma FP.isClosedClass : @IsClosedClass C _ FP
lemma isAffinelyCovered_reprBy B : IsAffinelyCovered ι (reprBy B)
lemma IsAffinelyCovered.devissage_bijective {M N f} (h : @Devissage C _ M N f) (rp : ∀ c, AllBijective (f (freeAb.obj (reprBy c)))) (k : IsAffinelyCovered ι Y) : AllBijective (f (freeAb.obj (ι ⋙ Y)))
-- ... (+16 more declarations in src/Lib/PadicComparison/Descent/AlmostAcyclic.lean)
```

### `Lib.PadicComparison.Duality.IntegrationOverLine`
- **Imports (1):** `Lib.Cohomology.ProjectiveLine.LineChernClass`
- **Declarations:** `13` theorems/lemmas, `12` definitions/structures
```lean
def projLinePow.component {ι} (q : (ringOf g ⋙ projLinePow ι).sections) (i : ι) : (projLineAlong g).sections
def topPoints:Subfunctor X
def atSection:relFreeAb (I.whisker (sectionLift g q)).topLocus ⟶ g ⋙ relFreeAb I.topPoints
def zerosEquiv
lemma exists_move_kernel (K:TorsionCoeff g) (hQ:∀ c m,m.IsMaximal→ ∃ d f,RingHom.ker ((ringOf g).map (f:c ⟶ d)).hom=m) (t:(_→ (projLineAlong g).sections)→ (g ⋙ X).sections) (h:∀ {r r'} c,(∀ j,(r j).1 c=(r' j).1 c)→ (t r).1 c=(t r').1 c):∀ q q' (δ : TotalH _ K.F),∃ δ',∀ C' [Category C'] (φ : C' ⥤ C) (Θ : Theory (φ ⋙ g)) T w,mapThenComp ...
lemma map_restrictAlong_restrictAlong:map (restrictAlong ψ) (map (restrictAlong φ) x)=map (restrictAlong (ψ ⋙ φ)) x
lemma lineBasis_naturality T i (x:TotalH S _):mapThenComp _ (M'.lineBasis i).toTotalH (mapThenComp (restrictAlong φ) T x)=mapThenComp (restrictAlong (precomp φ _)) (.map (restrictAlong (elementsProj _)) T) (mapThenComp _ (M.lineBasis i).toTotalH x)
lemma bijective_iff_of_hasUnivPoints {Y Y'} {u:Y' ⟶ φ ⋙ Y} (k:(Comparison.of φ β).HasUnivPoints u):IsLerayHirschBasis M.lineBasis (freeAb Y)↔IsLerayHirschBasis M'.lineBasis (freeAb Y')
-- ... (+17 more declarations in src/Lib/PadicComparison/Duality/IntegrationOverLine.lean)
```

### `Lib.PadicComparison.HodgeTate.GaloisTwist`
- **Imports (1):** `Lib.PadicComparison.HodgeTate.HodgeTatePairs`
- **Declarations:** `13` theorems/lemmas, `9` definitions/structures
```lean
abbrev PairH N
noncomputable def hodgeTateMap (h:ℕ):HodgeH N q→ₗ[k] PairH N
noncomputable def PairH.map:PairH N→ₗ[k] PairH N'
noncomputable def restrictToPairs:H (genericOver ⋙ N) genericCoeff n→ₗ[k] PairH N
lemma restrictToPairs_map x:restrictToPairs (.map _ (genericOver.whiskerLeft α) n x) = .map α (restrictToPairs x)
lemma hodgeTateMap_map:hodgeTateMap h (.map α x) = .map α (hodgeTateMap h x)
lemma hodgeTateMap_scale t (x:HodgeH N q):hodgeTateMap h (.scale t x) = t^h•hodgeTateMap h x
lemma HodgeTatePair.contractionPow_cup l (x:H M _ a) (y:TotalH L _):comp (.cup x.toTotalH y) (pullbackAlong wedgePairing (contractionPow l))=∑ h∈range (l+1),l.choose h•(-1:k)^((a+h)*(l - h))•cross (comp y (contractionPow (l - h))) (comp x.toTotalH (contractionPow h))
-- ... (+14 more declarations in src/Lib/PadicComparison/HodgeTate/GaloisTwist.lean)
```

### `Lib.PadicComparison.HodgeTate.HodgeTatePairs`
- **Imports (2):** `Lib.Cohomology.Duality.Contraction`, `Lib.PadicComparison.Crystalline.PeriodLifting`
- **Declarations:** `16` theorems/lemmas, `31` definitions/structures
```lean
class EmbeddedInQpBar (p : outParam ℕ) (k : outParam Type) [Field k] extends ThePrime p, Algebra k (PadicAlgCl p), CharZero k
def structMap
def thetaGeneric : Localization.Away (p : WittVector p c.TiltRing) →+* c.GenericRing
abbrev Thickening
lemma structMap_coe x : c.structMap x.1 = algebraMap _ _ (c.structureMap x)
lemma thetaGeneric_algebraMap_ainf a : c.thetaGeneric (algebraMap _ _ a) = c.structMap (theta a)
lemma thetaGeneric_mu : c.thetaGeneric (algebraMap _ _ mu) = 0
lemma thetaGeneric_spec : Surjective c.thickeningProj ∧ ker c.thetaGeneric = span {algebraMap _ _ xi}
-- ... (+39 more declarations in src/Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean)
```

### `Lib.PadicComparison.HodgeTate.HodgeTateVectors`
- **Imports (4):** `Lib.Cohomology.SmoothBaseChange.SmoothBaseChange`, `Lib.PadicComparison.HodgeTate.GaloisTwist`, `Lib.PadicHodge.Crystalline.RegularityFrobenius`, `Lib.Shimura.AbelianScheme.Specialisation`
- **Declarations:** `30` theorems/lemmas, `14` definitions/structures
```lean
abbrev crysPeriodCoeff:AbFunctor (CrysTest Amax)
class CrysPeriodAlgebra extends Algebra Ainf Amax,IsPeriodRingPair p Amax Bcris
def ocToAmaxModPd [h:CrysPeriodAlgebra]:OC→+* _ ⧸ pdIdeal Amax
def crysThickening:PadicTest ⥤ CrysTest Amax
lemma ocToAmaxModPd_untilt [h:CrysPeriodAlgebra] t:ocToAmaxModPd t.untilt=h.algebraMap (teichmuller p t)
lemma exists_crysPeriodAlgebra {N} {y:OC} (hy : ↑p∣y^N):∃ h:CrysPeriodAlgebra,IsScalarTower ℤ_[p] Ainf Amax∧(∀ (m:FrobGal) a,m•h.algebraMap a=h.algebraMap (m•a))∧ocToAmaxModPd y=0
lemma exists_etale_lift B [CommRing B] [Algebra D B] [e:Etale D B] (s:Surjective (algebraMap C D)):∃ T:CommAlg C,Etale C T∧Nonempty (D⊗[C] T≃ₐ[D] B)
lemma perfectRing_of_etale [Etale C D] [k:PerfectRing C p] (h:(p:C)=0):PerfectRing D p
-- ... (+36 more declarations in src/Lib/PadicComparison/HodgeTate/HodgeTateVectors.lean)
```

### `Lib.PadicComparison.Primitive.TiltedTheory`
- **Imports (2):** `Lib.PadicComparison.Descent.AlmostAcyclic`, `Lib.PadicComparison.HodgeTate.HodgeTatePairs`
- **Declarations:** `0` theorems/lemmas, `4` definitions/structures
```lean
def locConstToTilt:genericTest ⋙ testIncl ⋙ locConstAlg ⟶ tilt ⋙ restrictAlg _ _
abbrev oFlatLocConst
def primitiveMap:genericTest ⋙ oFlatLocConst ⟶ tilt
def tiltTheory (ac:IsAcyclicOnPerfect (moduleCoeff (tensorCoeff M))) : Theory (genericTestOver Ω)
```

## Lib.PadicHodge

### `Lib.PadicHodge.BlochKato.BlochKato`
- **Imports (1):** `Lib.PadicHodge.WachGamma.KisinModuleDefs`
- **Declarations:** `11` theorems/lemmas, `0` definitions/structures
```lean
lemma InClass.of_cyclotomic_pow c (h:∀ g x,L.ρ g x = χ g^c•x:=by simp):InClass F ⊥ (fun _↦{-c}) L
lemma jump_tateDual (h:IsPotCrys L.ρ) γ u:jump L.tateDual.ρ γ u=jump L.ρ γ (-u - 1)
lemma InClass.of_jointly_injective {ι} [Fintype ι] {M : ι→ _} (h:∀ a,InClass F K U (M a)) (f:∀ _,Y→ₗ[O] _) (hf:∀ a g x,f a (Y.ρ g x)=(M a).ρ g (f a x)) (hi:∀ x,(∀ a,f a x=0)→ x=0):InClass F K U Y
lemma InClass.dual:InClass F (K ·⁻¹) (U · |>.image (-· - 1)) Y.tateDual
lemma InClass.tensor:InClass F ⊥ (fun g↦.image₂ (· + ·) (U g) (U' g)) (Y.tensor L)
lemma exists_isKilledBy_tateDual_tensor {s q r} (hs:IsWeilPair (toGp s) 0) (m:Monic q) (m':Monic r) (k:K s (q.map (algebraMap ℤ_[p] _))) (k':K' s (r.map (algebraMap ℤ_[p] _))):∃ e,Monic e∧e.natDegree≤ q.natDegree*r.natDegree∧IsKilledBy (tateDual (Y.tensor L)).ρ s⁻¹ 0 (e.map (algebraMap ℤ_[p] _))
-- ... (+5 more declarations in src/Lib/PadicHodge/BlochKato/BlochKato.lean)
```

### `Lib.PadicHodge.Characters.LocalCharacters`
- **Imports (3):** `Lib.ClassField.Global.Avatars`, `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.PadicHodge.Crystalline.GoodCriterion`
- **Declarations:** `11` theorems/lemmas, `1` definitions/structures
```lean
def AvatarCompatAt
lemma eval₂_eq_zero_of_pos_pow {K A n} [Field K] [Ring A] {g:K→+* A} {α a:Fin n→ K} (S T:Subring.centralizer (.range g)) (u:(∏ i,(X - C (a i))).eval₂ g T=0) (o:∀ i,a i≠0) (h:∀ k > 0,(∏ i,(X - C (α i*a i^k))).eval₂ g (S.1*T^k)=0) : (∏ i,(X - C (α i))).eval₂ g S=0
lemma local_clauses_of_retract {ℓ} [ThePrime ℓ] [PadicIso ℓ] {E E' m m'} [Fintype m] [Fintype m'] {P:Matrix m' m (PadicAlgCl ℓ)} {P':Matrix m m' (PadicAlgCl ℓ)} [Field E] [Algebra E Ω] [Field E'] [EmbeddedNumberField E'] {r:GalRep ℓ E m} {r':_→* GL m' _} {A} (c : Ω≃+* Ω) i (hi:∀ x,c (algebraMap E' Ω (i x))=algebraMap E Ω x) {φ : _→* Ga...
lemma local_clauses_twist {ℓ} [ThePrime ℓ] [PadicIso ℓ] {E m} [Field E] [Algebra E Ω] [Fintype m] {r r':GalRep ℓ E m} A {μ} (h:∀ g,(r' g).1=(μ g).1•(r g).1):let ν
lemma exists_unramified_period [Free ℤ_[p] T] [Module.Finite ℤ_[p] T] (a:T) (h:∃ e:ℕ,↑p∣(1 - a)^e):∃ y:Ainf⊗[ℤ_[p]] T,IsUnit y∧(∀ m:FrobGal,∃ o,m•y=1⊗ₜ o*y)∧ ∀ s k,IsWeilPair s k→ (ofAdd k,s)•y=y∧s•y=1⊗ₜ a^k*y
lemma isPotCrys_of_unramified_char [Algebra (PadicAlgCl p) T] [IsScalarTower ℤ_[p] (PadicAlgCl p) T] (hj:IsOpenEmbedding 𝒥.toGp) (c:Continuous ν) (hI:∀ᶠ g in 𝓝 1,IsWeilPair (toGp g) 0→ ν g=1) {ρ : Γ→* End _ T} (e:∀ g x, ρ g x=(ν g).1•x):IsPotCrys ρ∧jump ρ = jump (1 : Γ→* End _ T)∧∀ s k,IsWeilPair (toGp s) k→ IsKilledBy ρ s k (X - C (ν ...
lemma JumpsRelAt.congr {r:GalRep ℓ E m} {R J J'} (hA:IsPlaceOver A w) (h:JumpsRelAt r A R J) (h':∀ τ,inducedPrime τ = w→ J τ = J' τ):JumpsRelAt r A R J'
-- ... (+5 more declarations in src/Lib/PadicHodge/Characters/LocalCharacters.lean)
```

### `Lib.PadicHodge.Comparison.CrystallineLimit`
- **Imports (1):** `Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix`
- **Declarations:** `8` theorems/lemmas, `2` definitions/structures
```lean
noncomputable abbrev groupRingHom
noncomputable abbrev viaGroupRing
lemma tau_mul_z_pow_dvd {n h a} (H:ainfToBPlus (tau*c.z^n)∣ainfToBPlus (c.E^h*a)):tau*c.z^n∣a
lemma frobEnd_pow_ainfToBPlus l s:(frobEnd^l) (ainfToBPlus s.1)=ainfToBPlus ((c.φ ^ l) s).1
lemma frobEnd_pow_ainfToBPlus_z l:(frobEnd^l) (ainfToBPlus c.z)=ainfToBPlus c.z^p^l
lemma tau_mul_z_dvd_smul_sub {y} (hy:y∈c.bicommutant):ainfToBPlus (tau*c.z)∣t•y - y
lemma radius_lemma (ht:t•c.z=teichmuller p epsTilt*c.z.1) {Z Z':Matrix d d BPlus} {h} (hZ:∀ i j,Z i j∈c.bicommutant) (e:Z'*Z=c.E^h•1) {G} (hG:t•Z=Z*Matrix.map G ainfToBPlus) {l} (hl:3*c.e≤ p^l) b:∃ (V:(Matrix d d Amax)ˣ) (C:Matrix d d _),(∀ g:Gp p,FixesLambda c.f g→ g•C=C)∧Z.map frobEnd^[l]=(c.frobE l).1^b•(C*V.1.map (algebraMap ..))∧∀...
lemma Lift.uniform_period_bound {p} [ThePrime p] Γ [Group Γ] [OverGp Γ p] h:∃ a:Amax,IsUnit (a:Bcris)∧∀ {T ι : Type} [AddCommGroup T] [Module ℤ_[p] T] [Fintype ι] (e:Basis ι ℤ_[p] T) {ρ},IsCrystallineUpTo h ρ→ (∀ t,a⊗ₜ t∈span Amax (fixedPeriods ρ _ ⊤))∧∃ U U',U*U'=a•1∧∀ g : Γ,((ρ g).toMatrix e e).map ((↑):_→ Amax)*U.map (toGp g•·)=U
-- ... (+2 more declarations in src/Lib/PadicHodge/Comparison/CrystallineLimit.lean)
```

### `Lib.PadicHodge.Crystalline.Defs`
- **Imports (1):** `Lib.PadicHodge.PeriodRings.BdR`
- **Declarations:** `1` theorems/lemmas, `17` definitions/structures
```lean
class OverGp Γ (p:outParam ℕ) [Fact p.Prime] [Group Γ]
class GroupOverGp (p:outParam ℕ) [Fact p.Prime]
def tensorAction {M} [Monoid M] [MulSemiringAction M B] [SMulCommClass M ℤ_[p] B] (m:M) (f:End R T):End ℤ_[p] (B⊗[ℤ_[p]] T)
def fixedPeriods [MulSemiringAction (Gp p) B] [SMulCommClass (Gp p) ℤ_[p] B] F
lemma isWeilPair_zero_iff {s}:IsWeilPair s 0↔s∈inertiaGroup _ (intQpBar p)
-- ... (+13 more declarations in src/Lib/PadicHodge/Crystalline/Defs.lean)
```

### `Lib.PadicHodge.Crystalline.GoodCriterion`
- **Imports (1):** `Lib.PadicHodge.Limit.LocalLimit`
- **Declarations:** `4` theorems/lemmas, `0` definitions/structures
```lean
lemma IsPotCrys.isCrystalline_of_inertia_fixes {p} [ThePrime p] {Γ R T} [Group Γ] [CommRing R] [AddCommGroup T] [Module R T] [Algebra ℤ_[p] R] [Module ℤ_[p] T] [IsScalarTower ℤ_[p] R T] [𝒥 : OverGp Γ p] {ρ : Representation R Γ T} (h:IsPotCrys ρ) (hI:∀ s,IsWeilPair (toGp s) 0→ linearFrob ρ s 0=1):IsCrystalline ρ
lemma IsFiniteTypeAt.aeval_eq_zero_of_roots (h:IsFiniteTypeAt r A) (hA:A ℓ = 1) {s} (hs:s∈inertiaGroup _ A) {P} (hP:PolyKillsAt r A s P) p:(∀ x,P.IsRoot x→ p.IsRoot x)→ Polynomial.aeval (r s).1 p=0
lemma PolyKillsAt.of_dvd {s P Q}:PolyKillsAt r A s P→ P∣Q→ PolyKillsAt r A s Q
lemma isGoodAt_iff:IsGoodAt r A↔IsFiniteTypeAt r A∧∀ s∈inertiaGroup _ A,PolyKillsAt r A s (Polynomial.X - 1)
```

### `Lib.PadicHodge.Crystalline.HodgeTateFrame`
- **Imports (1):** `Lib.PadicHodge.WachKisin.HodgeFrame`
- **Declarations:** `21` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def Lift.baseChangePairing
noncomputable abbrev overZp (ρ : Representation R Γ T)
noncomputable def periodTensorMap
lemma Lift.baseChangePairing_map {ψ : A→ₗ[ℤ_[p]] A'} {f f' f''} (h:∀ t t',b (f t) (f' t') = f'' (b t t')) x y (hψ : ∀ a b, ψ (a*b) = ψ a * ψ b:=by simp):baseChangePairing b (TensorProduct.map ψ f x) (TensorProduct.map ψ f' y)=TensorProduct.map ψ f'' (baseChangePairing b x y)
lemma baseChange_eq_periodTensorMap:f.baseChange B=periodTensorMap B B f
lemma tensorAction_smul (b:B) x:tensorAction B m g (b•x) = (m•b)•tensorAction _ m g x
lemma tensorAction_periodTensorMap {g':End R' _} (hf:∀ x,f (g x)=g' (f x)) (m:M) x:tensorAction _ m g' (periodTensorMap B B' f x) = periodTensorMap B _ f (tensorAction B m g x)
lemma tensorAction_tensorAction x:tensorAction B m g (tensorAction _ n k x) = tensorAction _ (m*n) (g*k) x
-- ... (+16 more declarations in src/Lib/PadicHodge/Crystalline/HodgeTateFrame.lean)
```

### `Lib.PadicHodge.Crystalline.Jumps`
- **Imports (1):** `Lib.PadicHodge.Crystalline.HodgeTateFrame`
- **Declarations:** `19` theorems/lemmas, `7` definitions/structures
```lean
def IsCrystallineUpTo (h:ℕ) (ρ : Representation R Γ T)
structure PadicRep Γ [Group Γ] p [ThePrime p]
noncomputable abbrev applyVec {m} [Fintype m] (u:T→ₗ[ℤ_[p]] Matrix m m (PadicAlgCl p)) v
def repMatrix
lemma periodTensorMap_injective [Flat ℤ_[p] T]:(periodTensorMap _ _ .id:Amax⊗[_] T→ Bcris⊗T).Injective
lemma equivFun_tensorAction g y:(e.baseChange B).equivFun (tensorAction B (toGp g) (ρ g) y)=coordAction ρ e g ((e.baseChange B).equivFun y)
lemma crysCocycles.map (h:c∈crysCocycles ρ) (f:T→ₗ[ℤ_[p]] _) (e:∀ g x,f (ρ g x) = σ g (f x)):f∘c∈crysCocycles σ
lemma crysCocycles.coboundary_mem x:(ρ · x - x)∈crysCocycles ρ
-- ... (+18 more declarations in src/Lib/PadicHodge/Crystalline/Jumps.lean)
```

### `Lib.PadicHodge.Crystalline.RegularityFrobenius`
- **Imports (3):** `Lib.GaloisRep.Main.LocalEmbedding`, `Lib.General.Groups.ResidualIrreducibility`, `Lib.PadicHodge.Crystalline.Jumps`
- **Declarations:** `96` theorems/lemmas, `19` definitions/structures
```lean
def Lift.thetaPhiInv
abbrev x7:c.S→ₐ[ℤ_[p]] ℂ_[p]
abbrev ainfToBPlus
def bicommutant
lemma Lift.d1 a : thetaPhiInv (n+1) (frobEnd a)=thetaPhiInv n a
lemma Lift.q7:∀ a,thetaPhiInv n a=PreTilt.coeff n a.constantCoeff
lemma Lift.thetaPhiInv_smul (g:Gp p):∀ a,thetaPhiInv n (g•a)=g•thetaPhiInv n a
lemma Lift.frobE_dvd_iff {c:Lift.Chart} {n a}:(c.frobE n).1∣a↔thetaPhiInv n a=0
-- ... (+107 more declarations in src/Lib/PadicHodge/Crystalline/RegularityFrobenius.lean)
```

### `Lib.PadicHodge.Limit.LocalLimit`
- **Imports (1):** `Lib.PadicHodge.Comparison.CrystallineLimit`
- **Declarations:** `8` theorems/lemmas, `3` definitions/structures
```lean
abbrev pPowMultiples m
def zmodPowToUnits m:QuotSpan (p^m:ℤ_[p])→+ DiscreteUnits (PadicAlgCl p)
abbrev IsPotCrys.reducedCocycle:crysCocycles ρ→+ Z1 V.ρ
lemma index_pPowMultiples m:(pPowMultiples T m).index=(p^m)^finrank ℤ_[p] T
lemma map_cyclotomicGp_smul [Module ℤ_[p] μ] (f : μ→+ DiscreteUnits (PadicAlgCl p)) {n} (h:∀ x,p^n•f x=0) x g:f ((cyclotomicGp g).1•x)=unitsRep g (f x)
lemma nsmul_zmodPowToUnits x:p^m•zmodPowToUnits m x=0
lemma crysCocycles.continuous_comp [TopologicalSpace μ] (q:T→+ μ) (k:∀ y,p^m•q y=0) {x} (hx:x∈crysCocycles ρ):Continuous (q∘x)
lemma IsPotCrys.ker_reducedCocycle:(h.reducedCocycle hj e k).ker=pPowMultiples _ m
-- ... (+3 more declarations in src/Lib/PadicHodge/Limit/LocalLimit.lean)
```

### `Lib.PadicHodge.PeriodRings.Ainf`
- **Imports (1):** `Lib.PadicHodge.PeriodRings.CpIntegers`
- **Declarations:** `15` theorems/lemmas, `14` definitions/structures
```lean
abbrev FrobGal
def OFlat
abbrev Ainf
def CFlat
lemma mk_complex_eq_mk_padicAlgCl {p} [Fact p.Prime] : #ℂ = #(PadicAlgCl p)
lemma theta_teichmuller x:theta (teichmuller p x)=x.untilt
lemma exists_tilt_lift_of_character (a:Multiplicative ℚ→* ℂ_[p]) (k:a (.ofAdd 1)=1):∃ χ : _ →* OFlat,∀ s,(χ s).untilt=a s
lemma isPrimitiveRoot_untilt_epsPow s:IsPrimitiveRoot (epsPow s).untilt s.toAdd.den
-- ... (+21 more declarations in src/Lib/PadicHodge/PeriodRings/Ainf.lean)
```

### `Lib.PadicHodge.PeriodRings.BdR`
- **Imports (2):** `Lib.ClassField.Places.CyclotomicCharacter`, `Lib.PadicHodge.PeriodRings.ThetaKernel`
- **Declarations:** `64` theorems/lemmas, `16` definitions/structures
```lean
structure Lift.AdicBasis.{u} (M : Type u) [AddCommGroup M] [Module S M]
abbrev nsmulRange n X [AddCommGroup X]
def Amax
def BPlus
lemma isHausdorff_of_injective_pi [IsHausdorff I F] {ι} (f : M →ₗ[S] ι → F) (h : Injective f := by simp) : IsHausdorff I M
lemma isAdicComplete_of_free [IsAdicComplete I S] [Free S M] [Module.Finite S M] : IsAdicComplete I M
lemma k9 (g : F →ₗ[S] C) (h₁ : Surjective (mkQ (I • ⊤) ∘ₗ β)) (h₂ : ∀ n, comap β (I ^ (n + n) • ⊤) ≤ comap g (I ^ n • ⊤)) : ∃ G : M →ₗ[S] C, ∀ f, G (β f) = g f
private lemma k3 {a} (t : S) (k : comap β (span {a, t} • ⊤) ≤ span {a, t} • ⊤) (h : ∀ y w : M, a • w = t • y → t = 0 ∨ ∃ c, a • c = y) n : comap β (span {t ^ n, a} • ⊤) ≤ span {t ^ n, a} • ⊤
-- ... (+72 more declarations in src/Lib/PadicHodge/PeriodRings/BdR.lean)
```

### `Lib.PadicHodge.PeriodRings.CpIntegers`
- **Imports (3):** `Lib.ClassField.Places.ProfiniteGalois`, `Lib.General.Algebra.AdicRingHomExt`, `Lib.General.LinearAlgebra.CommonEigenvectors`
- **Declarations:** `28` theorems/lemmas, `9` definitions/structures
```lean
def adicMap:AdicCompletion I R→+* AdicCompletion J S
abbrev actionOfHoms (h1:f 1=1) (hm:∀ a b,f (a*b)=f a*f b)
abbrev extendAction (hf:∀ m a,f m (i a)=i (m•a)) (h:∀ {F G:B→+* B},(∀ a,F (i a)=G (i a))→ F=G)
abbrev locAction x [Algebra R B] [Away x B] (h:∀ m,IsUnit ((algebraMap R B).comp (toRingHom M R m) x))
lemma evalₐ_adicMap n x:evalₐ J n (adicMap f h x)=quotientMap _ f (by grw [h,le_comap_pow]) (evalₐ I n x)
lemma adicMap_algebraMap (x:R):adicMap f h x=f x
lemma smul_natCast' (n:ℕ):m•(n:R)=n
lemma smul_algebraMap_eq_algebraMap_smul [SMulDistribClass M A R] (a:A):m•(a:R) = ↑(m•a)
-- ... (+29 more declarations in src/Lib/PadicHodge/PeriodRings/CpIntegers.lean)
```

### `Lib.PadicHodge.PeriodRings.ThetaKernel`
- **Imports (1):** `Lib.PadicHodge.PeriodRings.Ainf`
- **Declarations:** `48` theorems/lemmas, `1` definitions/structures
```lean
def toWittResidue:Ainf→ₐ[ℤ_[p]] WittVector p (ResidueField OFlat)
lemma mem_range_of_approx [s:Fact (shiftDiff N π).Surjective] [i:Fact (shiftDiff M π').Injective] (f:N→+ M) (hf:∀ n,f (π•n) = π'•f n) {X:Type*} (g:X→ M) (h:∀ x,∃ n y,g x=f n + π'•g y) x:∃ n,f n=g x
lemma exists_eq_pow_mul_of_not_forall_dvd (π x:R) (h : ¬∀ n, π ^ n∣x):∃ n c,x = π ^ n*c∧¬π∣c
lemma Witt.p_dvd_iff : ↑p∣a↔constantCoeff a=0
lemma Ainf.isUnit_iff_isUnit_constantCoeff:IsUnit a↔IsUnit (constantCoeff a)
lemma Witt.w8 (F G:k→+* k) s (h:(F - constantCoeff s•⇑G).Surjective):∃ b,map F b - s*map G b=a
lemma Witt.y0 [Nontrivial k] [h:IsAIC k] s a:∃ y:WittVector p k,frobenius y - s*y=a
-- ... (+42 more declarations in src/Lib/PadicHodge/PeriodRings/ThetaKernel.lean)
```

### `Lib.PadicHodge.WachGamma.GaloisOnFrames`
- **Imports (1):** `Lib.PadicHodge.WachGamma.KisinModuleDefs`
- **Declarations:** `42` theorems/lemmas, `2` definitions/structures
```lean
def basisValues:L.Functional→ₗ[BdR] Fin (finrank ℤ_[p] L.Carrier)→ BdR
def conjForm (μ : L.Functional) (g : Γ):L.Functional
lemma Hom.b3:∀ x,F.wittMap (m•x)=m•F.wittMap x
lemma wittMap_mem_ainfLattice F:x∈L.ainfLattice→ L.wittMap L' F x∈L'.ainfLattice
lemma Hom.comp_wittMap_mem_forms {μ} : μ∈L'.forms→ μ∘ₗ F.wittMap∈L.forms
lemma Hom.map_mem_kisinAinf:x∈L.kisinAinf→ F.wittMap x∈L'.kisinAinf
lemma Hom.wittMap_mem_frobKisinAinf:x∈L.frobKisinAinf l→ F.wittMap x∈L'.frobKisinAinf l
lemma d3 n a t:(L.letterOp i^n) (no_index (.mk a t))=k.letterTeich i⁻¹^n•.mk a (O.ζ.1^n•t)
-- ... (+36 more declarations in src/Lib/PadicHodge/WachGamma/GaloisOnFrames.lean)
```

### `Lib.PadicHodge.WachGamma.KisinModuleDefs`
- **Imports (1):** `Lib.PadicHodge.Limit.LocalLimit`
- **Declarations:** `29` theorems/lemmas, `49` definitions/structures
```lean
structure GalLattice
abbrev GalLattice.tateDual
def InClass
abbrev GalLattice.tensor
lemma InClass.isPotCrys (h : InClass F K U Y) : IsPotCrys Y.ρ
lemma Pairing.thirdPairing_equivariant g x t : P.thirdPairing (extensionRep (.toSpanSingleton _ _ P.thirdClass) g x) (ρ _ g t) = χ g • P.thirdPairing x t
lemma Pairing.modPairing_rho g y l : P.modPairing (Y.ρ g y) (L.ρ g l) = χ g • P.modPairing y l
lemma Lift.b5 : phiInvToBdR a r = 0 ↔ r = 0
-- ... (+70 more declarations in src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean)
```

### `Lib.PadicHodge.WachKisin.CrystallinePeriodMatrix`
- **Imports (1):** `Lib.PadicHodge.Crystalline.RegularityFrobenius`
- **Declarations:** `10` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def extensionRep:Representation R Γ (T×C)
lemma IsPotCrys.exists_hodge_basis {ι} [Fintype ι] (h:IsPotCrys ρ) e:∃ k,∃ N:(ι→ BdR)≃ₗ[ℤ_[p]] ι→ BdR,HasJumps (overZp ρ) (ofId ..) (univ.1.map k)∧(∀ g y,N (coordAction ρ e g y)=toGp g•N y)∧(∀ b,(∃ x : ι→ BdRPlus,N ((↑)∘x)=b)↔∀ i,b i∈hodgeFil (-k i))∧ ∃ W:_ˣ,∀ g,(repMatrix ρ e g).map (↑)*toGp g•hodgeMatrix W.1 k=hodgeMatrix W k
lemma isAdmissible_extensionRep [Module ℤ_[p] C] [IsScalarTower ℤ_[p] R C] {F} (h:IsAdmissible ρ F):IsAdmissible (extensionRep a) F
lemma jump_extension_le [Module.Finite R T] {γ u} (hu:u≠0):jump (extensionRep a) γ u≤ jump ρ γ u
lemma crysCocycles.eventually_eq_pow_smul [Module.Finite ℤ_[p] T] (h:IsPotCrys ρ) {c} (hc:c∈crysCocycles ρ) m:∀ᶠ g in nearOne Γ,∃ y,c g=p^m•y
lemma y2 (y:Bcris) (a:ℕ) {ν} (hν : mu∣ν) (h:∀ n,↑((⟨.ofAdd n,1⟩:FrobGal)•y)∈hodgeFil (-a)):∃ c:BPlus,c = ν ^ a•y
lemma Bcris.exists_padic_eq_of_frobEnd_fixed {y:Bcris} (h:frobEnd y=y) {x:BdRPlus} (hx:(y:BdR)=x):∃ a:ℚ_[p],a=y
-- ... (+4 more declarations in src/Lib/PadicHodge/WachKisin/CrystallinePeriodMatrix.lean)
```

### `Lib.PadicHodge.WachKisin.HodgeFrame`
- **Imports (3):** `Lib.ClassField.Places.FrobeniusOnRoots`, `Lib.ClassField.Places.TameInertia`, `Lib.PadicHodge.Crystalline.Defs`
- **Declarations:** `47` theorems/lemmas, `20` definitions/structures
```lean
def tUnit:BdRˣ
def hodgeFil (n:ℤ)
def evalOnBasis (b:Basis ι R T):(T→ₛₗ[toRingHom γ] ℂ_[p])≃ₗ[ℂ_[p]] ι→ ℂ_[p]
def flatFq
lemma exists_cyclotomicGp_eq_of_isClosed {S} (hS:IsClosed S) (H:∀ k ζ,IsPrimitiveRoot ζ (p^(k+1))→ ∃ g∈S,g ζ = ζ ^ a):∃ g∈S,(cyclotomicGp g).1=a
lemma exists_inertia_cyclotomicGp_eq (c:p.Coprime a):∃ g∈inertiaGroup _ (intQpBar p),(cyclotomicGp g).1=a
lemma tate_eq_zero_of_chi_twist {p} [ThePrime p] {x:ℂ_[p]} {u v:ℤ} (hu:u≠v) (h:∀ᶠ g in nhds 1,(cyclotomicGp g^u).1•g•x=(cyclotomicGp g^v).1•x):x=0
lemma b2 {A V ι} [CommRing A] [AddCommGroup V] [Module A V] (b:V≃ₗ[A] ι→₀ A) {W W':Submodule A _} (hP:∀ v∈W,v≠0→ (∀ y∈W,(∀ i,b v i=0→ b y i=0)→ ∀ k,b v k•y=b y k•v)→ ∃ u∈W ⊓ W',(∃ k,b u k=1)∧∀ i,b v i=0→ b u i=0):W≤ W'
-- ... (+59 more declarations in src/Lib/PadicHodge/WachKisin/HodgeFrame.lean)
```

## Lib.Shimura

### `Lib.Shimura.AbelianScheme.KernelRing`
- **Imports (1):** `Lib.General.Geometry.TensorPowers`
- **Declarations:** `9` theorems/lemmas, `13` definitions/structures
```lean
class abbrev AddObj
class ModuleObj [AddObj A]
class IsAbelianScheme extends AddObj A,Smooth A.hom,IsProper A.hom
structure IsGroupBaseChange {B} [AddObj B] [ModuleObj R B] (p : (CategoryTheory.Over.map b).obj B ⟶ A)
lemma IsLinear.smul_comp [h:IsLinear f] t:(c•t:T ⟶ A) ≫ f=c•t ≫ f
lemma isAdditive_of_universal (h:(fst A A+snd ..) ≫ f=fst .. ≫ f+snd .. ≫ f):IsAdditive f
lemma specOver.map_comp:map ψ ≫ map φ = map (ψ.comp φ)
lemma specOver.map_id:map (.id R C) = 𝟙 _
-- ... (+14 more declarations in src/Lib/Shimura/AbelianScheme/KernelRing.lean)
```

### `Lib.Shimura.AbelianScheme.Specialisation`
- **Imports (1):** `Lib.Shimura.Uniformisation.HolomorphicFamily`
- **Declarations:** `13` theorems/lemmas, `1` definitions/structures
```lean
def AllSpecializeTo S (Q:∀ {k} [Field.{0} k],(Spec ⟨k⟩ ⟶ S)→ _)
lemma countable_sections {W} (h:IsAffineOpen W):Countable Γ(X,W)
lemma exists_countable_residue_point {K} [Field K] t:∃ᵉ (z) (φ : X.residueField z→+* K),specMap φ ≫ X.fromSpecResidueField z=t∧Countable (X.residueField z)
lemma exists_generic_member {φ : P→ (_ ⟶ X)} (u:IsOpen U) (n:IsConnected U) (h:∀ b∈U,HolomorphicAt φ b):∃ b∈U,∀ c∈U, φ b (closedPoint ℂ) ⤳ φ c (closedPoint ℂ)
lemma IsDenseFamily.surjective (h : IsDenseFamily ξ) f [@UniversallyClosed Y X f] (y : Z→ _) (H : ∀ z,y z ≫ f = ξ z) : Surjective f
lemma pointFn_ext (hξ : IsSeparatingFamily ξ) {U f g} (hf:IsRegularOn f U) (hg:IsRegularOn g U) (h:∀ z,LandsIn (ξ z) U→ f _ (ξ z)=g _ (ξ z)) A t:LandsIn t U→ f A t=g A t
lemma hom_ext [IsSeparated G.hom] {f g:X ⟶ G} (h:∀ z,e z ≫ f=e z ≫ g):f=g
-- ... (+7 more declarations in src/Lib/Shimura/AbelianScheme/Specialisation.lean)
```

### `Lib.Shimura.AbelianScheme.ThetaFamily`
- **Imports (2):** `Lib.Shimura.Uniformisation.PeriodLattice`, `Lib.Shimura.Uniformisation.UniformisationExists`
- **Declarations:** `20` theorems/lemmas, `10` definitions/structures
```lean
structure ThetaFamily S (τ : S ⟶ Spec ⟨𝓞 E⟩)
abbrev ThetaObject (_:ThetaFamily D Z τ) T
def groupScheme
def toFamily:map x x.groupScheme ⟶ X.A
lemma exists_factor_through_isogeny {k} [CommRing k] [IsArtinianRing k] {A B C} [AddObj A] [IsAbelianScheme B] [IsAbelianScheme C] (f:A ⟶ B) [F:IsIsogeny f] (g:A ⟶ C) [IsAdditive g] (h:∀ S [CommRing S] [IsLocalRing S] [Algebra k S] [Module.Finite k S] [IsNoetherianRing S] (y:specOver k S ⟶ _),y ≫ f=0→ y ≫ g=0):∃ j,IsAdditive j∧f ≫ j=g
lemma finite_flat_of_quasiFinite {R} [CommRing R] [IsLocalRing R] {A B} [@IsAbelianScheme (Spec ⟨R⟩) A] [IsAbelianScheme B] (f:A ⟶ B) [IsAdditive f] (h:LocallyQuasiFinite f.left) (hf:Surjective f.left):IsIsogeny f
lemma Uniformisation.linear_ext {F G:V'→L[ℂ] _} (h:∀ z,u.expMap (F z)=u.expMap (G z)):F=G
lemma relIndex_comap_lattice {L} [IsFullRankLattice L] {F:V→ₗ[ℂ] V} (h:∀ z∈L,F z∈L) (hb:(⇑F).Injective):relIndex L.toAddSubgroup (L.toAddSubgroup.comap F)=F.det*conj F.det
-- ... (+22 more declarations in src/Lib/Shimura/AbelianScheme/ThetaFamily.lean)
```

### `Lib.Shimura.ComplexTheta.CanonicalMultiplier`
- **Imports (1):** `Lib.Shimura.Uniformisation.LieExponential`
- **Declarations:** `4` theorems/lemmas, `2` definitions/structures
```lean
def canonicalMultiplier x
def normalizedShift x
lemma thetaShift_prod [Fintype ι] {B : ι→ _} {A : ι→ V'→L[ℂ] V} {f : ι→ _} u:thetaShift (∑ i,pullForm (A i) (B i)) u (∏ i,f i∘A i)=∏ i,thetaShift (B i) (A i u) (f i)∘A i
lemma mem_thetaSpace_iff_normalizedShift:f∈B.thetaSpace (canonicalMultiplier B b)↔Differentiable ℂ f∧∀ l∈L,normalizedShift B b l f=f
lemma isAppellHumbert_canonicalMultiplier (re:∀ u w,(B u w).re=(B w u).re) (h:∀ᵉ (l∈L) (m∈L),∃ n:ℤ,B.riemannForm (b l) m=n):IsAppellHumbert B (canonicalMultiplier B b)
lemma IsAppellHumbert.normalizedShift_normalizedShift {χ} (h:IsAppellHumbert B χ):normalizedShift B b x (normalizedShift B b y f)=B.riemannPhase (b x) y•normalizedShift B b (x+y) f
```

### `Lib.Shimura.ComplexTheta.PeriodVanishing`
- **Imports (2):** `Lib.SiegelWeil.SingularForms.SingularForms`, `Lib.Weil.DualPair.FourierCoefficient`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma period_eq_zero {E n n₁ n₂} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n₁] [Fintype n₂] {T Y} (c:Continuous Y) (hY:(stdSpace E n).Γ.FixesLeft Y) (hK:HasLevel Y (Kf E n ⊓ supportedOn n T)) (o:n₁⊕n₂≃n) hs (h:DescentsVanish (hypSpace E n₁) (stdSpace ..) (1*upsilonU1^Fintype.card n₁) T Y) h₁:∫ u,Y (blockEmb (s₁:=1) (e:=o) ...
```

### `Lib.Shimura.ComplexTheta.ThetaDimension`
- **Imports (3):** `Lib.Adelic.Adeles.AdditiveCharDefs`, `Lib.General.Analysis.FundamentalDomain`, `Lib.Shimura.Uniformisation.LieExponential`
- **Declarations:** `14` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_factor_of_automorphy (h0:∀ z,f z≠0) (D:∀ l:L,let g:=(f <| l + ·) / f;∃ a:V→L[ℂ] ℂ,∀ z,HasFDerivAt g (g z•a) z):∃ B:RealComplexForm V,(∀ᵉ (l∈L) (z),f (z+l)=f z*(B l z).exp*f l / f 0)∧∀ u v,(B u v).re=(B v u).re
lemma IsPosRiemann.nondegenerate:B.riemannForm.Nondegenerate
lemma IsPosRiemann.eventually_add_neg:∀ᶠ A in nhds 0,IsPosRiemann (B + -A)
lemma IsPosRiemann.isDualFamily:IsDualFamily L.toAddSubgroup fun (a:B.dualLattice) x↦𝐞 (B.riemannForm x a)
lemma IsAppellHumbert.isCompact_range_norm_thetaShift:IsCompact (.range (‖B.thetaShift · f 0‖))
lemma IsAppellHumbert.apply_smul_of_nonpos u (h:B.riemannForm u (I•u)≤ 0) t:f (t•u)=(t*t*B u u / 2).exp*f 0
-- ... (+8 more declarations in src/Lib/Shimura/ComplexTheta/ThetaDimension.lean)
```

### `Lib.Shimura.Deformation.DrinfeldLifting`
- **Imports (1):** `Lib.Shimura.Extension.ArcExtension`
- **Declarations:** `18` theorems/lemmas, `4` definitions/structures
```lean
noncomputable abbrev placeTorsion
noncomputable def placeTorsionMap:placeTorsion x C→ₗ[𝓞 E] placeTorsion x C'
noncomputable def absFrobenius
def AgreeModEps T y y'
lemma isGoodAt_ker_spec {E} [Field E] [CMBase E] {D:PEL E} {k} [Field k] {ρ : _→+* k} (h:D.IsGoodAt (ker ρ)):Fact (ringChar k).Prime∧(ker ρ≠⊥∧∃ c, ρ c=0∧c≠0∧∃ t,t - 1∈ker ρ∧t•ker ρ≤ Ideal.span {c})∧∃ b:ℤ, ρ (D.β - b)=0∧IsCoprime (D.β - b) (Star.star D.β - b)∧Ideal.span {D.𝔑} ⊔ ker ρ * Ideal.span {↑(ringChar k),Star.star D.β - b} = ⊤
lemma placeTorsionMap_comp {C''} [CommRing C''] [Algebra k C''] ψ (y:placeTorsion x C''):placeTorsionMap (G.comp ψ) y=placeTorsionMap G (placeTorsionMap ψ y)
private lemma cr {V} [CommRing V] {A:Over (Spec ⟨V⟩)} [AddObj A] K [Field.{0} K] [IsAlgClosed K] [CharZero K] [Algebra V K] [FaithfulSMul V K] {S} [CommRing S] [Algebra V S] [Module.Finite V S] [Flat V S] {ι : specOver V S ⟶ A} (_:Mono ι) (h:∀ {T} (x y z:T ⟶ _),∃ w,w ≫ ι = x ≫ ι - y ≫ ι + z ≫ ι) {s} (n:s≠0):∃ o:S→ₐ[V] K,o s≠0
private lemma kf {V} [CommRing V] {A B:Over (Spec ⟨V⟩)} [AddObj A] [AddObj B] [ValuativeArc V] [IsSeparated B.hom] (ψ : A ⟶ B) [IsAdditive ψ] [IsFinite ψ.1] [Flat ψ.1] {Y Z j} [@IsClosedImmersion Z Y j] r (hr:∀ s:specOver V ℂ ⟶ A,IsOfFinAddOrder s→ s ≫ ψ = 0→ ∃ l,l ≫ j=s.1 ≫ r) ⦃T⦄ (z:T ⟶ A) (o:z ≫ ψ = 0):∃ l,l ≫ j=z.1 ≫ r
-- ... (+14 more declarations in src/Lib/Shimura/Deformation/DrinfeldLifting.lean)
```

### `Lib.Shimura.Eigenspace.EigenQuotient`
- **Imports (1):** `Lib.PadicHodge.Comparison.CrystallineLimit`
- **Declarations:** `4` theorems/lemmas, `1` definitions/structures
```lean
def IsEigenQuotient
lemma exists_isEigenQuotient [TopologicalSpace Γ] [IsTopologicalGroup Γ] (h:∀ i s g,Commute (T i s) (ρ i g)) (hc:∀ i x {N} (f:_→ₗ[ℚ_[ℓ]] Fin N→ PadicAlgCl ℓ),Continuous fun g↦f (ρ i g x)):∃ N r F,IsEigenQuotient (N:=N) ρ T θ r F∧Continuous r
lemma IsEigenQuotient.isCrystalline:IsCrystalline (matrixRep r)
lemma IsEigenQuotient.isKilledBy {f g} (hg:IsWeilPair (toGp g) f) (hφ : ∀ i y,∑ k∈s,m k•baseChange _ ((T i (t k)).restrictScalars _) (linearFrob (ρ i) (g^d k) (d k*f) y)=0):IsKilledBy (matrixRep r) g f (∑ k∈s,C (m k * θ (t k))*X^d k)
lemma IsEigenQuotient.exists_word_kill_of_jump_eq_zero {γ : _→ₐ[_] ℂ_[ℓ]} {u} {a:Gp ℓ} (ha:∀ x, γ x=a x) (hc:∀ i s g,Commute (T i s) (ρ i g)) (hc':∀ i s t,Commute (T i s) (T i t)) (e:jump (matrixRep r) γ u=0):∃ c:List σ→₀ _,(c.sum fun L z↦z*(L.map (a∘θ)).prod)=1∧∀ i y,HasHodgeTateWeight (ρ i) u y → (c.sum fun L z↦z•((L.map (T i)).prod....
```

### `Lib.Shimura.Extension.ArcExtension`
- **Imports (2):** `Lib.Shimura.AbelianScheme.ThetaFamily`, `Lib.Shimura.GoodReduction.ThetaOrthogonality`
- **Declarations:** `18` theorems/lemmas, `1` definitions/structures
```lean
def ThetaObject.IsRigid (x:ThetaObject X (Spec ⟨R⟩))
lemma ThetaObject.obj_isThetaStructure (x:ThetaObject X (Spec ⟨R⟩)) [IsLocalRing R]:IsThetaStructure (D.lagrangian.addSubgroupOf _) (.comp x.levelPoints (inclusion D.T_le_levelTorsion)) x.isProjEmbedding.1 (X.theta_law _ x.isGroupBaseChange).choose
lemma card_torsionBySet_adelicTorsion {I:Ideal (𝓞 E)} (hI:I≠⊥) : .card (torsionBySet (𝓞 E) (_root_.AdelicTorsion E n) I)=I.absNorm^Fintype.card n
lemma ThetaObject.finite_flat_surjective_smul {a : 𝓞 E} (ha:a≠0):IsIsogeny (a•𝟙 y.groupScheme)
lemma ThetaObject.exists_apply_eq_of_torsion (x:ThetaObject X (Spec ⟨ℂ⟩)) {f:_root_.AdelicTorsion E D.Index→ₗ[𝓞 E] 𝟙_ _ ⟶ x.groupScheme} (i:(⇑f).Injective) y:(∃ m≠0,m•y=0)→ ∃ l,f l=y | ⟨m,hm,h⟩ => have c
lemma Uniformisation.atGeneric_add a z:atGeneric u.expMap (z+a)=atGeneric u.expMap z ≫ (translation (u.expMap a)).1
lemma pull {S' L' e' f} F (he:∀ z,e (F z)=e' z ≫ f) (hF:∀ l∈L',F l∈L:=by aesop) : @HasThetaCoords S' _ V' _ L' e' (N.pull f) (B.pullForm F) (χ∘F) (θ∘F)
-- ... (+12 more declarations in src/Lib/Shimura/Extension/ArcExtension.lean)
```

### `Lib.Shimura.GoodReduction.ThetaOrthogonality`
- **Imports (1):** `Lib.CM.Sigma.SigmaFunction`
- **Declarations:** `21` theorems/lemmas, `8` definitions/structures
```lean
def torsionPoints (L:Submodule ℤ V)
structure IsAmpleType (χ) extends isAppellHumbert:IsAppellHumbert B χ,isPosRiemann:IsPosRiemann B
noncomputable def LatticeForm.sizeAt f (x:torsionPoints L)
noncomputable abbrev LatticeForm.thetaNorm (B:LatticeForm L) v f
lemma sizeAt_mul:(B+B').sizeAt v (f*g)=B.sizeAt v f*B'.sizeAt v g
lemma sizeAt_pow:(n•B).sizeAt v (f^n)=B.sizeAt v f^n
lemma valuation_eq_one_of_pow_eq_one {ζ} (hn : n≠0) (h : ζ ^ n=1) : v ζ = 1
lemma IsAppellHumbert.valuation_exp_riemannForm (hB:IsAppellHumbert B χ):∀ a b:torsionPoints L,v (exp (Real.pi*I*B.riemannForm a b))=1 | ⟨_,_,_,h⟩,⟨_,_,_,k⟩ => valuation_eq_one_of_pow_eq_one (by aesop) (hB.exp_riemannForm_pow_eq_one h k)
-- ... (+21 more declarations in src/Lib/Shimura/GoodReduction/ThetaOrthogonality.lean)
```

### `Lib.Shimura.HeckeTower.WildType`
- **Imports (1):** `Lib.Shimura.Uniformisation.RiemannFormAdelic`
- **Declarations:** `23` theorems/lemmas, `2` definitions/structures
```lean
def entryConj {R} [CommRing R] [StarRing R]
def tauHecke:heckeAlgebra n k 𝔑
lemma conjAtSplit_unitary:(conjAtSplit w g).1ᴴ * conjAtSplit w g=1
lemma conjAtSplit_mem_GU:conjAtSplit w g∈GU E n
lemma evalAt_conjAtSplit : .map (evalAt _) (conjAtSplit w g)=invTransposeGL g
lemma evalAt_conjAtSplit_of_ne {u}:u≠w.1→ star u≠w→ (conjAtSplit w g).map (evalAt u)=1
lemma dualComponent_conjAtSplit:dualComponent w (conjAtSplit w g)=g
lemma conj_conjAtSplit {g}:g∈GU E n→ ∀ m,g*conjAtSplit w m*g⁻¹=conjAtSplit w (dualComponent w g*m*(dualComponent w g)⁻¹)
-- ... (+17 more declarations in src/Lib/Shimura/HeckeTower/WildType.lean)
```

### `Lib.Shimura.IntegralModel.ModelExistence`
- **Imports (2):** `Lib.General.Geometry.Lefschetz`, `Lib.Shimura.Uniformisation.LiftedIsogenies`
- **Declarations:** `71` theorems/lemmas, `22` definitions/structures
```lean
def ballPeriod : ℂ × BallBase n →ₗ[ℂ] RealVectors E n →ₗ[ℝ] BallFibre E n
abbrev positiveBall
abbrev formReflection u
def AnalyticFamily.ballPoint {ν} (f : AnalyticFamily D) (P : Fin ν → _) (p : _ × _)
lemma ThetaObject.TorusModel.isRigid_pullback {E O W} [Field E] [CMBase E] [CommRing O] [ValuativeArc O] [FinComplexSpace W] {D : PEL E} {Z τ} {X : ThetaFamily D Z τ} {y : ThetaObject X (Spec ⟨O⟩)} {g ℓ} {Y : PeriodMap D g ℓ W} (a : y.TorusModel Y) {k} [Field k] [IsAlgClosed k] (χ : O →+* k) {x₀ : ThetaObject X _} (h : specMap χ ≫ y = ...
lemma exists_eq_formReflection (hH : H.IsHermitian) {J} (p : (H * J).PosDef) : IsReflection J → ∃ u, 0 < star u ⬝ᵥ H *ᵥ u ∧ J = formReflection H u | ⟨u, _, _⟩ => ⟨u, by obtain _ := p.dotProduct_mulVec_pos (by aesop : u ≠ 0), star_form p.1 simp_all [star_form hH, ext_iff_mulVec] grind⟩
lemma exists_analyticFamily_positiveBall e {H} (hS : IsConnected (positiveBall e H)) (hn : ∀ y ≠ 0, (e (star y)).1 = 0 → star y ⬝ᵥ H *ᵥ y < 0) {ℓ g β} (hβ : IsSignedFrameFor g ℓ β) (hH : β.map (Φ v₀) = H) : ∃ f : AnalyticFamily D, f.U.1 = positiveBall e H ∧ f.frame = g ∧ ∀ b ∈ f.U, f.reflection b = formReflection H (star (e.symm (1, b)...
lemma exists_ball_chart (hH : H.IsHermitian) {u a} (ha : star u ⬝ᵥ H *ᵥ u = a) (hu : 0 < a) : ∃ e, StarConvex ℝ 0 (positiveBall e H) ∧ (∀ y, a * (e y).1 = y ⬝ᵥ H *ᵥ u) ∧ e.symm (1, 0) = star u
-- ... (+85 more declarations in src/Lib/Shimura/IntegralModel/ModelExistence.lean)
```

### `Lib.Shimura.IntegralModel.NeatLevel`
- **Imports (6):** `Lib.Adelic.Adeles.NormAbsValue`, `Lib.Adelic.Adeles.OneSidedPoisson`, `Lib.Adelic.Reduction.MahlerForms`, `Lib.General.NumberTheory.QuadFieldSplitting`, `Lib.Shimura.Uniformisation.Frames`, `Lib.Weil.Unramified.SphericalHecke`
- **Declarations:** `19` theorems/lemmas, `28` definitions/structures
```lean
def spanOn D
def cosetFn a
def fixedToEigen {H} [Group H] (ι : H→* G) (J:=K.comap ι) (χ : J→* k:=1):Submodule k k[G]
def Model.cosetSum (ψ : _→ W) a
lemma asAlgebraHom_eq_sum_support (π : Representation k G W) : π.asAlgebraHom a=∑ g∈a.coeff.support,a.coeff g•π g
lemma single_one_mem_levelSpace : .single (mk 1) 1∈levelSpace (ofMulAction k G (G ⧸ K)) K
lemma spanOn.exists_mem_of_cosetFn_ne_zero {q}:_root_.cosetFn K a q≠0→ ∃ d∈D,d=q
lemma spanOn.mul (h':b∈spanOn k D') (H:∀ g∈D,∀ g'∈D',g*g'∈D''):a*b∈spanOn k D''
-- ... (+39 more declarations in src/Lib/Shimura/IntegralModel/NeatLevel.lean)
```

### `Lib.Shimura.ThetaGroup.ThetaStructure`
- **Imports (3):** `Lib.Cohomology.Etale.TestRings`, `Lib.General.Geometry.ConstantFunctions`, `Lib.Shimura.AbelianScheme.Specialisation`
- **Declarations:** `27` theorems/lemmas, `6` definitions/structures
```lean
def IsPullbackVia u
def IsSectionLift
abbrev IsTranslationLift [AddObj X] z (Φ : Module.End R (L.H0 R))
def coordSection j
lemma locallyQuasiFinite_of_pull_picClass [IsSeparated B.hom] {ι c m} {N:LineBundle _ ι} (h:N.IsProjEmbedding A.hom) {f:A ⟶ B} (hm:m≠0) (hf : .pull f.left c=m•N.picClass):LocallyQuasiFinite f.1
lemma Pic.ParallelogramLaw.pairing_add_add_pairing_sub:c.pairing (x+y) z+c.pairing (x - y) z=2•c.pairing x z
lemma Pic.ParallelogramLaw.pairing_nsmul_left:c.pairing (m•x) y=m•c.pairing x y
lemma Pic.ParallelogramLaw.nsmul_class_pairing:(m•c).pairing x y=c.pairing (m•x) y
-- ... (+25 more declarations in src/Lib/Shimura/ThetaGroup/ThetaStructure.lean)
```

### `Lib.Shimura.ThetaNormality.NormalGeneration`
- **Imports (2):** `Lib.General.Geometry.ReducedClosure`, `Lib.Shimura.GoodReduction.ThetaOrthogonality`
- **Declarations:** `16` theorems/lemmas, `3` definitions/structures
```lean
abbrev formSpan
def IsIntegralCoords (w:V→ ℂ) (p:V→ v.valuationSubring)
noncomputable def HasGoodReduction.normBall (_:HasGoodReduction B χ v r) f
lemma exists_arc {S ι} [IsLocallyNoetherian S] [Finite ι] η (hη : @IsDenseFamily ι S η) s:∃ᵉ (i) (v:Valuation ℂ NNReal) (a),specMap v.valuationSubring.subtype ≫ a = η i∧a (closedPoint _)=s
lemma map_homogeneousSubmodule_eq_formSpan:(homogeneousSubmodule ι R m).map (aeval x).toLinearMap = _root_.formSpan R x m
lemma thetaNorm_smul c:B.thetaNorm v (c•f)=v c*B.thetaNorm v f
lemma thetaNorm_zero:B.thetaNorm v 0=0
lemma thetaNorm_pow:(a•B).thetaNorm v (f^a)=B.thetaNorm v f^a
-- ... (+11 more declarations in src/Lib/Shimura/ThetaNormality/NormalGeneration.lean)
```

### `Lib.Shimura.ThetaNormality.RiemannRelation`
- **Imports (2):** `Lib.Shimura.ThetaNormality.NormalGeneration`, `Lib.Shimura.Uniformisation.RiemannFormAdelic`
- **Declarations:** `43` theorems/lemmas, `18` definitions/structures
```lean
def IsCutOutAt {J I K} [Field K] {S} r i σ (P:I→ LineBundle S J) t (Z:Set (J→ K))
def PEL.rescaledBeta
def PEL.rTorsion
def ratLift g
lemma isSeparatingFamily_stalk {A z x} [IsReduced A] (d : @IsDenseFamily W A x) (hx:(range (x · ≫ z)).Finite) s:IsSeparatingFamily fun n : Σ' w ψ,map ψ ≫ S.fromSpecStalk s=x w ≫ z↦lift _ _ n.2.2.symm
lemma stalk_eq_zero_of_dense (hξ : IsDenseFamily ξ) {x} a (h:∀ n : Σ' i ψ,map ψ ≫ S.fromSpecStalk x = ξ i,n.2.1 a=0):a=0
lemma IsSeparatingFamily.prod [IsLocallyNoetherian S] [Flat A.hom] [Flat B.hom] {y:∀ w, .mk (η w) ⟶ B} {e:∀ _,V→ (_ ⟶ A)} (k:IsSeparatingFamily (y · |>.1)) (hξ : IsDenseFamily ξ) (r:IsReduced A.left) (h:∀ w,IsSeparatingFamily fun v↦lift _ (𝟙 _) (e w v).w):IsSeparatingFamily fun z:W×V↦(lift (e _ z.2) (y z.1)).1
lemma exists_isLinearSystem {Z J Q X M} [Fintype J] [Fintype Q] {ξ : X→ (_ ⟶ Z)} (w:_→ X→ J→ ℂ) (sep:IsSeparatingFamily ξ) (hM:IsLinearSystem M) (blk:∀ a,M.IsHomogCoords (ξ a) (w false a)) (h:∀ b j s,∃ U,s∈U∧∃ e:Q→ _,∃ c,IsRegularOn c U∧∀ a,LandsIn (ξ a) U→ c _ (ξ a)*∑ q,w (!b) a (e q)=w b a j):∃ N,IsLinearSystem N∧(∀ a,N.IsHomogCoords...
-- ... (+53 more declarations in src/Lib/Shimura/ThetaNormality/RiemannRelation.lean)
```

### `Lib.Shimura.TraceFormula.DefiniteTrace`
- **Imports (2):** `Lib.GaloisRep.Pseudocharacter.FibreSum`, `Lib.LocalGL.TraceFormula.ChangingSigns`
- **Declarations:** `8` theorems/lemmas, `2` definitions/structures
```lean
abbrev definiteForms
def definiteForms.rep
lemma ratConj_eigenReflection {ε μ} {y:GL n E} z:ratConj z (eigenReflection ε y μ)=eigenReflection ε (z*y*z⁻¹) μ
lemma isSignedFrame_mul_iff z (h:g∈GU E n):IsSignedFrame (x*g) ℓ↔IsSignedFrame (toFinGL z*x) (ratConj z ℓ)
lemma finsum_countTerm_eq_sum w (h:(countTerm ε f 1).support.Finite):∑ᶠ c,countTerm ε f w c=∑ c∈h.toFinset,countTerm ε f 1 c*w c.out.2.1.1.charpoly c.out.2.2
lemma isReflection_eigenReflection {y:GL n E} (hz:y.1.charpoly.Separable):(∀ i,IsReflection (eigenReflection True y i))∧∀ J,IsReflection J→ ratConj y J=J→ ∃ i,y.1.map (Φ v₀)*(J+1)=numberedRoots (Φ v₀) y.1.charpoly i•(J+1)∧∀ j,J=eigenReflection True y j↔i=j
lemma heckeAlgebra.heckeCosetFn_conj (h : x∈levelGU n 𝔑) : heckeCosetFn f (x⁻¹*g*x)=heckeCosetFn f g
lemma heckeAlgebra.mem_GUPlus_of_ne_zero:heckeCosetFn f g≠0→ g∈GUPlus E n
-- ... (+2 more declarations in src/Lib/Shimura/TraceFormula/DefiniteTrace.lean)
```

### `Lib.Shimura.TraceFormula.MarkedEqDefinite`
- **Imports (2):** `Lib.Shimura.HeckeTower.WildType`, `Lib.Shimura.TraceFormula.DefiniteTrace`
- **Declarations:** `2` theorems/lemmas, `0` definitions/structures
```lean
lemma finsum_orbits_eq_zero_of_blocks {Γ X} [Group Γ] [MulAction Γ X] {F:orbitRel.Quotient Γ X→ ℂ} (π : X→ _) (hm:∀ p,p∈π p) (hπ : ∀ (z : Γ) {p q},p∈π q→ π (z•p)=z•π q) (h0:∀ s,F ⟦s⟧≠0→ stabilizer Γ s≤ ⊥∧(π s∩support (F ⟦·⟧)).Finite∧∑ᶠ p∈π s,F ⟦p⟧ = 0) : ∑ᶠ c,F c=0
lemma sum_countTerm_marked_eq_definite {E n} [Field E] [Ψ : CMBase E] [Fintype n] {𝔑 : 𝓞 E} (hN:IsNeat n 𝔑) (hn:Odd (card n)) {f:heckeAlgebra n ℂ 𝔑} (hr:IsRegularHecke f) {w₀ J χ} (hχ : IsCuspidalType J χ) (hJ : ↑f∈fixedToEigen (levelGU n 𝔑) (conjAtSplit w₀) J χ) w (fin:∀ ε, (countTerm ε f 1).support.Finite):∑ᶠ c,countTerm True f w c=∑...
```

### `Lib.Shimura.Transfer.PELDataExistence`
- **Imports (4):** `Lib.Adelic.CuspForms.WeightParameter`, `Lib.GaloisRep.Main.SplitPlaceCount`, `Lib.General.Geometry.Lefschetz`, `Lib.LocalGL.Iwahori.ExponentOfLabel`
- **Declarations:** `7` theorems/lemmas, `1` definitions/structures
```lean
structure IsTestVector 𝔑 (π : Representation ℂ (GL (Fin a) (𝔸f E)) W) (v:W) (w₀ w₁:SplitFinPlace E) {J} χ
lemma det_zpow_add {r:Fin a→ ℂ} {g:GL (Fin a) ℂ} (h:∀ i,g.1.charpoly.IsRoot (r i)) d (k:_→ ℤ):(Matrix.of fun i j↦r i^(d+k j)).det=Finset.univ.prod r^d*(Matrix.of (r · ^ k ·)).det
lemma trace_weylRep κ e {g : ι→ GL (Fin a) ℂ} {x : ι→ Fin a ↪ ℂ} (hg:∀ v i,(g v).1.charpoly.IsRoot (x v i)):(weylRep κ e g).trace*∏ v,(Matrix.vandermonde (x v)).det=∏ v,Matrix.det (.of fun i j:Fin a↦x v i^(e v + ↑(diagramWeight (rankAt (Fin a)) κ (v,j.rev)+j)))
lemma exists_local_hecke_element (π : Representation ℂ _ W) {w J z} (c:J≤ Kw ..) (χ : J→* ℂ) (hχ : ∀ g,conjAtSplit w g∈levelGU (Fin a) 𝔑→ ∃ h, χ ⟨g,h⟩=1) (hw : 𝔑∉(star w.1).1) t (cz:∀ g,Commute g z) (o:z*conjAtSplit w t∈GUPlus E _):let r (j:J)
lemma exists_test_function {w₀ w₁ J χ π} {φ : W} (h₂ : φ∈levelSpace π (levelGU (Fin a) 𝔑)):IsTestVector 𝔑 π φ _ w₁ χ→ ∀ {c:heckeAlgebra _ ℂ 𝔑},c.1∈spanOn ℂ (GU E _ ⊓ (dualComponent w₁).ker).carrier→ π.asAlgebraHom c φ = φ→ ∃ b,∀ m, π.asAlgebraHom ((b*c)^m).1 φ≠0∧let f
lemma exists_occursInWeight {E} [Field E] [CMType E] {a d₀} [HasQuadSubfield d₀ E] (ha:Odd a) (i:QuadField d₀→+* E) s₀ (κ : Weight E):∃ (ξ : Representation ℂ (GL (Fin a) E) _) (μ N:ℕ) (A:_→ ℤ),A s₀ = μ∧(∀ y,(stdSpace E _).weightRep κ.1 κ.2 (entryConj y) = ξ y.1)∧(∀ x:(QuadField d₀)ˣ, ξ (.scalar _ (star (x.map i)))=(∏ s,s x^(-A s))•1)∧∀...
private lemma exists_lagrangian {V G} [AddCommGroup V] [CommGroup G] (e:V→ V→ G) (l:∀ x y z,e (x - y) z=e x z / e y z∧e z (x - y)=e z x / e z y) (h:∀ x,e x x=1) S (i:IsChain (e · · = 1) S):∃ Λ : AddSubgroup V,S⊆Λ∧∀ x,x∈Λ↔∀ y∈Λ,e x y=1
-- ... (+1 more declarations in src/Lib/Shimura/Transfer/PELDataExistence.lean)
```

### `Lib.Shimura.Uniformisation.AppellHumbert`
- **Imports (2):** `Lib.General.Geometry.SerreSaturation`, `Lib.Shimura.AbelianScheme.ThetaFamily`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma Uniformisation.appell_humbert {A} [AddObj A] {ι V} [Finite ι] [FinComplexSpace V] (u:Uniformisation (O:=ℂ) A V) {N} (hN : @IsProjEmbedding _ _ ι N A.hom) (c:N.picClass.ParallelogramLaw):∃ B χ θ,HasThetaCoords u.L (atGeneric u.expMap) N B χ θ∧IsPosRiemann B
```

### `Lib.Shimura.Uniformisation.Frames`
- **Imports (2):** `Lib.Adelic.Adeles.AdeleIdempotent`, `Lib.General.LinearAlgebra.ValuedMatrix`
- **Declarations:** `4` theorems/lemmas, `13` definitions/structures
```lean
class CMBase E [Field E] extends CMType E,Nontrivial (InfinitePlace E)
def AdelicTorsion
def IsFrameFor
abbrev IsScalarFrame (c:ℚ)
lemma IsFrameFor.mul_iff {c:E} {g}:IsFrameFor β x→ (IsFrameFor (c•β) (x*g)↔IsFrameFor (c•1) g) | ⟨ε,h⟩ => (Equiv.mulLeft ε⁻¹).exists_congr' fun _↦by simpa [map_smul',gram_mul, -conjTranspose_mul,h,mul_smul,smul_comm c] using ((ε.isUnit.map (Ô ℚ).subtype).map _).smul_left_cancel
lemma IsReflection.conj {J} (z:GL n ℂ):IsReflection J→ IsReflection (z.1*J*z⁻¹.1) | ⟨u,w,_⟩ => ⟨z *ᵥ u,w ᵥ* z⁻¹,by simp [dotProduct_mulVec,mul_sub,sub_mul,mul_vecMulVec,vecMulVec_mul, *]⟩
lemma IsFrameFor.conj_iff:IsFrameFor (zᴴ * β * z.1) x↔IsFrameFor β (toFinGL z*x)
lemma IsSignedFrame.mul {x J} (h:IsSignedFrame x J) z {g}:g∈GU E n→ IsSignedFrame (toFinGL z*x*g) (ratConj z J) | ⟨c,a,k⟩ => h.rec fun _ ⟨h,H⟩↦⟨_,((IsFrameFor.conj_iff _ z⁻¹).2 (by simpa)).mul_iff.2 k,fun w↦by split <;> simpa [ratConj,units_smul_def,mul_assoc,↓map_smul',↓map_conjTranspose_mul_mul, *,↓← val_map_apply] using! (z⁻¹.map _)...
-- ... (+9 more declarations in src/Lib/Shimura/Uniformisation/Frames.lean)
```

### `Lib.Shimura.Uniformisation.HolomorphicFamily`
- **Imports (5):** `Lib.Adelic.Adeles.AdditiveCharBasic`, `Lib.General.LinearAlgebra.CommonEigenvectors`, `Lib.Shimura.AbelianScheme.KernelRing`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`, `Lib.Shimura.Uniformisation.Frames`
- **Declarations:** `44` theorems/lemmas, `31` definitions/structures
```lean
def IsCutDegree (J:Type) d r (σ : ℕ→ ℕ)
def thetaRanks {G} [AddGroup G] (T:AddSubgroup G) (r j:ℕ)
abbrev imageMod
structure IsCutOut r i (σ : ℕ→ ℕ) c (p : ι→ _) (I:Ideal (MvPolynomial J k))
lemma eventually_isCutDegree J [Finite J] r σ : ∀ᶠ d in .atTop,IsCutDegree J d r σ
lemma restrictSupport_le_homogeneousSubmodule {M}:restrictSupport A (degree ⁻¹' {d} \ M)≤ homogeneousSubmodule J A d
lemma map_eq_and_flat_of_isCutOut [Field K] {ψ : κ→ A→+* K} {r i σ c I₀} (Z:∀ c,(∀ n, ψ n c=0)→ c=0) (hr:1 < r) (hc:IsCutDegree J i r σ) {P : ι→ _} {I : κ→ _} (h₀:IsCutOut r i σ c (φ∘P ·) I₀) (h:∀ n,IsCutOut r i σ c (ψ n∘P ·) (I n)) (V:∀ f,f∈T↔∀ n,map (ψ n) f∈I n) (o := @MonomialOrder.lex J (exists_wellFoundedLT J).choose _):I₀=T.map (...
lemma PEL.T_le_levelTorsion:D.T≤ D.levelTorsion.toAddSubgroup
-- ... (+67 more declarations in src/Lib/Shimura/Uniformisation/HolomorphicFamily.lean)
```

### `Lib.Shimura.Uniformisation.LieExponential`
- **Imports (1):** `Lib.General.Analysis.HolomorphicIntegral`
- **Declarations:** `28` theorems/lemmas, `15` definitions/structures
```lean
class FinComplexSpace V extends NormedAddCommGroup V,NormedSpace ℂ V,Module.Finite ℂ V
abbrev RealComplexForm V [FinComplexSpace V]
class abbrev IsFullRankLattice
abbrev LatticeForm (_:Submodule ℤ V)
lemma coe_fourierChar_eq_exp t : 𝐞 t=exp (2 * π * I*t)
lemma riemannForm_def:B.riemannForm u v=(B u v - B v u).im / (2 * π)
lemma diffSymm (s:∀ u v,B u v=B v u):Differentiable ℂ B
lemma differentiable_thetaShift {f}:Differentiable ℂ f→ Differentiable ℂ (B.thetaShift u f)
-- ... (+35 more declarations in src/Lib/Shimura/Uniformisation/LieExponential.lean)
```

### `Lib.Shimura.Uniformisation.LiftedIsogenies`
- **Imports (3):** `Lib.Shimura.Deformation.DrinfeldLifting`, `Lib.Shimura.ThetaNormality.RiemannRelation`, `Lib.Shimura.Uniformisation.AppellHumbert`
- **Declarations:** `16` theorems/lemmas, `3` definitions/structures
```lean
structure ThetaObject.TorusModel
noncomputable def fullStructure:y.FullStructure
structure AnalyticFamily (D:PEL E)
lemma exMatTC:∃ h,∀ y,torsionClass (h *ᵥ frameCoords 1 y) = φ y
lemma PeriodMap.exists_uniformisation_of_dense {A N} [IsAbelianScheme A] d (h:SmoothOfRelativeDimension d A.hom) (hN:IsProjEmbedding N A.hom) (w:N.picClass.ParallelogramLaw) (e:V→+ ComplexPoint A) (hd:IsSeparatingFamily (atGeneric e)) (hl:∀ z,N.IsHomogCoords (e z).left (Y.thetaCoord · z)) (hL:∀ l∈Y.periodLattice,e l=0):∃ u:Uniformisati...
lemma exURoU (φ : O→+* ℂ):∃ ε : (Ô ℚ)ˣ,∀ t,∃ c,algebraMap O ℂ c = ψf E t∧φ c = ψf E (t*finAdeleIncl ℚ E ε)
lemma tpFTC z:m.fullStructure.torsionPoint (frameTorsionClass g z)=m.uniformisation.expMap (Y.periodPoint z)
lemma exists_isTranslationLift_of_dualLattice:∀ b∈Y.B.dualLattice (L:=m.uniformisation.L),Nat.card D.T•b∈m.uniformisation.L∧∃ Φ,IsTranslationLift _ (m.uniformisation.expMap b) Φ∧span O (range (coordSection y.isProjEmbedding.1))∈Φ.invtSubmodule
-- ... (+11 more declarations in src/Lib/Shimura/Uniformisation/LiftedIsogenies.lean)
```

### `Lib.Shimura.Uniformisation.PeriodLattice`
- **Imports (4):** `Lib.Adelic.Adeles.MatrixApprox`, `Lib.Adelic.Unitary.SpaceBasic`, `Lib.Shimura.ComplexTheta.CanonicalMultiplier`, `Lib.Shimura.Uniformisation.Frames`
- **Declarations:** `16` theorems/lemmas, `12` definitions/structures
```lean
abbrev RealVectors E (n:Type) [Field.{0} E]
structure ModuliPoint (E n) [Field.{0} E] [CMBase E] [Fintype.{0} n] (ν)
abbrev cmEmbedding {E:Type} [Field E] [CMType E]
def frameCoords
lemma torsionClass_eq_iff:torsionClass x=torsionClass y↔∀ i,x i - y i∈Ô E
lemma torsionClass_eq_zero:torsionClass x=0↔∀ i,x i∈Ô E
lemma torsionClass_induction {p:AdelicTorsion E n→ Prop}:(∀ y,p (torsionClass y))→ ∀ s,p s
lemma exists_nsmul_adelicTorsion_eq_zero:∀ s:AdelicTorsion E n,∃ m≠0,m•s=0
-- ... (+20 more declarations in src/Lib/Shimura/Uniformisation/PeriodLattice.lean)
```

### `Lib.Shimura.Uniformisation.RiemannFormAdelic`
- **Imports (3):** `Lib.General.Geometry.LocalTerms`, `Lib.Shimura.AbelianScheme.ThetaFamily`, `Lib.Shimura.IntegralModel.NeatLevel`
- **Declarations:** `5` theorems/lemmas, `6` definitions/structures
```lean
abbrev BallBase
abbrev BallFibre
noncomputable def IsPeriodMap.complexMul:(InfinitePlace E→ ℂ)→+* V→L[ℂ] V
structure Model {E} [Field E] [CMBase E] n [Fintype n] d₀ [HasQuadSubfield d₀ E] 𝔑 ν (R:Subalgebra (𝓞 E) E)
lemma smul_re_im (a:ℂ) (z:V):a•z=a.re•z+a.im•Complex.I•z
lemma IsPeriodMap.finrank_eq_abelianDim (_:IsPeriodMap ℓ Q):finrank ℂ V=abelianDim E n
lemma IsPeriodMap.ratConj_eq {J R} (p : IsPeriodMap J R) {z : GL n E} (F : V→ₗ[ℂ] V') (k : ∀ w,F (Q w)=R (realVecAction z w)) : ratConj z ℓ = J
lemma polarisationForm_toRealVectors y z:polarisationForm _ β' (toRealVectors y) (toRealVectors z)=Algebra.trace ℚ E (D'.ξ * star z ⬝ᵥ β' *ᵥ y)
-- ... (+3 more declarations in src/Lib/Shimura/Uniformisation/RiemannFormAdelic.lean)
```

### `Lib.Shimura.Uniformisation.UniformisationExists`
- **Imports (1):** `Lib.Shimura.ThetaGroup.ThetaStructure`
- **Declarations:** `8` theorems/lemmas, `0` definitions/structures
```lean
lemma isReduced_of_etale {A B} [CommRing A] [CommRing B] [IsDomain A] {_:Algebra A B} (_:Etale A B):IsReduced B
lemma section_eq_zero_of_torsion {R K g} [CommRing R] [IsLocalRing R] {B:Over (Spec ⟨R⟩)} [IsAbelianScheme B] (hd:SmoothOfRelativeDimension g B.hom) {m:ℕ} (u:IsUnit (m:R)) {x} (e:m•x=(0:_ ⟶ B)) [CommRing K] [Nontrivial K] {s:Spec ⟨K⟩ ⟶ _} (h:toUnit (.mk s) ≫ x=0):x=0
lemma eqPZS c (h:pull (f ▷ A').1 c=0):c=pull (A₁ ◁ 0).1 c
lemma pairing_eq_of_fpqc_cover {c c'} a (b : _ ⟶ B) [IsAdditive b] a' (b' : A' ⟶ B') [IsAdditive b'] (h : ∀ ⦃T⦄ (x : T ⟶ A) y,pairing c (x ≫ f ≫ a) (y ≫ b)=pairing c' (x ≫ f ≫ a') (y ≫ b')) ⦃T⦄ (x : T ⟶ A₁) y : c.pairing (x ≫ a) (y ≫ b)=c'.pairing (x ≫ a') (y ≫ b')
lemma contCP:ContinuousAt γ t₀↔HasGermAt (ContinuousAt · t₀) (γ · |>.1) t₀
lemma exHolC (hd:SmoothOfRelativeDimension d A.hom) x:∃ᵉ (φ) (ψ : (Fin d→ ℂ)→ ComplexPoint A), φ x=0∧(∀ᶠ y in 𝓝 x, ψ (φ y)=y∧ContinuousAt φ y)∧φ∘ψ =ᶠ[𝓝 0] id∧HolomorphicAt (ψ · |>.1) 0∧∀ {P} [FinComplexSpace P] {γ} {w:P}, γ w=x→ HolomorphicAt (γ · |>.1) w→ AnalyticAt ℂ (φ∘γ) w∧∀ v,IsFirstOrderConst (γ · |>.1) w v→ fderiv ℂ (φ∘γ) w v=0
-- ... (+2 more declarations in src/Lib/Shimura/Uniformisation/UniformisationExists.lean)
```

## Lib.SiegelWeil

### `Lib.SiegelWeil.Formula.SiegelWeilFormula`
- **Imports (5):** `Lib.SiegelWeil.Formula.ZeroTermHeight`, `Lib.Weil.DualPair.DatumLevel`, `Lib.Weil.Lift.Edge`, `Lib.Weil.MixedModel.EquivariantCoefficients`, `Lib.Weil.Unramified.UniformiserScalar`
- **Declarations:** `25` theorems/lemmas, `3` definitions/structures
```lean
def formLift:X→ₗ[ℂ] S.Form e→ₗ[ℂ] T.Form e'
def IsArrow φ
def conjForm (h:e'=star e):S.Form e→ₗ⋆[ℂ] S.Form e'
lemma coe_conjForm h (y:S.Form e):(conjForm h y:S.Form e')=(conj <| y ·)
lemma IsEdge.isArrow [WeilData E] {γ γ' Φ ψ ψ' f} (h:IsEdge (realPairWeil γ γ') e e' Φ) (a b:AutChar E) [a.HasWeight γ ψ] [b.HasWeight γ' ψ'] (hf:f∈(S.hom T).finitePart):IsArrow (pairThetaKer S T a b) e e' (integrated _ Φ f)∧IsArrow (pairThetaKer S T a b).swap (star e') (star e) (integrated _ Φ f)
lemma eq_formLift_of_coe_eq {y} z (a : z.1=lift K φ' y.1) : z=formLift K e e' φ' y
lemma coe_formLift y:formLift K e e' φ y=lift K φ y
lemma formRep_formLift k k' y:T.formRep _ k' (formLift K e _ φ y)=formLift K e e' (K.ω ((1,k),1,k') φ) (S.formRep e k y)
-- ... (+20 more declarations in src/Lib/SiegelWeil/Formula/SiegelWeilFormula.lean)
```

### `Lib.SiegelWeil.Formula.ZeroTermHeight`
- **Imports (1):** `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Declarations:** `14` theorems/lemmas, `9` definitions/structures
```lean
abbrev CompleteSplitting (p:Type) [Fintype p]
abbrev sw
abbrev Lagrangian
def mV x
lemma sourceTerm_zero:D₁.sourceTerm T 0=(D₁.homSource T).zeroTerm
lemma forall_colSpan_dot_eq_zero_iff {y}:(∀ x∈colSpan A,star x ⬝ᵥ y=0)↔Aᴴ *ᵥ y=0
lemma exDecO:∀ y,D₁.kᴴ *ᵥ S.J *ᵥ y=0→ ∃ a w,D₁.k *ᵥ a+D₁.i *ᵥ w=y
lemma Lagrangian.eq_of_le {L L':Lagrangian S}:L.1≤ L'→ L=L'
-- ... (+15 more declarations in src/Lib/SiegelWeil/Formula/ZeroTermHeight.lean)
```

### `Lib.SiegelWeil.Mass.TorusMajorant`
- **Imports (3):** `Lib.Adelic.Adeles.OneSidedPoisson`, `Lib.General.Algebra.LatticeComplement`, `Lib.Weil.Construction.FiniteVacuum`
- **Declarations:** `10` theorems/lemmas, `3` definitions/structures
```lean
def codifferent:AddSubgroup (selfAdjoint (𝔸f E))
def idealZeta s
def pAU
lemma isOpen_codifferent:(codifferent E M).IsOpen
lemma isCompact_codifferent {M} (hM:IsUnit M):IsCompact (SetLike.coe (codifferent E M))
lemma volume_codifferent:volume (SetLike.coe (codifferent E 1))=1
lemma le_two_of_pow_le_ofReal {x} (h:x^(μ + 1)≤ ENNReal.ofReal (1+2⁻¹^e)):x≤ 2
lemma lintegral_le_idealZeta_mul {R:Subring A} {μ} (hμ : idealZeta R μ≤ 2) {α} [MeasurableSpace α] {ρ : Measure α} {f : α→ _} {V s} (S:Ideal R→ _) (h:∀ᵐ x ∂ρ,x∈s→ ∃ I,I.cardQuot≠0∧x∈S I∧I.cardQuot ^ μ * (f x * ρ (S I))≤ V):∫⁻ x in s,f x ∂ρ≤ idealZeta R μ * V
-- ... (+5 more declarations in src/Lib/SiegelWeil/Mass/TorusMajorant.lean)
```

### `Lib.SiegelWeil.OneVector.OneVector`
- **Imports (2):** `Lib.Analytic.Landau.PolarLandau`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`
- **Declarations:** `2` theorems/lemmas, `0` definitions/structures
```lean
lemma intFC {k} (hk:1≤ k) {x} (hx:0≤ x):∫ z, 𝐞 (x*z)*((1+2 * π * .I*z:ℂ)^(k+1))⁻¹=x^k*cexp (-x) / k !
lemma classSum_norm_eq {E κ : Type} [Field E] [CMType E] [WeilData E] [Fintype κ] (hk:3≤ card κ) (K:Subgroup (Gf E κ)) [ho:IsLevel K] (Φ₀:LocallyConstant _ NNReal) (hi:∀ k∈K,∀ x, Φ₀ (↑k *ᵥ x) = Φ₀ x) (b:HasCompactSupport Φ₀) {α : E} (hα : star α = α) (hα':∀ v,0 < (Φ v α).re):let F (z:selfAdjoint _)
```

### `Lib.SiegelWeil.RallisInner.SharpData`
- **Imports (5):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`, `Lib.Weil.DualPair.Flip`, `Lib.Weil.Lift.Staircase`, `Lib.Weil.Periods.DegreeOfT`
- **Declarations:** `23` theorems/lemmas, `16` definitions/structures
```lean
def vacuumCoeff M (b:AutChar E) (g:Gf E n)
def cosetRep {A} (γ : Gf E n ⧸ localLevel n A):supportedOn n A
def dD : 𝒮 (S.hom T)→L⋆[ℂ] 𝒮 (S.hom T)→L[ℂ] 𝒮 ((S.sum S.neg).hom T)
def gS (S:Space E n s) (δ : U S.J):CompleteSplitting (S.sum S.neg) n
lemma index_pi_univ {I G} [Fintype I] [∀ i,Group (G i)] H:(@Subgroup.pi I G _ .univ H).index=∏ i,(H i).index
lemma ztGS δ f f':(gS S δ).lagrangian.zeroTerm T (dD f' f)=weilMatrixCoeff b f f' (S.ratEmbed δ⁻¹)
lemma exGrEq {a b f g f'} (hf:IsClean f) L (h:Lagrangian.zeroTerm T L (dD f' (pairWeil S T a b (g,1) f))≠0):∃ δ,(gS S δ⁻¹).lagrangian=L
lemma gsInj:(gS S ·⁻¹ |>.lagrangian).Injective
-- ... (+31 more declarations in src/Lib/SiegelWeil/RallisInner/SharpData.lean)
```

### `Lib.SiegelWeil.SingularForms.AdaptedHom`
- **Imports (2):** `Lib.SiegelWeil.Mass.TorusMajorant`, `Lib.Weil.DualPair.PairSplitting`
- **Declarations:** `17` theorems/lemmas, `4` definitions/structures
```lean
def radicalCentre
def centreCoeff (T:Matrix ..) (D:_→ ℂ) g
def _root_.IsAutFunction
def adaptedHomBasis
lemma mat_radicalCentre M:(H.radicalCentre M).mat=1+H.kAdelic*(M - Mᴴ)*H.lCoord
lemma mulRC {g c} (h : H.ActsOnFrame g c) M : g*H.radicalCentre M=H.radicalCentre (c*M*cᴴ)*g
lemma radicalCentre_mem:∀ M∈ratMatrices ..,H.radicalCentre M∈W.Γ | _,⟨a,rfl⟩ => by simpa using! H.radicalElt_mem_Gamma 0 ⟨-(j*2:E)•a,by aesop⟩
lemma continuous_radicalCentre:Continuous H.radicalCentre
-- ... (+13 more declarations in src/Lib/SiegelWeil/SingularForms/AdaptedHom.lean)
```

### `Lib.SiegelWeil.SingularForms.SingularForms`
- **Imports (2):** `Lib.SiegelWeil.SingularForms.AdaptedHom`, `Lib.Weil.DualPair.PairSumNegation`
- **Declarations:** `19` theorems/lemmas, `7` definitions/structures
```lean
abbrev bCC σ
def RadicalInvariant (e : 𝔸 E) g
def sh (B:W₀.Splitting W₂ p) x
def closureIntegers:Subring (𝔸 E)
lemma intKL:let O
lemma exists_isBaseAdapted_reindex (e : Unit≃p) : ∃ A' : V'.Splitting V _,IsBaseAdapted A'∧A'.k=D.k.submatrix id e∧A'.i=D.i
lemma exists_isBaseAdapted_stage (e:_≃p):∃ A₁:V'.Splitting _ n₁,IsBaseAdapted A₁∧(A₁.comp (removePlanes q V)).k=D.k.submatrix id e∧(A₁.comp (removePlanes ..)).i=D.i
lemma symm_adelic (A:W.Splitting W₂ p):A.symm.kAdelic=A.lAdelic∧A.symm.iAdelic=A.iAdelic∧A.symm.lCoord=A.kCoord∧A.symm.iCoord=A.iCoord∧A.symm.symm=A
-- ... (+18 more declarations in src/Lib/SiegelWeil/SingularForms/SingularForms.lean)
```

### `Lib.SiegelWeil.StrongApproximation.EqualRankConstant`
- **Imports (1):** `Lib.SiegelWeil.SingularForms.SingularForms`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma IsAutFunction.apply_eq_apply_one {E n m:Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s s₀} {W:Space E n s} {W₀:Space E m s₀} (H:W.Splitting W₀ Unit) {S D} (hD:IsAutFunction W D) (hS:S.Nonempty) (on:HasLevel D (supportedOn n S)) (hK:HasLevel D (Kf E n ⊓ Gf.trivialOn n S)) (h:(∀ c z g,D (H.radicalElt c z*g)=D g)...
```

### `Lib.SiegelWeil.Tower.LargeSideConstantTerm`
- **Imports (1):** `Lib.Weil.MixedModel.EquivariantCoefficients`
- **Declarations:** `11` theorems/lemmas, `4` definitions/structures
```lean
abbrev radicalMeasure
def constTermAt x f
def lValueProd S (ν : AutChar E) (e:ℕ)
def lValueProdInt
lemma exLTLD X [IsBaseAdapted A] [IsBaseAdapted X]:∃ l:_→ ℂˣ,∀ {F} [SemilocalField F] {S π} {χ : MulChar F _} (r:ReadsAt S π) (h:TameLocalChar χ),∃ γ, ‖γ‖ ^ 2=(Nat.card h.ResidueRing:ℝ)⁻¹∧∀ s β v x,let a
lemma ctInt x f:constTermAt A x f=∫ q,A.thetaTerm V a b f (lineRadical A q) x 1 ∂radicalMeasure
lemma hsCT {f}:HasSum (fun x↦constTermAt A (replicateCol _ x) f) (∫ q,pairTheta _ V a b f (lineRadical A q,1) ∂radicalMeasure)
lemma constTermAt_zero f:constTermAt A 0 f = θ _ (A.sourceTerm V 0 f)
-- ... (+7 more declarations in src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean)
```

## Lib.Weil

### `Lib.Weil.CompactLift.BranchingPeriod`
- **Imports (3):** `Lib.Adelic.CuspForms.AlgebraicForms`, `Lib.General.Algebra.JetChainRule`, `Lib.Weil.DualPair.DatumLevel`
- **Declarations:** `11` theorems/lemmas, `7` definitions/structures
```lean
def IsLiftWeight {Φ} n n' [Fintype n] [Fintype n'] κ (eb e : Φ→ ℤ)
def schurCoeffPoly
def Space.heisFinPart:Module.End ℂ V.finitePart
def pairWeilFinite
lemma jet_rename {σ τ R} (e : σ ↪ τ) [CommRing R] {P Q} (h : .rename e P=Q) F:jet R Q (F.rename e)=jet R P F
lemma Kernel.ω_ω p q Φ : k.ω p (k.ω q Φ)=k.ω (p*q) Φ
lemma Kernel.integrand_mem_smoothInvariants Φ (φ : AlgForm n κ e) h:(fun g↦k.jetMatrix (k.ω (g,h) Φ) (φ.1 g))∈smoothInvariants stdRatPoints
lemma Kernel.lift_equivariant a b Φ φ : k.lift (k.ω (a,b) Φ) (algFormRep κ e a φ)=algFormRep _ _ b (k.lift Φ φ)
-- ... (+10 more declarations in src/Lib/Weil/CompactLift/BranchingPeriod.lean)
```

### `Lib.Weil.CompactLift.RallisFormula`
- **Imports (6):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.LocalGL.Green.LabelIdempotents`, `Lib.Shimura.IntegralModel.NeatLevel`, `Lib.SiegelWeil.OneVector.OneVector`, `Lib.SiegelWeil.RallisInner.SharpData`, `Lib.Weil.Periods.BesselIntegral`
- **Declarations:** `11` theorems/lemmas, `1` definitions/structures
```lean
def Space.periodPairing {k d e} (h:IsConjKernelPair k) (w:S.ModerateWeight T) (r:GInf E t):S.Form (k d)→ₗ[ℂ] T.Form e→ₗ[ℂ] ℂ
lemma abs_log_mass_ratio_sub_le E [Field.{0} E] [CMType E] [WeilData E] j u (hu:8*numInfPlaces E≤ 2^u) (hj:4*u+12≤ j) : |log (mass E (j+1)) - log (mass E j) - numInfPlaces E*((j+1 / 2)*log (rootDiscr E)+log j.factorial - (j+1)*log (2 * π))|≤ 2 / 2^u
lemma IsHCParam.paramsCorrespond_iff [NumberField E] [Fintype n] [Fintype n'] {κ : InfinitePlace E→ _} {l:NumberField.InfinitePlace E→ n→ ℤ} {l':NumberField.InfinitePlace E→ n'→ ℤ} {ea eb ec:NumberField.InfinitePlace E→ ℤ} (h:IsHCParam κ ec l) (F:IsLiftWeight n n' κ eb ec):ParamsCorrespond (n:=n) (n':=n') ea eb l l' 1 1↔IsHCParam κ ea l'
lemma exists_lift_ofAlgForm_eq_smul [CMType E] [Fintype n] [Fintype n'] {κ l l' ea eb ec} [WeilData E] (h:IsHCParam κ ec l) (h':IsHCParam κ ea l') (hκ : IsLiftWeight n n' κ eb ec) {c} (hc:c≠0):∃ β : ℂ,∀ {a b:AutChar E} {ψ ψ'} {ha:a.HasWeight ea ψ} {hb:b.HasWeight eb ψ'} K [IsLevel K] k,thetaKernel hκ c ha hb K=k→ ∀ f φ,lift (pairThetaK...
lemma isThetaLift_thetaKernel [CMType E] [WeilData E] [Fintype n] [Fintype n'] {κ e ea eb} [Nonempty n] [Nonempty n'] {O a c} {K:Subgroup (Gf E n)} [IsLevel K] {hκ : IsLiftWeight n n' κ eb e} (hc:c≠0) {ψ ψ':O→ _} {ha hb:∀ _,_}:IsThetaLift κ e ea a fun o↦(thetaKernel hκ c (ha o:(a o n).HasWeight _ (ψ o)) (hb o:(a o n').HasWeight _ (ψ' o...
lemma Space.height_reindex e he g:(S.reindex e he).height (.reindex (t:=t) e he g)=S.height g
lemma Space.integrable_moderate_mul_forms {k d e r} (h:IsConjKernelPair k) (w:S.ModerateWeight T) (f:S.Form (k d)) (y:T.Form e):Integrable (fun z↦w.weightFn z*f z*y (w.groupMap z*r)) S.quotMeasure
-- ... (+5 more declarations in src/Lib/Weil/CompactLift/RallisFormula.lean)
```

### `Lib.Weil.Construction.DataProduct`
- **Imports (2):** `Lib.GLn.SchurModule.RationalRep`, `Lib.Weil.Construction.PairDefs`
- **Declarations:** `10` theorems/lemmas, `6` definitions/structures
```lean
class Space.IsStd
def Space.jetSeries (a:ℂ) : 𝒮 V→ₗ[ℂ] MvPowerSeries (InfinitePlace E×n) ℂ
abbrev boxes {Φ : Type} [Fintype Φ] (κ : Φ→ ℕ→ ℕ) N
def schurJet {Φ R} [Fintype Φ] [CommRing R] κ
lemma Space.jet_jetSeries_eq_theta f P a:jet ℂ P (V.jetSeries a f)=V.θ (V.integrated (polyVector _ (aeval (a•X ·) P)) f)
lemma blockEmb_mem_Gamma_iff hs {g}:blockEmb (e:=e) hs g∈(stdSpace E n).Γ↔g.1∈(stdSpace E _).Γ∧g.2∈ (stdSpace E _).Γ
lemma G.isClosedEmbedding_blockEmb:Topology.IsClosedEmbedding (blockEmb (E:=E) hs)
lemma realSigns_comp_split (hs:s∘e=s₁⊕ᵥ s₂) [WeilData E]:realSigns E s∘(Equiv.prodSumDistrib ..).symm.trans (.prodCongr (.refl _) e)=realSigns E s₁⊕ᵥ realSigns E s₂
-- ... (+8 more declarations in src/Lib/Weil/Construction/DataProduct.lean)
```

### `Lib.Weil.Construction.FiniteVacuum`
- **Imports (3):** `Lib.Adelic.Adeles.AdeleSelfDual`, `Lib.Adelic.Unitary.SpaceGram`, `Lib.General.NumberTheory.UpsilonValues`
- **Declarations:** `24` theorems/lemmas, `11` definitions/structures
```lean
noncomputable def G.ofMat m h
def vacuumFn {E} [Field E] [CMType E] [WeilData E] {n} [Fintype n] (x:n→ 𝔸 E)
def adelicHeis E [Field E] [CMType E] [WeilData E] {n} [Fintype n] (s:n→ ℤˣ):Heisenberg (n→ 𝔸 E)
def _root_.stdLattice (E ι : Type _) [Field E] [NumberField E]:AddSubgroup (ι→ 𝔸f E)
lemma G.mat_ofMat m h:(ofMat m h:G E s).mat=m
lemma psi₀_apply z:psi₀ E z = ψf E (algebraMap E _ j * α.1*star α.1*z)
lemma norm_psi₀ z : ‖psi₀ E z‖ = 1
lemma continuous_psi₀:Continuous (psi₀ E)
-- ... (+27 more declarations in src/Lib/Weil/Construction/FiniteVacuum.lean)
```

### `Lib.Weil.Construction.FockThetaFunctions`
- **Imports (3):** `Lib.Shimura.GoodReduction.ThetaOrthogonality`, `Lib.Shimura.Uniformisation.PeriodLattice`, `Lib.Weil.MixedModel.NameWeilAction`
- **Declarations:** `8` theorems/lemmas, `5` definitions/structures
```lean
noncomputable def finiteImage
def IsTightFrame (m:I→ ℕ) (M:ℕ)
structure Space.VacuumExpansion {E n:Type} [Field E] [CMType E] [WeilData E] [Fintype n] {s} (V:Space E n s) (δ : E) (N F)
abbrev Space.IsJetConjugate [Field I] [CMType I] [WeilData I] {n:Type} [Fintype n] {s} {V:Space I n s} σ (π : Equiv.Perm _) t t' f f'
lemma IsTightFrame.repeat_vectors {m M} (h:IsTightFrame w m M):IsTightFrame (fun x : Σ i,Fin (m i)↦w x.1) 1 M
lemma Space.constantCoeff_jetSeries {s} {V:Space E I s} t f:(V.jetSeries t f).constantCoeff=V.θ (V.projReal f)
lemma denseRange_finiteImage : @DenseRange _ _ (n→ E) finiteImage
lemma exists_finiteImage_approx {V:Space E n ε} {F} (hF:F∈V.finitePart) x:∃ γ,finiteImage γ - x∈stdLattice ..∧V.ϱ (finVec (finiteImage γ)) F=V.ϱ (finVec x) F
-- ... (+5 more declarations in src/Lib/Weil/Construction/FockThetaFunctions.lean)
```

### `Lib.Weil.Construction.PairDefs`
- **Imports (2):** `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.Weil.Construction.ThetaFunctional`
- **Declarations:** `25` theorems/lemmas, `27` definitions/structures
```lean
def realVec:(InfinitePlace E×n→ ℂ)→+ n→ 𝔸 E
def realCoord (p:_×_)
abbrev finCoord i
def finVec (x:n→ _) i
lemma realVec_realCoord_add:realVec (realCoord y)+(0,y · |>.2) = y
lemma adelicSum_real_eq_realVec s y:(adelicSum E (n:=n) s).equiv (y,0) = realVec y
lemma adelicHeis_beta_eq_prod:(adelicHeis E s).β x y=∏ i,(adelicHeis E fun _:Unit↦ s i).β (fun _↦x i) fun _↦y i
lemma vacuumFn_eq_prod:vacuumFn x=∏ i,vacuumFn fun _:Unit↦x i
-- ... (+44 more declarations in src/Lib/Weil/Construction/PairDefs.lean)
```

### `Lib.Weil.Construction.Projections`
- **Imports (2):** `Lib.Weil.Construction.PairDefs`, `Lib.Weil.Fock.FockHarmonicCoeff`
- **Declarations:** `38` theorems/lemmas, `0` definitions/structures
```lean
lemma heisRep_left_rho:(V.heisRep.left (adelicSum E s)).ρ y = V.ϱ (realVec y)
lemma heisRep_right_rho : (V.heisRep.right (adelicSum E s)).ρ y=V.ϱ (finVec y)
lemma rho_finVec:V.ϱ (finVec x) (V.ϱ (finVec y) f)=psi₀ E (half*star y ⬝ᵥ x)•V.ϱ (finVec (x+y)) f
lemma finHeisOp_finHeisOp:V.finHeisOp x (V.finHeisOp y f)=psi₀ E (star traceOneAdele*star y ⬝ᵥ x)•V.finHeisOp (x+y) f
lemma dataInner_finHeisOp:V.dataInner (V.finHeisOp x f) (V.finHeisOp x f') = V.dataInner f f'
lemma semichar_ne_zero:semichar (x:n→ 𝔸f E)≠0
-- ... (+32 more declarations in src/Lib/Weil/Construction/Projections.lean)
```

### `Lib.Weil.Construction.SubmoduleNormedSpace`
- **Imports (1):** `Lib.General.Groups.ValuationPair`
- **Declarations:** `5` theorems/lemmas, `1` definitions/structures
```lean
def Heisenberg.Rep.moveBy (g:G):H.Rep X
lemma conj_β : starRingEnd ℂ (H.β x y)=H.β y x
lemma Rep.rho_zero_apply:R.ρ 0 w=w
lemma IsVacuum.integral_norm_sq_eq_one (he : H.IsVacuum μ e):∫ x, ‖e x‖ ^ 2 ∂μ = 1
lemma IsVacuum.norm_le_one (he:H.IsVacuum μ e) : ‖e x‖≤ 1
lemma Heisenberg.Rep.moveBy_one:R.moveBy A 1=R
```

### `Lib.Weil.Construction.ThetaFunctional`
- **Imports (3):** `Lib.Adelic.Unitary.SpaceBasic`, `Lib.Weil.MixedModel.AdelicSum`, `Lib.Weil.Unramified.HeckeGL`
- **Declarations:** `38` theorems/lemmas, `14` definitions/structures
```lean
def Sat
def saturatingElem:{u // Sat (Ô E).matrix g u}
def chiAdelic:(𝔸 E)ˣ→* ℂ
def chiFin
lemma Sat.inv_mul_mem x p:Sat S g u→ x∈S∧g*x∈S∧p→ u⁻¹*x∈S
lemma Sat.map_of_le_comap {B':Type*} [Ring B'] (h:Sat S g u) (f:B→+* B') {S'}:S≤ .comap f S'→ Sat S' (g.map f) (u.map f)
lemma Sat.of_mem : ↑g∈S→ Sat S g 1
lemma mem_subring_matrix_iff {x}:x∈S.matrix↔∀ i j : ι,x i j∈S
-- ... (+44 more declarations in src/Lib/Weil/Construction/ThetaFunctional.lean)
```

### `Lib.Weil.DualPair.DatumLevel`
- **Imports (2):** `Lib.General.LinearAlgebra.BlockMatrices`, `Lib.Weil.DualPair.PairReal`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_level_pairWeil {E n n' s s'} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype n'] {S:Space E n s} {T:Space E n' s'} a b {f} (hf:f∈(S.hom T).finitePart) : ∃ K K':OpenSubgroup _,∀ᵉ (k∈K) (k'∈K'),pairWeil S T a b ((1,k),1,k') f=f
```

### `Lib.Weil.DualPair.Flip`
- **Imports (1):** `Lib.Weil.DualPair.PairSumNegation`
- **Declarations:** `4` theorems/lemmas, `4` definitions/structures
```lean
noncomputable def flipIdele (c:(Ô E)ˣ) (t:ℤˣ):(𝔸 E)ˣ
noncomputable def flipCoords:Std E (.id ℂ) (homSigns t s) (homSigns s t')
noncomputable def flipSpace:Space E _ (-t)
noncomputable def flipPoly t s
lemma flipCoords_apply x:(flipCoords (s:=s) hc ht).φ x=matToVec ((flipIdele c 1).1•(stdForm E s*(vecToMat x)ᴴ * stdForm E t))
lemma flipCoords_map_omega {V'} g h f:(flipCoords hc rfl).map ((V.hom W).ω (onHom (g,h)) f)=pairChar (upsilonU1^card n) (upsilonU1^card a) (h,g)•(W.hom V').ω (onHom (h, .neg g)) ((flipCoords hc rfl).map f)
lemma exists_pairTheta_flip V' (l:G E t') (hl:V'.x.1*l.mat=star (flipIdele c 1).1•V.x) b:∃ z, ‖z‖ = 1∧∀ a' f g h g',g'.mat=l.mat*g.mat→ pairTheta W V' (b⁻¹*upsilonU1^card n) (a'⁻¹*upsilonU1^card a) ((flipCoords hc ht).map f) (h,g')=z*pairTheta V W a' b f (g,h)
lemma realMap_flipCoords_polyVector P:(flipCoords (s:=s) hc ht).realMap (polyVector _ P) = polyVector _ (flipPoly t' s P)
```

### `Lib.Weil.DualPair.FourierCoefficient`
- **Imports (2):** `Lib.SiegelWeil.SingularForms.AdaptedHom`, `Lib.Weil.DualPair.ModularDataDecay`
- **Declarations:** `9` theorems/lemmas, `4` definitions/structures
```lean
noncomputable def vacuumFactor
noncomputable def Space.Splitting.IsAdapted.mixedModel : MixedModel (realSigns E s) (realSigns E s₀) (InfinitePlace E×p)
noncomputable def thetaTerm
abbrev HasIntegrableTerms (y:_→ ℂ := fun _↦1)
lemma scaleIdele_ne_zero v:(scaleIdele E).1.1 v≠0
lemma eq_of_integrated_zeroTerm_eq {v u} (e:∀ f,V₀.integrated v (D.zeroTerm (V.projReal f))=V₀.integrated u (D.zeroTerm (V.projReal f))) : v=u
lemma zeroTerm_integrated:∀ v f,D.zeroTerm (V.integrated v f) = V₀.integrated (h.mixedModel.slice 0 v) (D.zeroTerm (V.projReal f))
lemma mixedTerm_integrated x v f:D.mixedTerm (t⁻¹.1ᴴ *ᵥ x) (V.integrated v f)=V₀.integrated (h.mixedModel.slice (realCoord x) v) (D.mixedTerm (t⁻¹.1ᴴ *ᵥ (0,x · |>.2)) (V.projReal f))
-- ... (+5 more declarations in src/Lib/Weil/DualPair/FourierCoefficient.lean)
```

### `Lib.Weil.DualPair.Kronecker`
- **Imports (1):** `Lib.General.LinearAlgebra.ExtendColumns`
- **Declarations:** `1` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def kroneckerGL [CommSemiring R] (x:GL m R) (y:GL n R) : GL (m×n) R
noncomputable def U.kron [CommRing R] [StarRing R] {S K:Matrix n n R} {T:Matrix m m R} {J} (hS:S*K=1) (h:J=T⊗ₖ Kᵀ):U S×U T→* U J
lemma map_kronecker {a b c d R S} [Ring R] [Ring S] (f:R→+* S) (A:Matrix a b R) (B:Matrix c d R):(A⊗ₖ B).map f=A.map f⊗ₖ B.map f
```

### `Lib.Weil.DualPair.ModularDataDecay`
- **Imports (1):** `Lib.Weil.DualPair.PairReal`
- **Declarations:** `27` theorems/lemmas, `7` definitions/structures
```lean
def Space.lift φ (y:_→ ℂ) h
structure Space.ModerateWeight
abbrev swap:ThetaKernel X T S
def liftBilin:X→ₗ[ℂ] S.rapidFunctions.1→ₗ[ℂ] G E t→ ℂ
lemma lift_mul_right h k:lift K φ y (h*k)=lift K (K.ω (1,k) φ) y h
lemma theta_rat_mul {h}:∀ γ∈S.Γ,∀ g,K.θ (K.ω (γ * g,h) φ)=K.θ (K.ω (g,h) φ)
lemma isAutomorphic (L:OpenSubgroup _) (a:∀ k∈L,K.ω ((1,k),1) φ = φ) h:S.IsAutomorphic (K.θ <| K.ω ⟨·,h⟩ φ)
lemma moderate_growth:∃ C A,∀ g h φ, ‖K.θ (K.ω (g,h) φ)‖≤ C * ‖φ‖ * (S.height g*T.height h)^A
-- ... (+26 more declarations in src/Lib/Weil/DualPair/ModularDataDecay.lean)
```

### `Lib.Weil.DualPair.PairReal`
- **Imports (2):** `Lib.Adelic.CuspForms.Petersson`, `Lib.Weil.DualPair.PairSplitting`
- **Declarations:** `7` theorems/lemmas, `4` definitions/structures
```lean
abbrev PairFock
def pairHomInf
def realPairWeil
abbrev pairThetaKer:ThetaKernel (𝒮 (S.hom T)) S T
lemma continuous_realPairWeil:Continuous fun q:_×PairFock E s s'↦ realPairWeil γ γ' q.1 q.2
lemma det_eq_prod_principalMinor {u:USign s} (h : ↑u∈blockDiagAlg s):u.1.1.det=∏ σ, principalMinor u (s · = σ)
lemma realPairWeil_polyVector (hx:∀ w,↑(x w)∈blockDiagAlg s) (hy:∀ w,↑(y w)∈blockDiagAlg s') P:realPairWeil γ γ' (x,y) (polyVector _ P)=(∏ w,∏ σ∈{1, -1},principalMinor (y w) (s' · = σ)^(γ w - Nat.card {i // s i = -σ})*principalMinor (x w) (s · = σ)^(Nat.card {i // s' i = -σ} - γ' w))•polyVector _ (aeval (fun c↦∑ i,∑ j,ite (s' c.2.1=s c...
lemma pairWeil_integrated [HasWeight a γ ψ] [HasWeight b γ' ψ'] x y v f:pairWeil S T a b ((x,1),y,1) (integrated _ v f) = integrated _ (realPairWeil γ γ' (x,y) v) f
-- ... (+3 more declarations in src/Lib/Weil/DualPair/PairReal.lean)
```

### `Lib.Weil.DualPair.PairSplitting`
- **Imports (3):** `Lib.Adelic.Landherr.WeakApprox`, `Lib.Weil.Fock.OscillatorPair`, `Lib.Weil.MixedModel.AdaptedSplitting`
- **Declarations:** `50` theorems/lemmas, `4` definitions/structures
```lean
noncomputable def Space.dualFrame:GL n (𝔸 E)
noncomputable def homSource : (V.hom T).Splitting (V₀.hom T) (n'×p)
noncomputable def homTarget:(T.hom V).Splitting (T.hom V₀) (p×n')
noncomputable def sourceTerm x
lemma Space.theta_omega_ratEmbed_of_mul_k [WeilData E] (γ : U V.J) (D:V.Splitting (stdSpace E Empty) p) (a:GL p E) (h : γ.1.1*D.k=D.k*a.1) f:V.θ (V.ω (V.ratEmbed γ) f)=V.θ f
lemma Space.theta_omega_ratEmbed [WeilData E] (γ : U V.J) f : V.θ (V.ω (V.ratEmbed γ) f)=V.θ f
lemma Space.hom_point_inv_mul_kronecker {m m'} (A:Matrix n' m' E) (B:Matrix m n₁ E):(V'.hom T).x⁻¹.1*(A⊗ₖ Bᵀ).map toAdele = (T.x⁻¹.1*A.map toAdele)⊗ₖ (B.map toAdele*V'.x.1)ᵀ
lemma vecToMat_matToVec x : @vecToMat m m' R (matToVec x)=x
-- ... (+46 more declarations in src/Lib/Weil/DualPair/PairSplitting.lean)
```

### `Lib.Weil.DualPair.PairSumNegation`
- **Imports (1):** `Lib.Weil.DualPair.PairSplitting`
- **Declarations:** `30` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def scalarFin (n:Type) [Fintype n]:unitary (𝔸f E)→* Gf E n
noncomputable def negSource:Std E conj (homSigns s s') (homSigns (-s) s')
lemma onHom_snd_inv_mulVec x:(onHom p).2⁻¹.1.1 *ᵥ x=matToVec (p.2.2⁻¹.1.1*vecToMat x*p.1.2.1.1)
lemma G.onHom_atPlace:((onHom p).2.atPlace w).1=(p.2.2.atPlace w).1⊗ₖ (p.1.2⁻¹.atPlace w).1ᵀ
lemma G.onHom_mem_supportedOn:p.1.2∈supportedOn n A→ p.2.2∈supportedOn _ A→ (onHom p).2∈supportedOn _ A
lemma G.onHom_atPlace_mem:p.1.2.atPlace w∈Kw ..→ p.2.2.atPlace w∈Kw ..→ (onHom p).2.atPlace w∈Kw ..
lemma commute_scalarFin {ν}:Commute (scalarFin n ν) g
lemma G.det_of_supportedOn (hA:A.IsConjDisjoint) {g} (hg:g∈supportedOn n A):detFin s g = divStar (detOn A g.1)
-- ... (+24 more declarations in src/Lib/Weil/DualPair/PairSumNegation.lean)
```

### `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Imports (3):** `Lib.ClassField.HeckeCharacter.LocalCharacters`, `Lib.Weil.DualPair.FourierCoefficient`, `Lib.Weil.DualPair.PairSumNegation`
- **Declarations:** `21` theorems/lemmas, `11` definitions/structures
```lean
def Modulus.reductionK₀ {E:Type} [Field E] [NumberField E] [IsCMField E] {n:_} [Fintype n] (𝔪 : Modulus E)
abbrev modKernelI Ψ P g h
def vacuumDatum Ψ
abbrev renameRowsCols {ι a b c d} (e:a→ c) (f:b→ d)
lemma Modulus.factor_reductionK₀ {𝔪 𝔫 h} {k:Kf E n} : (reductionK₀ 𝔫 k).1.map (factor h)=(reductionK₀ 𝔪 k).1
lemma modKernelBilin_apply g h Ψ P:modKernelBilin S T a b 𝔪 g h Ψ P=modKernel S T a b 𝔪 Ψ P g h
lemma modKernel_twist μ μ' Ψ P g h:modKernel S T (a * μ) (b * μ') 𝔪 Ψ P g h = μ.1 h.det / μ'.1 g.det*modKernel S T a b 𝔪 Ψ P g h
lemma pairWeil_modDatum_Kf k k' Ψ v:pairWeil S T a b ((1,k.1),1,k'.1) (modDatum S T 𝔪 Ψ v)=(a.1 (detFin s' k'.1)*(b.1 (detFin s k.1))⁻¹).1•modDatum S T 𝔪 (Ψ <| (𝔪.reductionK₀ k')⁻¹.1 * · * (𝔪.reductionK₀ k).1) v
-- ... (+24 more declarations in src/Lib/Weil/DualPair/ThetaIntegralLaws.lean)
```

### `Lib.Weil.DualPair.TwoEdgesOnePair`
- **Imports (2):** `Lib.Weil.DualPair.Flip`, `Lib.Weil.Periods.BesselIntegral`
- **Declarations:** `20` theorems/lemmas, `5` definitions/structures
```lean
noncomputable abbrev flipSum (V:Space E ι ε) (V'':Space E _ ε'')
noncomputable def arrowProduct
noncomputable def tripleWeil
noncomputable def arrowTensor
lemma x_inv_mulVec_matToVec {E ι ι'} [Field E] [CMType E] [Fintype ι] [Fintype ι'] {ε ε'} {V:Space E ι ε} {V':Space E ι' ε'} w:(V.hom V').x⁻¹.1.mulVec (matToVec w)=V.homAtPoint V' w
lemma ratCoordMatrix_onHom:(U.hom V₀).ratCoordMatrix (.onHom (g,g₀)) = V₀.ratCoordMatrix g₀⊗ₖ (U.ratCoordMatrix g⁻¹)ᵀ
lemma pairWeil_homHeisOp [WeilData E] a b w f:pairWeil U _ a b (g,g₀) (homHeisOp w f)=homHeisOp (V₀.ratCoordMatrix g₀*w*U.ratCoordMatrix g⁻¹) (pairWeil U V₀ a b (g,g₀) f)
lemma det_ratCoordMatrix g:(U.ratCoordMatrix g).det=g.det
-- ... (+17 more declarations in src/Lib/Weil/DualPair/TwoEdgesOnePair.lean)
```

### `Lib.Weil.Fock.EntireTheta`
- **Imports (2):** `Lib.Weil.Construction.DataProduct`, `Lib.Weil.Construction.Projections`
- **Declarations:** `6` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def Space.entireTheta (f : 𝒮 V) y
lemma dataInner_integrated:V.dataInner (V.integrated v f) (V.integrated w f')=realInner v w*V.dataInner (V.projReal f) (V.projReal f')
lemma theta_integrated:V.θ (V.integrated v f)=∫ y,v y*f (realVec y) ∂realMeasure _
lemma Space.continuous_realVec:Continuous (realVec:_→ n→ 𝔸 E)
lemma Space.eq_zero_of_realVec (h:∀ y,f (realVec y)=0):f=0
lemma Space.entireTheta_eq_integral (hs:s=1) (h:V.projReal f=f) y:entireTheta f y=∫ w, (∑ p,y p*conj (w p)).exp*(realVac w*f (realVec w)) ∂realMeasure _
lemma Space.differentiable_entireTheta (hs:s=1) (h:V.projReal f=f):Differentiable ℂ (entireTheta f)
```

### `Lib.Weil.Fock.FockHarmonicCoeff`
- **Imports (4):** `Lib.DiscreteSeries.CuspKernel.CircleMean`, `Lib.DiscreteSeries.Theta.OscillatorDefs`, `Lib.GLn.SchurModule.Nabla`, `Lib.Weil.Fock.MixedFockModel`
- **Declarations:** `8` theorems/lemmas, `2` definitions/structures
```lean
noncomputable abbrev fockMatrixCoeff
noncomputable def complexLinearPart
lemma exists_enorm_le_mul_weightedNorm_of_sub N:∃ C:NNReal,∀ t (ℓ : @fockSpace ι _ ε→L[ℂ] ℂ) {v},0≤ t→ (t < 1→ ∀ v B,(∀ y, ‖y‖≤ t→ ‖ℓ v - ℓ (realHeisOp y v)‖≤ B)→ ‖ℓ v‖≤ B)→ ‖ℓ v‖ₑ≤ .ofReal (C * ‖ℓ‖ * t^N)*weightedNorm N v
lemma realWeil_vacVector_zero:realWeil u vacVector 0=(principalMinor u (ε · = -1))⁻¹
lemma fockMatrixCoeff_raiseOp_lowerOp j:fockMatrixCoeff u Q (raiseOp ε j P)=∑ i,u.1 i j * ε i*fockMatrixCoeff u (lowerOp ε i Q) P∧ε j*fockMatrixCoeff u Q (lowerOp ε j P)=∑ i,conj (u.1 i j)*fockMatrixCoeff u (raiseOp ε i Q) P
lemma realInner_X_mul i:realInner (polyVector ε (X i*P)) Q=realInner (polyVector ε P) (pderiv i Q)
lemma realInner_polyVector {ι} [Fintype ι] {ε : ι→ ℤˣ} (P:MvPolynomial ι ℂ) : ∀ Q,realInner P (polyVector ε Q)=fockPairing ℂ (map conj P) Q
lemma denseRange_polyVector:DenseRange (polyVector ε)
-- ... (+2 more declarations in src/Lib/Weil/Fock/FockHarmonicCoeff.lean)
```

### `Lib.Weil.Fock.FockTensor`
- **Imports (4):** `Lib.DiscreteSeries.Haar.UnitaryNorm`, `Lib.General.Analysis.HolomorphicIntegral`, `Lib.General.Measure.HaarModulus`, `Lib.Weil.Construction.SubmoduleNormedSpace`
- **Declarations:** `76` theorems/lemmas, `31` definitions/structures
```lean
def IsVacuum.modelSubmodule : Submodule ℂ (W → ℂ)
def IsVacuum.Model
def IsVacuum.toL1 : he.Model →ₗ[ℂ] W →₁[μ] ℂ
def heisRep : H.Rep (Model H)
lemma IsVacuum.integrable_mul_kernel x {f} : Integrable f μ → Integrable (fun y ↦ f y * (H.β y x * e (x - y))) μ
lemma add_apply : (v + w) x = v x + w x
lemma smul_apply c : (c • v) x = c * v x
lemma zero_apply : (0 : Model H) x = 0
-- ... (+99 more declarations in src/Lib/Weil/Fock/FockTensor.lean)
```

### `Lib.Weil.Fock.MixedFockModel`
- **Imports (1):** `Lib.Weil.Fock.FockTensor`
- **Declarations:** `16` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def weightedNorm
def IsRapidDatum
structure MixedModel (ε' : ι'→ _) (ε : ι→ _) (p) [Fintype p]
lemma weightedNorm_zero:weightedNorm 0 v = ‖v‖ₑ
lemma weightedNorm_smul:weightedNorm N (c•v') = ‖c‖ₑ * weightedNorm N v'
lemma weightedNorm_eq:weightedNorm N v=∫⁻ y, .ofReal ((1 + ‖y‖)^N * ‖v y‖) ∂realMeasure ι
lemma weightedNorm_realHeisOp_le y:weightedNorm N (realHeisOp y v)≤ (1 + ‖y‖ₑ)^N*weightedNorm N v
lemma norm_le_weightedNorm {S} {ℓ : _→L[ℂ] ℂ} (h:∀ z, ‖ℓ (realHeisOp z vacVector)‖ / (1 + ‖z‖)^N≤ S) : ‖ℓ v‖ₑ≤ .ofReal S*weightedNorm N v
-- ... (+11 more declarations in src/Lib/Weil/Fock/MixedFockModel.lean)
```

### `Lib.Weil.Fock.OscillatorPair`
- **Imports (3):** `Lib.DiscreteSeries.Rigidity.AnalyticVectors`, `Lib.Weil.DualPair.Kronecker`, `Lib.Weil.Fock.FockHarmonicCoeff`
- **Declarations:** `7` theorems/lemmas, `4` definitions/structures
```lean
def pairHom:USign ε'×USign ε→* USign (pairSign 1 ε ε')
def detTwist
structure OscillatorRep
structure OscillatorPair π' extends OscillatorRep T π
lemma hasDerivAt_realWeil {ι : Type} [Fintype ι] {ε : ι→ _} {γ : ℝ→ _} {Y} (h0 : γ 0=1) (h:HasDerivAt (γ · |>.1.1) Y 0) P:HasDerivAt (fun t↦realWeil (γ t) (polyVector ε P)) (weilDeriv ε Y P) 0
lemma norm_pairHom_le g h : ‖(pairHom ε ε' (g,h)).1.1‖≤ ‖g.1.1‖ * ‖h.1.1‖
lemma isUnitaryRep_detTwist {a} (hn:∀ {g}, ‖(f g).1.1‖≤ a * ‖g.1.1‖) (hf:Continuous f:=by rw [continuous_U_iff_matrix];fun_prop [kroneckerMap]):IsUnitaryRep (Fintype.card C) (detTwist f γ) realInner
lemma isDerivedAction_detTwist {ρ} F (c:ℤˣ) (hρ : ρ.ρ = weilDeriv ε'∘ₗ F+(γ : ℂ)•(traceLinearMap ..).smulRight 1) (h:∀ Y,f (expU Y)=c•F (NormedSpace.exp (c•Y.1))):IsDerivedAction (detTwist f γ) (polyVector ε') ρ
-- ... (+3 more declarations in src/Lib/Weil/Fock/OscillatorPair.lean)
```

### `Lib.Weil.Fock.ReproducingFormula`
- **Imports (2):** `Lib.Cohomology.Etale.TestRings`, `Lib.GaloisRep.EvenRank.ThetaLift`
- **Declarations:** `6` theorems/lemmas, `0` definitions/structures
```lean
lemma linSubst_letterMinor {i} {c:p→ n} {κ} (hi:∀ a,s' (i a) = κ) (hc:c.Injective) (h:∀ k,s k = κ↔k∈range c) (u:GInf E s) τ : linSubst (complexLinearPart (pairHomInf (s':=s') (u⁻¹,1))) (letterMinor τ i c)=principalMinor (u τ) (s · = κ)•letterMinor τ i c
lemma realInner_realPairWeil_eq_holMinorsPi (s:n→ _) (s':n'→ _) P (hP:P∈supported ℂ {p | realSigns E (homSigns s s') p=1}) {ν c:_→ ℕ} γ e (h:∀ u:GInf E s,linSubst (complexLinearPart (pairHomInf (s':=s') (u⁻¹,1))) P=(∏ w,principalMinor (u w) (s · = 1) ^ ν w*principalMinor (u w) (s · = -1)^c w)•P) u:let v w i
lemma prod_letterMinor_mem_holomorphicData {O} (ho : @IsPosFirstOrder (p⊕q) (1⊕ᵥ -1) O) (i:p ↪ n') d γ : let Q
lemma realPairWeil_mem_span_pairedDetProd i {Y:Matrix n' n' E} (hY:IsUnit Y) d γ y:realPairWeil (s:=1⊕ᵥ -1) (s':=1) γ 0 (1,y) (polyVector _ (∏ w,∏ _:Fin d,letterMinor w i (@inl p q)))∈span ℂ (.range fun I:_→ Fin d→ _↦polyVector _ (pairedDetProd (X ⟨·,·,inl ·⟩) fun w k↦(Y.map (Φ w)).submatrix (I w k) id))
lemma letterPoly_highestVector_holomorphic {o} {l:n→ ℤ} (hl:∀ a b,s a=s b→ O a < O b→ l a < l b) (hi:(-l).Injective) (hO:∀ a,o a = #{b | s b=s a∧s a*l a < s a*l b}) c {κ γ w} (hκ : ∀ τ i,card {a // s a=c} < i→ κ τ i=0):let Q
lemma reproducing_formula_modKernel [WeilData E] {𝔪 N} [Fact (N≠0)] (hN : 𝔪.ideal = .span {N}) (h𝔪 : Nonempty 𝔪.places) (S:Space E n s) {c b γ' γ u} (hc:c.HasWeight γ' 1) (hb:b.HasWeight γ 1) (hd:∀ w,IsKDominant s O (u w)) (hi:Integrable (holMinorsPi s u)) (hn:2*card n < card n') (e:n ↪ n') {Q₀} (hQ:Q₀≠0∧polyVector _ Q₀∈holomorphicData...
```

### `Lib.Weil.GaussSum.LocalHomUnit`
- **Imports (1):** `Lib.General.LinearAlgebra.AdelicRingDefs`
- **Declarations:** `14` theorems/lemmas, `8` definitions/structures
```lean
noncomputable def matrixFourier (f:Matrix N a R→ ℂ) (ρ : Matrix a N R)
def IsPrimitiveMulChar (χ : MulChar R ℂ)
def compUpTo {M:ℕ→ _} [∀ j,AddCommGroup (M j)] [∀ j,Module R (M j)] (L:∀ j,M j→ₗ[R] M (j+1)):∀ j,M 0→ₗ[R] M j | 0 => .id | j+1 => L j∘ₗ compUpTo L j omit [Fintype R] hψ
def TensorChain:ℕ→ ModuleCat ℂ | 0 => .of ℂ ℂ | j+1 => .of ℂ (S j⊗[ℂ] TensorChain j)
lemma exists_primitive_residue_addChar {R F} [CommRing R] [CommRing F] {O:Subring F} {π : O→+* R} {g} {ψ : AddChar F ℂ} (h:Surjective π∧∀ x, π x=0↔g*x.1∈O) (hψ : ∀ t,(∀ s∈O, ψ (t*s)=1)↔t∈O):∃ φ : AddChar R ℂ, φ.IsPrimitive∧∀ x, φ (π x) = ψ (g*x)
lemma sum_addChar_dotProduct (z:a→ R):∑ x, ψ (z ⬝ᵥ x)=ite (z=0) (Fintype.card (a→ R)) 0
lemma sum_addChar_trace_mul (ρ : Matrix a N R):∑ v:Matrix N a R, ψ (ρ * v).trace=ite (ρ = 0) (Fintype.card (Matrix N a R)) 0
lemma matrixFourier_matrixFourier y:matrixFourier ψ (matrixFourier ψ f) y=f (-y)*Fintype.card (Matrix a N R)
-- ... (+14 more declarations in src/Lib/Weil/GaussSum/LocalHomUnit.lean)
```

### `Lib.Weil.Lift.Edge`
- **Imports (3):** `Lib.Adelic.CuspForms.ReproducingKernel`, `Lib.DiscreteSeries.Theta.LocalThetaCorrespondence`, `Lib.Weil.DualPair.FourierCoefficient`
- **Declarations:** `4` theorems/lemmas, `5` definitions/structures
```lean
structure IsHalfEdge
structure IsEdge extends IsHalfEdge Ω e e' Φ
abbrev negIf {α} [Neg α] d (l : α)
def ParamsCorrespond s t
lemma integral_piTensor_eq_integratedRep {A} (hu : ∀ w,IsUnitaryRep A (π w) realInner) (k : _→ _→ ℂ) (a : ∀ w,Continuous (k w)) (hk : ∀ w,Integrable fun g↦k w g * ‖g.1.1‖ ^ A) (v : _→ fockSpace η) {X} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] (T : _→L[ℂ] X) : let F (x : GInf E s)
lemma isHalfEdge_of_oscillatorPair {T:_→ _} (hp:∀ w,OscillatorPair (T w) (π w) (π' w)) (hΦ : ∀ w,IsJointHarmonic (T w) (l w) (l' w) (Φ w)) (hΩ : ∀ v,(∀ x, Ω (x,1) (piTensor v)=piTensor fun w↦π w (x w) (v w))∧∀ y, Ω (1,y) (piTensor v)=piTensor fun w↦π' w (y w) (v w)):IsHalfEdge Ω (typeKernel (-l) s) (typeKernel l' t) (piTensor (polyVect...
lemma isEdge_of_isJointHarmonic (hΦ : ∀ w,IsJointHarmonic (.std t s (γ w) (-γ' w)) (l' w) (-l w) (Φ w)):IsEdge (realPairWeil γ γ') (typeKernel l s) (typeKernel l' t) ↑(∏ w,rename (w,·) (Φ w))
lemma ParamsCorrespond.isEdge_jointHarmonic (h:ParamsCorrespond γ γ' l l' s t):IsEdge (realPairWeil γ γ') (typeKernel l s) (typeKernel l' t) (jointHarmonic γ γ' l l' s t)
-- ... (+1 more declarations in src/Lib/Weil/Lift/Edge.lean)
```

### `Lib.Weil.Lift.Staircase`
- **Imports (2):** `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.Weil.Lift.Edge`
- **Declarations:** `15` theorems/lemmas, `6` definitions/structures
```lean
def traceChar [WeilData E] {𝔪 : Modulus E} (u:Matrix n _ 𝔪.ResRing) (y:Matrix n' n 𝔪.ResRing)
def holomorphicData:Set (PairFock E s s')
def IsAdelicHol
def rapidOfLevel
lemma prod_mem_holomorphicData (ho:IsPosFirstOrder s o) {P l' ν : _→ _} {l:_→ HCParam s} (hl:∀ w a b,s a=s b→ o a < o b→ l w a < l w b) (h:∀ w,(std (R:=n') 1 s (γ w) (-e w)).IsJointHighest (l' w) (-l w) (P w) (ν w) (u w)) {Q} (q:Q=∏ w,(P w).rename (w,·)):Q≠0∧polyVector _ Q∈holomorphicData s 1 o u γ e
lemma mem_holomorphicData_of_highestVector {κ e' l ξ} (f:_→ₗ[ℂ] _) (hl:∀ w,(l w).Injective) (law:∀ y ξ,realPairWeil γ e (1,y) (f (star ξ))=f (star (conjWeylRep (n:=n') κ e' y ξ))) (h:f (highestVector κ l)∈holomorphicData s 1 o u γ e):f ξ∈holomorphicData s 1 o u γ e
lemma isAdelicHol_pairTheta {s':n'→ _} [WeilData E] {S T a b φ ψ v f k} [AutChar.HasWeight a γ φ] (h:v∈holomorphicData s s' o u γ e) [AutChar.HasWeight b e ψ]:IsAdelicHol o u (pairTheta S T a b (integrated _ v f) ⟨·,k⟩)
lemma star_mem_rapidOfLevel (h : F∈rapidOfLevel V a) : star F∈rapidOfLevel V a
-- ... (+13 more declarations in src/Lib/Weil/Lift/Staircase.lean)
```

### `Lib.Weil.MixedModel.AdaptedSplitting`
- **Imports (2):** `Lib.Adelic.Landherr.Landherr`, `Lib.Weil.MixedModel.NameWeilAction`
- **Declarations:** `82` theorems/lemmas, `28` definitions/structures
```lean
abbrev hypSigns p:p⊕p→ ℤˣ
noncomputable def hypSpace : Space E _ (hypSigns p)
def IsOrthoIntegral {E:Type _} [Field E] [NumberField E] {n m:Type _} [Fintype m] (M:Matrix m n _)
structure Space.Splitting p [Fintype p]
lemma signs_comp_refl {m} {t:m→ ℤˣ}:t∘Equiv.refl m=t
lemma isOrthoIntegral_hypSpace:IsOrthoIntegral (hypSpace E p).x.1∧IsOrthoIntegral (hypSpace E p).x⁻¹.1
lemma IsOrthoIntegral.of_stdForm s : IsOrthoIntegral (n:=n) (stdForm E s)
lemma IsOrthoIntegral.one:IsOrthoIntegral (1:Matrix n n (𝔸 E))
-- ... (+102 more declarations in src/Lib/Weil/MixedModel/AdaptedSplitting.lean)
```

### `Lib.Weil.MixedModel.AdelicSum`
- **Imports (2):** `Lib.Weil.Construction.FiniteVacuum`, `Lib.Weil.Fock.FockTensor`
- **Declarations:** `20` theorems/lemmas, `10` definitions/structures
```lean
def integralBox
def boxIndicator x
class IsSchwartzBruhat (Ψ : (n→ 𝔸f E)→ ℂ)
def detOn:GL n (𝔸f E)→* (𝔸 E)ˣ
lemma boxIndicator_apply x:boxIndicator n S x=ite (x∈integralBox n S) 1 0
lemma mem_integralBox {x}:x∈integralBox n S↔∀ i,idem S*x i∈Ô E
lemma isOpen_integralBox:(integralBox n S).IsOpen
lemma detOn_apply w:(detOn S g.1).1.2 w=ite (w∈S) (g.atPlace w).1.det 1
-- ... (+22 more declarations in src/Lib/Weil/MixedModel/AdelicSum.lean)
```

### `Lib.Weil.MixedModel.EquivariantCoefficients`
- **Imports (2):** `Lib.SiegelWeil.StrongApproximation.EqualRankConstant`, `Lib.Weil.DualPair.ThetaIntegralLaws`
- **Declarations:** `10` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def coneIntegrand β (σ : ℝ) v (p:maxCompact E t'×(_→ ℂ)ˣ)
noncomputable def ReadsAt.ψ (h:ReadsAt S π)
noncomputable def adaptedFrame (h:ReadsAt S π) (A:W'.Splitting W r') [k:IsBaseAdapted A]:IntegralFrame F n' n r'
lemma integrable_coneIntegrand β {σ} (h:1≤ σ) {v} (hv:IsRapidDatum v):let F
lemma ReadsAt.psi_apply (h : ReadsAt S π) z : h.ψ (π z)=psi₀ E (idem S*z)
lemma ReadsAt.hasIntegralConductor_psi (h:ReadsAt S π):HasIntegralConductor h.ψ
lemma mixedTerm_localDatum [Fintype p] (h:ReadsAt S π) {D:(W'.hom V').Splitting _ p} {u} (hu:D.IsAdapted 1 u) {Φ U} (k : Φ∈schwartzBruhat U) x v {Ψ} (f:_→ _→ _) (H:∀ y z, Φ (vecToMat ((D.frameAt 1 u).map (π ·.2) *ᵥ ((π ·.2)∘x⊕ᵥ z⊕ᵥ matToVec y)))=(∏ i,ite (z i∈O) (f i (z i)) 0) * Ψ y):D.mixedTerm (u⁻¹.1ᴴ *ᵥ WeilData.scaleIdele E•x) (loc...
lemma ReadsAt.sourceTerm_localDatum {E} [Field E] [CMType E] [WeilData E] {n a b m} [Fintype n] [Fintype a] [Fintype b] [Fintype m] {s t r} {X:Space E m r} {W₁:Space E n s} (D:X.Splitting W₁ b) (V:Space E a t) {F} [SemilocalField F] {S} {π : 𝔸f E→+* F} (h:ReadsAt S π) [IsBaseAdapted D] {G Φ U} (k : Φ∈schwartzBruhat U) x v:let y
-- ... (+5 more declarations in src/Lib/Weil/MixedModel/EquivariantCoefficients.lean)
```

### `Lib.Weil.MixedModel.NameModulus`
- **Imports (2):** `Lib.General.Algebra.LatticeComplement`, `Lib.Weil.Construction.Projections`
- **Declarations:** `28` theorems/lemmas, `11` definitions/structures
```lean
def heisenbergComb S
def name S
structure Modulus E [Field E] [NumberField E] [IsCMField E]
abbrev ResRing
lemma integrated_name v f:V.integrated v (V.name S Ψ f)=V.name S Ψ (V.integrated v f)
lemma name_projOn f:V.name S Ψ (V.projOn S f)=V.name S Ψ f
lemma smul_name (c:ℂ) f:c•V.name S Ψ f=V.name S (c•Ψ) f
lemma projOn_name_vacElem {T} (hT:Disjoint S.conjClosure T):V.projOn T (V.name S Ψ V.vacElem)=V.name S Ψ V.vacElem
-- ... (+31 more declarations in src/Lib/Weil/MixedModel/NameModulus.lean)
```

### `Lib.Weil.MixedModel.NameWeilAction`
- **Imports (2):** `Lib.Weil.Fock.EntireTheta`, `Lib.Weil.MixedModel.NameModulus`
- **Declarations:** `24` theorems/lemmas, `5` definitions/structures
```lean
noncomputable def finitePart (V:Space E n s)
structure Std (σ : ℂ→+* ℂ) s₁ s
def Std.map : 𝒮 V₁→SL[σ] 𝒮 V
def Std.realMap
lemma vacElem_mem_finitePart:V.vacElem∈V.finitePart
lemma finHeisOp_mem_finitePart:f∈V.finitePart→ V.finHeisOp x f∈V.finitePart
lemma rho_finVec_mem_finitePart:f∈V.finitePart→ V.ϱ (finVec x) f∈V.finitePart
lemma projReal_of_mem_finitePart:f∈V.finitePart→ V.projReal f = f
-- ... (+21 more declarations in src/Lib/Weil/MixedModel/NameWeilAction.lean)
```

### `Lib.Weil.MixedModel.RapidSections`
- **Imports (2):** `Lib.General.LinearAlgebra.SmoothMatrices`, `Lib.Weil.Fock.MixedFockModel`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma MixedModel.exists_section {ι ι'} [Fintype ι] [Fintype ι'] {ε : ι→ _} {ε' : ι'→ _} {p:Type} [Fintype p] (h:MixedModel ε' ε p) {τ : _→ ℂ} (hτ : ContDiff ℝ ∞ τ) (hc:HasCompactSupport τ) {u:_→ _} (hu:ContDiff ℝ ∞ fun x↦(u x).1.1) {ξ} (hξ : IsRapidDatum ξ):∃ Φ,IsRapidDatum Φ∧∀ x,h.slice x Φ = τ x•realWeil (u x) ξ
```

### `Lib.Weil.Periods.BesselIntegral`
- **Imports (2):** `Lib.Weil.CompactLift.BranchingPeriod`, `Lib.Weil.Periods.DegreeOfT`
- **Declarations:** `5` theorems/lemmas, `6` definitions/structures
```lean
def Space.homAtPoint (V:Space E ι ε) (V':Space E _ ε')
abbrev Space.homBicharacter
abbrev Space.twistedPairWeil
abbrev Space.homHeisOp
lemma Space.homBicharacter_eq:V.homBicharacter V' x y=stdAddChar E (toAdele (A.j / 2)*(V.formAdjoint V' y*x).trace)
lemma Space.finCoord_homAtPoint:finCoord (V.homAtPoint V' x)=matToVec (A.α⁻¹.1•(V'.xFin⁻¹.1*x.map Prod.snd*V.xFin.1))
lemma isCocompact_ratBessel:(Y.ratBessel.subgroupOf Y.besselGroup).Cocpt
lemma exists_eichlerMap x y k (h:∀ p,Y.gradeOf p≤ 0 ⊔ k→ x p=0:=by grind) (h':∀ q,Y.gradeOf q≠-k→ y q=0:=by grind):let J
-- ... (+3 more declarations in src/Lib/Weil/Periods/BesselIntegral.lean)
```

### `Lib.Weil.Periods.DegreeOfT`
- **Imports (1):** `Lib.Weil.Periods.FiniteBesselGroup`
- **Declarations:** `3` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def ideleLogVal {E} [Field E] [NumberField E] (x:(𝔸f E)ˣ) w
lemma Grading.hasDegreeGe_neg_one_stringMap:HasDegreeGe Y'.gradeOf Y.gradeOf (-1) (Y.stringMap Y')
lemma Grading.hasDegreeGe_zero_mul_stringMap_mul_sub {g δ}:g∈Y.besselGroup→ δ∈Y'.besselGroup→ HasDegreeGe Y'.gradeOf Y.gradeOf 0 (V'.ratCoordMatrix δ * (Y.stringMap Y'*V.ratCoordMatrix g) - Y.stringMap Y')
lemma Grading.formAdjoint_stringMap_mul_stringMap:V.formAdjoint V' (Y.stringMap Y')*Y.stringMap Y'=Y.shift∧(Y'.c=Y.c→ Y.stringMap Y'*V.formAdjoint V' (Y.stringMap Y')=Y'.shift)
```

### `Lib.Weil.Periods.FiniteBesselGroup`
- **Imports (2):** `Lib.Adelic.Unitary.SpaceBasic`, `Lib.General.NumberTheory.UpsilonValues`
- **Declarations:** `32` theorems/lemmas, `21` definitions/structures
```lean
abbrev gradedBlocks A B
def gradedGram (N:R)
def Space.ratCoordMatrix:G E ε→* Matrix ι ι (𝔸 E)
structure Grading N X s
lemma gradeOf_inl a (Y:Grading V N X s):Y.gradeOf (Y.indexEquiv (.inl a))=0
lemma gradeOf_inr a (Y:Grading V N X s):Y.gradeOf (Y.indexEquiv (.inr a))=s - 1 - 2*a
lemma ratCoordMatrix_inclX h:V.ratCoordMatrix (Y.inclX h)=gradedBlocks Y.indexEquiv Y.indexEquiv h.mat 1
lemma HasDegreeGe.mul {R ι κ} [CommRing R] {w'' w' w d d' y x} (h : @HasDegreeGe R ι' κ _ w'' w' d x) (h' : @HasDegreeGe R ι ι' _ w' w d' y) {e} (he:e≤ d+d':=by omega):HasDegreeGe w'' w e (x*y)
-- ... (+45 more declarations in src/Lib/Weil/Periods/FiniteBesselGroup.lean)
```

### `Lib.Weil.Periods.UnfoldingStep`
- **Imports (1):** `Lib.Weil.DualPair.TwoEdgesOnePair`
- **Declarations:** `17` theorems/lemmas, `5` definitions/structures
```lean
abbrev Grading.Survives D w
def Space.ratParabolic (V:Space E _ ε')
def constTerm w
abbrev constTermAtT g h
lemma Grading.eq_of_survives {w D} (H:Y.Survives Y' D w) v k (h:(∀ p,Y.gradeOf p < 1 ⊔ (2+Y.gradeOf k)→ v p=0)∧(∀ p,D p≤ Y.gradeOf k ⊔ -1→ (w *ᵥ v) p=0)∧ ∀ p q,D p+Y.gradeOf q≤ 0→ w p (Y.stringReversal k)=0∨v q=0:=by simp;grind) : ((V.formAdjoint V' (Y.stringMap Y')*Y.stringMap Y') *ᵥ v) k=((V.formAdjoint V' w*w) *ᵥ v) k
lemma Grading.exists_gradeOf_succ_isUnit_stringMap:∀ k,ite (Y'.indexEquiv.symm k).isRight 0 1≤ Y'.gradeOf k→ ∃ a,Y.gradeOf a=Y'.gradeOf k+1∧IsUnit (Y.stringMap Y' k a)∧∀ {w},Y.AgreesWithT Y' w→ ∀ m,(∀ l,Y'.gradeOf l≤ Y'.gradeOf k∨m l=0)→ m ⬝ᵥ (w · a) = m k*Y.stringMap Y' k a
lemma Grading.agreesWithT_mul_iff {w γ} (hγ : γ∈Y.besselGroup) (hw:Y.AgreesWithT Y' w):∀ δ,Y.AgreesWithT Y' (V'.ratCoordMatrix δ * (w*V.ratCoordMatrix γ))↔ δ∈Y'.besselGroup
lemma Grading.hasDegreeGe_of_survives {w} (hw:Y.AgreesWithT Y' w) (H:Y.Survives Y' Y'.gradeOf w):HasDegreeGe Y'.gradeOf Y.gradeOf 0 (w - Y.stringMap Y')
-- ... (+14 more declarations in src/Lib/Weil/Periods/UnfoldingStep.lean)
```

### `Lib.Weil.Unramified.HeckeGL`
- **Imports (2):** `Lib.Adelic.Adeles.AdelicModulus`, `Lib.Adelic.Unitary.CongruenceLevel`
- **Declarations:** `23` theorems/lemmas, `4` definitions/structures
```lean
def localCongruence (m:ℕ):Subgroup (GL n (LocField w))
def residueOrZero (x:LocField w):ResField w
abbrev residueKer (z:Matrix m n (LocField w))
def basicCosetRep
lemma isOpen_localCongruence {m}:(localCongruence n w m).IsOpen
lemma mem_localCongruence_zero:g∈localCongruence n w 0↔∃ h,reduceGL ⟨g,h⟩=1
lemma eventually_localCongruence_subset {s}:s∈nhds 1→ ∀ᶠ m in .atTop,SetLike.coe (localCongruence n w m)⊆s
lemma pow_pow_mem_localCongruence {q:ℕ} (hq : ↑q∈w.1) (h:g∈localCongruence n w 0) k:g^q^k∈localCongruence n w k
-- ... (+19 more declarations in src/Lib/Weil/Unramified/HeckeGL.lean)
```

### `Lib.Weil.Unramified.SphericalHecke`
- **Imports (2):** `Lib.General.LinearAlgebra.CommonEigenvectors`, `Lib.Weil.Unramified.HeckeGL`
- **Declarations:** `24` theorems/lemmas, `15` definitions/structures
```lean
abbrev maxCompactAt
def heckeSplit
abbrev sphericalAt w
abbrev Weight (E:Type) [Field E]
lemma FinPlace.IsSplit.star:w.IsSplit→ (Star.star w).IsSplit
lemma Gf.supportedOn_star:supportedOn n {star w}=supportedOn n {w}
lemma levelSpace_le_sphericalAt {S:Finset _}:w∉S→ star w∉S→ levelSpace π (Kf .. ⊓ trivialOn n S)≤ sphericalAt π w
lemma mem_sphericalAt_iff:v∈sphericalAt π w↔v∈levelSpace (π.comp (atSplit hw)) (Kw ..)
-- ... (+31 more declarations in src/Lib/Weil/Unramified/SphericalHecke.lean)
```

### `Lib.Weil.Unramified.UniformiserScalar`
- **Imports (1):** `Lib.ClassField.HeckeL.AutCharLFunction`
- **Declarations:** `0` theorems/lemmas, `1` definitions/structures
```lean
noncomputable def AutChar.frobValue {E:Type} [Field E] [CMType E] [WeilData E] (a:AutChar E) n [Fintype n] w
```

## Main

### `Main`
- **Imports (1):** `New.Main`
- **Declarations:** `5` theorems/lemmas, `0` definitions/structures
```lean
theorem riemannHypothesis : RiemannHypothesis
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf
theorem LFunction_eq_zero_re : DirichletLZerosOnLine
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine
```

## New.Columns

### `New.Columns.ChainValuation`
- **Imports (2):** `New.Rows.MemberKernels`, `New.Trace.GoodIdempotent`
- **Declarations:** `45` theorems/lemmas, `13` definitions/structures
```lean
noncomputable def Data.IsMarked.markOperator (h:D.IsMarked Λ) (l : Λ):Module.End embValRing D.Column
noncomputable def Data.jetExponent p j ev
noncomputable def detKernel Ψ
noncomputable def detPeriod
lemma Data.IsServed.m_dvd_orderOf [hq:Fact p.Prime] (h:D.IsServed p) : D.m∣orderOf (D.placeOfInt (-p))
lemma Data.le_loss p:D'.f*D'.logB^2*(D'.a / p)≤ D'.loss p
lemma Data.placeOfInt_mul_mem_tops_iff (o:Odd e):∀ τ∈D'.tops, D'.placeOfInt (-p^e) * τ∈D'.tops↔D'.o₀ p∣e
lemma Data.p_mem_inducedPlace σ : ↑p∈(D'.inducedPlace σ).1
-- ... (+50 more declarations in src/New/Columns/ChainValuation.lean)
```

### `New.Columns.ColumnDefs`
- **Imports (5):** `Lib.Shimura.IntegralModel.NeatLevel`, `Lib.SiegelWeil.Formula.SiegelWeilFormula`, `New.Curve.ConjugatesOfJets`, `New.Seesaw.IndexTypes`, `New.Seesaw.NamesAtSplitLevel`
- **Declarations:** `24` theorems/lemmas, `19` definitions/structures
```lean
noncomputable def Data.TameChar.pow ϑ n
structure Data.MFoldTwist (D:Data P) extends D.Twist
noncomputable abbrev Data.chainChar (D:Data P) ϑ j
noncomputable def Data.MFoldTwist.powTwist ϑ (n:LiftIndex D)
lemma Data.twist_one_spec:((1:D.Twist).toAutChar=1∧(1:D.MFoldTwist).1=1)∧(1:D.Twist).Q = ∅
lemma Data.ne_d_of_placeClass_eq {e σ} (h:P.placeClass ⟨_,rfl⟩ (D.placeOfInt (-p^e) * σ)=P.placeClass ⟨_,rfl⟩ σ):p≠P.d
lemma Data.summable_localAsk [Fact p.Prime] (h:chiK P.d p≠1) y σ : Summable fun e↦ite (0 < e∧(Odd e∨p=P.d)) (y / p^e - D.nominalWeight (D.placeOfInt (-p^e) * σ))⁺ 0
lemma Data.exists_isFrobPacking {n:_→ ℕ} (hn:∀ σ,D.nominalWeight σ≤ n σ∧n σ≤ D.nominalWeight σ + D.x^42) (hp:p.Prime) (h:chiK P.d p≠1):∃ i y, IsFrobPacking p n i y∧let L
-- ... (+35 more declarations in src/New/Columns/ColumnDefs.lean)
```

### `New.Columns.SizeEstimates`
- **Imports (2):** `New.Columns.ColumnDefs`, `New.Filling.BoxPartition`
- **Declarations:** `8` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def heightPerRow
noncomputable abbrev nonsplitPrimes
noncomputable def allowedLoss p
lemma Space.card_classes_le {E} [Field E] [CMType E] {N} [NeZero N] (h : ↑N∈differentIdeal ℤ (𝓞 E)) {n} [Fintype n] : .card (StdClasses (Kf E n))≤ (1+2*shortBasisConst E n N^3)^(4*numInfPlaces E*card n^2)
lemma primeSum_eq_sum_localAsk {U} (hU : ⌈D.x₁⌉₊≤ U) {y} σ (hy:y≤ ↑D.a) : D.primeSum y σ = ∑ p∈range U with p.Prime,2*D.localAsk p y σ * .log p
lemma diagramWeight_le_by_index {j} (hj:j < D.m) τ i:diagramWeight (rankAt (D.X (j+1))) D.κ (τ,i)≤ ite (i=0) (D.κ τ 1) (ite (i < D.k) (D.w 0 τ) 0)+(ite (i=0) (D.b₁+D.b₂) 0+D.h₂^2)
lemma norm_map_star_piG_sq : ‖σ (star (D.piG:P.K).1)‖ ^ 2=D.gProd
lemma jetSize_le_add {l r e:ℕ} (h:l≤ r+e) : D.jetSize l≤ D.jetSize r+(.log (↑(r+e)+1) - (P.bigOmega D.s / D.gProd).log)*e
-- ... (+3 more declarations in src/New/Columns/SizeEstimates.lean)
```

### `New.Columns.TwistedHeckeType`
- **Imports (2):** `New.Seesaw.LiftCharacters`, `New.TwistedHecke.ElementaryDivisors`
- **Declarations:** `5` theorems/lemmas, `0` definitions/structures
```lean
lemma Data.norm_detCharAt_diagN_le {i} (hi:i≤ 2*D.m) k j S : ‖ιₚ (detCharAt (D.chainChar ϑ i).baseChange k (l.diagN (D.InitIndex j) S))‖≤ D.N^(2*D.f*D.b)
lemma Data.name_lastColDatum_mem_raises x {j} (hj:j < D.m):l.name (lastColDatum lastBasisVector) (translateDatum x j)∈(liftKernel ϑ j).raises 1 1 (D.N^(D.f*D.b))
lemma Data.chain₂_pairTranslates_eq_smul_chain {P} (D:Data P) [PadicPlace _] ϑ (l:=D.isSplitLevel_nonInducedPlaces):∃ t, ‖ιₚ t‖≤ D.N^(2*D.m*D.f*D.b)∧∀ᵉ (v:∀ _,_) (φ∈D.ramifiedColumns),chain₂ (D.liftKernel ϑ) (D.pairTranslates (projOnFinPart _ D.piPlaces <| v ·)) (D.ϱ + 1) φ = t•chain (D.liftKernel ϑ) (fun j↦(D.liftKernel ϑ j).ω (D.diag...
lemma Data.gaugeLe_Bmu_at_N {P} (D:Data P) [PadicPlace D.N] (l:=D.isSplitLevel_nonInducedPlaces) {ϑ Ψ} (H:IsGoodDatum ϑ Ψ) {φ} (r : φ∈D.ramifiedColumns) (hφ : (fourierOp (D.nonInducedRep 0)^(D.ϱ + 1)) φ∈integralFormsAt D.Column (D.diagPointN 0)):GaugeLe 1 (D.N^(3*D.m*D.f*D.b)) (Bμ ϑ Ψ φ)
lemma Columns.hasType_markOperator {P p} {D:Data P} [Fact p.Prime] [PadicPlace p] {Λ l N W ℓ x y z Q} [NeZero N] (L:D.IsMarked Λ) (a:l∈Λ) (hW:W=(l.valuation D.E).valuationSubring) (T:TwistingData N W embValRing) (hp : ¬IsUnit (T.p:embValRing)) (e:T.p=p) (t:_≃Subtype Q) (hS:∀ σ,Q σ↔σ∈D.tops∧(inducedPlace σ = l∨inducedPlace σ = star l)) ...
```

## New.Core

### `New.Core.ModuleIndex`
- **Imports (1):** `Lib.Adelic.Witt.FrameAction`
- **Declarations:** `8` theorems/lemmas, `2` definitions/structures
```lean
def IndexDvd
def HasType p M n (y:End O V) (c:ℝ)
lemma IndexDvd.comap (h:IndexDvd M N z) (f:U→ₗ[O] V):M'≤ M.comap f→ (∀ x∈M',f x∈N→ x∈N')→ IndexDvd M' N' z
lemma IndexDvd.of_le:M≤ N→ IndexDvd M N z
lemma IndexDvd.trans (h:IndexDvd M N z) (g:IndexDvd N P a):IndexDvd M P (z*a)
lemma IndexDvd.map (h:IndexDvd M N z) (f:V→ₗ[O] U):M'≤ M.map f ⊔ N'→ N.map f≤ N'→ IndexDvd M' N' z
lemma IndexDvd.sup {f : ι→ V→ₗ[O] U} (h:∀ i,IndexDvd M (.comap (f i) N') z) (s:Finset ι) : IndexDvd (span O (.image2 (f ·) s M∪N')) N' (z ^ #s)
lemma IndexDvd.comp (e:M.map f≤ M):IndexDvd M (M.map f ⊔ a•M) z→ IndexDvd M (N ⊔ a•M) z'→ IndexDvd M (N.map f ⊔ a•M) (z*z')
-- ... (+2 more declarations in src/New/Core/ModuleIndex.lean)
```

## New.Curve

### `New.Curve.ConjugatesOfJets`
- **Imports (6):** `Lib.CM.Reciprocity.SemilinearWeilLaw`, `Lib.Cohomology.Etale.TestRings`, `New.Core.ModuleIndex`, `New.Data.Weights`, `New.Rows.StackedDeterminants`, `New.Seesaw.AdmissibleComb`
- **Declarations:** `21` theorems/lemmas, `22` definitions/structures
```lean
def localAsk (y:ℝ) σ
def forcedPart
def gain
abbrev IsSmallNonsplit
lemma _root_.hasSum_live_inv_pow {d p:ℕ} [Fact d.Prime] [Fact p.Prime] (h:chiK d p≠1) c:HasSum (fun e↦ite (0 < e∧(Odd e∨p=d)) (c / p^e:ℝ) 0) (2 / (1 - chiK d p)*c*(1 / (p - 1) - nonsplitWeight d p))
lemma exists_null_coupling_frames {p:ℕ} [Fact p.Prime] {Φ n} [Fintype Φ] [Fintype n] (pr:ℕ→ Φ→ Φ) S N κ ev (Y : Φ→ n→ ℕ→ valRingCp p) θ : ∃ M:∀ _ h,Matrix (Fin h) (Fin h) _, ‖θ‖ ^ ∑ e∈S,∑ σ,couplingCount p κ N ev σ (pr e σ) e≤ ∏ j : Σ _,Fin N, ‖(M j.1 j.2).det‖ ^ κ j.1 j.2∧∀ {R} [CommRing R] [CharP R p] (g:_→+* R),g θ = 0→ ∀ (j:S) σ {h...
lemma norm_schurJet_le {p:ℕ} [Fact p.Prime] {Φ n n'} [Fintype Φ] [Fintype n] [Fintype n'] {κ} (hκ : FitsRanks n n' κ) {pr S ρ ω ϖ θ Θ ev} (hϖ : ‖ϖ‖ = p^(-ρ)) (hπ : ‖(θ : valRingCp p).1‖ = p ^ ω) (g : Φ→ ℕ→ _→ ℕ) (hg:∀ e∈S,∀ σ h b, σ∈ev∨h=1∧pr e σ∈ev→ g σ 1 b≠0∨g (pr e σ) h b≠0) {i'} {i:WeylIndex n κ} : let N
lemma isAdmissibleComb_name {E n:Type} [Field E] [CMType E] [WeilData E] [Fintype n] {s} (V:Space E n s) (𝔪 : Modulus E) {Ψ p B u v} {g : 𝓞 E} {q:ℕ} (hg:g*q∈𝔪.ideal) (hΨ : ∀ x, Ψ x∈integralAway q) (hB:p→ ∀ σ : ℂ≃+* ℂ,∑ x, ‖σ (Ψ x)‖≤ B) (hv:V.projOn 𝔪.places u = v) (d:{d // 𝔪.reduction (d*q)=0}:=⟨algebraMap _ _ g,by simpa using Quotient...
-- ... (+35 more declarations in src/New/Curve/ConjugatesOfJets.lean)
```

### `New.Curve.KatzDivisibility`
- **Imports (2):** `Lib.CM.FormalGroup.FormalHeight`, `Lib.General.Algebra.DepthBounds`
- **Declarations:** `6` theorems/lemmas, `1` definitions/structures
```lean
def IsIntegralOnNullCone {p} [Fact p.Prime] {Φ c} [Fintype Φ] [Fintype c] (pr:ℕ→ Φ→ Φ) (S:Finset ℕ) (ϖ : ℂ_[p]) θ B (Θ : MvPowerSeries _ ℂ_[p])
lemma CMLattice.jet_theta_prod_integral {d} [PrimeSevenModEight d] (C:CMLattice d) {p} [Fact p.Prime] [PadicPlace p] {I σ} [Fintype I] [Fintype σ] {c:I→ σ→ _} {δ} (k:∀ i x, ‖(ιₚ (conj δ))⁻¹*c i x / d‖≤ 1) (u : δ∈quadInt d) (h0 : δ≠0) {y:I→ ℂ} (w:∀ i, δ * y i∈C.Λ) Q:jet _ (.map ιₚ (.map ((valRingCp p).comap ιₚ).subtype Q)) (∏ i,(taylorV...
lemma exists_norm_eq_inv_pow_bounds x t ε J k (hQ:p^e=Q+1) (H:e≠0∧ε≤ 1∧x+1+Q * J=p*t + ε + Q*k:=by omega):∃ a, ‖(x+1:ℂ_[p])‖ = (↑p)⁻¹^a∧(1 < a→ p < x+1)∧ (a=0∨k≡ε + J [MOD p])∧∀ n≤ p,n*(a - e)≤ k+t
lemma norm_coeff_le_of_deriv (hp:13≤ p) (he:e=1∨e=2) (hQ:p^e=Q+1) {ϖ : ℂ_[p]} (hπ : ‖ϖ ^ Q‖ ^ 2=(↑p)⁻¹^e) (ϖ0 : ϖ≠0) {m n Z μ} (hn:d⁄dX n∈seriesToCp.range) (hw:d⁄dX Z∈seriesToCp.range) (hn0:coeff 0 n=0) (R:∀ j,¬Q∣j→ coeff (j+1) Z=0) (nc:coeff (Q+1) Z = -(ϖ ^ Q)⁻¹) (m0:∀ k≤ 2,coeff k m=0) (hm:d⁄dX m=n*d⁄dX Z) (hμ : μ = (ϖ ^ (p+1) / p)⁻¹...
lemma coeff_subst_tangent {p} [Fact p.Prime] {Z:ℂ_[p]⟦X⟧} {m} (h:X^(m+1)∣Z - X) k (hk:k≤ m+1) g:coeff k (subst Z g)=coeff k g+coeff 1 g*coeff k (Z - X)
lemma CMLattice.exists_formal_parameter {d} [PrimeSevenModEight d] (C:CMLattice d) {p:ℕ} [Fact p.Prime] [PadicPlace p]:∃ e ϖ,∃ (π : valRingCp p) (S E:(valRingCp p)⟦X⟧),(e≠0∧‖ϖ‖ = p^(-nonsplitWeight d p)∧(↑p)⁻¹≤ ‖π.1‖∧‖π.1‖ < 1∧(seriesToCp S).constantCoeff=0∧S - S^p^e=X + π•E∧∃ T∈C.phiSeriesRing,rescale ϖ T = ϖ•seriesToCp S)∧(chiK d p≠1...
lemma CMLattice.katz_divisibility_limit {d} [PrimeSevenModEight d] (C:CMLattice d) {p} [Fact p.Prime] [PadicPlace p] n:∃ f∈C.phiSeriesRing, (p^(nonsplitWeight d p - 1 / (p - 1)))^n≤ ‖n ! * f.coeff n‖
```

## New.Data

### `New.Data.Weights`
- **Imports (4):** `Lib.ClassField.HeckeCharacter.SplittingCharExists`, `Lib.ClassField.HeckeL.AutCharLFunction`, `Lib.Weil.Construction.FockThetaFunctions`, `New.Curve.KatzDivisibility`
- **Declarations:** `132` theorems/lemmas, `64` definitions/structures
```lean
def lambdaClass ν
def lambdaSum r y
def logDerivMean [NeZero M] s
def primeError [NeZero M] x
lemma lambdaClass_nonneg_and_abs_le ν : 0≤ lambdaClass d M ν∧|lambdaClass d M ν|≤ 2 * ν
lemma abs_lambdaSum_exp_le r v : |lambdaSum d M r (rexp v)|≤ 2*rexp v
lemma re_logDerivMean_one:(logDerivMean d 1 1).re = -1 - chowlaSelbergConst d
lemma primeError_eq_sum (A:ℕ) {z:ℝ} (u:0 < z) (h:z≤ A):primeError d M z=∑ ν∈Icc 1 A, lambdaClass d M ν * (A / ν - A / z)⁺ / A - z.log / φ M - re (logDerivMean d M 1)
-- ... (+188 more declarations in src/New/Data/Weights.lean)
```

## New.DiscreteSeries

### `New.DiscreteSeries.BesselExistence`
- **Imports (2):** `New.DiscreteSeries.RestrictionLemma`, `New.RealPlace.BesselOrthonormal`
- **Declarations:** `6` theorems/lemmas, `7` definitions/structures
```lean
class Frame (𝔰 : Shape) (ε : outParam _) extends SignFrame 𝔰.J₁ ε
structure Filling.IsBessel {𝔰 ε b f} [Frame 𝔰 ε] (B:BesselSystem 𝔰 b f) (l:HCParam ε) kw
noncomputable def Shape.besselGraph:Subgroup (𝔰.G₁×U (1:Matrix 𝔰.κ _ ℂ))
noncomputable def Shape.besselGraphChart
lemma besselGraph_fst_mem_besselS:s.1.1∈besselS
lemma lintegral_unfold_besselGraphMeasure f (m:Measurable f):∫⁻ g,f g=∫⁻ y,∫⁻ s, f (x*(s.1.1*y)) ∂𝔰.besselGraphMeasure ∂besselQuotMeasure
lemma besselGraph_trace_mul_sub_eq_zero {M:Matrix _ _ ℂ} (h:M.BlockTriangular FI.level) : trace (M*(s.1.1.1.1 - (embedH s.1.2).1.1))=0
lemma IsSteep.exists_isTwoFactor_besselPairHom {X} [Fintype X] {B} {l:HCParam ε} {e:X⊕Fin (2 * 𝔰.ϱ + 2)≃𝔰.BesselIndex} (H:IsSteep l B e) (τ : X⊕Unit≃𝔰.κ) {u:HCParam 1} {a:ℕ} (ha:∀ i,u.lowestKType i=ite (i = τ (.inr ())) a 0) {b} (hB:1≤ B) (hb:3*B+a≤ b^2*2) (b1:8*(𝔰.ϱ + 1)≤ b):∃ x,besselSize x≤ b^(5 * 𝔰.n)∧IsTwoFactor l u (besselPairHom...
-- ... (+5 more declarations in src/New/DiscreteSeries/BesselExistence.lean)
```

### `New.DiscreteSeries.RestrictionLemma`
- **Imports (3):** `Lib.DiscreteSeries.FlenstedJensen.TailBounds`, `Lib.General.LinearAlgebra.FramedCoefficient`, `Lib.Weil.DualPair.ModularDataDecay`
- **Declarations:** `14` theorems/lemmas, `6` definitions/structures
```lean
noncomputable abbrev gapWeightedNormSq
def HCParam.phase (x:Matrix n n ℂ×Matrix m m ℂ)
structure IsSteep
abbrev subOnePair s
lemma exists_det_compress_eq_exp_logOneAdd (hP:IsStarProjection P) (hQ:IsStarProjection Q) (hδ : δ≤ 2⁻¹) (hX : ‖X‖≤ δ) (h0:(⁅P,Q⁆ * Y).trace=0) (h1 : ‖⁅P,X⁆ - Y‖≤ δ * c) (hY : ‖Y‖≤ c) (hD : ‖Q - P‖≤ c):∃ r,(1+P*X).det=cexp ((Q*logOneAdd X).trace - 4⁻¹*(Y*Y).trace+r)∧‖r‖≤ 100 * δ * c^2
lemma exists_principalMinor_eq_exp (hg:l.HasGap h) (g:USign ε):let X
lemma sum_norm_lie_coordProj_sq:letI a
lemma norm_weightMinors_sq_le_exp (k:maxCompactU ε) : ‖weightMinors w k‖ ^ 2≤ (-(gapWeightedNormSq w k / 2)).exp
-- ... (+12 more declarations in src/New/DiscreteSeries/RestrictionLemma.lean)
```

## New.Endgame

### `New.Endgame.LongForms`
- **Imports (4):** `New.Exchange.CrudeRows`, `New.Rows.LiftVolumeHeight`, `New.Seesaw.SeesawTheorem`, `New.Selmer.FitTwistsExist`
- **Declarations:** `22` theorems/lemmas, `8` definitions/structures
```lean
noncomputable def Data.liftLoss Λ j
noncomputable def Data.mainHeight
noncomputable def Data.mainAsk
noncomputable def Data.remainder
theorem IsMarked.hasType_markOperator {P p} {D:Data P} [h₀:Fact p.Prime] [PadicPlace p] {Λ} (hΛ : D.IsMarked Λ) s {l} (hl:l∈Λ):HasType ↑p D.integralColumns s (hΛ.markOperator ⟨l,hl⟩) ((128*D.markExponent l * (D.logB / (D.m*p))+1 / D.x^14*s+D.x^40)*finrank ℂ D.Column)
lemma Data.IsGoodDatum.exists_hecke_transfer (hΛ : D.IsMarked Λ) l (hl:l∈Λ) (hw:_≠l) j:∃ c:ℕ→ ℂ,(j < D.m→ ∀ i,c i∈embValRing)∧∀ x∈ Ψ.support,let C
lemma Data.IsGoodDatum.mem_raises {x} (h:x∈Ψ.support) j {g} (hc:∀ l,∃ i≤ D.ceilLogM p,g l∈basicDoubleCoset _ _ i):(D.liftKernel ϑ j).ω (1,atSplits hΛ.1 g) (translateDatum x j)∈ (D.liftKernel ϑ j).raises 1 1 (p^(∑ l∈Λ,markExponent l+liftLoss Λ j))
lemma Data.IsGoodDatum.exists_move_markOperator j {L:List Λ} (hn:L.Nodup):∃ t:End ℂ _, ∀ x∈Ψ.support,let Φ
-- ... (+22 more declarations in src/New/Endgame/LongForms.lean)
```

## New.Exchange

### `New.Exchange.AlgebraicPartDefs`
- **Imports (2):** `New.Forms.AuxiliaryPair`, `New.Trace.GoodIdempotent`
- **Declarations:** `20` theorems/lemmas, `14` definitions/structures
```lean
noncomputable def chosenIndexEmb [h:Nonempty n]:Unit ↪ n
structure LValueData (E n:Type) [Field E] [CMType E] [Fintype n] extends LevelPlaces E
noncomputable abbrev LValueData.auxPair (X:LValueData E n)
noncomputable def LValueData.kernelValue c f g h
lemma Data.card_Y_le {j} (hj:j≤ D.m):Fintype.card (D.Y j)≤ D.n D.m
lemma Data.isHCParam_Y:IsHCParam D.columnsY (D.lastEntry D.m) (D.paramY D.m)
lemma Data.card_V:Fintype.card (D.RowIndex⊕Fin D.t)=D.r+D.t
lemma Data.card_filter_basisNumber {q} [DecidablePred q] a b (hq:∀ x,q x↔↑(D.basisNumber x)∈Ico a b) (h:b≤ D.r) : #{x | q x}=b - a
-- ... (+26 more declarations in src/New/Exchange/AlgebraicPartDefs.lean)
```

### `New.Exchange.ChainNorms`
- **Imports (2):** `New.Exchange.TriangleLevelExponent`, `New.SiegelWeil.DescentsVanishPlanes`
- **Declarations:** `20` theorems/lemmas, `8` definitions/structures
```lean
structure IsTriangle
noncomputable abbrev weightedChain t i
def CostsSquares
def formNegEquiv l : S.Form (typeKernel l s) ≃ₗᵢ[ℂ] S.neg.Form (typeKernel l _)
lemma IsTriangle.weightedChain_descent i n (hi : i + n < m) : ∃ β κ, (∀ t y, weightedChain w a t _ n (d t i 0 (a t i 0 y)) = (w t n.succ / w t 1 / w t 0 / conj (β t) : ℂ) • d t i n (weightedChain w a t i _ y)) ∧ (G → M n (κ * β) ∧ ∀ t y z, ⟪z, a t i n (weightedChain w a t i n (j i y))⟫ = κ t * ⟪d t i n z, weightedChain w a t _ n (j _ y)⟫)
lemma IsTriangle.eq_zero_of_weightedChain {t} : ∀ n i, i + n ≤ m → ∀ y, weightedChain w a t i n (j i y) = 0 → y = 0
lemma IsTriangle.inner_weightedChain_eq (hG : G) {U} [AddCommGroup U] [Module ℂ U] {s : U → V} (S : I → ℕ → End ℂ U) (hS : ∀ i < m, ∀ t x y, w t 0 * ⟪a t i 0 (j i x), a t i 0 (j i (s y))⟫ = ⟪x, s (S t i y)⟫) : ∀ n i, i + n = m → ∃ κ, M (n * n) κ ∧ ∀ t, ∃ T : End ℂ U, T.det = ∏ k ∈ Ico i m, (S t k).det ∧ ∀ x y, ⟪weightedChain w a t i n ...
lemma CostsSquares.mul (h : D.CostsSquares n c) (h' : D.CostsSquares n' c') (e : n + n' ≤ N) : D.CostsSquares N (c * c') | θ, o => ((h θ o).mul (h' θ o)).mono (by grw [← e]; grind) (by simp [field])
-- ... (+20 more declarations in src/New/Exchange/ChainNorms.lean)
```

### `New.Exchange.CrudeRows`
- **Imports (2):** `New.Exchange.RowLadder`, `New.Exchange.SteepParameters`
- **Declarations:** `19` theorems/lemmas, `1` definitions/structures
```lean
def Data.HasRoute {i j} (h:i≤ D.m) (h':j≤ D.m) k
lemma Data.iotaPlus_adjoint_weightedChain {P} (D:Data P) z ϑ {i} (h:i≤ D.m) y : let U
lemma Data.gridLevelForms_eq_map_iotaPlus {P} (D:Data P):D.gridLevelForms 0=(D.gridLevelForms _).map (D.iotaPlus 1 _ 0)
lemma eq_zero_of_petersson_restrict_eq_zero {P:Parameters} {D:Data P} (n:Type) [Fintype n] [Nonempty n] {s:n→ ℤˣ} {V:Space D.E n s} (A:ℕ) {L N:ℕ} (β : ℝ) {m:ℝ} {t:n⊕Unit→ ℤˣ} {l:_→ HCParam s} {l':_→ HCParam t} {e:s⊕ᵥ 1=t} (hg:∀ w,(l w).HasLargeGap (4*A)) (hg':∀ w,(l' w).HasLargeGap (2*A)) (hl:∀ w i, |l w i|≤ L) (hA:8*(Fintype.card n+1)...
lemma Data.eq_zero_of_orthogonal_gridLevelForms {P} (D:Data P):∃ g,∀ y∈D.principalForms (D.spaceY 0),(∀ φ∈D.gridLevelForms 0,(spaceY ..).petersson y (fun x↦ φ (G.reindex (.refl _) D.gridSigns_zero.symm (.sum (x,1))*(g,1)))=0)→ y.1=0
lemma triangleOrder_eq_mul_levelIndex j:∃ C,∀ ϑ,D.triangleOrder false ϑ j=C*levelIndex ϑ false 0 j
lemma diagonalPeriodForm_formRep {j h g} u y φ : diagonalPeriodForm ϑ h g (formRep _ _ u y) (formRep _ _ (U.block (D.gridDiagEquiv j) (u,1)) φ)=diagonalPeriodForm ϑ h g y φ
-- ... (+13 more declarations in src/New/Exchange/CrudeRows.lean)
```

### `New.Exchange.ExchangeTheorem`
- **Imports (5):** `Lib.ClassField.HeckeCharacter.LevelModulus`, `Lib.SiegelWeil.Tower.LargeSideConstantTerm`, `Lib.Weil.DualPair.Flip`, `Lib.Weil.MixedModel.RapidSections`, `New.Exchange.SquareLawFourier`
- **Declarations:** `32` theorems/lemmas, `9` definitions/structures
```lean
def localSection
def matchingPairs
noncomputable abbrev thetaSmall v (Ψ : _→ ℂ)
noncomputable def thetaOnRealData α γ F x p
lemma exists_common_coset_reps : ∃ (ℓ : (_→ ℂ)→ₗ[ℂ] ℂ) (r : GL b F ⧸ intGL b O→ GL b F),(∀ t f,(∀ q,f (r q)≠0→ q∈t)→ ℓ f=∑ q∈t,f (r q))∧∀ y : Matrix n b F,HasLeftInv y→ (∃! q,IsPrimitiveMatrix O (y*(r q).1))∧∃! q,IsPrimitiveMatrix O (y*(r q).1⁻¹)
lemma localSection_of_primitive (hy:HasLeftInv y):∃ g:GL b F,IsPrimitiveMatrix O (y*g.1)∧∀ Ψ,(∀ x, Ψ x≠0→ IsPrimitiveMatrix O x)→ localSection χ y Ψ = χ g.1.det * Ψ (y*g.1)
lemma TameLocalChar.isClopen_primitive (_:TameLocalChar χ) (e:b⊕a≃n):IsClopen {y:Matrix n a F | IsPrimitiveMatrix O y}
lemma matchingPairs.translate_mem {p} (h : p∈matchingPairs χ e) (g : GL n F) : (χ g.1.det•(p.1 <| · * g.1),(p.2 <| g⁻¹.1 * ·))∈matchingPairs χ e
-- ... (+33 more declarations in src/New/Exchange/ExchangeTheorem.lean)
```

### `New.Exchange.RowLadder`
- **Imports (1):** `New.Exchange.ChainNorms`
- **Declarations:** `10` theorems/lemmas, `35` definitions/structures
```lean
abbrev EdgeTuple
abbrev GridDatum
abbrev IsMuEdge (p q:Node)
def edgeChar (e:_×_)
lemma edgeCharProd_mul g':edgeCharProd (g*g') w = edgeCharProd g w*edgeCharProd g' w
lemma legDescents_congr (h:∀ e∈D.legEdges z b,S e=S' e):legDescents S z b = legDescents S' z b
lemma gridPathMap_congr (h:∀ e∈D.gridPath z a b',S e=S' e):gridPathMap S z a b' = gridPathMap S' z a b'
lemma IsShortSum.bind {n k w w' X} [Fintype X] {κ : _→ X→ ℂ} {t} {Λ : GridDatum ϑ} (N:card X≤ tupleBound ϑ ^ k) (H:∀ S x, κ S x≠0→ LeftInvOnMuEdges S w→ IsOfFinOrder (κ S x)∧LeftInvOnMuEdges (t S x) w'):IsShortSum n w Λ→ IsShortSum (n+k) w' (Λ.bind κ t) | ⟨_,W,c,s,h⟩ => ⟨_,W×ˢ ⊤,(c•κ∘s).uncurry,(t∘ s).uncurry,by simp [pow_add,mul_le_mu...
-- ... (+37 more declarations in src/New/Exchange/RowLadder.lean)
```

### `New.Exchange.SquareLawFourier`
- **Imports (1):** `Lib.Weil.MixedModel.EquivariantCoefficients`
- **Declarations:** `14` theorems/lemmas, `6` definitions/structures
```lean
structure SquareLaw σ c (L:Matrix a n R→ ℂ) (L':Matrix n b R→ ℂ)
abbrev inclusionDatum (R:Type) [CommRing R] {a b:Type}:Matrix (a⊕b) a R→ ℂ
def nextDatum (p:_→ ℂ) (y:Matrix (n⊕b) (a⊕b) R)
def swapFirstTwo:a⊕n⊕b≃n⊕a⊕b
lemma partner_block {n a b R} [Fintype n] [Fintype a] [Fintype b] [CommRing R] (e:b⊕a≃n) (χ : MulChar R ℂ) (f:_→ ℂ):IsPartner ⊤ e χ (fun x↦let x:=x.submatrix id e; χ⁻¹ x.toCols₂.det*f (x.toCols₂⁻¹*x.toCols₁)) fun y↦let y
lemma isForm_neg_iff_and_integral_neg (S:Space E _ (-s)) (Γ : ∀ g,G.neg g∈S.Γ↔g∈W.Γ := by simp [Space.neg,flipSpace,Space.mem_Γ_iff_range,← map_inv,← smul_one_eq_diagonal,← mul_assoc,← star_mul]):(∀ l F,W.IsForm (typeKernel l s) (F <| G.neg ·)↔S.IsForm (typeKernel l (-s)) F)∧∀ F:_→ ℂ,integral S.quotMeasure F=∫ g,F g.neg ∂W.quotMeasure
lemma thetaLarge_move [WeilData E] (c:GL n E) (k:G E s) (hk:W.x=(c.map toAdele)⁻¹*W₁.x*k.toUnitary) {μ} (𝔠 : SplitTameChar E μ):∃ u:Circle,∀ v Φ g,thetaLarge W V 𝔠 v Φ g=u*thetaLarge W₁ V₁ 𝔠 v Φ (k*g)
lemma sum_eq_sum_fromRows (f:Matrix (N⊕n) a R→ ℂ):∑ w,f w=∑ y,∑ z,f (fromRows y z)
-- ... (+12 more declarations in src/New/Exchange/SquareLawFourier.lean)
```

### `New.Exchange.SteepParameters`
- **Imports (2):** `New.DiscreteSeries.RestrictionLemma`, `New.Trace.GoodIdempotent`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma Data.exists_isSteep {P} (D:Data P) z:∃ e:D.InitIndex 0⊕Fin (2*D.ϱ + 2+z.toNat)≃ _,∀ τ,IsSteep (D.gridParam z 0 0 0 τ) (D.w 0 τ) e
```

### `New.Exchange.TriangleLevelExponent`
- **Imports (3):** `New.Columns.SizeEstimates`, `New.Exchange.ExchangeTheorem`, `New.Seesaw.PairTensorData`
- **Declarations:** `25` theorems/lemmas, `6` definitions/structures
```lean
noncomputable def AuxPair.gramFactor:ℂ
noncomputable abbrev Data.rallisTerm j (V:Space _ _ s) (y' y:D.principalForms V) γ
def Data.TameChar.IsIntegralMeasure (F:D.TameChar→ ℂ)
noncomputable def pointDatum
lemma Data.norm_mul_gProd_pow_mem_modulus {ϑ c} : ↑(ϑ.levelNorm*D.gProd^c)∈(D.𝔪 ϑ c).ideal
lemma Data.lineMultiplier_integral_and_small:∃ c≠(0:ℂ),∀ i ϑ h,let y
lemma AuxPair.adjoint_theta_eq_formLift [Nonempty r] {l} (h:O.FitsParams l) {y:O.W.Form _} {z} (a:∀ Ξ,inner ℂ z Ξ = O.W.petersson y (O.θ Ξ)):z.1=(stdSpace ..).toAlgForm O.isHCParam_paramV (formLift O.pairThetaKernel (typeKernel l _) _ (O.fockDatum (highestVector _ O.paramV)) y)
lemma AuxPair.lift_auxDatum_eq_lift_modDatum v {y} (hy:y∈O.W.rapidFunctions) (h:HasLevel y (levelOf O.chosenPlace ⊥)):lift O.pairThetaKernel (integrated _ v O.auxDatum) y=lift O.pairThetaKernel (modDatum _ _ _ ((Nat.card (O.TwistGL r):ℂ)•O.levelIndicator) v) y
-- ... (+23 more declarations in src/New/Exchange/TriangleLevelExponent.lean)
```

## New.Filling

### `New.Filling.AmplitudeSums`
- **Imports (1):** `New.Filling.UnipotentCovolume`
- **Declarations:** `13` theorems/lemmas, `0` definitions/structures
```lean
lemma isStable_besselS:S.IsStable (S.ratMiddle E).besselS
lemma measurePreserving_pi_orbitMeasure {P} [Fintype P]:MeasurePreserving (fun p↦(p.2 · |>.1)*p.1) (.prod (.pi fun _↦orbitMeasure ν volume) (.pi fun _↦ν)) (@volume (P→ 𝔰.G₁) _)
lemma tsum_integral_apply {X J I} [MeasurableSpace X] {μ : Measure X} [Countable J] [Fintype I] {g:J→ X→ EuclideanSpace ℂ I} (m:∀ j,Measurable (g j)) (h:∑' j,∫⁻ x, ‖g j x‖ₑ ∂μ < ∞) i:(∑' j,∫ x,g j x ∂μ) i=∫ x,∑' j,g j x i ∂μ
lemma besselFn_mul_of_mem_classUnip {c} (u:S.classUnip c) y:S.besselFn (S.ratToInf u*y) = S.besselFn y
lemma besselKernel_besselU_mul {u u'} (a:u∈besselU) (a':u'∈besselU) γ y:S.besselKernel (u * γ * u'⁻¹) (S.ratToInf u*y) = ((S.unipotentChar (S.ratToFin u))⁻¹*S.unipotentChar (S.ratToFin u'))•S.besselKernel γ y
lemma lintegral_classCutoff_mul_prod {w:_→ _} (hm:∀ v,Measurable (w v)) (hU:∀ v,besselU.FixesLeft (w v)) c:∫⁻ y,S.classCutoff c y*∏ v,w v (y v) = .ofReal S.unipCovolume*∏ v,∫⁻ y,w v y ∂besselQuotMeasure
-- ... (+7 more declarations in src/New/Filling/AmplitudeSums.lean)
```

### `New.Filling.BesselSystem`
- **Imports (2):** `Lib.DiscreteSeries.CuspKernel.BesselSchurBound`, `New.Filling.EichlerFlag`
- **Declarations:** `1` theorems/lemmas, `15` definitions/structures
```lean
def Shape.openCellConst
def Shape.bandConst
def besselSize
abbrev InCut
lemma Shape.openCellConst_pos:0 < 𝔰.openCellConst
-- ... (+11 more declarations in src/New/Filling/BesselSystem.lean)
```

### `New.Filling.BlockBound`
- **Imports (2):** `New.Filling.ThinClasses`, `New.RealPlace.OpenCellBound`
- **Declarations:** `7` theorems/lemmas, `0` definitions/structures
```lean
lemma sum_latticeDisc_inv_le [StablyUnram E] [ok:S.IsAdmissible] s:∑ c,∑' T:{T:Submodule E _ // finrank E T+s = 𝔰.k},ENNReal.ofReal (S.latticeDisc c T.1^(𝔰.k+1))⁻¹≤ .ofReal (card S.Classes / S.N^(𝔰.k*numInfPlaces E)*S.tailScale^(s+1))
lemma HasLevel.norm_shared_vector_lt (h:S.IsNear γ∧S.HasLevel j γ) {u b Y} (U:u∈besselU0) (hb : ↑j≤ b.1) (H:paddedLeading j (S.frameProducts γ)=Y) v a:2 * ‖Φ v ((frameImage (u * γ).1.1 *ᵥ Y.det•Y⁻¹ᵀ b) (.inl a))‖ < S.levelPrime 0 ^ 𝔰.n^4
lemma tsum_invPowWeight_le_of_codim_le [StablyUnram E] {t} s (h:A⊆{p | S.IsLabelledTerm j c t p}) T {n:_→ ℕ} (hQ:∀ p∈A,S.frameValueIndex c (S.termElem c p) S.gIdele T∣n (S.termElem c p)) (hT : 𝔰.k≤ finrank E T+s):∑' p:A,S.invPowWeight c n p≤ .ofReal (S.b^(2000 * 𝔰.n^6*(s+1)*numInfPlaces E))
lemma submoduleIndex_gIdele_smul {n} {M N:Submodule (Ô E) (n→ 𝔸f E)} (h:1≤ submoduleIndex N M) (i:N≤ M):submoduleIndex (S.gIdele•M) M=submoduleIndex (S.gIdele•N) N
lemma sum_pairWeight_le:∑ c,∑ c',∑' (γ) (γ'),S.pairWeight j c c' γ γ'≤ .ofReal (2*S.tailScale^2)
lemma enorm_amplitudeSum_le_classSize_top (hT:S.IsStable T) (h:∀ γ∈T,S.termDisc γ≠0) c s c' : ‖S.amplitudeSum T c s c'‖ₑ≤ ∑' γ : ↥(T∩S.termsOver c s c'), ite (S.IsNearRep c c' γ) (.ofReal (S.unipCovolume*S.classSize ⊤ (S.termDiscNorm γ))) 0
-- ... (+1 more declarations in src/New/Filling/BlockBound.lean)
```

### `New.Filling.BoxPartition`
- **Imports (2):** `Lib.General.LinearAlgebra.PartnerAlgebra`, `New.Filling.NearTerms`
- **Declarations:** `34` theorems/lemmas, `20` definitions/structures
```lean
def linkMetric
def linkDiscSq (e:GL τ' (𝔸f E))
def HasIntegralLifts (γ : S.G E) m
abbrev IndexBelow
lemma liouville_gram [Fintype σ] [Fintype τ] [StablyUnram E] {Q:Matrix τ τ E} (hQ:∀ w,(Q.map (Φ w)).PosDef) (a b:Matrix τ σ E) (v v':GL σ (𝔸f E)) (h:(aᴴ * Q*b).det≠0) {x} (hx:0≤ x) (i:let δ := (vᴴ * (finAdeleMat (aᴴ * Q*b)*v'.1)).det;IsUnit δ→ x≤ genIndex δ):x^2≤ genIndex v.1.det^2*(|↑(Algebra.norm ℚ (aᴴ * Q*a).det)| * |↑(Algebra.norm ...
lemma framePair_last_eq_zFormPair_mul (k:T.G):((framePair k).submatrix id (.map (fun _↦𝔰.top) fun _↦𝔰.top))ᴴ * T.splitGram=zFormPair T*linkMatrix k
lemma classCoord_eq_fromBlocks {S:Filling E 𝔰} c:S.classCoord c=fromBlocks 1 0 0 (((S.classCoordX₀ c).fromCols (fromRows 0 1)).fromBlocks 0 0 1)
lemma finrank_link (γ : S.G E):finrank E (link γ) = 𝔰.k+1
-- ... (+46 more declarations in src/New/Filling/BoxPartition.lean)
```

### `New.Filling.CrudeBoundDefs`
- **Imports (1):** `New.Filling.LevelBridge`
- **Declarations:** `1` theorems/lemmas, `18` definitions/structures
```lean
def Filling.vectorFixer {i} (w:S.chosenPlaces i) (d:_×{v:_→ ResField w.1 // v≠0})
def Filling.FixesNormAtLeast s x
def Filling.fixingSet Sg (d:∀ _,_)
abbrev Filling.zFormPair
lemma Filling.reduction_apply_congr {k} l i w {a b} (h : k.1.1 a b=l.1.1 a b) : S.reduction k i w a b=S.reduction l i w a b
-- ... (+14 more declarations in src/New/Filling/CrudeBoundDefs.lean)
```

### `New.Filling.DegreeBounds`
- **Imports (1):** `New.Seesaw.BesselGeneric`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma Data.exists_last_stage_map {P} (D:Data P) {M} e:∃ R:D.Stage M→ₗ[ℂ] _,(∀ {ϑ Ψ y} {φ : D.Column},liftChainY ϑ M y=R (chainComb ϑ Ψ D.translateDatum M φ)→ ι ϑ y=Bμ ϑ Ψ φ)∧∀ t,∃ C,∀ x {ψ} {F:_→ ℂ},(∀ k,F ((D.lastGrading e).inclX k)=algFormCoeff 1 t ψ (.blockEmb (e := .refl _) Sum.elim_one_one.symm (k,1)))→(D.lastGrading e).ratBessel....
```

### `New.Filling.EichlerFlag`
- **Imports (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.General.Topology.LocalDefs`
- **Declarations:** `9` theorems/lemmas, `12` definitions/structures
```lean
def latMiddleGram {R} [CommRing R] (𝔰 : Shape) (N:R) : 𝔰.Form R
def middleBaseChange
def besselLatticeBasis:GL 𝔰.BesselIndex R
def frameDisc Z
lemma gram_besselLatticeBasis:p*star ↑p=N→(besselLatticeBasis 𝔰 p).1ᴴ * (𝔰.middleGram N).splitGram*besselLatticeBasis 𝔰 p=(latMiddleGram 𝔰 N).splitGram
lemma SieveSystem.pi (K:SieveSystem u ι n J ψ En Λ β) [SFinite (@volume C _)] {ι' Λ'} {J' En' γ : τ→ _} (H:∀ v,SieveSystem unitOrOne ι' n (J' v) wave (En' v) Λ' (γ v)):SieveSystem (Prod.map (unitOrOne∘·) u) (.map (ι'∘·) ι) n (fun i p q↦(∏ v,J' v i ((·.1 v)∘p) ((·.1 v)∘q))*J i ((·.2)∘p) ((·.2)∘q)) (fun x↦(∏ v,wave (x.1 v)) * ψ x.2) ((∏ ...
lemma SieveSystem.q4 (K:SieveSystem u ι n J ψ En Λ β) {i} (hi:i≤n) (a : τ→ _) : let F c
lemma SieveSystem.q5 [TopologicalSpace C] [FirstCountableTopology C] (K:SieveSystem u ι n J ψ En Λ β) {i} (h:i≤n) (b:C→ τ→ ℕ→U) {c:C→U} (e:∀ x p,b x p i=c x):let F x
-- ... (+13 more declarations in src/New/Filling/EichlerFlag.lean)
```

### `New.Filling.FillingAdmissible`
- **Imports (2):** `Lib.Adelic.Adeles.FinitePlaceDensity`, `New.Filling.DegreeBounds`
- **Declarations:** `71` theorems/lemmas, `22` definitions/structures
```lean
noncomputable def ji {A : Type} {𝔰} [CommRing A] [StarRing A] (π : Aˣ) t x
noncomputable abbrev Level.congGroup
structure IntegralPlace.IsLatticeLevel
class IntegralPlace.IsStdLevel (F : Level ι T (m + 1)) extends P.IsLatticeLevel F
lemma jj (hN : π * star ↑π = N) : let J
lemma continuous_tailVector : Continuous fun z : A × (𝔰.κ → A) ↦ ji π z.1 z.2
lemma HyperbolicBasis.jk [IsHermUnit (latMiddleGram 𝔰 N).splitGram] (F : HyperbolicBasis ι (latMiddleGram 𝔰 N) m) (hN : π * star ↑π = N) {Φ : _ → ℝ≥0} (hΦ : Continuous Φ) (cΦ : HasCompactSupport Φ) {c} (hc : ∫⁻ e, Φ e ∂F.floorQuadric 𝔰.top < c) : ∀ᶠ S in (𝓝 0).smallSets,MeasurableSet S→∫⁻ τ,∫⁻ y in {y | star y ⬝ᵥ y - ((π * star π)⁻¹ * ...
lemma IntegralPlace.jl {N} [IsHermUnit (latMiddleGram 𝔰 N).splitGram] (hN : N∈R∧star N=N) (hg : g.1∈R∧star g.1=g) (hm : 𝔰.k=card ι + 2 * m + 1) : ∃ F : Level ι (latMiddleGram 𝔰 N) m,P.IsLatticeLevel F∧F.g=g
-- ... (+85 more declarations in src/New/Filling/FillingAdmissible.lean)
```

### `New.Filling.FillingTheorem`
- **Imports (3):** `New.Filling.BlockBound`, `New.Filling.RowDimension`, `New.Seesaw.UnfoldingStages`
- **Declarations:** `28` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def zm (v:n→H)
def IsSpread {W} [AddCommMonoid W] [Module ℂ W] (B:S→V→ₗ[ℂ] W) η
noncomputable def Data.poincare:D.Column→ₗ[ℂ] D.principalForms (D.spaceY 0)
lemma zk f (h:∀ a b, ⟪u a,v b⟫_ℂ=f (a⁻¹*b)) : ⟪∑ a,u a,∑ a,v a⟫_ℂ = card G*univ.sum f
lemma zl [Fintype k] (π : G→* GL n k) (A:_→Matrix n m k) {Θ} (h0:∀ s,0≤ Θ s) (hu:∀ a b, ⟪u a,u b⟫_ℂ = Θ (a⁻¹*b)) Y (hY:0≤Y) (h:∀ b,∀ v≠0,∑ s with A b *ᵥ v=cond b invTransposeGL 1 (π s)•A b *ᵥ v, Θ s≤Y):card k*∑ s with ((A true)ᵀ * (π s).1*A false).det=0, Θ s≤2*univ.sum Θ + card k^card m * √(card k^card n)*Y
lemma inner_dyadSum {l} [Fintype l] (v:n→H) (w:l→H) : ⟪zm b v,zm b w⟫_ℂ = ∑ x,∑ y,‖⟪w y,v x⟫_ℂ‖ ^ 2
lemma zn [FiniteDimensional ℂ H] (P:EuclideanSpace ℂ n→ₗ[ℂ] H) (R:End ℂ H) (U A:Submodule ℂ _) {ε} (k:∑ x,‖(P.adjoint∘ₗ P - 1) (.single x 1)‖≤ ε) (h:∀ v∈U,P v - R (P v)∈A):finrank ℂ U - ε - ∑ x,‖R (P (.single x 1))‖ ^ 2≤re ⟪zm b (P <| .single · 1),zm b (stdOrthonormalBasis ℂ A ·)⟫_ℂ
lemma exists_few_translates {B : Θ→ V→ₗ[ℂ] W} {η} (hη : 0 < η) (h:IsSpread B η) [Nontrivial V]:∃ t, #t*finrank ℂ V≤5*finrank ℂ W*Real.log (1 + η⁻¹)∧(1 - 4 * η)*finrank ℂ W≤finrank ℂ ↥(⨆ s∈t,(B s).range)
-- ... (+23 more declarations in src/New/Filling/FillingTheorem.lean)
```

### `New.Filling.LatticeChart`
- **Imports (1):** `New.Filling.CrudeBoundDefs`
- **Declarations:** `11` theorems/lemmas, `0` definitions/structures
```lean
lemma continuous_besselFn i:Continuous (S.besselFn · i)
lemma continuous_besselKernel : Continuous (S.besselKernel γ)
lemma enorm_besselKernel y : ‖S.besselKernel γ y‖ₑ = (∏ v,‖(S.besselSys v).W σ (y v)‖ₑ)*∏ v,‖(S.besselSys v).W σ (((S.ratToInf γ)⁻¹*y) v)‖ₑ
lemma enorm_amplitude_le c c' : ‖S.amplitude c c' γ‖ₑ≤ S.amplitudeAbs c c' γ
lemma isIntMatrix_middleBaseChange_mul {m} {l:Matrix _ m _}:(IsIntMatrix (Ô E) (scaleAt S.piBar⁻¹.1 𝔰.k₀*l)→IsIntMatrix (Ô E) (middleBaseChange 𝔰 S.piBar*l))∧(IsIntMatrix (Ô E) (middleBaseChange 𝔰 S.piBar*l)↔IsIntMatrix (Ô E) l∧∀ j,l 𝔰.k₀ j∈Ô E ∙ ↑S.piBar)
lemma forall_inclHFin_sub_one_iff (P:_→_):P 0→((∀ a b,P (((S.inclHFin k).1.1 - 1) a b))↔∀ a b,P ((middleBaseChange 𝔰 S.piBar*((k.1.1 - 1)*scaleAt (star S.piBar⁻¹.1) 𝔰.k₀) :) a b))
-- ... (+5 more declarations in src/New/Filling/LatticeChart.lean)
```

### `New.Filling.LevelBridge`
- **Imports (2):** `Lib.Adelic.Transference.MassBasic`, `New.Filling.BesselSystem`
- **Declarations:** `45` theorems/lemmas, `61` definitions/structures
```lean
structure Filling
abbrev g
abbrev ratMiddle
abbrev latMiddle
lemma map_splitGram_ratMiddle {R'} [CommRing R'] (f:R→+* R'):(S.ratMiddle R).splitGram.map f = (S.ratMiddle _).splitGram
lemma varpi_ne_zero:S.ϖ.val≠0
lemma basisScale_besselFrame:∀ b,S.basisScale v (𝔰.besselFrame b) = S.kappa v^(𝔰.ϱ - b) / √S.N
lemma coe_kappa:S.kappa v=S.g * Φ v S.ϖ / (2 * π * .I)
-- ... (+98 more declarations in src/New/Filling/LevelBridge.lean)
```

### `New.Filling.LinkPairing`
- **Imports (1):** `New.Filling.BoxPartition`
- **Declarations:** `9` theorems/lemmas, `0` definitions/structures
```lean
lemma HasLevel.j2 (h : S.HasLevel j γ):let r
lemma s20_j3 [StablyUnram E] [Fintype τ] {t} (hk : γ∈S.termsOver c t c') (hj:S.HasLevel j γ) {v : Matrix _ τ E} (hv:HasLeftInv v) (hL:colSpan v=link γ):let k
lemma HasIntegralLifts.j4 c':HasIntegralLifts c γ m→let k
lemma HasIntegralLifts.j5 {s} {y:Matrix _ (Fin s) E} {f} (o:mᴴ * S.linkMetric*y=0):HasIntegralLifts c γ (finAdeleMat (fromCols m y)*f.1)→∃ᵉ (a) (v) (z:Matrix τ _ (𝔸f E)),HasIntegralLifts c γ (finAdeleMat m*a.1)∧HasIntegralLifts c γ (finAdeleMat m*z+finAdeleMat y*v.1)∧S.linkDiscSq m a*S.linkDiscSq y v=S.linkDiscSq (fromCols m y) f
lemma HasLevel.j6 (h:S.HasLevel j γ):∃ a y,(a⊕ᵥ -1⊕ᵥ (0⊕ᵥ y):_→E)∈link γ∧S.termDisc γ = leadingMinor (S.frameProducts γ) j*star (leadingMinor (S.frameProducts γ) j)*(1 - star (y ())*y ())
lemma one_le_xRowsIndex_and_saturationIndex (h : γ∈S.termsOver c s c') (hc:S.HasLevel j γ):1≤S.xRowsIndex j (S.termPosition c c' γ)∧1≤S.saturationIndex (S.termPosition c c' γ)∧0 < S.classGauge j c c' γ
-- ... (+3 more declarations in src/New/Filling/LinkPairing.lean)
```

### `New.Filling.NearTerms`
- **Imports (5):** `Lib.General.Algebra.LatticeComplement`, `Lib.Shimura.IntegralModel.NeatLevel`, `New.Filling.LatticeChart`, `New.Filling.StableCells`, `New.RealPlace.FrameNorm`
- **Declarations:** `40` theorems/lemmas, `3` definitions/structures
```lean
noncomputable abbrev finAdeleMat
noncomputable def sublatticeBasis (hs:finrank E V=s:=by rfl):{m // IsPrimitiveMatrix (Ô E) (H*m)∧∃ᵉ (y:Matrix _ (Fin s) E) (a:GL (Fin s) (𝔸f E)),HasLeftInv y∧colSpan y=V∧m=finAdeleMat y*a.1}
noncomputable def sublatticeDisc
lemma finAdeleMat_conjTranspose:finAdeleMat Mᴴ = (finAdeleMat M)ᴴ
lemma map_conjTranspose (φ : E→+* ℂ):Mᴴ.map φ = (M.map φ)ᴴ
lemma finAdeleMat_smul (a:E):finAdeleMat (a•M)=(a : 𝔸f E)•finAdeleMat M
lemma mul_eq_zero_of_range_le_ker [Fintype τ]:colSpan y≤A.mulVecLin.ker→ A*y=0
lemma exists_basis_extend_ker [Fintype σ] {x} (h:(A*x).det≠0) {L} (hL:colSpan x≤L):∃ s y,finrank k (SubmoduleElem (L ⊓ A.mulVecLin.ker))=s∧HasLeftInv (x.fromCols y)∧colSpan (x.fromCols y)=L∧colSpan y≤L∧A*y=0∧∀ t:Fin s→k,y *ᵥ t∈colSpan x→t=0
-- ... (+35 more declarations in src/New/Filling/NearTerms.lean)
```

### `New.Filling.PoincareSeries`
- **Imports (3):** `New.DiscreteSeries.BesselExistence`, `New.Filling.AmplitudeSums`, `New.Seesaw.GradingsOfY`
- **Declarations:** `11` theorems/lemmas, `9` definitions/structures
```lean
structure Fits (l kw:_→_) (Y:Grading V S.N _ _) (η : Gf E 𝔰.κ)
def stdPrincipalLevel:OpenSubgroup (Gf E 𝔰.BesselIndex)
def ratEquiv:S.G E≃* V.Γ
def adelicEquiv:_root_.G E ε≃* S.G (𝔸 E)
lemma adelicEquiv_ratEquiv γ : X.adelicEquiv (X.ratEquiv γ) = S.ratToAdelic γ
lemma realHomeo_mul g':X.realHomeo (g*g').1=S.adelicToInf (X.adelicEquiv g)*X.realHomeo g'.1
lemma finiteEquiv_eq_adelicToFin:X.finiteEquiv g.2=(S.inclHFin η)⁻¹*S.adelicToFin (X.adelicEquiv g)*S.inclHFin η
lemma reduction_finiteEquiv_iff k s:(∃ h,S.reduction ⟨X.finiteEquiv k,h⟩=s)↔∃ h,Kf.reduceFamily _ ⟨k,h⟩=Sigma.uncurry s
-- ... (+12 more declarations in src/New/Filling/PoincareSeries.lean)
```

### `New.Filling.RowDimension`
- **Imports (2):** `New.Rows.Separation`, `New.Trace.GoodFormTransfer`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma Data.decrPosition_paramW {P} (D:Data P) v i:decrPosition (D.paramW v) i=D.basisNumber i
```

### `New.Filling.StableCells`
- **Imports (1):** `New.Filling.CrudeBoundDefs`
- **Declarations:** `13` theorems/lemmas, `0` definitions/structures
```lean
lemma splitGram_mulVec v:T.splitGram *ᵥ v=(v <| eStar ·)⊕ᵥ (T *ᵥ (v <| inr <| inl ·)⊕ᵥ (v <| inl ·))
lemma linkMatrix_mulVec t:linkMatrix γ *ᵥ t=(t <| inr <| inl ·)⊕ᵥ (γ⁻¹.1.1 *ᵥ t <| inr <| inl ·)
lemma isotropicFramePair_mulVec_eq_zero_iff {t}:t∈((isotropicFramePair γ)ᴴ * T.splitGram).mulVecLin.ker↔(∀ a,t (eStar a)=0)∧ ∀ a,(γ⁻¹.1.1 *ᵥ t) (eStar a)=0
lemma mem_link {p}:p∈link γ↔∃ a,(γ.1.1 *ᵥ (a⊕ᵥ (p∘inr⊕ᵥ 0)))∘inr=p∘inl⊕ᵥ 0
lemma IsNormalForm.inv:IsNormalForm j γ→ IsNormalForm j γ⁻¹
lemma Filling.exists_frameImage_eq_of_isNormalForm {j:Fin (𝔰.ϱ + 2)} (h:IsNormalForm j γ) (y:_→F):∃ x y',(∀ a,↑j≤a.1→y' a=y a)∧frameImage 1 *ᵥ x=frameImage γ.1.1 *ᵥ y'
-- ... (+7 more declarations in src/New/Filling/StableCells.lean)
```

### `New.Filling.ThinClasses`
- **Imports (2):** `New.Filling.AmplitudeSums`, `New.RealPlace.VolumeKernel`
- **Declarations:** `12` theorems/lemmas, `6` definitions/structures
```lean
noncomputable def energy
noncomputable def linkEnergy [Side] (R:Set _)
noncomputable def classSize (j:Fin (𝔰.ϱ + 2)) x
noncomputable def boxCutoff
lemma amplitudeSum_split [Side]:S.amplitudeSum T=S.amplitudeSum (T∩Uᶜ)+S.amplitudeSum (T∩U)
lemma energy_add_le (hε : 0 < ε):energy (A+B) Ω≤ (1 + ε)*energy A Ω + (1 + ε⁻¹)*energy B Ω
lemma energy_sub_cut_le:energy (S.amplitudeSum U - S.amplitudeSum (σ := .cut) U) Ω≤ (S.b^30)⁻¹*S.besselEnergy
lemma IsNear.le_classSize_and_cellMass_le {S:Filling E 𝔰} {γ} [ok:S.IsAdmissible] (n:S.IsNear γ) (N:1≤ S.termDiscNorm γ):(S.b^(𝔰.k^3*numInfPlaces E))⁻¹≤ S.classSize ⊤ (S.termDiscNorm γ)∧∏ v,cellMass (S.ratToInf γ v) (S.besselSys v).deg S.boxSize (Fintype.card (S.besselSys v).I)≤ (S.unipCovolume*S.classSize ⊤ (S.termDiscNorm γ) / 2)^2
-- ... (+10 more declarations in src/New/Filling/ThinClasses.lean)
```

### `New.Filling.UnipotentCovolume`
- **Imports (3):** `Lib.General.NumberTheory.FundamentalDomains`, `New.Filling.BoxPartition`, `New.RealPlace.BesselOrthonormal`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma Filling.lintegral_classCutoff_eq_unipCovolume {E} [Field E] [CMType E] [StablyUnram E] {𝔰} (S:Filling E 𝔰) c [S.IsAdmissible] (y:_→_):∫⁻ u,S.classCutoff c fun v↦u v*y v ∂(.pi fun _↦𝔰.besselHaar) = .ofReal S.unipCovolume
```

## New.Forms

### `New.Forms.AuxiliaryPair`
- **Imports (2):** `Lib.Weil.Lift.Staircase`, `New.Rows.StackedDeterminants`
- **Declarations:** `10` theorems/lemmas, `5` definitions/structures
```lean
abbrev LevelPlaces.TwistGL {E} [Field E] [CMType E] (S:LevelPlaces E) n [Fintype n]
noncomputable def LevelPlaces.twistLift (S:LevelPlaces E) (A:TwistGL S n)
noncomputable def AuxPair.levelIndicator y
noncomputable def AuxPair.paramV w i
lemma AuxPair.upsilon_eq_sum : ↑O.auxDatum=∑ A,O.pairThetaKernel.ω ((1,(O.twistLift A).1),1) (modDatum _ _ _ O.levelIndicator vacVector)
lemma AuxPair.pairWeil_upsilon k k' j (h:reduceFamily _ k'=firstBlockHom _ O.incl (reduceFamily O.chosenPlace k)*j.1):O.pairThetaKernel.ω (k,k') O.auxDatum.1=((∏ i,O.ψ _ (reduceFamily O.chosenPlace k i).1.det)⁻¹*O.auxLevelChar j)•O.auxDatum
lemma AuxPair.isHCParam_paramV:IsHCParam O.κ O.detExp O.paramV
lemma realPairWeil_fockLetters (s:r→_) ord γ' (y:GInf E 1) c F:realPairWeil (n':=n) (s:=s) (fun _↦negCount s) γ' (1,y) (fockLetters s ord c F)=fockLetters s ord c (rowSubst (fun τ↦ite (c=1) (y τ).1.1ᵀ (y τ)⁻¹.1.1) F)
-- ... (+7 more declarations in src/New/Forms/AuxiliaryPair.lean)
```

## New.Lift

### `New.Lift.CokernelKillers`
- **Imports (2):** `Lib.PadicHodge.BlochKato.BlochKato`, `New.Lift.HodgeExpansion`
- **Declarations:** `19` theorems/lemmas, `17` definitions/structures
```lean
structure KummerChart.PairingSide (O:Coeffs) extends kerLattice : JumpLattice O
abbrev KummerChart.PairingSide.extLattice
abbrev KummerChart.PairingSide.trivLattice:JumpLattice O
abbrev KummerChart.PairingSide.projTriv:S.extLattice.Hom S.trivLattice
lemma zq:∀ x,S.wittFst (n•x)=n•S.wittFst x+S.trivLattice.wittMap S.kerLattice (.fst ..∘ₗ extensionRep S.α (snd n)∘ₗ .inr ..) (n•S.projTriv.wittMap x)
lemma Pairing.zr x y:n•P.wittPairing x y=P.wittPairing (n•x) (n•y)
lemma Pairing.ScaledCupBounds.of_isSafe {e₁ e₂ e₃ c c'} x w x' (he:e₁+e₂+e₃≤e) (hx:S.projTriv.wittMap x=p^e₁•.mk 1 c) (hw:S.projTriv.wittMap w=p^e₁•.mk 1 c) (hx':S'.projTriv.wittMap x'=p^e₂•.mk 1 c') (H:∀ g:k.galMonoid,(∀ h:k.galMonoid,P.IsSafe e₃ (g•x - x) (g•(h•x' - x')))∧P.IsSafe e₃ (w - x) (g•x' - x')∧P.IsSafe e₃ (g•w - w) (g•(φ•x'...
lemma sum_twoWindows_le {n p d} {c:ℤ} (m H:ℕ) (e:n≤p*m) (hH : |c| + n≤H):(twoWindows n c).sum (padicValInt p · + d)≤(4*m+2)*p.log H+(4*n+2)*d
-- ... (+28 more declarations in src/New/Lift/CokernelKillers.lean)
```

### `New.Lift.ExponentLattices`
- **Imports (1):** `Lib.PadicHodge.WachGamma.GaloisOnFrames`
- **Declarations:** `27` theorems/lemmas, `4` definitions/structures
```lean
def Lift.KummerChart.cost a n
def withExponents:Submodule Ainf L.Ambient
abbrev locLetterPart
def coordRetract
lemma Lift.KummerChart.exists_depth_step (hn:n≠0):∃ g:galMonoid,∃ ω : _ˣ,∃ υ X,g•(k.frobE a).1=↑ω * k.frobE a∧(∀ s:k.S,(k.frobE a).1∣g•s - s)∧(k.frobE a).1∣υ * X - p^cost a n∧zTau*X=(ω ^ n).1 - 1
lemma Lift.KummerChart.exists_depth_step_zero:∃ t:Fin (p^cost a 0)→ galMonoid,∀ (g:galMonoid) (s:k.S),(k.frobE a).1∣g•∑ l,t l•s.1 - ∑ l,t l•s.1
lemma valueAt_zero:L.valueAt 0 μ x = μ x
lemma zs:(k.frobE a).1•x∈kisinLocAinf↔x∈kisinLocAinf
-- ... (+23 more declarations in src/New/Lift/ExponentLattices.lean)
```

### `New.Lift.ExponentTheorems`
- **Imports (2):** `Lib.PadicHodge.Crystalline.GoodCriterion`, `New.Lift.CokernelKillers`
- **Declarations:** `37` theorems/lemmas, `17` definitions/structures
```lean
noncomputable abbrev Lift.KummerChart.wK {p:ℕ} [ThePrime p] [Γ:GroupOverGp p] {k:KummerChart Γ} O:JumpLattice O
abbrev kJ:S.Hom S.extLattice
noncomputable abbrev wJ
noncomputable def qZ o
lemma kU (i:Letter):i.stepBack 0=i
lemma wL:∀ y,wittFst _ (S.kJ.wittMap y)=y∧S.projTriv.wittMap (S.kJ.wittMap y)=0
lemma wX {u v:_→ _} (h:∀ i,u i∈S.extLattice.letterPart i∧v i∈S'.extLattice.letterPart i) (f:∀ i,P.IsSafe κ (u i) (v i)):P.IsSafe κ (∑ i,u i) (∑ i,v i)
lemma kM (W:Submodule BdRPlus _) {μ} (h:μ∈S.forms) (m:∀ t,μ (.mk 1 t)∈W):∃ ν∈S.extLattice.forms,S.extLattice.ainfLattice≤ (W.restrictScalars _).comap ν∧ν∘ₗS.kJ.wittMap=μ
-- ... (+46 more declarations in src/New/Lift/ExponentTheorems.lean)
```

### `New.Lift.HodgeExpansion`
- **Imports (1):** `New.Lift.ExponentLattices`
- **Declarations:** `14` theorems/lemmas, `5` definitions/structures
```lean
abbrev s21_z0
def s21_q6
abbrev s21_v7 (lo hi:ℕ→ ℤ→ ℤ) a u
abbrev wittPairing:A.Ambient→ₗ[WittCFlat] L.Ambient→ₗ[WittCFlat] C.Ambient
lemma jF (hk:IsUnramified):(↑p∣n→ n=0)→ k.cost a n≤ 3*a
lemma zU {lo hi} (hx:x∈withExponents i lo) (H:x∈s21_q6 (withExponents i hi)):x∈withExponents i (s21_v7 lo hi)
lemma jY (c:localFieldOf k.Γ'):∀ g:k.galMonoid,g•(c:BdR)=c
lemma kR a n:∃ m,∃ t:Fin m→ galMonoid,∃ υ:Ainf,∀ x∈kisinLoc,∀ μ∈L.forms,(∃ c:localFieldOf Γ',valueAt a μ x-c∈hodgeFil n)→ ∃ c:localFieldOf Γ',valueAt a μ (p^cost a n•x+∑ l,υ•zTauUnit⁻¹•(t l•x-x))-c∈hodgeFil (n+1)
-- ... (+11 more declarations in src/New/Lift/HodgeExpansion.lean)
```

## New.Main

### `New.Main`
- **Imports (3):** `Lib.Analytic.QuadraticTwist.ZeroFreeTwist`, `New.Endgame.LongForms`, `Statements`
- **Declarations:** `11` theorems/lemmas, `0` definitions/structures
```lean
lemma entireL_ne_zero_of_primeError_le {M} [NeZero M] {a:ZMod M} {β} (hβ : 1 / 2 < β) (ha:IsUnit a) (h:∀ d:Primes,d=a→ (d.1 % 8=7∧M.Coprime d)∧∀ᶠ x in atTop,primeError d M x≤ x^(β - 1)) ρ (hρ : β < ρ.re) (χ : DirichletCharacter ℂ M):entireL χ ρ≠0
lemma IsPolar.eventually_moment_le {E r} (h:IsPolar E r):∀ᶠ R in 𝓝[>] 3,∀ᶠ t in atTop, (∀ v≥ 0, |E v|≤ t*v.exp)∧∀ k,let F v
lemma IsPolar.exists_window_sub_mul_le {E r E' r'} (h:IsPolar E r) (h':IsPolar E' r'):∀ᶠ t in atTop,∀ X∈Icc 0 t.exp,∃ u∈Icc t (t^2),E u - X*E' u≤ (-t).exp
lemma exists_three_term_free {G H} [CommGroup G] [CommGroup H] (φ : G→* H) c g (n M L:ℕ) (hL:0 < L) (h:(L*M)^n≤ orderOf (φ g)):∃ T,(∀ σ∈T,∃ e, σ = c*g^e)∧(M^n / (n*M^2):ℝ)≤ #T∧∀ i j,0 < i→ i < j→ j≤ L→ ∀ σ∈T,∀ τ∈T,∀ ρ∈T, φ (τ / σ)^j = φ (ρ / σ)^i→ φ (τ / σ)=1
lemma exists_mul_principal {K} [Field K] [NumberField K] {I J:Fin (classNumber K+1)→ FinPlace K} (H:∀ i,((I i).1*(J i).1).IsPrincipal):∃ i j,i≠j∧((I i).1*(J j).1).IsPrincipal
lemma exists_data P {ε : ℝ} (e0:0 < ε / 6) (e1 : ε < 1 / 100):∀ᶠ x in atTop,∃ D:Data P,D.x=x∧log D.x₁=x^(ε / 6)∧(1e6*log x)^2≤ log D.x₁∧ log (log D.b) = ε * log x∧towerDeg D.s / log D.b≤ #D.thick
-- ... (+5 more declarations in src/New/Main.lean)
```

## New.Patching

### `New.Patching.OnePrimeTie`
- **Imports (3):** `Lib.GaloisRep.LocalGlobal.TypeFrobenius`, `Lib.LocalGL.TaylorWiles.AuxPlaceOperators`, `New.Selmer.RibetFirstOrder`
- **Declarations:** `8` theorems/lemmas, `2` definitions/structures
```lean
def zO:(ZMod m→ ℤ)→+ R
noncomputable def BaseLevel.jC (P:EllAdicIntegers[X]) (h g:Gal(Ω/E)):D.heckeAlgebra L
lemma kP {E} [Field E] [NumberField E] {w:FinPlace E} N [NeZero N] {m} (hm:m∣w.q-1) {u h} (hu:∀ z,z∈Subgroup.zpowers ((LocInt w).unitGroupToResidueFieldUnits ⟨u,h⟩)):∃ (H:Subgroup (GL (Fin N) (ResField w))) (a:H→* Multiplicative (ZMod m)) (lg d:_→ _),∃ γ,(∀ g:Kw _ w,(reduceGL g∈H↔g.1∈blockParahoric (min 1))∧(∀ h,a ⟨reduceGL g,h⟩=lg (g....
lemma vO f g:ρ g*zO ρ c f=zO ρ c (f <| · - (c g).toAdd)
lemma qK {ι} (B:_→+ R) (f g:ι→ ℤ) (h:∀ x,(g x:ZMod m)=f x):σ (B f)=σ (B g)
private lemma k5 (a:H→* Multiplicative (ZMod m)) (B:_→+ R) (hB:∀ f (p:H),B f*ρ p=B (f <| · - (a p).toAdd)) (𝒜:Subring R) (hρ:∀ g,ρ g∈𝒜) (h𝒜:∀ f,B f∈𝒜) {A} {ac:A→ R} (hc:∀ {x},x∈𝒜→ ∀ t,Commute (ac t) x) {Ψ L γ} {n k:ℕ} (hΨ : ∑ p:H,ρ ↑p⁻¹*Ψ*ρ p=n) (hX:∀ p∈H,ρ p*B 1=B 1) (h:L*B 1=0) (hL:∀ g,L*ρ g=L) (tf:IsSMulRegular R (Fintype.card Γ)) (...
lemma BaseLevel.k4 {j} {r s:D.heckeAlgebra Q.w} {Γ} [Group Γ] [Fintype Γ] {ρ:Γ→* D.integralEnd Q.w} {c g b} k i (B:_→ₗ[ℂ] _) (hρ:∀ g,ρ g∈D.localOps Q j) (hb:∀ y,b.1 y=B ((zO ρ c g).1 y)) (f:ZMod (ℓ^ν)→ ℂ) (h:∀ x (ψ:AddChar _ ℂ) z,z.1∈x.1.1→ (∀ g,(ρ g).1 z=ψ (c g).toAdd•z)→ z.1≠0→ ψ k≠i→ ιℓ.symm (r.1 x)•z.1=ιℓ.symm (s.1 x)•B z) (e:∀ x,f...
lemma BaseLevel.charpoly_mem_heckeAlgebra g i:(N ·.1 g |>.1.charpoly.coeff i)∈D.heckeAlgebra L
-- ... (+2 more declarations in src/New/Patching/OnePrimeTie.lean)
```

## New.RealPlace

### `New.RealPlace.BandLimits`
- **Imports (4):** `Lib.DiscreteSeries.Bruhat.ComplexFloorMeasure`, `New.Filling.StableCells`, `New.RealPlace.BesselOrthonormal`, `New.RealPlace.LocalTheorem`
- **Declarations:** `11` theorems/lemmas, `7` definitions/structures
```lean
structure RealPlaceSizes (𝔰:Shape) ρ s (b:ℝ)
noncomputable def RealPlaceSizes.complexLevel:Level {i // i≠𝔰.k₀} (𝔰.middleGram (1:ℂ)) 0
noncomputable def RealPlaceSizes.j9
noncomputable def RealPlaceSizes.gauge (hF:RealPlaceSizes 𝔰 ρ s b) (hρ:ρ≤ L:=by rfl) : Gauge hF.complexLevel
lemma RealPlaceSizes.vX:(hF.j9≠0∧hF.j9 ≠ ∞)∧hF.complexLevel.groupMeasure=hF.j9•ℙ∧(∀ f,Measurable f→ besselU.FixesLeft f→ ∫⁻ g,f g ∂hF.complexLevel.upperMeasure 0=hF.j9 * ∫⁻ g,f g ∂besselQuotMeasure) ∧ .ofReal (volU 𝔰.k/volU 𝔰.r)*hF.j9≤ 1
lemma vM {m ι:Type} [Fintype m] [Fintype ι] (C:Matrix m ι ℂ) (_:card ι=s+1+3*𝔰.n) (h4:4≤ L) (_:C.rank≤ 3*𝔰.n) (c:card ι≤ L):∃ (D:Finset ι) (O:Matrix ι D ℂ),C*O=0∧Oᴴ*O=1∧∀ j,∫⁻ u in {u | ∀ i,‖u i‖≤ L^j},(.ofReal (‖star (Oᴴ *ᵥ u)⬝ᵥOᴴ *ᵥ u‖/36))⁻¹^s≤ (.ofReal L^2)^(99*𝔰.n*(j+1))
lemma RealPlaceSizes.wA (hF:RealPlaceSizes 𝔰 ρ s b):4≤ ρ
lemma z2:hF.complexLevel.IsCut F
-- ... (+10 more declarations in src/New/RealPlace/BandLimits.lean)
```

### `New.RealPlace.BesselCut`
- **Imports (2):** `New.DiscreteSeries.BesselExistence`, `New.RealPlace.OpenCellBound`
- **Declarations:** `2` theorems/lemmas, `0` definitions/structures
```lean
lemma IsBesselFunction.hasSchurBound_of_convolve_eq (hg:l.HasLargeGap A) (hL:∀ a,|l a|≤ L) {F} (hW:IsBesselFunction (I:=I) rep F) (h2:Integrable F besselQuotMeasure) (B:ℝ):let e
lemma HasPeakAt.exists_cut_isCutPair (hg:l.HasLargeGap A) {L:ℕ} (hL:∀ a,|l a|≤ L) f [NeZero f] {n Y b x} (H:HasPeakAt (I:=I) l rep Y x (b^n)) (hR:besselSize x≤ b^(5*𝔰.n)) (b2:2000≤ b) (hM:n+99*𝔰.r^2≤ 𝔰.r^3) (hb:𝔰.r+L+1≤ b^4) (hf:3*𝔰.r^3*f≤ A):∃ F V : C(_,_),convolve F (l.formalDegree*l.psiInFrame ·)=F∧IsCutPair b f rep (·.rec F V)
```

### `New.RealPlace.BesselOrthonormal`
- **Imports (4):** `Lib.DiscreteSeries.Bessel.BesselNormInvariance`, `Lib.DiscreteSeries.Bessel.RealMeasures`, `Lib.General.Analysis.HolomorphicIntegral`, `New.RealPlace.FrameNorm`
- **Declarations:** `27` theorems/lemmas, `12` definitions/structures
```lean
def jU
def Shape.j1
def zM
def jP P
lemma vP (h:det Z≠0):gramDiscReal Z=‖det Z‖^2*zM Z
lemma jD:Z∈j1↔0< gramDiscReal Z
lemma kY:Continuous (@gramDiscReal 𝔰)
lemma jO:IsOpen 𝔰.j1
-- ... (+31 more declarations in src/New/RealPlace/BesselOrthonormal.lean)
```

### `New.RealPlace.FrameNorm`
- **Imports (1):** `New.Filling.BesselSystem`
- **Declarations:** `19` theorems/lemmas, `0` definitions/structures
```lean
lemma wU:Continuous (@frameVector 𝔰 · a)
lemma frameVector_mul (hs:s∈besselU0⊔besselH):frameVector (s*y)=frameVector y
lemma frameVector_eq_sum (hs:s∈besselU):frameVector y a=∑ b,frameMatrix s b a•frameVector (s*y) b
lemma norm_frameVector_le:‖frameVector y a‖≤ ‖y.1.1‖
lemma norm_sum_le_mul_norm_sum_frameVector {ι} [Fintype ι] (e c:ι→ _) i:‖∑ a,c a*s.1 i (𝔰.besselFrame (e a))‖≤ ‖(s*y).1.1‖*‖∑ a,c a•frameVector y (e a)‖
private lemma k9 (hs:s∈besselS):besselSize y≤ ‖(s*y).1.1‖+1
-- ... (+13 more declarations in src/New/RealPlace/FrameNorm.lean)
```

### `New.RealPlace.LocalTheorem`
- **Imports (2):** `New.Filling.BesselSystem`, `New.RealPlace.WeightPlancherel`
- **Declarations:** `20` theorems/lemmas, `11` definitions/structures
```lean
def Level.headDensity (_:Level ι T m)
abbrev translatePairing d x y
structure Place.IsBessel (η:Aˣ):Prop extends IsBoundedMeasurable W
structure Level.IsCut:Prop extends P.IsBessel W F.g⁻¹
lemma frameGram_diag_mul {b:Fin 𝔰.n} (h:x∈unitriGroup (b+1)⊓GT b) y:T.frameGram (x*y).1.1 b b=T.frameGram y b b∧T.frameGram (y*x).1.1 b b=T.frameGram y b b
lemma Gauge.pivotModulus_sq_le_of_capped {k d ε l g} (hK:F.IsPairingKernel j k d) (hx:x∈F.positions) (hc:∀ σ∈GT l,k (σ*g) (σ*(g*x))≠0→ ∃ a:Fin _,l≤ a∧volume (F.floorValues a (σ*g) x)≤ ε):F.pivotModulus l k g (g*x)^2≤ ε^F.volumeExponent*(Γ.Λ^(10^4*𝔰.n))^(𝔰.ϱ-l)*(F.weightedSquareSum k x l g/F.floorWeight l g x)
lemma Gauge.v4 [F.groupMeasure.IsHaarMeasure] {k d c} (hK:F.IsPairingKernel j k d) (hj:j≤ 𝔰.ϱ) (e:(∏ l∈.range 𝔰.ϱ,Γ.wB l)*∫⁻ g,∫⁻ y,‖k g y‖ₑ^2 ∂F.upperMeasure 0 ∂F.upperMeasure 0=c):∫⁻ x in Γ.positionsOfSize,F.selfNorm j k x ∂F.groupMeasure≤ 𝔰.n*c
lemma Level.enorm_floorForm_le ω:‖F.floorForm j p q W ω‖ₑ≤ F.headDensity j p q*∫⁻ x,F.formModulus j p q W x ω ∂F.groupMeasure
-- ... (+23 more declarations in src/New/RealPlace/LocalTheorem.lean)
```

### `New.RealPlace.OpenCellBound`
- **Imports (2):** `New.Filling.StableCells`, `New.RealPlace.BesselOrthonormal`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma BesselSystem.open_cell {𝔰 B f ρ γ y} (X:BesselSystem 𝔰 B f) (hγ:0< gramDiscReal (realFrameGram γ)) (hy:y∈frameBox ρ) (hz:γ⁻¹*y∈frameBox ρ) (hρ:B≤ ρ):∃ A n m,∃ t:U (1:Matrix 𝔰.κ 𝔰.κ ℂ)×(𝔰.middleGram (1:ℂ)).besselU0→ _,IsCompact A∧Measurable t∧IsL2Contraction m (volume.restrict A) n (fun (i,j) x y↦X.W .full (γ*t x*y) i*conj (X.W .f...
```

### `New.RealPlace.VolumeKernel`
- **Imports (1):** `New.Filling.LinkPairing`
- **Declarations:** `10` theorems/lemmas, `2` definitions/structures
```lean
def frameVolume
def frameX₀Part
lemma tsum_inv_index_pow_le_of_congr [StablyUnram E] {α π σ τ:Type} {x:ℝ≥0∞} [Fintype σ] [Fintype τ] [Fintype π] {c:(𝔸f E)ˣ} (hc : ↑c∈Ô E) {B:Set α} (Y:α→ Matrix σ π _) (hY:∀ a∈B,IsIntMatrix (Ô E) (Y a)) {m:Matrix π τ _} (hm:IsPrimitiveMatrix (Ô E) m) {s} (e:τ⊕Fin s≃π) {K} (hK:c•intVectors ..≤ K) (n:α→ ℕ) (hn:∀ a∈B,submoduleIndex K (co...
lemma HasLevel.jG (h:S.HasLevel j γ) (b:Fin _) (hb:b.1< j→ b=𝔰.top):let y
lemma col_eq_zero_of_norm_lt_one {n} {l:Matrix 𝔰.κ n E} (h:IsIntMatrix (Ô E) (S.classCoordX₀ c*finAdeleMat l)) {i} a (H:∀ v,∑ a,‖Φ v (l a i)‖^2< 1):l a i=0
lemma IsLabelledTerm.eq_of_frameImage_eq [S.IsAdmissible] {j t p p' u u'} (hu:u∈S.classUnip₀ c) (hu':u'∈S.classUnip₀ c):S.IsLabelledTerm j c t p→ S.IsLabelledTerm j c t p'→ frameImage (u*p.2).1.1=frameImage (u'*p'.2).1.1→ p=p'
lemma HasLevel.exists_frameImage_toRows₂_eq_add [StablyUnram E] {c' c'' γ γ' j ι} [Fintype ι] (q:ι ↪ _) (h:S.HasLevel j γ) (H:∀ a∉Set.range q,↑j≤ a.1) (h':S.HasLevel j γ') (e:S.frameProducts γ'=S.frameProducts γ):let ξ
lemma frameVolume_pos:0< frameVolume γ
-- ... (+4 more declarations in src/New/RealPlace/VolumeKernel.lean)
```

### `New.RealPlace.WeightPlancherel`
- **Imports (2):** `Lib.DiscreteSeries.Bruhat.BigCell`, `Lib.DiscreteSeries.CuspKernel.CircleMean`
- **Declarations:** `85` theorems/lemmas, `30` definitions/structures
```lean
structure Size
noncomputable def weylRatio j p q
def vecsOfSize i
def HasMatSize i (X:Matrix l n A)
lemma s21_k8:(weylRatio j p q:T.G).1.1=diagonal fun i↦ite (floorOf i< j⊓𝔰.ϱ) (ite (level i< 𝔰.ϱ) (p (floorOf i)/q (floorOf i)).1 (star (q (floorOf i)/p (floorOf i)).1)) 1
lemma wQ:(weylRatio j p q:T.G)⁻¹=weylRatio j q p
lemma card_succ_le_floorOf:card {i:𝔰.BesselIndex // a+1≤ floorOf i}=𝔰.k+1+2*(𝔰.ϱ-(a+1))
lemma IsHead.wG:S.IsHead j p→ S.IsHead j (star p)
-- ... (+107 more declarations in src/New/RealPlace/WeightPlancherel.lean)
```

## New.Rows

### `New.Rows.Carrier`
- **Imports (2):** `New.Exchange.ExchangeTheorem`, `New.Rows.StackedDeterminants`
- **Declarations:** `10` theorems/lemmas, `4` definitions/structures
```lean
abbrev blockSigns:b→ ℤˣ
def posBlockEmb:GInf E (1:m→ _)→* GInf E (blockSigns j)
def matchedPoly
private abbrev v8
private lemma c9 k:(posBlockEmb j k τ)⁻¹.1.1=posBlockEmb j k⁻¹ τ∧↑(posBlockEmb j k τ)∈blockDiagAlg (blockSigns j)∧principalMinor (posBlockEmb j k τ) (blockSigns j · = 1) = (k τ).1.1.det∧principalMinor (posBlockEmb j k τ) (blockSigns j · = -1)=1
lemma card_neg_blockSigns:card {i // blockSigns f i = -1}=card l
lemma realPairWeil_stackedDetProd k u : realPairWeil γ 0 (posBlockEmb j k,u) (v8 j (stackedDetProd e fun τ↦(η τ · * (k τ).1.1⁻¹ᵀ)))=(∏ τ,(k τ).1.1.det^card (ι τ))⁻¹•v8 j (stackedDetProd e η)
lemma real_matching:∃ Q₀,∀ v,∃ κ,∀ (ℓ : _→ _→L[ℂ] ℂ) (ℓ':_→ₗ[ℂ] ℂ),(∀ g x w, ℓ g (realPairWeil γ 0 x w) = ℓ (g*x.1) w)→ (∀ x Q,realPairWeil (s:=blockSigns f) γ 0 (1,x) (polyVector _ Q₀)=polyVector _ Q→ ℓ x v = ℓ' Q)→ ∀ η, κ * ℓ 1 (v8 j (stackedDetProd e η)) = ℓ' (matchedPoly (ι := ι) f j η)
-- ... (+6 more declarations in src/New/Rows/Carrier.lean)
```

### `New.Rows.ComparisonForms`
- **Imports (2):** `New.Filling.FillingTheorem`, `New.Rows.RowVolume`
- **Declarations:** `5` theorems/lemmas, `8` definitions/structures
```lean
noncomputable def loss
abbrev smallHookNumber
def SmallFormValues
abbrev Data.Tables
lemma q2 (L:DividedLattice O) {κ h v g S} {f:l→ n} (hl:HasColumnsBelow n l κ) (hS:∃ K:GL l O.chosenModulusSq.ResRing,∀ i,∀ j∉S,V.genResidue*(L.reducedInverse.submatrix id f*K.1) i j=0) (e:g⁻¹.1.1.submatrix id f=inclMatrix _ f*h⁻¹.1.1):‖schur κ (fun τ↦((g*L.γ)⁻¹.1.1.submatrix id f).map (adeleExtension (weightEmbedding ιₚ τ))) *ᵥ ιₚ∘v‖≤ ...
lemma kO {s L} (H:V.IsGlued s L) h y η:weylGauge O.κ O.detExp (U.block V.ε h*L.γ) (cartanProduct V.ε 1 y η)≤ ‖(M:ℂ_[p])‖⁻¹^V.loss*(weylGauge _ 0 h.1 y*weylGauge (ι:=⟨ιₚ.comp conj⟩) _ 0 h.2 (star η))
lemma zS s:∀ g,classAut (stdSpace ..).embFin.range (rowFixingLevel _ ((zV j ϑ).zD s) (zV j ϑ).fixedEmb) g = ⊥
lemma kG {κ} (e:∀ i g,D.fNatural j i g=κ*cosetKernelSum _ (bigChar ϑ j) ((zV j ϑ).zD i.1) (.trans inl inl) (lineMultiplier ϑ j i) g) F ζ:conj κ*inner ℂ F ((D.goodLift ϑ j).adjoint (comparisonForm j ϑ ζ))=Nat.card (zV j 1).qC*D.gProd^(zV j 1).loss*conj (v5 j).1*∑ i,conj (cf_v9 j 1 i).1.weilScalar*∫ g,conj (F.1.1 g*D.fNatural j i g)*tabl...
-- ... (+5 more declarations in src/New/Rows/ComparisonForms.lean)
```

### `New.Rows.GluedFormTheta`
- **Imports (2):** `New.Columns.SizeEstimates`, `New.Rows.MemberKernels`
- **Declarations:** `9` theorems/lemmas, `7` definitions/structures
```lean
structure DividedLattice {E r n} [Field E] [CMType E] [Fintype r] [Fintype n] (O:AuxPair E r n)
noncomputable def DividedLattice.reducedInverse
noncomputable def DividedLattice.weilScalar:ℂ
noncomputable def DividedSplitting.zD
lemma Data.depth_indicator_jet {P} (D:Data P) (m:_→ ℕ) (hm:∀ σ,D.nominalWeight σ≤ m σ∧m σ≤ D.nominalWeight σ+D.x^42):∃ t≠0,(∀ σ:ℂ≃+* ℂ,‖σ t‖≤ exp (D.f*D.m/D.k*D.b))∧∀ 𝔪,𝔪.ideal = .span {D.piGBar}→ ∀ p [Fact p.Prime] [PadicPlace p],∃ α x₀,(∀ σ,∑ i,α (σ,i,())=m σ)∧p^(-D.forcedPart p)≤ ‖ιₚ (P.vacuumScale D.s^12/t*(∏ σ,(m σ)!)*coeff α (Spa...
lemma DividedLattice.reduceAt_conj_eq_one j (t:O.chosenModulusSq.reductionK₀ j=1):∃ h,∀ i,Kf.reduceAt (O.chosenPlace i) ⟨L.γ⁻¹*j.1*L.γ,h⟩=1
lemma DividedLattice.kW (C G:Matrix n n (Ô E)) (h:C*G=O.genIntAdele•1):∃ L:DividedLattice O,L.reducedInverse=G.map O.chosenModulusSq.reduction
lemma kQ:rowFixingLevel _ (V.zD s) V.fixedEmb≤ levelOf O.chosenPlace ⊥
-- ... (+8 more declarations in src/New/Rows/GluedFormTheta.lean)
```

### `New.Rows.LiftVolumeHeight`
- **Imports (1):** `New.Rows.ComparisonForms`
- **Declarations:** `12` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def Pair.xiSum ϑ (F:_→ X.auxPair.FormV)
noncomputable def compressedGramOp (L:Submodule ℂ V) (gl:T→ₗ[ℂ] V):End ℂ L
lemma exists_twisted_classSum_ge [Field E] [CMType E] (w : κ→ _) S (hS:∀ i,w i∈S) (ι : ℂ→+* ℂ_[l]) (s:Gf E Unit→ ℂ) {Γ K} (hΓ : stdRatPoints≤ Γ) (hK:levelOf w ⊥≤ K) [HasFiniteType Γ K] (a:∀ g,classAut Γ K g = ⊥):∃ z,∃ χ : tameChars S, ‖ι (s 1)‖≤ ‖ι (classSum Γ K (fun g↦χ.1.1.1 (detFin 1 (g*z))*s (g*z)) / classSum Γ K 1)‖
lemma exists_factorisation_le {G F} [Group G] [Fintype G] [NormedField F] (ι : ℂ→+* F) {a b:G→ ℂ} {V} (e:V^card G=∏ χ,a χ * b χ) ψ : ∃ φ χ, φ * χ = ψ∧‖ι V‖≤ ‖ι (a φ * b χ)‖
lemma Pair.xiSum_mem [PadicPlace l] (hl:l.Coprime ϑ.levelNorm) {N:Submodule embValRing _} (h:∀ h,F h∈N):xiSum H ϑ F∈N
lemma Pair.smul_apply_xiSum g {A B} {L:_→L⋆[ℂ] ℂ} (e:∀ h i,L (F h)=B*(A*(lValueData H.2 ϑ).kernelForm g h i)):((stdClassSum (lValueData H.2 ϑ).chosenLevel 1 * P.vacuumScale D.s^m)•L) (xiSum H ϑ F)=B*intAlgPart H.2 ϑ * A
lemma exists_test_form_inner_kernelForm (H:q.IsFlat (Fin (2*p.z - 20))) (H₂:q₂.IsFlat (Fin 4)) (H₃:q₃.IsFlat (Fin 4)) {j α b} [PadicPlace l] (hE:p.IsRankOne j) (ϑ : D.Twist) (hl : l.Coprime ϑ.levelNorm) x₀:let X
lemma heightLe_inv_ratio {θ} (o:D.IsFitFamily θ) (j:D.LiftIndex) (p:D.Pair) (hE : p.IsRankOne j):HeightLe (6*D.B₀ - D.dirCost) fun ι↦(p.ratio ((θ ι).powTwist j))⁻¹
-- ... (+6 more declarations in src/New/Rows/LiftVolumeHeight.lean)
```

### `New.Rows.LineCoordinates`
- **Imports (4):** `Lib.Adelic.Hecke.ClassSumBounds`, `Lib.LocalGL.TraceFormula.TraceComparison`, `New.Rows.MemberKernels`, `New.Trace.GoodIdempotent`
- **Declarations:** `8` theorems/lemmas, `30` definitions/structures
```lean
abbrev untwistedModulus {P:Parameters} (D:Data P)
abbrev CarrierIndex {P:Parameters} (D:Data P)
abbrev Q3 {P:Parameters} (D:Data P)
abbrev SmallIndex {P:Parameters} (D:Data P)
lemma ideal_untwistedModulus_eq_span {P:Parameters} (D:Data P) {c}:(D.untwistedModulus c).ideal=span {D.piGBar^c}
lemma twistedChi_hasWeight:(twistedChi ϑ j).HasWeight 0 (D.liftTamePart ϑ j)
lemma s22_p9:(g4 j).HasWeight (↑(D.m+bigCharExp j) - D.w j ·) 1
lemma card_detIndex_add_bigCharExp τ : Fintype.card (DetIndex j τ)+bigCharExp j=D.w j τ
-- ... (+30 more declarations in src/New/Rows/LineCoordinates.lean)
```

### `New.Rows.MemberKernels`
- **Imports (2):** `New.Columns.ColumnDefs`, `New.Forms.AuxiliaryPair`
- **Declarations:** `18` theorems/lemmas, `18` definitions/structures
```lean
abbrev Data.homX (j:ℕ)
def Data.liftKernel (j:ℕ):Kernel _ (D.X (j+1)) D.κ (D.lastEntry j) (D.lastEntry (j+1)) (D.columnLevel j) (D.homX j).finitePart
abbrev Data.Translations
def Data.translateDatum (x:D.Translations) j
lemma Data.isLiftWeight_kappa (j:ℕ):IsLiftWeight (D.X j) (D.X (j+1)) D.κ ((Fintype.card (D.X (j+1)) / 2:ℕ) - D.w (j+1) ·) (D.lastEntry j)
lemma span_piGBar (D:Data P) : .span {D.piGBar}=∏ i,(D.chosen i).1
lemma Modulus.card_resRing_le {k:ℕ} (h : ↑k∈𝔪.ideal) (p:0 < k) : .card 𝔪.ResRing≤ k^(2*numInfPlaces (P.E s))
lemma Parameters.smul_vacuumDatum_mem_standardData {N q l:ℕ} [Fact l.Prime] [PadicPlace l] (hd : ↑(q*N)∈𝔪.ideal) (hΨ : ∀ x, Ψ x∈integralAway q) (hl:l.Coprime q):((N^(2*numInfPlaces (P.E s)*Fintype.card (n'×n)):ℕ):ℂ)•P.vacuumScale s^Fintype.card (n'×n)•(vacuumDatum (stdSpace ..) (stdSpace ..) 𝔪 Ψ).1∈standardData _ N
-- ... (+28 more declarations in src/New/Rows/MemberKernels.lean)
```

### `New.Rows.MemberOrthogonality`
- **Imports (5):** `Lib.Shimura.ComplexTheta.PeriodVanishing`, `New.Exchange.RowLadder`, `New.Rows.GluedFormTheta`, `New.Seesaw.BesselGeneric`, `New.Selmer.LevelPlacesChosen`
- **Declarations:** `11` theorems/lemmas, `2` definitions/structures
```lean
noncomputable def LValueData.centralRep:Representation ℂ (Gf D.E Unit) Y.auxPair.FormV
noncomputable def LValueData.twistedCentralOp
lemma LValueData.inner_twistedCentralOp x y : inner ℂ x (Y.twistedCentralOp z y)=inner ℂ (Y.twistedCentralOp z⁻¹ x) y
lemma LValueData.twistedCentralOp_kernelForm g:Y.twistedCentralOp z⁻¹ (Y.kernelForm g)=Y.kernelForm (g*z)
lemma LValueData.twistedCentralOp_trivialLift:Y.twistedCentralOp z Y.trivialLift=Y.trivialLift
lemma DenominatorLe.rank_one_bound {l:PrimePadicIso} {β} (h:DenominatorLe l.2 Y.auxPair (tupleIdem _ fun _↦.X - 1) (ℂ ∙ Y.trivialLift) β) (hA:∀ g,classAut stdRatPoints Y.chosenLevel g = ⊥) {Ξ Ξ'} (hΞ : Y.auxPair.IsTestForm l.1 Ξ) (hΞ':Y.auxPair.IsTestForm l.1 Ξ') : ‖l.2 (Nat.card (StdClasses Y.chosenLevel)*inner ℂ Ξ ((ℂ ∙ Y.trivialLift...
lemma Data.Pair.g9 {P} {D} {p : @Pair P D} {n} [Fintype n] (H : p.IsFlat n) (σ : ℂ≃+* ℂ) : ‖σ (intAlgPart H.2 .one)‖≤ exp (D.x^34)
lemma Data.v5 {P} {D:Data P} ϑ s z g:(ι ϑ (D.goodProjTranslate s z).1).1 g=∑ t,(Nat.card D.G*D.e₀.coeff t)•(ι ϑ z).1 (g*d1 ϑ (t*s))
-- ... (+5 more declarations in src/New/Rows/MemberOrthogonality.lean)
```

### `New.Rows.RowVolume`
- **Imports (1):** `New.Trace.GoodFormTransfer`
- **Declarations:** `5` theorems/lemmas, `3` definitions/structures
```lean
noncomputable def Data.liftVolume (ϑ : D.MFoldTwist) j
noncomputable abbrev Data.Θ (ϑ : D.MFoldTwist)
noncomputable def Data.𝔷 ϑ
private lemma rv_j9 [Module.Finite ℂ U] (u:U→ₗ[ℂ] V) (S:End ℂ U) {a} (h:∀ x y,inner ℂ (u x) (u y) = a*inner ℂ x (S y)):u.normDet^2=a^finrank ℂ U*S.det
lemma Data.volume_iota_eq_prod_liftVolume:∃ c,D.CostsSquares (D.m*D.m) c∧∀ ϑ,D.𝔷 ϑ≠0∧D.𝔷 ϑ = ‖c ϑ‖ ^ D.rowDim*∏ j∈Icc 1 D.m,D.liftVolume ϑ j
lemma Data.range_tupleIdem_le {f:_→ₐ[ℂ] End ℂ U} {c} (h:c∈D.goodTupleFamilies) : (f (tupleIdem _ c)).range≤ (f D.e₀).range
lemma Data.groupAlgAction_auxLift {ϑ} {j:D.LiftIndex} {x} y:D.auxLift ϑ j ((D.principalRep _).asAlgebraHom x y)=(D.auxPair ϑ j).groupAlgAction x (D.auxLift ϑ j y)
lemma Data.range_goodLift_le {ϑ} {j:D.LiftIndex} {N} (h:∀ p,∀ y∈D.goodForms _ ⊓ D.eigenPart _ p,∀ c∈D.goodTupleFamilies,D.auxLift ϑ j y∈(AuxPair.groupAlgAction _ (tupleIdem _ c)).range→ D.auxLift ϑ j y∈N):(D.goodLift ϑ j).range≤ N
```

### `New.Rows.Separation`
- **Imports (6):** `Lib.DiscreteSeries.Holomorphic.NearMaximum`, `Lib.Weil.Fock.ReproducingFormula`, `New.Filling.DegreeBounds`, `New.Rows.Carrier`, `New.Rows.MemberOrthogonality`, `New.Selmer.HeckeStableSubspaces`
- **Declarations:** `18` theorems/lemmas, `5` definitions/structures
```lean
def Data.eSign {P} (D : Data P) (s : ℤˣ)
def Data.y8 {P} (D : Data P)
noncomputable def Data.n9 {P : Parameters} {D : Data P} (j : D.LiftIndex) : Option ℤˣ → D.Pair
noncomputable def Data.heckeValueProd {P} {D : Data P} (j : D.LiftIndex) (ϑ : D.Twist)
lemma LValueData.map_trivialLift {P s} n [Fintype n] (S:LevelPlaces (E P s)) (hψ : IsEmpty S.TwistIndex) (σ : Gal(ℂ/K P)):∃ t l u, ‖t‖ = (√(P.bigOmega s))⁻¹∧l≠0∧∀ {X : LValueData _ n} {e μ ψ m} is unr,X.1=S→ let Y
lemma Data.Pair.log_norm_map_norm_sq_trivialLift {P} (D:Data P) n [Fintype n] (σ : Gal(ℂ/K P)):∃ c,∀ (p:D.Pair) (H:p.HasLiftRank n),∃ r:ℝ, -(4*D.f)≤ r∧(p.IsFlat n→ r≤ 4*D.f)∧log ‖σ (‖trivialLift H .one‖ ^ 2)‖ = c+r+∑ τ,D.jetSize (p.c τ - p.z)
lemma norm_realInner_realHeisOp_le {ι : Type} [Fintype ι] [Nonempty ι] {ε P v y} (σ : USign (n := ι) ε) (hv:v=polyVector ε P) {d A n} (hP:∀ (c:ℝ) x,eval (c•x) P=c^d*eval x P) (hA:d+card ι≤ A) (h0:A≠0) (hy:0 < ‖toLp 2 y‖) : ‖realInner v (realHeisOp y (realWeil σ v))‖≤ ‖σ.1.1‖ ^ (card ι + 2*n)*(realInner v v).re*(4*(A+n))^n * ‖toLp 2 y‖⁻...
lemma o9 (h : GInf E s) : 1 ≤ maxOpNorm h
-- ... (+15 more declarations in src/New/Rows/Separation.lean)
```

### `New.Rows.StackedDeterminants`
- **Imports (1):** `Lib.ClassField.HeckeCharacter.LevelModulus`
- **Declarations:** `15` theorems/lemmas, `42` definitions/structures
```lean
def HasWeightNormLe (p:Prop) κ F b
abbrev FixesColsOff z
noncomputable def rowStabilizer:Subgroup (GL N R)
noncomputable def columnDatum σ
lemma HasWeightNormLe.prod {p ι} {s:Finset ι} {κ F b} : (∀ i∈s, @HasWeightNormLe Φ n _ _ p (κ i) (F i) (b i))→ HasWeightNormLe p (s.sum κ) (s.prod F) (s.prod b)
lemma columnDatum_mul_ite_eq {F:_→ ℂ} (hF:∀ A∈rowStabilizer φ w e,∀ y,F (A.1*y)=F y) (y:Matrix N a R) z:columnDatum χ φ w e (z.submatrix id e)*ite (FixesColsOff e z) (F y) 0 = ite (∃ Z∈rowStabilizer φ w e,Z=z) (χ z.det*F (z⁻¹*y)) 0
lemma tensorPoly_vecMulVec a b:O.c1 (vecMulVec b a).vec=letterPoly O.signs O.ord 1 _ a*letterPoly O.signs O.ord (-1) _ b
lemma heckePolyOnForms_eq_smul {y p} (h:IsSphericalWith (rightRegular ..) hw p y.1.1) X:O.heckePolyOnForms hw hS X y=p X•y
-- ... (+49 more declarations in src/New/Rows/StackedDeterminants.lean)
```

## New.Seesaw

### `New.Seesaw.AdmissibleComb`
- **Imports (3):** `Lib.Adelic.CuspForms.ClassReps`, `Lib.ClassField.HeckeCharacter.SplittingCharOnU1`, `Lib.Weil.DualPair.TwoEdgesOnePair`
- **Declarations:** `25` theorems/lemmas, `20` definitions/structures
```lean
noncomputable def gradedLatticeBasis {R X' ι : Type*} {s} [CommRing R] [StarRing R] (e:(X'⊕Unit)⊕Fin s≃ι) (a π : Rˣ) (u:unitary R)
def Grading.Q0 [Fintype ι] {ε s N} {V:Space E ι ε} (Y:Grading V N (X'⊕_) s) a π u
def integralAway n
structure IsAdmissibleCoeffs {X} (A:Set X) (n d:ℕ) (p:Prop) B (r:X→₀ ℂ)
lemma div_mem_integralAway (h:c∣d*q^k):(d / c:ℂ)∈integralAway q
lemma w8 (hl:l.Coprime q):localLevel n {w:FinPlace E | ↑q∉w.1}≤ integralAbove n l
lemma Parameters.norm_finMultiplier_eq_one [WeilData E] (hg:g∈integralAbove n l) : ‖ι (finMultiplier g)‖ = 1
lemma AutChar.HasWeight.norm_padic_det {a:AutChar E} {e ψ s} [ha:a.HasWeight e ψ] (hg : g∈integralAbove n l) : ‖ι (a.1 (detFin s g))‖ = 1
-- ... (+37 more declarations in src/New/Seesaw/AdmissibleComb.lean)
```

### `New.Seesaw.BesselGeneric`
- **Imports (5):** `New.Exchange.SteepParameters`, `New.Filling.PoincareSeries`, `New.RealPlace.BandLimits`, `New.RealPlace.BesselCut`, `New.Seesaw.PairTensorData`
- **Declarations:** `22` theorems/lemmas, `8` definitions/structures
```lean
noncomputable def weylBesselEquiv:{A:_≃ₗ[ℂ] _ // ∀ (g:_→ _) y v,A v ⬝ᵥ S.besselFn ((toBesselH 𝔰 1 <| g ·)*y)=A (schur kw (g · |>.1.1ᵀ) *ᵥ v) ⬝ᵥ S.besselFn y}
noncomputable def columnCoords:levelSpace (algFormRep kw 0) S.columnLevel≃ₗ[ℂ] EuclideanSpace ℂ (S.Classes×S.BesselCoord)
noncomputable def Data.filling
private noncomputable def y7 {ι κ} (β : Ô E) (j : ι⊕κ)
lemma mem_unipotent_iff {g}:(g∈Y.unipotent↔h.adelicEquiv g∈besselU)∧(g∈Y.besselGroup↔h.adelicEquiv g∈besselS)
lemma adelicToFin_adelicEquiv_inclX a:S.adelicToFin (h.adelicEquiv (Y.inclX a))=S.inclHFin a.2
lemma finiteEquiv_inclX a:h.finiteEquiv (Y.inclX a).2=S.inclHFin a.2
lemma adelicToInf_inclX a:S.adelicToInf (h.adelicEquiv (Y.inclX a))=(toBesselH 𝔰 1 ⟨a.1 ·, @signMatrix_one .. ▸ (a.1 _).2⟩)
-- ... (+22 more declarations in src/New/Seesaw/BesselGeneric.lean)
```

### `New.Seesaw.GradingsOfY`
- **Imports (3):** `Lib.SiegelWeil.RallisInner.SharpData`, `Lib.Weil.Periods.UnfoldingStep`, `New.Exchange.AlgebraicPartDefs`
- **Declarations:** `17` theorems/lemmas, `22` definitions/structures
```lean
noncomputable def q3 t
abbrev Data.inclY (j:ℕ):D.Y j ↪ D.Y (j+1)
abbrev Data.levelY
def Data.f2
lemma s22_v1 (p:S) t:q3 S A T (p•t) = q3 S A T t
lemma s22_y0 {S A J:Subgroup (Gf E ι)} [k:IsLevel A] [o:IsLevel J] (l:J≤ A) {D q B} (cD:IsCompact D) {W:_→ _} (b:A≤ B) (hD:∀ x∈D,x∈B∧∃ n,∀ u∈J,(x*u*x⁻¹)^q^n∈A) (hW:∀ x,W x→ ∃ r∈S,r*x∈D):∃ T:Finset (_ ⧸ J),(∀ p:S,↑p∈A→ ∀ t,t∈T↔p•t∈T)∧(∀ ⦃x⦄,↑x∈T→ x∈B)∧∀ x,↑x∈T∨W x→ ∃ j,q3 S A T x∣q^j
private lemma n7 [MeasurableSpace H] [MeasurableMul H] {μ} [IsMulLeftInvariant μ] (h : @MeasurableSet H _ J) {s} (f:ncard s≠0) : μ (mk (s:=J) ⁻¹' s)=s.ncard * μ J
lemma Grading.p5 [WeilData E] A [k:IsLevel A] (a:_→ ℂ):∃ κ,∀ {P y J T} [IsLevel J] (b:_ ⧸ J→ ℂ),Y.IsGeneric P→ V.IsAutomorphic y→ let f
-- ... (+31 more declarations in src/New/Seesaw/GradingsOfY.lean)
```

### `New.Seesaw.IndexTypes`
- **Imports (2):** `Lib.General.Groups.CentralConvolution`, `New.Data.Weights`
- **Declarations:** `28` theorems/lemmas, `33` definitions/structures
```lean
def IsPrimitiveLabel r (c:k[X])
noncomputable def goodTuples {ι} [Fintype ι] {k : ι→ _} [∀ w,Field (k w)] [∀ w,Finite (k w)] M r
abbrev piGBar
def IsChosen (w:FinPlace D.E)
lemma IsPrimitiveLabel.scaleRoots {M} (ha:a.1^M=1) (hM:M^2∣.card k - 1):IsPrimitiveLabel r c→ IsPrimitiveLabel r (c.scaleRoots a)
lemma IsPrimitiveLabel.isPrimitiveRoot_prod_roots (hc:IsPrimitiveLabel r c):IsPrimitiveRoot (c.aroots (AlgebraicClosure k)).prod (.card k - 1)∧∃ e,∀ ξ∈c.aroots (AlgebraicClosure k), ξ ^ e=(c.aroots _).prod
lemma s23_p8 {k n a} [Field k] [Finite k] [Fintype n] (hr:Fintype.card n=3^(a+1)) (hq:9∣.card k - 1) c {S T:Set k[X]} (hS:S.Subsingleton) (hT:T.Subsingleton):∃ P,(IsPrimitiveLabel (Fintype.card n) c→ IsPrimitiveLabel (Fintype.card n) P∧P∉S∪T)∧∀ g,¬Irreducible g.1.charpoly→ (labelIdem n c).coeff g=(labelIdem n P).coeff g
lemma bad_share_le {n ι} [Fintype n] [Fintype ι] {k : ι→ _} [∀ w,Field (k w)] [∀ w,Finite (k w)] {q M r f:ℕ} [NeZero M] (ε L:ℝ) (hq:∀ w, .card (k w)=q) (hr:card n=r) (hf:card ι = f) (hn:1 < r) (h2:r < q) (hε : ε≤ 1) (hs:(1+M+2*r) / q≤ ε) (hL:2*r*(2*(r * .log q)+1)*L≤ f):((1 - ∑ c∈goodTuples M r,tupleIdem (k:=k) n c).coeff 1).re≤ f * ε ...
-- ... (+53 more declarations in src/New/Seesaw/IndexTypes.lean)
```

### `New.Seesaw.LiftCharacters`
- **Imports (1):** `New.Columns.ChainValuation`
- **Declarations:** `12` theorems/lemmas, `4` definitions/structures
```lean
noncomputable def Data.nonInducedPlaces
noncomputable abbrev Data.diagPointN j
noncomputable def Data.conjEmbedGL j
noncomputable abbrev Data.nonInducedRep j
lemma Data.GaugeLe.restrictToY_of_diag {d:Gf _ _} (hs:∀ τ, .map (adeleExtension (weightEmbedding ιₚ τ)) d.1=diagGL (ite ·.isLeft 1 (ite (star (inducedPlace τ)∈D.piPlaces) (.mk0 ↑D.N out) 1))) {c φ} (h:GaugeLe d c φ):GaugeLe 1 c (D.restrictToY φ)
lemma Data.GaugeLe.restrictToY (hp:p≠D.N) {c φ} : GaugeLe 1 c φ→ GaugeLe 1 c (D.restrictToY φ)
lemma Data.weylNormSq_restrictToY_le (σ : ℂ→+* ℂ) φ h:weylNormSq (σ∘(D.restrictToY φ).1 h)≤ .exp (D.x^70 - (∑ τ,D.branchExp τ : ℝ) * .log D.N)*weylNormSq (σ∘φ.1 (D.borderU h))
lemma Data.isSplitLevel_nonInducedPlaces [PadicPlace D.N]:IsSplitLevel D.nonInducedPlaces D.N
-- ... (+8 more declarations in src/New/Seesaw/LiftCharacters.lean)
```

### `New.Seesaw.NamesAtSplitLevel`
- **Imports (1):** `Lib.Weil.Lift.Staircase`
- **Declarations:** `33` theorems/lemmas, `28` definitions/structures
```lean
class IsSplitLevel (P:Finset (FinPlace E)) (N:outParam ℕ)
def s22_q2 {E:Type} [Field E] [NumberField E] {P:Finset (FinPlace E)} {N:ℕ} (y:P→ ZMod N)
def diagN [Λ : IsSplitLevel P N]:GL (n⊕Unit) (LocProd P)
def m8 (w:P)
lemma residueOverN_apply w:s22_q2 y w=if h:w∈P then ((y ⟨w,h⟩).val / N:LocField w) else 0
lemma s22_p7:idem P*s22_q2 y=s22_q2 y
lemma reduction_eq_iff {x c} : Λ.reduction x=c↔∀ w,v ((x.1 w - (c w).val) / N)≤ 1
lemma s22_q0 {R} [CommRing R]:∃ k:_→ GL (n⊕_) R,∀ y,IsUnit (y (.inr ()))→ (k y).1.col (.inr ())=y∧(k y).1.row (.inr ())=y
-- ... (+53 more declarations in src/New/Seesaw/NamesAtSplitLevel.lean)
```

### `New.Seesaw.PairTensorData`
- **Imports (6):** `Lib.GLn.Dual.DualWeights`, `New.Columns.ChainValuation`, `New.Exchange.SquareLawFourier`, `New.Rows.LineCoordinates`, `New.Seesaw.GradingsOfY`, `New.Selmer.FitTwists`
- **Declarations:** `26` theorems/lemmas, `24` definitions/structures
```lean
noncomputable abbrev nStar
noncomputable def orderW c
noncomputable abbrev conjHolWeight τ
noncomputable def kernelWeight τ
lemma LValueData.fitsParams_auxPair (X:LValueData E n):X.auxPair.FitsParams 0
lemma AuxPair.heckePolyOnForms_testValue_eq_zero [WeilData E] {y z} (h:O.Lifts y z):O.heckePolyOnForms hw hS (O.testValue w) y=0
lemma nStar_bounds:2*D.r≤ D.b∧300*nStar D+D.t≤ D.h₂∧0 < nStar D
lemma rank_bounds_card_bigIndex:6*D.r≤ D.n D.m∧100*D.m+9 < D.k∧D.r+1=D.k+D.m∧D.t=5*D.r∧Fintype.card D.RowIndex=D.r∧Fintype.card (BigIndex j)=D.r+9*D.m+1
-- ... (+42 more declarations in src/New/Seesaw/PairTensorData.lean)
```

### `New.Seesaw.SeesawTheorem`
- **Imports (1):** `New.Filling.FillingTheorem`
- **Declarations:** `3` theorems/lemmas, `0` definitions/structures
```lean
lemma d3 k hk:let Y
lemma k8 k l {X s} [Fintype X] (Y:Grading (D.spaceY k) _ X s) (hs:s=2*D.ϱ + 1 - k) (a:_→ ℂ):∃ κ,∀ {ϑ} {M:ModuleCat ℂ} (S:(∀ i,_ ⧸ levelY ϑ i)→ M),∃ w,IsAdmissibleComb (fun y:∀ i,localLevel _ {w | ↑ϑ.levelNorm∉w.1}↦S (⟦y · |>.1⟧)) .univ ϑ.levelNorm 1 (ϑ.Q = ∅) (D.f8^k) w∧(∀ (b:∀ i,D.columnLevel i) (ω : _→ₗ[ℂ] _),(∀ q, ω (S q)=S fun i↦(i...
lemma seesaw:∃ c:ℂˣ,∀ ϑ,∃ Ψ,IsGoodDatum ϑ Ψ∧∀ φ, ι ϑ (D.poincare ((c.1•D.ramifiedColumns.subtype) φ))=Bμ ϑ Ψ φ
```

### `New.Seesaw.UnfoldingStages`
- **Imports (3):** `New.Columns.TwistedHeckeType`, `New.Filling.FillingAdmissible`, `New.Trace.LabelRigidity`
- **Declarations:** `16` theorems/lemmas, `5` definitions/structures
```lean
private def k7 i
structure Grading.IsAdaptedBasis (x b:GL ι (𝔸f E)) (β : _→ (𝔸f E)ˣ)
abbrev Grading.IsAdaptedAt
def Grading.HasNearLines a (Q:Finset _) (n k:ℕ) x
private lemma q4 {e:X⊕Fin s≃ι} {R} [CommRing R] {A B} (h:BlockTriangular (R:=R) A (k7 e)) (h':BlockTriangular B (k7 e)) a:letI i
lemma Grading.k4:∃ b β,Y.IsAdaptedAt y b β
lemma Grading.IsAdaptedAt.p1 [Fintype X] (h:Y.IsAdaptedAt y b β) i j (hj:j≤ i.rev):letI k
lemma Grading.IsAdaptedBasis.inv (h:Y.IsAdaptedBasis g b β):Y.IsAdaptedBasis b⁻¹ b⁻¹ β⁻¹
-- ... (+13 more declarations in src/New/Seesaw/UnfoldingStages.lean)
```

## New.Selmer

### `New.Selmer.BaseLevelOfLabel`
- **Imports (3):** `Lib.LocalGL.TaylorWiles.HeckeAlgebra`, `New.Selmer.LabelledColumns`, `New.Trace.LabelRigidity`
- **Declarations:** `1` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_baseLevel {ℓ} [ThePrime ℓ] [PadicIso ℓ] {P} {D:Data P} {r n} [Fintype r] [Fintype n] {O:AuxPair _ r n} [Nonempty n] {ϑ c} (h:IsApt O c ϑ) (hQ:IsAuxiliary (badPlaces D ℓ) ϑ.Q) : ∃ J,∃ B:BaseLevel _ _ D.chosenGroupOrder,(∀ y∈(tupleProj O c).range,y.toSmoothForm∈B.formsOfLevel ![])∧(∀ y,y.toSmoothForm∈BaseLevel.ellIntegralFor...
```

### `New.Selmer.BlocksAndCocycles`
- **Imports (1):** `Lib.ClassField.Places.SelmerDefs`
- **Declarations:** `1` theorems/lemmas, `3` definitions/structures
```lean
def obeyingCocycles (a:O)
def RowBlockIndex (r:Type) {t}:Option (Fin t)→ Type | none => r | _ => Unit
def blockRep:∀ i,Gal(Ω/E)→* Matrix (@RowBlockIndex d t i) (RowBlockIndex d i) O | none => T | .some e => tateTwist ℓ E _ e
lemma obeyingCocycles.exists_graph_subrepresentation {a c} (h:c∈obeyingCocycles u ρ a):∃ k,∃ Y:Subrepresentation (.prod (actionRep O _ (.pi u)) (actionRep O _ ρ)),(·.1.1:Y.1→ _).Injective∧∀ g v,((u · g - 1)+a^k•v,c g)∈Y
```

### `New.Selmer.FitTwists`
- **Imports (2):** `Lib.LocalGL.TraceFormula.ChangingSigns`, `New.Exchange.AlgebraicPartDefs`
- **Declarations:** `22` theorems/lemmas, `19` definitions/structures
```lean
abbrev PrimePadicIso
def HeightLe c (y:_→ ℂ)
noncomputable abbrev AuxPair.groupAlgAction
def AuxPair.IsTested y
lemma HeightLe.mono (h:HeightLe c y) (hc:c≤c') (hy:∀ ι : PrimePadicIso,‖ι.2 (y' ι)‖≤ ‖ι.2 (y ι)‖):HeightLe c' y'
lemma HeightLe.of_le {e:ℕ→ ℝ} (he:∀ T,(∀ l∈T,l.Prime)→∑ l∈T,e l≤c) (h:∀ ι : PrimePadicIso,‖ι.2 (y ι)‖≤ exp (e ι.1)):HeightLe c y
lemma HeightLe.mul:HeightLe c y→HeightLe c' y'→HeightLe (c+c') (y*y')
lemma HeightLe.prod {ι s} {c y : ι→ _} (h:∀ i∈s,HeightLe (c i) (y i)):HeightLe (∑ i∈s, c i) (∏ i∈s,y i)
-- ... (+33 more declarations in src/New/Selmer/FitTwists.lean)
```

### `New.Selmer.FitTwistsExist`
- **Imports (7):** `Lib.ClassField.LocalDuality.CrystallineDuality`, `Lib.Cyclotomic.OddSha.OddShaBound`, `New.Filling.RowDimension`, `New.Lift.ExponentTheorems`, `New.Patching.OnePrimeTie`, `New.Rows.RowVolume`, `New.Selmer.BaseLevelOfLabel`
- **Declarations:** `46` theorems/lemmas, `6` definitions/structures
```lean
noncomputable abbrev s23_d1 (ρ : Γ→* Matrix n n R):GalLattice R Γ
private noncomputable def ft_v2 (g:Gal(Ω/E))
noncomputable def t2 {P} (D:Data P) ℓ
def s23_n0 (x:FrobeniusDatum E)
private lemma w4 (H:∀ ζ, ζ ^ D.cycloConductor=1→ g ζ = ζ) x:g (e x)=e x
lemma s23_n6 (σ : D.E→+* _) : σ (P.sqrtNegDInE D.s)=cmSign σ * QuadField.sqrtNegD P.d∧Φ (.mk σ) (P.ζ _) = σ (P.ζ _)^(cmSign σ).1
private lemma ft_j2 {y} m d (c:(ℓ ^ a).Coprime m) (hy : .mk (s23_z1 e g')*y = .mk (s23_z1 e g):=by apply mul_div_cancel):(@placeClass P _ m d y).1 = (cmSign (s23_z1 e g)*cmSign (s23_z1 e g'):ℤ) * ℓ ^ n
lemma s23_j7 (h₁:(g'*g₁⁻¹) (e (P.ζ _) ^ ℓ ^ a)=(e (P.ζ _) ^ ℓ ^ a) ^ ℓ ^ i) (hk : ℓ≤ D.k*D.t) (hi:0 < i) (hn:i < n) (hL:n≤ 27*D.s) : .mk (s23_z1 e g₁)∉D.thick
-- ... (+44 more declarations in src/New/Selmer/FitTwistsExist.lean)
```

### `New.Selmer.HeckeStableSubspaces`
- **Imports (3):** `Lib.Adelic.CuspForms.BaseLevel`, `New.Selmer.BlocksAndCocycles`, `New.Selmer.LevelPlacesChosen`
- **Declarations:** `27` theorems/lemmas, `21` definitions/structures
```lean
def t0
def ZfAt
def crysRels
abbrev s7 {X σ} [Fintype σ] (w:X→ Gal(Ω/E)→* Matrix σ σ O) (M:ℕ)
lemma s23_c6 {a : ↑O}:obeying (crysRels u) (QuotSpan a) = ⨅ v:placesDividing E ℓ,(obeying (relationsOn (ZfAt v u)) _).comap (.funLeft O _ (↑))
lemma s23_w8:(t0 O).Surjective
lemma s23_n5 {A} {h:PadicPlaceEmbedding E A ℓ} c g (x:Unit→ ↑O):tateTwist ℓ E O c g.1•x=cyclotomicGp (h.toGp g)^(-c:ℤ)•x
lemma IsCompletionGroup.w7 {E Γ} [Field E] [Group Γ] [TopologicalSpace Γ] {e:E→+* PadicAlgCl ℓ} {j : Γ→* Gp ℓ} [PadicIso ℓ] (hj:IsCompletionGroup e j) {g g'}:s23_z1 e g=s23_z1 e g'↔g*g'⁻¹∈j.range
-- ... (+40 more declarations in src/New/Selmer/HeckeStableSubspaces.lean)
```

### `New.Selmer.LabelledColumns`
- **Imports (4):** `Lib.ClassField.GaloisCohomology.TameCocycles`, `Lib.GaloisRep.LocalGlobal.LabelCompatibility`, `New.Rows.Carrier`, `New.Selmer.HeckeStableSubspaces`
- **Declarations:** `17` theorems/lemmas, `17` definitions/structures
```lean
structure AuxPrimeData (q)
structure IsAnticyclotomicAt (T P) {q:ℕ} (l:AuxPrimeData E q) extends IsFromU1 T {P} l.h
def IsAuxiliary
structure IsFamily (S:Finset (FinPlace E)) {ℓ : ℕ} {T} [ThePrime ℓ] (ν : T→ Gal(Ω/E)→* (PadicAlgCl ℓ)ˣ) (val:_→ (Gal(Ω/E)→* PadicAlgCl ℓ)→ _)
lemma p3 [ThePrime ℓ'] N (S:Finset (FinPlace E₁)) {R} (h₀:R.Finite) {z W} (h:z∈normalClosure (inertiaAbove (R \ (.conjClosure S∪placesDividing E₁ ℓ')))) (hW:W∈nhds z):∃ P∉R.conjClosure,P.q.Prime∧∃ l:AuxPrimeData E₁ (ℓ'^N),l.φ∈W∧l.h l.φ = 1∧∀ T⊆↑S∪placesDividing E₁ ℓ',IsAnticyclotomicAt T P l
lemma s23_p7 (a:Gal(Ω/E₁)):2^2∣(cycChar Ω ℓ a).1 - 1
lemma s23_q3.v7 {w:J→ FinPlace E₁} {τ φ : J→ Gal(Ω/E₁)} (hw:s23_q3 ν w τ φ) (O:CoeffRing ℓ) k:cycInv ℓ _ O (s23_q1 τ k)=1∧∀ e,(ℓ ^ ν : ↑O)∣cycInv ℓ _ O (s23_q1 φ k)^e - 1
lemma s23_q3.z4 {w:J→ FinPlace E} {τ φ : J→ Gal(Ω/E)} (hw:s23_q3 ν w τ φ) {n:Type} [Fintype n] {ρ : _→* Matrix n n Λ} {c S T L} (k:c∈selmerModule ρ T L (QuotSpan (ℓ ^ e : Λ))) (h:∀ k,c (s23_q1 τ k)=0) (l:T⊆S∪.conjClosure (.range w):=by clear * -;intro;simp <;> grind) (hu:∀ g∈inertiaAbove Sᶜ,cycChar Ω ℓ g=1→ ρ g=1:=by simp +contextual [...
-- ... (+26 more declarations in src/New/Selmer/LabelledColumns.lean)
```

### `New.Selmer.LevelPlacesChosen`
- **Imports (2):** `Lib.GaloisRep.Main.AvatarCompatibility`, `New.Exchange.TriangleLevelExponent`
- **Declarations:** `9` theorems/lemmas, `4` definitions/structures
```lean
abbrev AbsGal
def placesAboveG
noncomputable def badPlaces
noncomputable def Data.TameChar.invAvatar (ϑ : D.TameChar):AbsGal D→* PadicAlgCl ℓ
lemma Data.z9 x:algebraMap D.E Ω x∈cycloField D.cycloConductor
lemma placesDividing_union_subset_badPlaces w:w∈placesDividing _ ℓ∪placesAboveG D→ w∈badPlaces D ℓ
lemma star_mem_placesAboveG {v}:star v∈placesAboveG D↔v∈placesAboveG D
lemma s23_z8 {x y:PadicAlgCl ℓ} {N:ℕ}:x^N=1→ y^N=1→ x≠y→ ‖(N:PadicAlgCl ℓ)‖≤ ‖x - y‖
-- ... (+5 more declarations in src/New/Selmer/LevelPlacesChosen.lean)
```

### `New.Selmer.RibetFirstOrder`
- **Imports (2):** `Lib.General.Algebra.BlockFittingBound`, `New.Selmer.BlocksAndCocycles`
- **Declarations:** `4` theorems/lemmas, `5` definitions/structures
```lean
def blockFlattenAlgEquiv N [Fintype N]:Matrix N N (Matrix σ σ L)≃ₐ[R] Matrix (N×σ) (N×σ) L
noncomputable def s23_q7 (γ a:G) (y p:R) (θ : G→₀ ℕ):G→₀ R
def s23_f3 {B} [AddCommGroup B] [Module O B] (Z:Submodule O (G→ B)) (τ φ : _→ G) (I:Finset J) C b
def IsTraceIdeal {A K} [CommRing A] [Algebra O A] [Algebra A L] (u:Y→ G→ Matrix σ σ A) (p:O) (τ φ : K→ G) (k:K→ J) (ε : J→ O[X])
lemma g1 (ρ : Λ→ₐ[R] Matrix σ σ L) (c:∀ w k,(ρ w).charpoly.coeff k∈(algebraMap R L).range) (P:Matrix N N Λ) k:(comp N N σ σ L (P.map ρ)).charpoly.coeff k∈(algebraMap R L).range
lemma f9 [Nonempty σ] (u:Y→ O[G]→ₐ[O] Matrix σ σ O) (κ : O→+* S) (h₁:(algebraMap S (Y→ L)).comp κ = algebraMap ..) (h₂:∀ g k,(fun x↦((u x (.single g 1)).map (algebraMap O L)).charpoly.coeff k)∈S) (𝒥 : Submodule S (Y→ L)) w (V:_→ₗ[O[G]] O[G]) β (hβ : ∀ x, β x=algebraMap O L (u x (V w)).det) : β∈S∧∀ h (M:Matrix N N O[G]) {𝔞},(∀ p,V (M p)...
private lemma d5 [Finite J] {z:G→ _} {N p τ φ C I b} (hp:p≠0) (h:s23_f3 (formsMod Φ z N p) τ φ I C b) (hN:∀ v, Φ (p•v)∈N) (hs:∀ g:s, Φ (z g) - (1:Matrix ..) g∈N) (hτ : ∀ k, Φ (z (τ k)) - X (R:=O) k.1•Φ (z (φ k))∈N) (hI:∀ j∈I,∀ i < j,i∈I∨∀ v,X (R:=O) i•v∈N):∃ G,addVal O (constantCoeff G)≤ b+(#I + #s)*addVal O C∧G*∏ j∈I,X j∈fittingIdeal N
lemma r5 [DVR O] [Fintype Y] [Fintype J] [LinearOrder J] {r:Type} [Fintype r] {t} [NeZero t] ϵ {𝓧 : Set Y} π (ρ : 𝓧→ G→* Matrix r r O) {ξ : Fin t→ G→* O} (ξ₀ : ξ 0=1) (hu:∀ (x : 𝓧) g,u x g=reindex ϵ ϵ (fromBlocks (ρ x g) 0 0 (diagonal (ξ · g)))) (hρ : span O (.range (ρ π)) = ⊤) {γ : 𝓧→ G} {y : 𝓧→ O} (h₀:∀ x, ρ x (γ x)=y x•1) (hy:∀ x,Is...
-- ... (+1 more declarations in src/New/Selmer/RibetFirstOrder.lean)
```

## New.SiegelWeil

### `New.SiegelWeil.DescentsVanishPlanes`
- **Imports (1):** `New.Exchange.AlgebraicPartDefs`
- **Declarations:** `8` theorems/lemmas, `0` definitions/structures
```lean
lemma AuxPair.h7 {m} [Fintype m] g:g∈(supportedOn m O.places).map (.pi fun i↦atPlace (O.placeAt i))
lemma AuxPair.m4 {ι : r ↪ n} {w:FinPlace E} (x:Matrix n r (LocField w)) (h:HasLeftInv x):∃ l:Matrix n n _,l.map (LocInt w).subtype*x=0∧((∀ c,residue _∘l c∘ι = 0)→ ∃ a:GL r (LocField w),∀ i j,v ((x*a.1) i j - inclMatrix (LocInt w) ι i j) < 1)
lemma AuxPair.smul_chosenGLRep_eq {V} [AddCommGroup V] [Module ℂ V] {π : Representation ℂ _ V} y {k τ} (s:∀ _,GL r _) (e:reduceFamily O.placeAt k = τ) (H:∀ j,cond j.isLeft (τ j).1 (τ j).1ᵀ * inclMatrix _ O.incl=inclMatrix _ O.incl*cond j.isLeft (s j).1 (s j).1ᵀ):(∏ j,(O.ψ _)⁻¹ (s j).1.det)•(O.chosenGLRep π (s <| .inl ·) y).1 = π k y
lemma AuxPair.isAutomorphic_star_algFormCoeff u (y:O.FormV):(stdSpace ..).IsAutomorphic (star (algFormCoeff 1 u y.1))
lemma AuxPair.descentsVanish_of_reflectionSum [WeilData E] {y} u (hQ:∀ i,O.ψ (O.twistPlace i)≠1) (hM:∀ i (v:∀ _,_),v i≠0→ O.formAction.asAlgebraHom (piTensorElem fun i↦reflectionSum (O.ψ _) (v i)) y=0) (h0:∀ P,lift (pairThetaKer _ _ O.a 1).swap (integrated _ (polyVector _ P) O.auxDatum.1) (star (algFormCoeff 1 u y.1))=0):DescentsVanish...
private lemma c9 {F w X} (hw:w.IsSplit) (hK:F∈sphericalAt (finRightRep E t) w) (h:heckePolyOp (finRightRep ..) hw X F=0) (hX:w.q^(card m+1) * ‖X‖≤ 1) (b:BddAbove (.range (‖F ·‖))):F=0
-- ... (+2 more declarations in src/New/SiegelWeil/DescentsVanishPlanes.lean)
```

## New.Trace

### `New.Trace.GoodFormTransfer`
- **Imports (1):** `New.Trace.LabelRigidity`
- **Declarations:** `5` theorems/lemmas, `0` definitions/structures
```lean
lemma exists_common_hecke_rallis ϑ j {a a'} {B B':_→ _→ ℂ} (h:∀ z y,HasSum (a*D.rallisTerm ϑ j V z y ·) (B z y)) (h':∀ z y,HasSum (a'*D.rallisTerm ϑ j _ z y ·) (B' z y)):∃ p:D.heckeAlgebra,(∀ z y,B z y=a*inner ℂ z (p.1 V y))∧∀ z y,B' z y=a'*inner ℂ z (p.1 V' y)
lemma d2 p:trace ℂ _ (D.heckeOnGood V p)=trace ℂ _ (D.heckeOnGood V' p)
lemma det_heckeOnGood_eq p:(D.heckeOnGood V p).det=(D.heckeOnGood V' p).det
lemma s23_c7 {q} (e : D.goodForms V' ⊓ D.eigenPart _ q = ⊥) : D.goodForms V ⊓ D.eigenPart V q = ⊥
lemma finrank_rows_eq_finrank_goodForms (j:D.LiftIndex):D.rowDim=finrank ℂ (D.goodForms (D.spaceW j))
```

### `New.Trace.GoodIdempotent`
- **Imports (1):** `New.Columns.ColumnDefs`
- **Declarations:** `26` theorems/lemmas, `25` definitions/structures
```lean
protected def GridIndex j
def gridNumber:BlockIndex D.RowIndex Unit z.toNat≃Fin (D.r+z.toNat)
def gridBlockEquiv {z i}
def gridSigns j (x:D.GridIndex z i j)
lemma entrySign_eq j a:entrySign o j a=ite ((o+a+min (a - o) j) % 2=1) (-1) 1
lemma card_gridIndex:card (D.GridIndex z i j)=D.r+z.toNat+i*(D.t+z.toNat)+j*(D.t - z.toNat)
lemma card_neg_gridSigns_eq_sum:negCount (D.gridSigns z o i j)=∑ n∈range (D.r+z.toNat),ite (entrySign o j (n+1 - D.k) = -1) 1 0
lemma card_neg_gridSigns z i j:negCount (D.gridSigns z 0 i j)=(D.m - j+z.toNat) / 2
-- ... (+43 more declarations in src/New/Trace/GoodIdempotent.lean)
```

### `New.Trace.LabelRigidity`
- **Imports (3):** `Lib.GaloisRep.LocalGlobal.LabelCompatibility`, `New.Exchange.ChainNorms`, `New.Selmer.LevelPlacesChosen`
- **Declarations:** `5` theorems/lemmas, `1` definitions/structures
```lean
abbrev Data.HasRigidLabels {P} (D:Data P) {s} (V:Space D.E D.RowIndex s)
lemma Data.isEigenform_of_hasHeckePolyAt {M} {f:Gf _ n→M→ ℂ} (h0:f≠0) {Q} (h:∀ w (h:D.IsSplitOffLevel w),HasHeckePolyAt f w h.1 (Q w)):IsEigenform f Q
lemma Data.occurringLabels_subsingleton {v:_ ↪ n} {S J χ' κ ν} {L:_→ₗ[ℂ] LevelPlaces.LevelForm S J χ' κ ν} [Nonempty n] (hL:(⇑L).Injective) {p} {F:_→_} (hF:∀ y∈D.eigenPart V p,∀ w (h:D.IsSplitOffLevel w),IsSphericalWith (rightRegular ..) h.1 (F w) (L y).toSmoothForm.1) x {m b} χ ψ (hk:∀ y,HasParahoricType (s:=m) (L y).toSmoothForm.1 (D...
lemma Data.hasParahoricType_chosenGLRep {P} (D:Data P) {n} [Fintype n] {r} [Fintype r] {O:AuxPair D.E r n} {S:Submodule ℂ (_→ WeylIndex n O.κ→ ℂ)} {π : Representation ℂ _ S} {u i v f} (e:∀ k,(π (atSplit v k) u.1).1=rightRegular ℂ _ _ (atSplit v k) f):HasParahoricType f v O.incl (if ·∈Set.range O.incl then 0 else 1) (O.ψ _)⁻¹ (s:=1) 1 f...
lemma Data.hasRigidLabels_spaceW {P} (D:Data P) (j:D.LiftIndex):D.HasRigidLabels (D.spaceW j)
lemma Data.hasRigidLabels_spaceY_zero {P} (D:Data P):D.HasRigidLabels (D.spaceY 0)
```

## New.TwistedHecke

### `New.TwistedHecke.ElementaryDivisors`
- **Imports (4):** `Lib.General.Algebra.ZerosCostDegree`, `Lib.General.LinearAlgebra.HaarUnique`, `Lib.LocalGL.Green.CuspidalAtScalars`, `New.Core.ModuleIndex`
- **Declarations:** `46` theorems/lemmas, `28` definitions/structures
```lean
def permStep (σ : T → Perm (Fin k)) : Module.End ℝ (Fin k × T → ℝ)
def slab (D : T → ℝ)
def pieriCone
def twoBlock r (b : Fin k)
lemma det_interlacing_indicator {x y : Fin k → ℝ} (hx : Antitone x) (hy : Antitone y) : det (of fun b c ↦ ite (y c < x b) (1 : ℝ) 0) = ite ((∀ b, y b < x b) ∧ ∀ b c, b.1 + 1 = c.1 → x c ≤ y b) 1 0
lemma isBounded_inter_slab [Fintype T] (D : T → ℝ) Y : Bornology.IsBounded (Y ∩ slab k D)
lemma volume_inter_slab_eq_signed_sum {v : Fin (m + 1) → _} (hP : 1 < P) D {Ω : Set _} (hΩ : ∀ ν, permStep v P 1 ν ∈ Ω ↔ ν ∈ pieriCone v P) : let Δ τ
lemma prod_mul_volume_inter_slab {N} [NeZero N] {v P} (hP : 1 < P) (D : ZMod N → ℝ) {Ω} (hΩ : ∀ ν, permStep v P 1 ν ∈ Ω ↔ ν ∈ pieriCone v P) : (∏ l : Fin k, ((P ^ N) ^ (l.1 + 1) - 1) / (P ^ N - 1)) * volume.real (Ω ∩ slab k D) = volume.real (slab k D)
-- ... (+66 more declarations in src/New/TwistedHecke/ElementaryDivisors.lean)
```

## Statements

### `Statements`
- **Imports (0):** _Mathlib only (leaf)_
- **Declarations:** `0` theorems/lemmas, `4` definitions/structures
```lean
def RiemannZetaZerosOnLine : Prop
def DirichletLNonvanishingRightOfHalf : Prop
def DirichletLZerosOnLine : Prop
def PrimitiveDirichletLZerosOnLine : Prop
```

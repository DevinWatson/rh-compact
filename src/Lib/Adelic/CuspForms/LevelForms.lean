import Lib.General.LinearAlgebra.BlockMatrices -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.Adelic.CuspForms.ClassReps
import Lib.Adelic.CuspForms.SmoothFormPairing
import Lib.Weil.Unramified.UniformiserScalar
import Lib.DiscreteSeries.FlenstedJensen.TailBounds
section
open Matrix Kronecker Fintype PolyRep
section
open Finset MatMul
variable {Φ} (n) [Fintype Φ] [Fintype n] (kp km l : Φ→ ℕ→ ℕ)
abbrev mixedWeight τ i:=kp τ i+km τ (card n - i)
structure PolyRep.MixedCartanEmbedding where
 matrix:Matrix (WeylIndex n kp×WeylIndex n km) (WeylIndex n l) ℤ
 hasLeftInv:HasLeftInv matrix
 gram_eq:matrixᵀ * weylGram n kp⊗ₖ weylGram n km*matrix=weylGram _ _
 top R [Field R] [CharZero R]:let v {κ} p:=weylEval (R:=R) _ κ (permArray fun _ a↦
 p (equivFin n a))
 matrix.map (↑) *ᵥ v Fin.val=(vecMulVec (v (·.rev)) (v Fin.val)).vec
 intertwines {R} [Field R] [CharZero R] (g : Φ→ GL n R) v :
 matrix.map (↑) *ᵥ weylRep l (-∑ i∈Ico 1 (card n),
 km · i) g *ᵥ v=schur kp (g ·)⊗ₖ schur _ (fun τ↦(g τ)⁻¹.1ᵀ) *ᵥ matrix.map (↑) *ᵥ v
noncomputable def mixedCartan:MixedCartanEmbedding n kp km (mixedWeight n kp km):=Nonempty.some <| by
 obtain ⟨J,J',_⟩:=exists_dual_isometry (κ := km) (rowPos n) _ rfl (by tauto);let K R [CommRing R]:=mulLinearMap R (kronecker (diagonal 1) (J.map (↑))) (comulMatrix R _ kp _);have _ R [CommRing R]:(K ℤ).map (↑)=K R:=by aesop (add simp mul_apply)
 refine ⟨.mk (l:=_+_) (K ℤ) (hLCM.imp' (mulLinearMap ℤ · (1⊗ₖ J')) ?_) (.trans ?_ (cmIE 1).1) ?_ ?_⟩ <;> simp_all [K,weylRep,← (_⊗ₖ _).mul_assoc,← mul_kronecker_mul,← cmIE,transpose_mul,← kroneckerMap_transpose,kronecker_smul,funext @Int.cast_id,cmWE,← mulVec_mulVec (weylEval _ _ _)]
end
section
open HasFiniteType Sum
variable {Φ n N m R L:Type} [CommRing R] [Fintype Φ] [Fintype n] [Fintype N] [Fintype m] {kp km : Φ→ _} [NormedField L] [IsUltrametricDist L] (ε : N⊕m≃n)
omit [Fintype n] in
lemma map_intCast_mul_mulVec (A:Matrix n m ℤ) (B:Matrix m N ℤ) (v:N→ R):(A*B).map (↑) *ᵥ v=A.map (↑) *ᵥ B.map (↑) *ᵥ v:=by simp [← Int.coe_castRingHom]
lemma lIMC {η}:(mixedCartan ..).2.choose.map (@Int.cast R _) *ᵥ (mixedCartan n kp km).1.map (↑) *ᵥ η = η := by simp [↓← map_intCast_mul_mulVec,(mixedCartan ..).2.choose_spec]
lemma norm_schur_mulVec_le (F : FitsRanks N n kp) {A : _→ Matrix n N L} (h : ∀ τ i j, ‖A τ i j‖≤ 1) v : ‖schur kp A *ᵥ v‖≤ ‖v‖ := one_mul ‖v‖ ▸ norm_mulVec_le (congr($(schur_map F (⟨_,h · · ·⟩) NormedField.valuation.integer.subtype) · ·∈_).ge (Subtype.prop _)) v
abbrev HasColumnsBelow n N [Fintype n] [Fintype N] (kp : Φ→ _):=FitsRanks N n kp∧schurDetExp N n kp=0
noncomputable def cartanProduct (g : Φ→ GL n R):=((vecMulVecBilin ..).compl₁₂ (schur kp (g · |>.1.submatrix id (ε∘inl))).mulVecLin (schur km fun τ↦(g τ)⁻¹.1ᵀ.submatrix id (ε∘inr)).mulVecLin).compr₂ (((mixedCartan ..).2.choose.map (↑)).mulVecLin∘ₗ .pi fun p↦entryLinearMap _ _ p.1 p.2)
lemma HasColumnsBelow.schur_mul_schur (hN:HasColumnsBelow n N kp) (A : Φ→ Matrix n N R) (B : Φ→ Matrix N N R):schur kp A*schur kp B=schur _ fun τ↦A τ * B τ := by simp_all [schur_mul_right]
variable (hN:HasColumnsBelow n N kp) (hm:HasColumnsBelow n m km) (ε : N⊕m≃n) {K:Type} [Field K] [CharZero K]
include hN hm
omit [CharZero K] in
lemma map_cartanProduct (y:WeylIndex N kp→ ℂ) (η : WeylIndex m km→ ℂ) (f:ℂ→+* K):f∘cartanProduct ε 1 y η = cartanProduct ε 1 (f∘y) (f∘η):=funext (by simp_all [cartanProduct,← mul_inclMatrix,← map_inclMatrix f,schur_map,entrywise])
lemma mixedCartan_mulVec_cartanProduct y η : (mixedCartan n kp km).1.map (↑) *ᵥ cartanProduct ε 1 y η = (vecMulVec (schur _ (fun _↦inclMatrix K (ε∘inl)) *ᵥ y) (schur _ (fun _↦inclMatrix K (ε∘inr)) *ᵥ η))ᵀ.vec:=by
 exact congr($((ext_schur_weylEval (rowPos N) fun u y _↦ext_schur_weylEval (rowPos m) fun w η _↦by
  let δ := (((equivFin N).sumCongr ((equivFin m).trans Fin.revPerm)).trans finSumFinEquiv).trans ((finCongr (by simp [← card_congr ε])).trans (equivFin n).symm)
  simp [cartanProduct, -mulVec_mulVec];erw [(_:LinearMap.pi _ _=_),lIMC]
  any_goals rw [(mixedCartan ..).5 fun τ↦(by simp : IsUnit (reindex ε δ (fromBlocks (u τ) 0 0 (w τ)ᵀ⁻¹))).unit,MixedCartanEmbedding.top]
  ext;simp [*,← card_congr ε,schur_mulVec_weylEval_of_detExp_zero,inv_fromBlocks_zero₂₁_of_isUnit_iff',weylEval,nablaBasis,tableauPoly,minor,RingHom.map_det,map]
  convert mul_comm .. <;> simp [← ε.symm_apply_eq,permArray,reindex_equiv δ, δ] <;> cases ε.symm _ <;> simp <;> grind [Finset.univ.sum_eq_zero,Fin] : .compr₂ _ (mulVecLin _)=((vecMulVecBilin ..).compl₁₂ (mulVecLin _) (mulVecLin _)).compr₂ (.pi fun _↦entryLinearMap ..))) y η)
lemma weylRep_cartanProduct y η (g:_→ GL n K):weylRep (mixedWeight n kp km) (-∑ i∈.Ico 1 (card n),km · i) g *ᵥ cartanProduct ε 1 y η = cartanProduct ε g y η := lIMC.symm.trans (congrArg _ (funext (by simp_all [↓MixedCartanEmbedding.intertwines,mixedCartan_mulVec_cartanProduct,mul_inclMatrix,HasColumnsBelow,mul_comm])))
lemma weylNormSq_cartanProduct (y:WeylIndex N kp→ ℂ) (η : WeylIndex m km→ ℂ):weylNormSq (cartanProduct ε 1 y η)=weylNormSq y*weylNormSq η := have h:=mixedCartan_mulVec_cartanProduct hN hm ε y η
  by convert congr((star $h ⬝ᵥ weylGramOver⊗ₖ weylGramOver *ᵥ $h).re)
     simp [weylNormSq,star_mulVec,dotProduct_mulVec,← (mixedCartan ..).3, -mulVec_mulVec]
     congr 3 with;simp [mul_apply]
     simp_all [↓map_vecMulVec_star,star_mulVec,← dotProduct_mulVec,← coe_weylNormSq,schur_conjTranspose_weylGram_schur,mul_comm,inclMatrix,← ext_iff,mul_apply]
attribute [local simp] Finset.smul_sum classSum smul_smul
variable {G G' W W'} [Group G] [Group G'] {Γ} {K:Subgroup G} {Γ' K'} [AddCommGroup W] [Module ℚ W] [AddCommGroup W'] [Module ℚ W'] [TopologicalSpace G] [TopologicalSpace G'] [@HasFiniteType G _ Γ K _] [@HasFiniteType G' _ Γ' K' _] {A} [Ring A] [Algebra ℚ A] (a:A) (f:G→ A)
omit hN hm
lemma map_classSum {F} [FunLike F W _] [AddMonoidHomClass F W W'] (L:F) f:L (classSum Γ K f)=classSum Γ K (L <| f ·):=by simp [map_rat_smul]
lemma classSum_sum {ι} s (f : ι→ _→ W):classSum Γ K (∑ i∈s,f i ·)=∑ i∈s,classSum Γ K (f i):=by simpa using Finset.sum_comm
lemma classSum_comm (f:G→ _→ W):classSum Γ K (classSum Γ' K' <| f ·)=classSum Γ' K' fun g'↦classSum Γ K (f · g'):=by simpa [mul_comm] using Finset.sum_comm
lemma mul_classSum:a*classSum Γ K f=classSum Γ K (a*f ·):=by simp [Finset.mul_sum]
@[simp] lemma classSum_mul:classSum Γ K f*a=classSum Γ K (f · * a):=by simp [Finset.sum_mul]
lemma smul_classSum_mem {S} [SetLike S W] [AddSubmonoidClass S W] (p:S) {M} (hM:∀ g,Nat.card (classAut Γ K g)∣M) {f} (hf:∀ g,f g∈p):M•classSum Γ K f∈p:=by simp_all [← smul_assoc,← division_def,← Nat.cast_div_charZero,Nat.cast_smul_eq_nsmul,sum_mem,nsmul_mem]
lemma classSum_le_card_mul_sq {f M} (h:∀ g, √(f g)≤ M):classSum Γ K f≤ Nat.card (DoubleCosets Γ K)*M^2:=by simp_all [Real.sqrt_le_iff];grw [(h _).2,Nat.cast_inv_le_one];simp
end
end
section
open Finset Int
section
open MeasureTheory ComplexConjugate Complex Circle
variable {n} [Fintype n] {ε o Φ F} [Fintype Φ] {u : Φ→ _} (ho : @IsPosFirstOrder n ε o) (hu:∀ τ,IsKDominant ε o (u τ)) (hF:IsHolOfWeight ε o u F)
attribute [local simp] holMinorsPi holMinors sum_nonneg zpow_add₀ weightMinors_ite_eq_zpow ite_eq_iff prod_ne_zero_iff fieldEq diagTorus Measure.real
lemma holMinors_ite_sign {a b} (h:a≤ b) (g:USign ε):holMinors ε (if ε · = 1 then a else b) g=g.1.1.det^b / principalMinor g (ε · = 1)^(b - a):=by rw [holMinors,weightMinors_ite_eq_zpow,div_eq_div_iff,← weightMinors_add_ite,← weightMinors_const,← weightMinors_add_ite] <;> simp <;> grind
  [neg_sum_abs_le_and_le_sum_abs (if ε · = 1 then a else b)]
@[simp] lemma holMinorsPi_one:holMinorsPi ε u 1=1:=by simp
include ho hu
omit [Fintype Φ] in
lemma IsPosFirstOrder.iKDs a τ : IsKDominant 1 o fun i↦cond a 1 0*u τ i+ite (ε i=1) (2*∑ j, |u τ j|) 0:=by have:=neg_sum_abs_le_and_le_sum_abs (u τ);grind [IsKDominant,IsPosFirstOrder,units_eq_one_or (ε _)]
lemma isHolOfWeight_holMinorsPi:IsHolOfWeight ε o u (holMinorsPi ε u):=by
 choose f _ using (isHolOfWeight_weightMinors (ε := ε) ho.1 1 <| ho.iKDs hu ·)
 use f true / f false
 simp_all (maxDischargeDepth:=4) [AnalyticAt.div,diagChar,IsBorelMatrix.diag_ne_zero ho.1, -mul_ite]
include hF
lemma IsHolOfWeight.circle_mean_holMinorsPi h:∫ θ : UnitAddCircle,F ((fun _↦diagTorus ε (θ.toCircle^o ·))*h)*∏ τ,∏ i,↑((θ.toCircle^o i)^u τ i)⁻¹=holMinorsPi ε u h*F 1:=by
 simp [← integral_mul_const];convert! (hF.mul ho.1 (isHolOfWeight_weightMinors ho.1 1
 (ho.iKDs hu false))).circle_mean_weightMinors ho.1 (by
 simpa using! ho.iKDs hu true) _ 1 analyticOnNhd_const using 2 <;> simp (maxDischargeDepth:=4) [-mul_ite,Pi.add_def,← weightMinors_ite_eq_zpow,funext_iff]
lemma IsHolOfWeight.integral_mul_conj_holMinorsPi (hi:Integrable fun h↦F h*conj (holMinorsPi ε u h)):∫ h,F h*conj (holMinorsPi ε u h)=(∫ h, ‖holMinorsPi ε u h‖ ^ 2)*F 1:=by rw [← integral_complex_ofReal,← integral_mul_const,integral_eq_of_circle_mean (map_mul_left_eq_self _ fun _↦diagTorus ε fun i↦·.toCircle^o i) hi];simp [← conj_mul',mul_assoc,← hF.circle_mean_holMinorsPi, *,← integral_const_mul, -holMinorsPi];congr! 2;simp (disch:=simp) [← coe_inv_eq_conj, -pow_ite,mul_div_mul_comm]
lemma IsHolOfWeight.eq_holMinorsPi_mul (i:∀ g,F g⁻¹=conj (F g)) h:F h=holMinorsPi ε u h*F 1:=by simp [mul_comm, -Circle.coe_zpow,← fun t y↦by
  simpa [← i,← coe_inv_eq_conj,← coe_zpow, -fieldEq] using congrArg
    conj (hF.apply_mul_diagTorus y⁻¹ t),← hF.circle_mean_holMinorsPi, *, -holMinorsPi]
end
section
open Fintype GlModule HCParam.IsKHighest Finite
lemma dsCoeff_eq_holMinors {n} [Fintype n] {ε o} (ho : @IsPosFirstOrder n ε o) [Nonempty n] A γ w (hu:IsKDominant ε o w) (hw:HasHolGap ε w γ) (h:500*card n^3+A+card n+1 < γ):let l:HCParam ε := 2*w+twoRho (-o) ⊤
  l.HasLargeGap A∧∀ g:USign ε,l.dsCoeff g=holMinors ε w g:=ho.rec (by
  intro t _ l
  clear_value (L:l=_)
  simp [funext_iff,twoRho] at L
  have k a b (q:o a < o b):ite (ε a = ε b) (l b < l a) (2*(γ - card n)≤ l b - l a):=by
    grind [IsKDominant,HasHolGap,twoRho,twoRho_lt_twoRho q,units_eq_one_or (ε _)]
  have hg:l.HasLargeGap A:=⟨(by grind [o · |>.lt_or_le <| o ·]),(by grind [card_lt_add_card_gt_add_one t ·]),gapThreshold.eq_1 n A ▸ mod_cast by grind⟩
  obtain ⟨rfl,x⟩:=(by grind [(by simpa [twoRho,← sum_boole,← sum_sub_distrib,add_assoc,← sum_add_distrib] using (L · ▸ two_mul_lowestKType hg _ :))]:l.lowestKType=w),isKHighest_dsGenerator hg
  simpa [holMinorsPi,hg] using ((isHolOfWeight_coeffMap (c:=fun _ g↦⟨⟨(·.1.1 g),by simp⟩,by simp⟩) t (fun _↦⟨x.1,by
    have ⟨(a,b),m⟩:=exists_max fun (a,b)↦ite (l.dsAction.E a b l.dsGenerator=0) 0 (o b - o a)
    by_contra;have:=cBnd hg.isUnitaryCasimirGe_dsAction.1
      ⟨(x.eWW [(a,b)] · |>.1),by simp +contextual [word,aaB,x.2,mSMS,DFunLike.ite_apply] at *;grind⟩
    simp [word,sub_mul] at *
    grind [x.2 a]⟩) (fun _ _ _ _↦hasDerivAt_rightDeriv_expU _ _ _)
    (.mkPiAlgebra ..)).eq_holMinorsPi_mul ho (by simpa) (by simp [← dsCoeff_inv]) ![·]))
end
end
noncomputable section
open Matrix NumberField MvPolynomial ComplexConjugate ComplexOrder Subgroup Real PolyRep Finset
section
variable {E r n:Type} [Field E] [NumberField E] [IsCMField E] [Fintype r] [Fintype n]
variable (E) in
structure LevelPlaces where
 (ChosenIndex TwistIndex) [fintypeChosen:Fintype ChosenIndex] [fintypeTwist:Fintype TwistIndex]
 chosenPlace:ChosenIndex→ _
 twistPlace:TwistIndex→ FinPlace E
 apart:IsConjApart (chosenPlace⊕ᵥ twistPlace)
lemma maxCompactAt_le_levelOf {ι} {u : ι→ FinPlace E} {w H} (h:w∉(Set.range u).conjClosure):maxCompactAt n w≤ levelOf u H := .trans (by simp_all [LE.le];grind [star_star]) inf_trivialOn_le_levelOf
def fockLetters {Φ} (s:r→ ℤˣ) (ord:r→ ℕ) (c:ℤˣ):MatrixPoly (Σ _ : Φ,n) ℂ→ₐ[ℂ] MvPolynomial (Φ×n×r) ℂ := aeval fun x↦∑ a with s a=c∧ord a=x.2,X (x.1.1,x.1.2,a)
def letterPoly {Φ} [Fintype Φ] s ord c κ := (@fockLetters r n _ Φ s ord c).toLinearMap∘ₗ toPoly _ κ
end
variable {E n:Type} [Field E] [CMType E] [Fintype n] (P:LevelPlaces E)
abbrev stdClassSum {X} [AddCommMonoid X] [Module ℚ X]:=classSum (W:=X) (stdSpace E n).Γf
namespace LevelPlaces
attribute [instance] fintypeChosen fintypeTwist apart
section
variable {E:Type} [Field E] [NumberField E] [IsCMField E] (P:LevelPlaces E)
instance isConjApart_chosenPlace:IsConjApart P.chosenPlace:=⟨P.apart.1.comp Sum.inl_injective,fun _ _↦P.apart.2 (.inl _) (.inl _)⟩
abbrev placeAt:=P.chosenPlace⊕ᵥ P.twistPlace
abbrev places:=Set.range P.placeAt
end
variable (S:LevelPlaces E) (H:Subgroup (∀ i,GL n (ResField (S.placeAt i)))) (χ : H→* ℂ) (κ : NumberField.InfinitePlace E→ ℕ→ ℕ) (e:NumberField.InfinitePlace E→ ℤ)
def LevelForm:Type:=levelSpace (algFormRep κ e) _ (χ.comp (levelOf.reduction ..)) deriving AddCommGroup,Module ℂ,Module ℚ
instance : CoeFun (S.LevelForm H χ κ e) fun _↦Gf E n→ WeylIndex n κ→ ℂ := ⟨(·.1.1)⟩
attribute [local simp] map_classSum mul_classSum mul_sum Rat.smul_def mul_nonneg gramForm_apply toLinearMapₛₗ₂'_apply dotProduct mulVec
variable {S H χ κ e} (σ : ℂ≃+* ℂ) (φ φ':S.LevelForm H χ κ e)
namespace LevelForm
lemma algFormRep_eq_self_of_mem {k} (hk:k∈levelOf S.placeAt ⊥):algFormRep κ e k φ.1 = φ.1:=by simp [levelSpace_levelOf_apply φ.2 _ 1 (mem_levelOf.1 hk).2]
lemma mem_sphericalAt {w} (hS:w∉S.places.conjClosure) : φ.1∈sphericalAt (algFormRep ..) w:=by simp [↓algFormRep_eq_self_of_mem,maxCompactAt_le_levelOf hS _]
def _root_.evalForm g:=(⟨⟨(· g),by tauto⟩,by tauto⟩:S.LevelForm H χ κ e→ₗ[ℂ] _)
lemma _root_.apply_eq_evalForm g : φ g=evalForm g φ := rfl
def toSmoothForm:S.LevelForm H χ κ e→ₗ[ℂ] (stdSpace E n).forms (κ,e):=Submodule.subtype _
@[irreducible] def innerAt:=((stdLevelIndex (levelOf _ H):ℂ)•smoothPairing (toLinearMapₛₗ₂' ℂ (.comp ↑σ⁻¹ ((starRingEnd ℂ).comp σ)) _ (weylGramOver (κ := κ))) (σ.injective <| by simpa [Int.cast_comm] using gramForm_map_weightRep σ · · ·)).compl₂ (toSmoothForm (χ := χ))∘ₛₗ toSmoothForm (χ := χ) (e:=e)
lemma innerAt_eq_stdClassSum : innerAt σ φ φ' = σ⁻¹ (stdClassSum (levelOf _ H) fun g↦gramForm (σ∘φ g) (σ∘φ' g)):=by unfold innerAt;generalize_proofs;dsimp [smoothPairing];rw [classIntegral_eq_of_le (pairing_mem_smoothInvariants ‹_› ..).1 (fun k hk g↦σ.injective (by simp [← mul_assoc,RCLike.mul_conj,← map_pow, @Complex.norm_eq_one_of_pow_eq_one _ (.card H),ne_of_gt,fun φ : LevelForm ..↦(congr($(φ.2 ⟨_,hk⟩).1 g) : φ.toSmoothForm.1 _ = χ _•φ.toSmoothForm.1 g)])) (levelOf_le_Kf (H:=H))];simp [mul_comm];rfl
lemma conj_innerAt : σ⁻¹ (conj (σ (φ'.innerAt σ φ))) = φ.innerAt σ φ':=by simp [innerAt_eq_stdClassSum,starRingEnd_apply,star_form weylGram_posDef.1, -dotProduct]
lemma eq_zero_of_innerAt_self (h : φ.innerAt σ φ = 0) : φ = 0:=eq_of_eq_on_class_reps Quot.out_eq (funext fun _↦by_contra fun H↦(classSum_pos (fun _↦weylGram_posDef.posSemidef.dotProduct_mulVec_nonneg _) (weylGram_posDef.dotProduct_mulVec_pos (by simpa [funext_iff] using! H))).ne' ((map_eq_zero _).1 (innerAt_eq_stdClassSum σ φ φ ▸ h :)))
end LevelForm
instance : NormedAddCommGroup (S.LevelForm H χ κ e):=InnerProductSpace.Core.toNormedAddCommGroup (cd:=⟨⟨⟨(·.innerAt 1)⟩,LevelForm.conj_innerAt 1,by simp [LevelForm.innerAt_eq_stdClassSum,classSum,sum_nonneg,← weylNormSq.eq_1, -dotProduct],by simp,by simp⟩,LevelForm.eq_zero_of_innerAt_self 1⟩)
instance : InnerProductSpace ℂ (S.LevelForm H χ κ e) := .ofCore _
instance : FiniteDimensional ℂ (S.LevelForm H χ κ e):=finite_levelSpace_smoothFormRep
attribute [local simp] LevelForm.innerAt_eq_stdClassSum
lemma isOfFinOrder_level_char k:IsOfFinOrder (χ.comp (levelOf.reduction ..) k) := χ.isOfFinOrder (isMulTorsion_of_finite _)
variable {E n:Type} [Field E] [NumberField E] [IsCMField E] [Fintype n] {S:LevelPlaces E} {H:Subgroup (∀ i,GL n (ResField (S.placeAt i)))} {χ : H→* ℂ} in
instance : Fact (χ.comp (levelOf.reduction _ H) =ᶠ[nhds 1] 1):=⟨.mono ((isOpen_levelOf (w:=S.placeAt) (H := ⊥)).preimage continuous_subtype_val |>.mem_nhds (by simp)) fun k h↦by simp [show levelOf.reduction _ _ k=1 from Subtype.ext (mem_levelOf.1 h).2]⟩
lemma map_inner_self_eq {χ' l p c c'} {B:S.LevelForm H χ' _ l} {a a':_→ ℂ} (h:∀ g i, σ (φ g i)=c*a g*B g (Equiv.piCongrLeft' _ p i)) (h':∀ g i,star (σ (star (φ g i)))=c'*a' g*B g (p.piCongrLeft' _ i)) (hc:∀ g,a g*star (a' g)=1) : σ (inner ℂ φ φ)=star c'*c*inner ℂ B B:=by set f:=p.piCongrLeft' _;simp_all [inner,↓star_involutive.eq_iff,reindex_equiv f,weylGram_eq_submatrix κ p];grind
namespace LevelForm
variable (σ : ℂ≃+* ℂ) {l:ℕ} [Fact l.Prime] (j:PadicPlace l)
def normSqAt:=classSum stdRatPoints (levelOf _ H) fun g↦weylNormSq (σ∘φ g)
lemma norm_map_inner_le : ‖σ (inner ℂ φ' φ)‖≤ √(φ.normSqAt σ) * √(φ'.normSqAt ((starRingAut.trans σ).trans starRingAut)):=by simp_rw [inner,innerAt_eq_stdClassSum,normSqAt,classSum,finsum_eq_sum_of_fintype,map_sum];grw [norm_sum_le,← sum_sqrt_mul_sqrt_le];gcongr;grw [← sqrt_mul,smul_mul_smul,weylNormSq,weylNormSq,← posDef_cauchy_schwarz weylGram_posDef];repeat simp [-mul_sum]
lemma _root_.gramForm_mem_embValRing {g u v} (hu:weylGauge (ι := ⟨j.ιₚ.comp conj⟩) κ e g u≤ 1) (hv:weylGauge (ι := j) κ e g v≤ 1):gramForm (n:=n) u v∈embValRing (ι := j):=let ⟨γ,h,_⟩:=exists_mul_mem_integralAbove l g 1;by erw [← @weylGauge_embFin (γ := γ), @weylGauge_le_one_iff (hk:=h),← gramForm_map_weightRep 1] at *;exact sum_mem fun _ _↦mul_mem (hu _) (sum_mem fun _ _↦mul_mem (by simp) (hv _))
def integralForms:Submodule embValRing (S.LevelForm H χ κ e) := .copy ((integralFormsAt ⊤ 1).comap (toSmoothForm.restrictScalars _)) {φ | ∀ g,weylGauge κ e g (φ g)≤ 1} (by unfold integralFormsAt GaugeLe;aesop (add simp top_inf_eq))
lemma norm_inner_le_one {A} (hA:∀ g,Nat.card (classAut stdRatPoints (levelOf _ H) g)∣A) (a : φ∈integralForms ⟨j.ιₚ.comp conj⟩) (b : φ'∈integralForms j) : ‖j.ιₚ (A•inner ℂ φ φ')‖≤ 1:=by simpa only [inner,innerAt_eq_stdClassSum] using! smul_classSum_mem _ hA (gramForm_mem_embValRing j (a _) <| b ·)
variable {J:Type} [Fintype J] (y:J→ S.LevelForm H χ κ e) {V β : ℝ}
def pm (σ : J→ ℂ≃+* ℂ):=of fun i l↦stdClassSum (levelOf _ H) fun g↦gramForm (σ i∘y i g) (σ l∘y l g)
def covolumeSq σ := ‖(pm y fun _↦σ).det‖
variable {y} {σ} {k:ℕ} {z:Fin k→ S.LevelForm H χ κ e} (hz:∀ a,(z a).normSqAt σ≤ exp β)
open MatrixOrder in
private lemma pm_psd {σ}:(pm y σ).PosSemidef:=Eq.subst (a:=stdClassSum (levelOf _ H) fun g↦let T:=of fun a i↦σ i (y i g a);Tᴴ * weylGramOver*T) (by simp [pm,classSum,Matrix.mul_assoc,Matrix.sum_apply,entrywise]) (finsum_nonneg fun _↦((weylGram_posDef.posSemidef.conjTranspose_mul_mul_same _).smul (by simp)).nonneg).posSemidef
lemma norm_map_det_gram_le (h:∀ σ,covolumeSq y σ≤ exp V) : ‖σ (Matrix.gram ℂ y).det‖≤ exp V:=by simpa [σ.map_det,pm,inner,toBlocks₁₂,Matrix.map] using le_of_sq_le_sq ((norm_det_sq_le_of_posSemidef ((fromBlocks_toBlocks (pm (y⊕ᵥ y) (cond ·.isLeft ((starRingAut.trans σ).trans starRingAut) σ))).substr pm_psd)).trans (by rw [sq];gcongr <;> apply h)) V.exp_nonneg
include hz
lemma covolumeSq_le:covolumeSq z σ≤ exp (k * β):=by grw [covolumeSq,hadamard_det_inequality pm_psd,exp_nat_mul,← Fin.prod_const];gcongr;simpa [↓← Complex.re_eq_norm.2 pm_psd.diag_nonneg,pm,normSqAt,weylNormSq,← Complex.reLm_coe] using hz _
lemma covolumeSq_elim_le (h:covolumeSq y σ≤ exp V):covolumeSq (y⊕ᵥ z) σ≤ exp (V+k * β):=by grw [exp_add,← h,← covolumeSq_le hz];exacts [fischer_det_inequality pm_psd,norm_nonneg _]

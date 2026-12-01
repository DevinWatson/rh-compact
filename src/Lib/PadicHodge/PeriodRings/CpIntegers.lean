import Lib.General.Algebra.AdicRingHomExt -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.General.LinearAlgebra.CommonEigenvectors
import Lib.ClassField.Places.ProfiniteGalois
section
noncomputable section
open Ideal MulSemiringAction AdicCompletion IsLocalization Algebra algebraMap
variable (M) {R S:Type*} [Monoid M] [CommRing R] [MulSemiringAction M R] [CommRing S] {I J} (f:R→+* S) (h:I≤ comap f J) {π : R} (x:AdicCompletion (span {π}) R)
attribute [local simp] span_singleton_pow mem_span_singleton mul_smul
@[irreducible] def adicMap:AdicCompletion I R→+* AdicCompletion J S:=liftRingHom J (fun n↦(quotientMap _ f (by grw [← le_comap_pow,← h])).comp (evalₐ I n)) fun e↦by
 ext x;simp [evalₐ,← x.2 e,eval];rcases x.1 _;rfl
@[simp] lemma evalₐ_adicMap n x:evalₐ J n (adicMap f h x)=quotientMap _ f (by grw [h,le_comap_pow]) (evalₐ I n x):=by rw [adicMap];generalize_proofs;aesop
@[simp] lemma adicMap_algebraMap (x:R):adicMap f h x=f x:=ext_evalₐ (by simp)
variable {A B} [CommRing A] [CommRing B] [Algebra A R] (i:R→+* B) (f:M→ B→+* B) (m:M)
abbrev actionOfHoms (h1:f 1=1) (hm:∀ a b,f (a*b)=f a*f b):={compHom B ⟨⟨f,h1⟩,hm⟩ with smul:=(f ·)}
@[simp] lemma smul_natCast' (n:ℕ):m•(n:R)=n:=smul_algebraMap m n
abbrev extendAction (hf:∀ m a,f m (i a)=i (m•a)) (h:∀ {F G:B→+* B},(∀ a,F (i a)=G (i a))→ F=G):=actionOfHoms M f (by aesop) fun _ _↦h (by simp [*])
abbrev locAction x [Algebra R B] [Away x B] (h:∀ m,IsUnit ((algebraMap R B).comp (toRingHom M R m) x)):=extendAction M _ (Away.lift x <| h ·) (by simp) (ringHom_ext (.powers x) <| RingHom.ext ·)
instance (priority:=50) wittAction p [Fact p.Prime]:MulSemiringAction M (WittVector p R):=actionOfHoms M (WittVector.map <| toRingHom M R ·) (by aesop) (by aesop)
variable {M} [SMul M A]
instance : SMulDistribClass M R R:=⟨by simp⟩
@[simp] lemma smul_algebraMap_eq_algebraMap_smul [SMulDistribClass M A R] (a:A):m•(a:R) = ↑(m•a):=(smul' ..).symm
lemma smulDistribClass_of_tower [Algebra A B] [Algebra B R] [IsScalarTower A B R] [MulSemiringAction M B] [SMulDistribClass M A B] (h:∀ {m:M} (b:B),m•(b:R) = ↑(m•b)):SMulDistribClass M A R:=⟨by simp [*,smul_def,IsScalarTower.algebraMap_eq A B R]⟩
@[local simp] lemma evalₐ_eq_zero n : cast π ^ n∣x↔evalₐ _ n x=0:=by simpa [evalₐ, -quotientEquivAlgOfEq_coe_eq_factorₐ] using! congr(x∈$(pow_smul_top_eq_ker_eval ⟨{π},by simp⟩))
lemma exists_approx n:∃ y:R,cast π ^ n∣x - y:=⟨(x.evalₐ _ n).out,by simp⟩
variable {x} {X} [AddCommGroup X] [Module R X]
lemma pow_dvd_iff {n} {y:R}:(π : type_of% x)^n∣y↔π ^ n∣y:=by simp [Quotient.eq_zero_iff_mem]
lemma eq_zero_of_forall_pow_dvd (h:∀ n,cast π ^ n∣x):x=0:=ext_evalₐ (by aesop)
lemma isAdicComplete:IsAdicComplete (span {(π : type_of% x)}) (type_of% x):=by simpa using isAdicComplete_self (span {π}) ⟨{π},by simp⟩
lemma isSMulRegular_completion {n:ℕ} (h:IsSMulRegular X n):IsSMulRegular (AdicCompletion (span {(n:R)}) X) n :=
 (map_ext _ (by tauto)).subst ((ofPowSMul_injective _ 1).comp (congr _ (.ofInjective (n:Module.End R X) h ≪≫ₗ .ofEq _ _ (by ext;simp [Submodule.ideal_span_singleton_smul,
 Submodule.pointwise_smul_def,Nat.cast_smul_eq_nsmul]))).injective)
end
end
noncomputable section
open Ideal Metric NeZero PadicComplex Perfection ValuationRing Valued UniformSpace.Completion
attribute [-simp] IsUnit.dvd RCLike.norm_natCast
variable {p:ℕ} [Fact p.Prime] {R R':Type} [CommRing R] [CommRing R'] [Fact ¬IsUnit (p:R)] [Fact ¬IsUnit (p:R')] (f:R→+* R') (x:PreTilt R p)
def tiltMap:PreTilt R p→+* PreTilt R' p:=Perfection.map p (quotientMap _ f (by simp))
lemma coeff_tiltMap {x:PreTilt R p} {n} {y:R} (h:y=coeff _ p n x):f y=coeff _ p n (tiltMap f x) := .symm (congrArg _ h.symm)
lemma tiltMap_id:tiltMap (.id R) x=x:=congrArg (x.map p ·) Quotient.factor_eq
lemma tiltMap_comp {R''} [CommRing R''] [Fact ¬IsUnit (p:R'')] f
 (g:R'→+* R'') (x:PreTilt R p):tiltMap (g.comp f) x=tiltMap g (tiltMap f x):=Perfection.ext (by (repeat erw [coeff_map]);rcases coeff _ _ · x;rfl)
lemma witt_hom_ext {b R} [CommRing b] [CharP b p] [PerfectRing b p] [CommRing R]
 [IsHausdorff (span {(p:R)}) R] {f g:_→+* R} (h:∀ x:b,f (WittVector.teichmuller p x)=g (.teichmuller p x)):f=g:=ringHom_ext_of_approx (⟨_,by simp [h], .trans
 ⟨_,pow_succ ..⟩ <| WittVector.dvd_sub_sum_teichmuller_iterateFrobeniusEquiv_coeff · ·⟩)
variable [IsAdicComplete (span {(p:R)}) R] [IsAdicComplete (span {(p:R')}) R']
@[simp] lemma untilt_tiltMap:(tiltMap f x).untilt=f x.untilt:=teichmuller_spec
 (⟨f <| (powMulEquiv _ p).symm^[·] x |>.untilt,coeff_tiltMap f (by aesop),by simp [← map_pow]⟩)
lemma fontaineTheta_map_tiltMap x:WittVector.fontaineTheta _ p (.map (tiltMap f) x)=f (WittVector.fontaineTheta
 R p x):=by simp_rw [← RingHom.comp_apply];congrm $(witt_hom_ext (by simp)) _
lemma untilt_dvd_iff [IsDomain R] [IsIntegrallyClosed R]:∀ {x y:PreTilt R p},x.untilt∣y.untilt↔x∣y := @((quotientMulEquiv ..).surjective.forall₂.2 fun x y↦⟨fun h↦map_dvd _ (by
 repeat erw [teichmuller₀_mapMonoidHom_idealQuotientMk] at h
 have K := @coeffMonoidHom_pow_p_pow_self R _ p
 choose e he using ((IsIntegrallyClosed.pow_dvd_pow_iff out).1 <| K y · ▸ K .. ▸ h)
 by_cases ∀ n,x.coeffMonoidHom _ _ n≠0
 use ⟨e,by simpa [*,mul_pow] using y.coeffMonoidHom_pow_p⟩,extMonoid he
 use 1,extMonoid (by grind [pow_eq_zero_iff,ne p])),map_dvd _⟩)
lemma untilt_surjective_of_isAIC [h:IsAIC R]:(PreTilt.untilt:PreTilt R p→ R).Surjective:=(⟨_,teichmuller₀_mapMonoidHom_idealQuotientMk (x:=⟨Nat.rec · _,fun _↦Function.surjInv_eq (h.exists_pow_eq p) _⟩)⟩)
lemma fontaineTheta_surjective_of_isAIC [IsAIC R]:(⇑(WittVector.fontaineTheta R p)).Surjective:=untilt_surjective_of_isAIC.forall.2 (⟨_,WittVector.fontaineTheta_teichmuller ·⟩)
variable [IsDomain R] [ValuationRing R]
instance : IsDomain (PreTilt R p) := @NoZeroDivisors.to_isDomain _ _ (coeff _ p 0).domain_nontrivial
 ⟨by simp [← zero_dvd_iff,← untilt_dvd_iff];simp [← WittVector.fontaineTheta_teichmuller]⟩
instance : ValuationRing (PreTilt R p):=iff_dvd_total.2 ⟨by simp [← untilt_dvd_iff,dvd_total]⟩
abbrev Gp (p:ℕ) [Fact p.Prime]:=Gal(PadicAlgCl p/ℚ_[p])
abbrev OC {p} [ThePrime p] := ↥𝓞_ℂ_[p]
abbrev intQpBar (p:ℕ) [Fact p.Prime]:=(PadicAlgCl.valued p).v.valuationSubring
@[simp] lemma b8 {x}:x∈𝓞_ℂ_[p]↔‖x‖≤ 1:=by simp [norm_eq_norm,Valuation.norm_def];rfl
lemma valuation_intQpBar_le_iff x y:intQpBar p x≤ intQpBar p y↔‖x‖≤ ‖y‖ := v.isEquiv_valuation_valuationSubring.symm ..
@[simp] lemma valuation_intQpBar_lt_one_iff {z}:intQpBar p z < 1↔‖z‖ < 1:=by simpa using (valuation_intQpBar_le_iff 1 z).not
instance : IsIsometricSMul (Gp p) (PadicAlgCl p):=⟨(AddMonoidHomClass.isometry_of_norm · (spectralNorm_eq_of_equiv _ · |>.symm))⟩
instance : UniformContinuousConstSMul (Gp p) (PadicAlgCl p):=⟨(isometry_smul _ · |>.uniformContinuous)⟩
instance : IsIsometricSMul (Gp p) ℂ_[p]:=⟨(isometry_smul _ · |>.completion_map)⟩
@[simp] lemma smul_coe_Cp (g:Gp p) x:g•x=(g x:ℂ_[p]):=mod_cast rfl
instance : ContinuousSMul (Gp p) ℂ_[p]:=⟨continuous_prod_of_dense_continuous_lipschitzWith' _ 1 denseRange_coe (isometry_smul _ · |>.lipschitz) (by
 simpa using! (isLocallyConstant_smul · |>.comp coe' |>.continuous))⟩
instance completionAction:MulSemiringAction (Gp p) ℂ_[p] :=
 let f g:=mapRingHom (MulSemiringAction.toRingHom ..) (continuous_const_smul g)
 ⟨(f · |>.map_one),(f · |>.map_mul)⟩
@[simp] lemma norm_smul_Cp (g:Gp p) (x:ℂ_[p]) : ‖g•x‖ = ‖x‖ := by simpa using dist_smul g x 0
instance : UniformContinuousConstSMul ℤ_[p] (PadicAlgCl p):=⟨(uniformContinuous_const_smul ·.1)⟩
variable {p:ℕ} [ThePrime p] (x y:OC)
@[local simp] lemma OC.dvd_iff_norm_le:x∣y↔‖y.1‖≤ ‖x.1‖ := by simp [norm_eq_norm,Valuation.norm_def,(PadicComplexInt.integers p).dvd_iff_le]
instance : MulSemiringAction (Gp p) OC:=(IsInvariantSubring.mk (by simp)).toMulSemiringAction
@[simp] lemma OC.coe_smul (g:Gp p) (x:OC):(g•x).1=g•x:=rfl
abbrev cyclotomicGp:=cycChar (Γ := Gp p) (PadicAlgCl p) p
instance : Fact ¬IsUnit (p:OC):=⟨by simp [isUnit_iff_dvd_one,norm_p_lt_one]⟩
lemma OC.exists_dvd_pow {s t:OC} : ¬IsUnit s→ t≠0→ ∃ n,t∣s^n:=by simp_all [isUnit_iff_dvd_one,exists_pow_lt_of_lt_one,le_iff_lt_or_eq,exists_or,or_imp]
instance : IsLocalization.Away (p:OC) ℂ_[p] := .mk _ (by simp [ne]) (pow_unbounded_of_one_lt ‖·‖
    (by simp [Fact.out]:1 < (p:ℝ)) |>.imp (by simp [norm_p_eq_inv];clear x y;bound)) (by simp)
instance : IsAdicComplete (span {(p:OC)}) OC:=(IsAdic.isAdicComplete_iff <| IsTopologicalAddGroup.ext ⟨⟩ inferInstance <| (nhds_basis_closedBall_pow (by simp [ne])
    (norm_p_lt_one
  (F:=ℂ_[p]))).eq_of_same_basis <| by convert hasBasis_nhds_zero_adic _;ext;simp [span_singleton_pow,mem_span_singleton]).2 ⟨(isClosed_integer _).completeSpace_coe,inferInstance⟩
instance : IsAIC OC := .of_isIntegrallyClosedIn ℂ_[p]

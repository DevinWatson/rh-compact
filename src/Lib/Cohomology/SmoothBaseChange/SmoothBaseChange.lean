import Lib.ClassField.Places.DecompositionLocal -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.Cohomology.ProjectiveLine.NormalizationPullback
section
section
noncomputable section
open CategoryTheory AlgebraicGeometry CommRingCat LocallyConstant WittVector Function AddCommGrpCat TensorProduct Pi
variable {ℓ} [ThePrime ℓ] {n:ℕ} (R:CommRingCat) (Ω) [CommRing Ω] [Algebra R Ω] (Γ) [Group Γ] [MulSemiringAction Γ Ω] [SMulCommClass Γ R Ω]
abbrev ellAdicCoeff:=moduleCoeff (asModules ((testIncl ⋙ locConstAlg) ⋙ wittFunctor ℤ_[ℓ]))
def ellAdicPull n {M N}:=AddMonoidHom.mk' (fun α : M ⟶ N↦(H.mapₗ ℤ_[ℓ] ellAdicCoeff α n).baseChange ℚ_[ℓ]) (by aesop (add simp [H.mapₗ,H.map,Abelian.Ext.mk₀_add,tmul_add]))
attribute [local simp] ellAdicPull H.mapₗ H.map_comp
lemma ellAdicPull.comp {M N K} α β x : @ellAdicPull ℓ _ n M N α (@ellAdicPull ℓ _ n N K β x)=ellAdicPull n (α ≫ β) x:=by induction x <;> simp_all
def geomPoints : Over (Spec R) ⥤ PointFunctor := .mk (pointsToBase ·.hom |> baseChangeOf <| ofHom (algebraMap R Ω)) fun f↦{app _ := ↾fun x↦⟨(⟨x.1.1.1 ≫ f.1⟩,_), .trans congr(⟨Spec.preimage $(by simp)⟩) x.2⟩}
def ellAdicCohom n:=(geomPoints R Ω).op ⋙ .mk _ fun u↦ModuleCat.ofHom (ellAdicPull n (freeAb.map (mapOnTests u.unop)))
def ellAdicCohom.galoisAction X n : Representation ℚ_[ℓ] Γ (ellAdicCohom R Ω n ⟨X⟩) := .comp ⟨⟨fun g : Ω≃ₐ[R] Ω↦ellAdicPull n (freeAb.map (mapOnTests (baseChangeTransition _ (ofHom g) (by aesop)))),congr($((ellAdicCohom ..).map_id _).1)⟩,by intros;ext;erw [ellAdicPull.comp,← freeAb.4];rfl⟩ (MulSemiringAction.toAlgAut ..)
lemma ellAdicCohom.map_galoisAction {X Y} (f:X ⟶ Y) (g : Γ) x:(ellAdicCohom R Ω n).map f.op ((galoisAction ..) g x)=(galoisAction ..) g ((ellAdicCohom ..).map f.op x):=by (repeat erw [ellAdicPull.comp,← freeAb.4]);rfl
lemma exists_ellAdicCoeff_modShortExact_pow k:∃ q:ellAdicCoeff ⟶ locConstCoeff ⟨TruncatedWittVector ℓ k (ZMod ℓ)⟩,ModShortExact ↑(ℓ ^ k) q:=⟨_,modShortExact_of_isReductionMod (q:={app _:=ofHom (.mk' _ (LocallyConstant.ext fun a↦((truncate k).comp (map (evalRingHom a))).map_add · ·))}) fun A↦(witt_reduction_spec (ZMod ℓ) (locConstAlg _)).2.imp (·.1.pow _) fun v↦⟨(truncate_surjective _ _ _ ·.flip |>.imp fun _↦congrArg unflip),fun x↦.trans (by erw [← mem_ker_truncate,← sub_zero x,map_sub,sub_eq_zero,sub_zero];exact
  (LeftInverse.injective flip_unflip).eq_iff) (v.2 ..)⟩⟩
lemma ellMod:∃ q:ellAdicCoeff ⟶ locConstCoeff ⟨ZMod ℓ⟩,ModShortExact ↑ℓ q∧∀ N n,IsDerivedComplete (ℓ : ℤ_[ℓ]) (H N ellAdicCoeff n):=have w A:=witt_reduction_spec (ZMod ℓ) (locConstAlg _)
 ⟨_,modShortExact_of_isReductionMod (q:={app _:=ofHom constantCoeff.toAddMonoidHom}) (⟨w · |>.2.1.1,(w _).1⟩), .cohomology (IsCompleteTorsionFree.isDerivedComplete (B:=wittFunctor _ _) <| w · |>.2.1)⟩
lemma finite_H_ellAdicCoeff {N} (_:Finite (H N (locConstCoeff ⟨ZMod ℓ⟩) n)):Module.Finite ℤ_[ℓ] (H N ellAdicCoeff n):=ellMod.elim fun c ⟨k,d⟩↦let q:=H.push N c _; .of_surjective ((basisFun ..).constr ℕ (invFun q))
 ((d ..).exists_eq_of_approx (.of_isAdicComplete (PadicInt.maximalIdeal_eq_span_p.rec {})) _ _ fun x↦⟨(basisFun ..) (q x),(k.exists_smul_eq_of_push_eq_zero _ (q.sub_mem_ker_iff.2 (invFun_eq ⟨x,rfl⟩).symm)).imp (by simp_all [-basisFun_apply])⟩)
lemma IsCohomEquiv.bijective_ellAdicPull {M N α} (h:IsCohomEquiv (locConstCoeff ⟨ZMod ℓ⟩) α):Bijective (@ellAdicPull ℓ _ n M N α):=ellMod.elim fun _ ⟨e,d⟩↦map_bijective (f:=1) bijective_id ((h.bij.of_mod (β := 𝟙 (𝟭 _ ⋙ _)) e e rfl (by tauto) (d _)).eqv _)
end
end
open CategoryTheory TensorProduct Functor PadicTest AlgebraTensorModule WittVector PadicInt ZMod Comparison
variable {p} [ThePrime p] {S} [CommRing S] [Algebra Ainf S] [Algebra ℤ_[p] S] [IsScalarTower ℤ_[p] Ainf S] (b) [CommRing b] [Algebra (ZMod p) b] (K) [CommRing K] [Algebra S K] [Module.Flat S K] [Algebra ℤ_[p] K] [IsScalarTower ℤ_[p] S K] {Ψ} (θ : asModules (tilt ⋙ periodAlg S) ⋙ tensorWith K K ≅ Ψ)
noncomputable local instance : Algebra ℤ_[p] b := .compHom _ (constantCoeff.comp (fromPadicInt p))
local instance : IsScalarTower ℤ_[p] (ZMod p) b := .of_compHom ..
lemma exists_primitive_period_comparison (hS : IsPeriodRingPair p S K) : ∃ γ : genericTest ⋙ asModules ((testIncl ⋙ locConstAlg) ⋙ wittFunctor ℤ_[p]) ⋙ tensorWith K K ⟶ Ψ, (∀ A a x, γ A (a ⊗ₜ x) = θ.1 A (a ⊗ₜ .of _ _ (1 ⊗ₜ .map (locConstToTilt A).1.1 x))) ∧ ∀ {N N'} {α : N' ⟶ _ ⋙ N}, FP N → FP N' → (∀ n, Module.Finite ℤ_[p] (H N ellAdicCoeff n)) → CoeffCompBij primitiveMap α (almostCoeff (OFlat ⊗[Ainf] S)) → (ofModuleHom _ γ).IsBijective α := let Θ := (testIncl ⋙ locConstAlg) ⋙ wittFunctor _
  let c := NatIso.ofComponents (fun _ ↦ (cancelBaseChange ..).symm.toModuleIso) fun _ ↦ by
    exact ModuleCat.hom_ext tmul_ext
  let j : Θ ⋙ _ ⟶ (oFlatLocConst ⋙ wittFunctor ⋙ algBaseChange S) ⋙ 𝟭
    _ := open Algebra.TensorProduct in (baseChangeTranspose ..).2
    (.mk fun _ ↦ ConcreteCategory.ofHom ⟨includeRight.1.comp (map includeRight.1), fun z ↦ .trans (congrArg (tmul _ 1) (ext fun _ ↦ (includeRight.2 _).trans (congrArg _ (cast_id ..)))) ((includeRight.2 _).trans congr($(IsScalarTower.algebraMap_eq ..) z ⊗ₜ 1).symm)⟩)
  let o := whiskerRight (j ≫ whiskerLeft _ (algCompletion.of ..)) _
  ⟨whiskerLeft _ (c.1 ≫ whiskerRight o _) ≫ whiskerRight primitiveMap (asModules (periodAlg ..) ⋙ tensorWith ..) ≫ θ.1, fun _ _ _ ↦ congrArg (θ.1 _ <| _ ⊗ₜ ·) ((adicMap_algebraMap ..).trans (congrArg _ (congrArg₂ (tmul _) (mul_one 1) (ext fun _ ↦ one_smul OFlat _)))), fun hN hN' hf P ↦ by
  have h₀ A : IsPerfectTorsionFree (oFlatLocConst A) := ⟨perfectRing_tensor (by simp) ⟨.of _ OFlat, inferInstance⟩ ⟨_, perfectRing_locConstAlg _⟩, .of_ne_zero (M := _ ⊗ _) pFlat_ne_zero⟩
  obtain ⟨v, w⟩ := witt_reduction_spec (ZMod p), witt_reduction_spec OFlat, (h₀ · |>.1),
    isTorsionFree_of_dvd_pow (S := ℤ_[p]) hS.isSMulRegular_natCast (unitCoeff_spec · ▸ by aesop)
  refine (isBijective_iff_of_coeff_iso (whiskerRight c.1 (moduleCoeff (𝟭 _))) _ ((isoWhiskerRight θ (moduleCoeff (𝟭 _))).eq_comp_inv.2 rfl)).2 (((hN.isBijective_of_isReductionMod ⟨.of_ne_zero NeZero.out, maximalIdeal_eq_span_p.rec {}⟩ hS.isCompleteTorsionFree (locConstAlg.1 ·.1 |> v |>.2.1) irreducible_p (Θ := Θ) o (by simp
    [Module.rank_lt_aleph0]) (isCompleteTorsionFree_completion <| isSMulRegular_tensor_witt hS.regular <| h₀ ·) fun A _ _ q h ↦ ?_).baseChangeMap_bijective_iff hN).1 (by tauto) |>.trans (P.periodAlg_of_almostCoeff hN hS (by tauto) h₀ isPerfectTorsionFree_tilt) rfl)
  let B := locConstAlg.1 A.1
  let g := (⟨constantCoeff, fun _ ↦ congr(algebraMap _ _ $(cast_id p _))⟩ : Θ A →ₐ[ℤ_[p]] B).toLinearMap
  obtain ⟨_ : IsScalarTower ℤ_[p] Ainf OFlat, ⟨t, u⟩, ⟨s, k⟩, ⟨-, e⟩⟩ := .of_compHom ..,
    h.comp_algebraMap, (v _).1.lTensor g (L := S), (w _).1.lTensor (wittConstCoeff (oFlatLocConst A)) (L := S), CompatibleSMul.of_algebraMap_surjective OFlat B (@ringHom_surjective p ℤ_[p] _ _)
  let E := (cancelBaseChange ..).symm ≪≫ₗ congr (.refl S S) (.ofBijective (rTensor _ B _) ((w _).1.bijective_rTensor ((Algebra.linearMap Ainf OFlat).restrictScalars ℤ_[p]) (ZModModule.char_nsmul_eq_zero p)) ≪≫ₗ equivOfCompatibleSMul (ZMod p) ..)
  have i : (wittConstCoeff ..).baseChange S ∘ₗ (j A).1.toLinearMap = E.1 ∘ₗ g.baseChange S :=
    ext fun a x ↦ congr($(by simp) ⊗ₜ ($(by simp) ⊗ₜ _))
  use t.forall.2 fun _ ↦ (E.surjective.comp s _).imp ((q.comp _).sub_mem_ker_iff.1 ∘ (u _).2 ∘ (e _).1 ∘ LinearMap.sub_mem_ker_iff.2 ∘ congr($i ·).trans), fun x ↦ by
    erw [u, ← e, congr($i x), E.map_eq_zero_iff, k]; rfl⟩
end
section
open CategoryTheory Functor AlgebraicGeometry
variable {C C' D} [Category C] [Category C'] [Category D] {F F'} (c:Comparison F F') {ψ : C ⥤ D} {ψ':C' ⥤ D} (η : ψ' ⟶ c.φ ⋙ ψ)
lemma Comparison.isClosedClass:IsClosedClass fun N↦c.IsBijective (N := ψ ⋙ N) (whiskerRight η N):=(c.devissage ((whiskeringLeft ..) ψ) ((whiskeringLeft ..).map η)).2
abbrev Comparison.IsBijectiveOn P:=c.IsBijective (freeAbMap (Y := ψ ⋙ P) (whiskerRight η P))
class IsCharted {R} (Y:Over (Spec R)) k [CommRing k] [Algebra R k] where
 exists_isCharting:∃ V, @IsCharting k _ (algPointsOf k R Y) V
end
open CategoryTheory AlgebraicGeometry ObjectProperty Function Ideal nonZeroDivisors Algebra
 PrimeSpectrum CommRingCat Set Localization TensorProduct IsSmoothAt Comparison
set_option backward.isDefEq.respectTransparency false
section
variable {C} [Category C] {ℓ A} [CommRing A] [InvertsPrime A ℓ] {g:C ⥤ TestOver A}
 (D:ComparedTheory g)
lemma ComparedTheory.mem_of_isClosedClass_of_isCharting [PreValuationRing A] {P} (c:IsClosedClass P) (b:∀ {X},P (freeAb X)↔D.IsGood (relFreeAb (offClosedFibre X))) {k} [CommRing k] [Algebra k A] {X} (T:∃ V, @IsCharting k _ X V) (h:P (freeAb (reprBy (.ofSelf A)))):P (freeAb ((ι _ ⋙ restrictAlg k A) ⋙ X)):=T.elim fun V T↦b.2 ((D.isGood_iff_of_locally_bijective (V.whisker _).ι
 (T.1.whisker _ · · · · |>.imp (by simp;tauto))).1 (b.1 (T.2 _ (c.comap (restrictAlong _)) fun e
 _↦((c.comap (restrictAlong _)).of_bijective _ (pointMap_algBaseChange_unit_bijective _) (by
 choose a n d _ _ k using (exists_isStandardEtale_mvPolynomial (R:=A) (p := @asIdeal (A⊗[k] e.R)
  _ ·))
 have ⟨s,e⟩:=finite_cover_nhds (isOpen_basicOpen.mem_nhds∘' n)
 exact b.2 ((D.isGood_iff_of_locally_bijective (⨆ p:s,testUnitLocus (a p)).ι fun c φ m M↦
  (iUnion₂_eq_univ_iff.1 e (comap φ.1.1.1 ⟨m,M.isPrime⟩)).elim fun _↦(⟨_,·.2,by aesop⟩)).1
  (b.1 (c.freeAb_iSup {testUnitLocus (a p*f) | (p) (f)} (fun | _,⟨p,f,rfl⟩ => ((fun x↦(k
  p).of_isLocalizationAway (Sₛ := Away x) x) (algebraMap _ _ f)).1.elim fun P↦⟨(c.iff_of_isIso
  (freeAb.map ((testUnitLocus.nonempty_iso_away _).some.2 ≫ (ι _).whiskerLeft (reprMap
  (CommAlgCat.isoMk ((P.equivRing.trans P.equivAwayAdjoinRoot).restrictScalars A)).1) ≫
  (testUnitLocus.nonempty_iso_away _ _).some.1))).1 (b.2 (D.isGood_standard_etale
  (b.1 (c.of_bijective _ pointMap_ofSelf_bijective h)) _ (MvPolynomial.finSuccEquiv ..))),fun _
  ⟨q,g,_⟩↦⟨p,f*a q*g,by aesop (add simp testUnitLocus)⟩⟩) (⟨·,1,by simp⟩))))) :))))
end
variable {ℓ} [ThePrime ℓ] {R:CommRingCat} (A) [CommRing A] [Algebra R A] (Y:Over (Spec R))
noncomputable def algToBaseChange:algPointsOf A R Y ⟶ forget₂ .. ⋙ geomPoints R A Y :=
 ⟨fun c↦↾(⟨(⟨_⟩,⟨ofHom _⟩),congr(⟨$(Spec.homEquiv.eq_symm_apply.1 ·.1.w)⟩)⟩),fun _ _ f↦by
 ext;exact baseChangeOf.ext rfl (f.1.2 · |>.symm)⟩
lemma isBijective_algToBaseChange F:(Comparison.restrict (TestOver.toTest A) F).IsBijective (freeAbMap (Y:=testIncl ⋙ _) ((ι _).whiskerLeft (algToBaseChange A Y))):=HasUnivPoints.isBijective fun c y↦⟨⟨@.of A _ _ _ y.1.2.1.1.toAlgebra,c.2⟩,⟨Over.homMk _
 (Spec.homEquiv.eq_symm_apply.2 congr($(y.2).1))⟩, 𝟙 c,by aesop,fun _ _ f k↦
 ⟨⟨CommAlg.homOfRingHom _ (congr($k.1.2.1.1 ·).symm)⟩,⟨.symm congr(⟨$k.1.1.1,_,_⟩),
 rfl⟩,by bound⟩,by simpa using! bijective_id⟩
lemma isCohomEquiv_generic_fibre {A:ClosurePlace} {p:ℕ} [Fact p.Prime] (hp:A.valuation p < 1) (hℓ : IsUnit (ℓ : A)) [Algebra R A] Y [IsCharted Y R] :
  Components ⟨ZMod ℓ⟩ (Y:=geomPoints R A Y) (baseChangeTransition _ (ofHom A.subtype) rfl):=by
  obtain ⟨_,_,j,J⟩:=InvertsPrime.mk hℓ,(.comp (algebraMap (PadicAlgCl ℓ) _)
    Classical.ofNonempty : Ω→+* ℂ_[ℓ]).toAlgebra,exists_comap_intQpBar_eq hp
  have L:=have : FaithfulSMul A ℂ_[ℓ]:=A.faithfulSMul;hasLineFormula_locallyConstant A
  let κ := Comparison.restrict (TestOver.resScalars A Ω) (locConstAlong (𝟭 _))
  exact IsBijective.eqv ((@isBijective_algToBaseChange _ Ω _ (.compHom ..) Y _).trans_iff.1 ((isBijective_algToBaseChange A Y (locConstCoeff _)).trans (ComparedTheory.mem_of_isClosedClass_of_isCharting ⟨_,Empty,nofun,L,L⟩ (κ.devissage (𝟭 _) (𝟙 _)).isClosedClass (@fun X↦((HasUnivPoints.isBijective (Y:=(offClosedFibre X).toFunctor) (Y':=_ ⋙ X) (u:={app c := ↾(⟨·,eq_top_of_isUnit_mem _ (mem_map_of_mem _ ((A.valuation_lt_one_iff p).2 hp)) ((isUnit_of_invertible ↑p).map (algebraMap Ω c.1))⟩)}) fun c y↦(hasUnivPoints_structurePt A Ω c
    ⟨⟨CommAlg.homOfRingHom _ (IsLocalization.lift_eq fun a:A⁰↦by
    simpa using! eq_top_mono ((map_mono (by intro;simp +contextual [radical,mem_span_singleton,
      (J ▸ Valuation.integer.integers _:(Valued.v.comap j).Integers A).dvd_iff_le,
      isUnit_iff_dvd_one,(exists_pow_lt_of_lt_one ..).imp fun _↦le_of_lt])).trans (map_radical_le
      (I:=span {a.1}) _)) y.2)⟩⟩).imp fun _ ⟨_,s,_,k,B⟩↦by exact ⟨_,s,rfl,fun d _ f e↦
    (k d ⟨⟩ f congr(⟨⟨CommAlgCat.ofHom $(IsLocalization.algHom_ext A⁰ (by ext))⟩⟩)).imp fun _ ⟨⟨_,
    rfl⟩,n⟩↦⟨⟨by simpa using congr($e.1).symm,rfl⟩,by tauto⟩,B⟩).trans_iff (c := .id _)).trans
    ((isCohomEquiv_iff_isBijective.symm.trans (relFreeAb.isCohomEquiv_iff_subsingleton _)).trans ⟨fun h↦⟨Unique.bijective (B:=TotalH (relFreeAb _) (locConstAlong ..)), .of_subsingleton⟩,fun h n↦⟨fun _ _↦DirectSum.of_injective _ (h.1.2.subsingleton.1 ..)⟩⟩)) ‹IsCharted ..›.1
    (by simpa using! (κ.isBijective_of_repr (u := 𝟙 _) ⟨⟨structureMap⟩⟩ (((pointMap_ofSelf_bijective
    _).of_comp_iff' _).1∘' pointMap_ofSelf_bijective) (((@bijective_const_of_isDomain (.of A) _
    _).of_comp_iff _).1
      (bijective_const_of_isDomain (B := .of Ω))
  ))) :) rfl))

import Lib.Shimura.Deformation.DrinfeldLifting -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.Shimura.Uniformisation.AppellHumbert
import Lib.Shimura.ThetaNormality.RiemannRelation
section
open Set Matrix NumberField CategoryTheory Complex LinearMap Submodule LineBundle AlgebraicGeometry Polynomial AddChar IsIntegrallyClosed Category Function ValuativeArc
variable {E n} [Field E] [NumberField E] [Fintype n] (φ : (n→ E)→ₗ[𝓞 E] AdelicTorsion E n)
lemma exMatTC:∃ h,∀ y,torsionClass (h *ᵥ frameCoords 1 y) = φ y:=by
 choose r hr using
  (_root_.id <| Quot.exists_rep <| φ <| Pi.single · · : ∀ _ _,∃ y,torsionClass y=_)
 choose a _ h using fun j↦((isCompact_pi_infinite fun _↦isCompact_Ô).vadd (r j 1)).inter_iInter_nonempty _ (fun x↦(isOpen_preimage_torsionClass {torsionClass (r j x)}ᶜ).isClosed_compl.preimage_of_continuous (f:=(x•·))) fun u↦by
  choose m b e using IsLocalization.exist_integer_multiples (nonZeroDivisors (𝓞 E)) u _root_.id;use m.1•r j m.1⁻¹,⟨_,torsionClass_eq_iff.1 ?_,add_sub_cancel ..⟩,mem_biInter fun x h↦?_
  repeat (try erw [mem_preimage,smul_comm,← smul_assoc,← e _ h]);simp;simp_all
   [← map_smul,← Pi.single_smul,Algebra.smul_def,← division_def]
 use aᵀ;simp_all [mulVec_eq_sum,frameCoords,transpose_transpose a,← map_sum φ,Finset.univ_sum_single]
variable {E:_} [Field E] [CMBase E] {D:PEL E} {Z τ} {X:ThetaFamily D Z τ} {O} [CommRing O] [ValuativeArc O] (y:ThetaObject X (Spec ⟨O⟩)) {g ℓ V} [FinComplexSpace V] (Y:PeriodMap D g ℓ V)
structure ThetaObject.TorusModel where
 baseHom_eq c:algebraMap O ℂ (y.baseHom c) = Φ v₀ c.val
 uniformisation:Uniformisation y.groupScheme V
 (χ θ) hasThetaCoords :
  HasThetaCoords uniformisation.L (atGeneric uniformisation.expMap) y.lineBundle Y.B χ θ
 equivariant (c : 𝓞 E) w:uniformisation.expMap (Y.Q (cmEmbedding c.val•w))=c•uniformisation.expMap (Y.Q w)
 level_eq l:y.levelPoints l=uniformisation.expMap (Y.torsionLift l)
 lattice_eq:uniformisation.L=Y.periodLattice
lemma PeriodMap.exists_uniformisation_of_dense {A N} [IsAbelianScheme A] d (h:SmoothOfRelativeDimension d A.hom) (hN:IsProjEmbedding N A.hom) (w:N.picClass.ParallelogramLaw) (e:V→+ ComplexPoint A) (hd:IsSeparatingFamily (atGeneric e)) (hl:∀ z,N.IsHomogCoords (e z).left (Y.thetaCoord · z)) (hL:∀ l∈Y.periodLattice,e l=0):∃ u:Uniformisation A V,HasThetaCoords u.L (atGeneric u.expMap) N Y.B Y.multiplier (flip Y.thetaCoord)∧u.expMap=e∧u.L=Y.periodLattice∧d=abelianDim E D.Index:=by
  obtain ⟨⟨u⟩,o⟩:=hN.neUnif h,HasThetaCoords.mk hN.1 Y.isAppellHumbert_periodLattice Y.thetaCoord_mem_thetaSpace hl;obtain ⟨⟨B',_,_,h',hp'⟩,⟨F,hF⟩,T,U,C, -⟩:=u.appell_humbert hN w,u.universal e (o.holomorphicAt hN 0),exists_theta_evaluation o
  have P {M χ θ} (t:HasThetaCoords (ι := D.T) _ (atGeneric _) M B' χ θ) :
    HasThetaCoords Y.periodLattice _ M .. := t.pull _ (f := 𝟙 _) (congr($(hF ·).1))
  have ⟨ρ,_⟩ :=
    (P h').riemannForm_eq_of_isFrame o (picClass_eq_iff.1 rfl).choose_spec (o.holomorphicAt hN)
  have key b (hb:∀ l∈Y.periodLattice,B'.riemannPhase (F l) b=1) l (hl':l∈u.L) :
      B'.riemannPhase l b=1:=(fun M (t:HasThetaCoords _ _ M ..)↦by
    choose σ v using fun a↦Y.isAppellHumbert_periodLattice.thetaSpace_le_of_thetaShift_mem
      (Y.thetaCoord_mem_thetaSpace 0) (Y.thetaCoord_ne_zero _) T.range (Y.dualLattice_periodLattice ▸ fun _ ⟨_,a,j⟩↦j ▸ Y.thetaShift_thetaCoord (s:=⟨_,a⟩) rfl 0 ▸ smul_mem _ _ ⟨_,C _⟩)
      ((P t).2.of_riemannForm_eq Y.isAppellHumbert_periodLattice ρ (by aesop) ((P t).3 a))
    simp [U] at v
    have r q:PointFn.IsRegularOn _ ((N.mul M.inv).opens q):=((σ q.2).2.1.1 _).mono inf_le_left
    have ⟨G,hG,H⟩:=h'.exists_theta_of_isSection t ⟨r,fun p q _ _ a b↦hd.pointFn_ext ((r p).mono (by order)) (.mul (regular ..) (r q)) (by simp +contextual [hl .., *,(P t).4 ..,field]) _ _ (by simp_all)⟩ (h'.holomorphicAt hN)
    have H0 z:G (F z)≠0:=(hl z).ne_zero.elim fun i k↦((P t).4 z).ne_zero.elim fun a m h↦
      m (by simpa [*] using H _ a _ (((P h').4 ..).1.1 ((hl ..).1.2 k.isUnit)).ne_zero)
    simpa [F.map_zero ▸ H0 0,h'.2.ne_zero hl',field,eq_comm,one_smul ℂ l ▸ (h'.2.add t.2.neg).apply_smul_of_nonpos hG l (by simp) 1] using
      hG.2 _ hl' 0) _ (h'.pull_translate (u.atGeneric_add b))
  let G:=LinearEquiv.ofBijective F.1 (.of_comp_left (f:=(B'.riemannForm∘ₗ F.1.restrictScalars ℝ).flip) (BilinForm.toDual _ (ρ ▸ Y.isPosRiemann.nondegenerate :).flip).bijective (ker_eq_bot.1 (bot_unique (hp'.nondegenerate.flip.ker_eq_bot ▸ le_ker_iff_comp_subtype_eq_zero.2 (flip_inj (ext_on u.3.2.1 (eq_zero_of_exp_eq_one _ fun ⟨b,h⟩↦key b (by simp_all [LinearMap.ext_iff]) · ·)))))))
  exact ⟨⟨e,Y.periodLattice,funext hF ▸ u.surjective.comp G.surjective,(⟨hL ·,fun h↦Y.isPosRiemann.isDualFamily.5 _ fun y↦ρ ▸ key _ (by simpa [← ρ] using!
    ((Y.isPosRiemann.isDualFamily.1 y).2 · · 0)) (F _) (by simp [*])⟩),(⟨o.holomorphicAt hN ·,fun _ h↦G.ker.le ((u.immersive _).2 _ ((isJet_comp_iff F.hasFDerivAt (u.immersive _).1).1 (by aesop)))⟩),(u.universal · · |>.imp' (G.symm.toContinuousLinearEquiv∘L ·) fun _↦(· · ▸ hF _ ▸ congrArg _ (G.4 _)))⟩,o,by simp [← Y.isPeriodMap.finrank_eq_abelianDim,G.finrank_eq]⟩
namespace ThetaObject.TorusModel
variable {y Y} (m:y.TorusModel Y)
noncomputable def π w:=m.uniformisation.expMap (Y.Q w)
lemma exURoU (φ : O→+* ℂ):∃ ε : (Ô ℚ)ˣ,∀ t,∃ c,algebraMap O ℂ c = ψf E t∧φ c = ψf E (t*finAdeleIncl ℚ E ε):=by
 choose! ζ J using fun (z:ℂ) h↦isIntegral_iff (R:=O).1
  ((IsPrimitiveRoot.orderOf z).isIntegral (orderOf_pos_iff.2 h)).tower_top
 refine .elim ((isCompact_Ô.prod isCompact_Ô).inter_iInter_nonempty (fun t↦{p | φ (ζ (ψf E t)) = ψf _ (t*finAdeleIncl _ _ p.1)∧(ψf E (t*finAdeleIncl _ _ (p.1*p.2))).1 = ψf _ t}) (fun _↦by apply_rules [IsClosed.and,isClosed_eq,Continuous.subtype_val] <;> fun_prop) fun U↦?_) fun _ ⟨⟨a,c⟩,H⟩↦⟨.mkOfMulEqOne ⟨_,a⟩ ⟨_,c⟩ (Subtype.ext (adeleMap_injective (algebraMap _ E) (eq_of_ψf (by aesop)))),(⟨_,J _ <| isOfFinOrder_ψf ·,by aesop⟩)⟩
 choose N hN _ using exists_forall_mul_mem_Ô (U.restrict id);obtain ⟨P,_,I⟩:=isPrimitiveRoot_exp N hN,NeZero.mk hN,IsFractionRing.injective O ℂ;have Q:=(J _ (P.isOfFinOrder hN) ▸ P).of_map_of_injective I;have P':=isRoot_cyclotomic_iff.1 (map_cyclotomic _ φ ▸ (Q.isRoot_cyclotomic hN.pos).map);obtain ⟨⟨k,_⟩,l,_⟩:=P.eq_pow_of_pow_eq_one P'.1,P'.eq_pow_of_pow_eq_one P.1;refine ⟨(k,l),by simp,mem_biInter fun t _↦(Q.eq_pow_of_pow_eq_one (ξ := ζ (ψf E t)) (I (by simp_all [isOfFinOrder_ψf,← Circle.coe_pow,← map_nsmul_eq_pow, ψf_of_mem]))).elim ?_⟩;simp [-nsmul_eq_mul,← nsmul_eq_mul',map_nsmul_eq_pow];grind [isOfFinOrder_ψf,P.isOfFinOrder,pow_right_comm]
noncomputable def fullStructure:y.FullStructure:=have K:=by simpa [← m.lattice_eq] using @Y.sub_mem_periodLattice_iff
  by refine ⟨⟨⟨(m.uniformisation.expMap <| Y.periodPoint <| ratLift g ·), ?_⟩, ?_⟩,fun _↦?_,m.level_eq,fun ι↦Y.isFrameFor.elim fun a F↦(exURoU ι).imp' (a * ·) fun ε H k s t _ _↦(H _).imp fun _ h↦⟨by simpa [mul_right_comm]
    using h.2,fun _ _↦(lift_commutator_iff_weil_pairing _ m.hasThetaCoords · · |>.2 (by
    simpa [*,mul_add,map_add_eq_mul,(ψf_unit_eq_one _).2,(D.mem_T _).1,Y.riemannForm_eq, -nsmul_eq_mul,← frameTorsionClass_apply,show ∀ ξ a b,xiForm ξ (frameCoords g a) (k•b)=k*xiForm ξ s t+xiForm ξ (k•s) (b - t)+xiForm ξ (frameCoords g a - s) (k•b) by simp [star_trivial,xiForm, -nsmul_eq_mul];grind,
      Circle.ext_iff] using (fourierChar_polarisationForm F (ratLift g (torsionClass s)) (k•ratLift g (torsionClass t))).symm))⟩⟩ <;>
    simp [← equivariant,← toRealVectors_smul,K,← map_add,map_add (frameTorsionClass g)]
lemma tpFTC z:m.fullStructure.torsionPoint (frameTorsionClass g z)=m.uniformisation.expMap (Y.periodPoint z):=by simpa [← m.lattice_eq] using! Y.sub_mem_periodLattice_iff.2 (frameTorsionClass_ratLift _)
lemma exists_isTranslationLift_of_dualLattice:∀ b∈Y.B.dualLattice (L:=m.uniformisation.L),Nat.card D.T•b∈m.uniformisation.L∧∃ Φ,IsTranslationLift _ (m.uniformisation.expMap b) Φ∧span O (range (coordSection y.isProjEmbedding.1))∈Φ.invtSubmodule:=m.lattice_eq ▸ Y.dualLattice_periodLattice ▸ fun b H@⟨w,a,h⟩↦⟨Y.card_nsmul_mem_periodLattice H,(y.obj_isThetaStructure.theta_law 1 ⟨_,a⟩).imp fun _ k↦⟨h ▸ by simpa [← tpFTC,m.level_eq] using! k.1,span_le.2 (by aesop)⟩⟩
lemma multiplier_eq_canonicalMultiplier l (h:l∈m.uniformisation.L):m.χ l=canonicalMultiplier Y.B (Y.intAction D.β) l:=by
 have P c:=m.hasThetaCoords.pull _ (e':=atGeneric m.uniformisation.expMap) (f:=(c•𝟙 y.groupScheme).1) (by simp [PeriodMap.intAction,equivariant,atGeneric,← Over.comp_left]) (m.lattice_eq ▸ Y.intAction_mem_periodLattice c)
 simpa [add_comm _ l,m.hasThetaCoords.2.semicharacter,m.hasThetaCoords.2.ne_zero,field,(m.lattice_eq ▸ Y.intAction_mem_periodLattice _) l h,h] using! (((m.hasThetaCoords.mul m.hasThetaCoords).mul (P _)).riemannForm_eq_of_isFrame (P (D.β + 1)) (picClass_eq_iff.1 (by
  simpa [Pic.pairing,add_smul,eq_sub_iff_add_eq] using!
   y.hasClassLaws.2 0 (𝟙 _))).choose_spec).2.1 l h
variable {V'} [FinComplexSpace V'] {g' ℓ'} {x x':ThetaObject X (Spec ⟨O⟩)} {Y':PeriodMap D g' ℓ' V'} (z:GL D.Index E) (hz:ratConj z ℓ = ℓ') (m:x.TorusModel Y) (m':x'.TorusModel Y')
attribute [local simp] PeriodMap.intAction riemannForm_pullForm polarisationForm star_mulVec dotProduct_mulVec π ext_iff₂
lemma torsionPoint_comp {z ψ} (h:∀ w,m.π w ≫ ψ = m'.π (realVecAction z.1 w)) y:m.fullStructure.torsionPoint (torsionClass y) ≫ ψ = m'.fullStructure.torsionPoint (torsionClass ((g'⁻¹*toFinGL z*g).1 *ᵥ y)) :=
 denseRange_frameCoords (g:=g).induction_on y ⟨IsLocallyConstant.comp₂ isOpen_preimage_torsionClass (.comp_continuous isOpen_preimage_torsionClass (by fun_prop)) (m.fullStructure.torsionPoint · ≫ ψ = m'.fullStructure.torsionPoint ·) Not⟩ (by simpa [← tpFTC,frameTorsionClass_apply,frameCoords,LinearMap.compLeft,comp_def,RingHom.map_mulVec] using h <| toRealVectors ·)
lemma exists_matrix_of_hom ψ [hψ : IsLinear ψ] {μ : ℕ} (hμ : μ≠0) (H:x'.lineBundle.picClass.pull ψ.left = μ•x.lineBundle.picClass):∃ z:GL D.Index E,(∀ w,m.π w ≫ ψ = m'.π (realVecAction z w))∧(∀ y w, μ * polarisationForm D Y.β y w=polarisationForm D (z.1ᴴ * Y'.β * z) y w)∧ratConj z ℓ = ℓ':=by
 have ⟨F,hF⟩:=m'.uniformisation.universal ((IsAddMonHom.addMonoidHom ψ _).comp _)
  ((m.uniformisation.immersive 0).1.comp_hom _)
 have R:=(m.hasThetaCoords.pow μ).riemannForm_eq_of_isFrame (m'.hasThetaCoords.pull _ (congr(_ ≫ $(hF ·).1)) (by simp_all)) (picClass_eq_iff.1 (by aesop)).choose_spec;choose f _ v using fun y↦(exists_nsmul_adelicTorsion_eq_zero (frameTorsionClass g y)).choose_spec |> (Y'.nsmul_mem_latticeOver ·.1 (S := ⊥) (u:=F (Y.Q (toRealVectors y))) |>.1 (by simp [← m'.lattice_eq,← tpFTC,← nsmul_comp,← map_nsmul m.fullStructure.torsionPoint, *]))
 have L c:F∘L Y.intAction c=Y'.intAction c∘L F :=
  m'.uniformisation.linear_ext (by simp [equivariant, *])
 simp [DFunLike.ext_iff,reindex_equiv Y.Q,← Y'.Q.eq_symm_apply] at L v hF
 have ⟨z,h⟩:∃ z,∀ w,F (Y.Q w)=Y'.Q (realVecAction z w) :=
  ⟨toMatrix' (.extendScalarsOfIsLocalization (nonZeroDivisors (𝓞 E)) E (by use! f <;> simp [*,← toRealVectors_injective.eq_iff])),drTRV.eq⟩
 obtain ⟨z,rfl⟩:=z.mulVec_injective_iff_isUnit.1 fun a b k↦toRealVectors_injective (Y.Q.injective (sub_eq_zero.1 ((R.1 ▸ (Y.isPosRiemann.nsmul hμ).nondegenerate (L:=Y.periodLattice)).1 _ (by simp [*]))));use z, ?_, ?_,Y.isPeriodMap.ratConj_eq Y'.isPeriodMap F h <;> simp_all [↓← Y.riemannForm_eq,Y'.riemannForm_eq,↓map_conjTranspose_mul_mul]
include hz
lemma exists_isogeny {k} {μ : ℕ} (hk:g'⁻¹*toFinGL z*g=k) (hi:∀ i j,k i j∈Ô E) (hμ : IsScalarFrame k⁻¹ μ):x'.baseHom=x.baseHom∧∃ ψ,IsIsogeny ψ∧IsLinear ψ∧x'.lineBundle.picClass.pull ψ.left = μ•x.lineBundle.picClass∧(∀ y,m.fullStructure.torsionPoint (torsionClass y) ≫ ψ = m'.fullStructure.torsionPoint (torsionClass (k *ᵥ y)))∧∀ w,m.π w ≫ ψ = m'.π (realVecAction z w):=by
  obtain ⟨_,S,rfl⟩:=(z.map _).mul_inv_eq_iff_eq_mul.1 hz,Y.Q.surjective,hk
  let F:V→L[ℂ] V':={Y.Q.arrowCongr Y'.Q (realVecAction z.1).toContinuousLinearMap with map_smul' a:=by simp_all [↓S.forall,← Y'.Q.symm.injective.eq_iff,smul_re_im a,← PeriodMap.isPeriodMap _ _,funext_iff]}
  have ⟨ψ,a,G,c⟩:=(fun L R↦have P:=m'.hasThetaCoords.pull F (fun _↦.symm (comp_id _)) L;exists_hom_of_hasThetaCoords (s':=m'.uniformisation.expMap.comp F) _ m.hasThetaCoords (by simp_all) x.obj_isThetaStructure.4 (by grind [exists_isTranslationLift_of_dualLattice]) x'.isProjEmbedding x.isProjEmbedding x.hasClassLaws.1 x'.hasClassLaws.1 ⟨P.1,m.hasThetaCoords.2.nsmul μ,(P.2.of_riemannForm_eq (m.hasThetaCoords.2.nsmul μ) R (by simp_all [multiplier_eq_canonicalMultiplier,canonicalMultiplier,mul_left_comm,S.forall,F,← Complex.exp_nat_mul,← mulVec_smul]) <| P.3 ·),(F · |> m'.hasThetaCoords.4
    |>.smul (by simp))⟩) (by simpa [lattice_eq,F,frameLattice,mem_classLattice] using
    (realVecAction_mem_frameLattice hi (P := ·))) (by simp [F,S.forall,PeriodMap.riemannForm_eq,← map_conjTranspose_mul_mul,vecMul_smul,Matrix.map_smul',Finset.mul_sum,Y.isSignedFrameFor.conj_eq_smul Y'.isSignedFrameFor hμ];grind)
  use RingHom.ext (IsFractionRing.injective O ℂ <| m.baseHom_eq · ▸ m'.baseHom_eq _), ψ,finite_flat_of_quasiFinite _ (locallyQuasiFinite_of_pull_picClass x.isProjEmbedding (by aesop) c) ((isSeparatingFamily_atGeneric m'.uniformisation.surjective).2.surjective _ (atGeneric m.π∘realVecAction z⁻¹∘Y'.Q.symm) ?_),⟨fun c↦(isSeparatingFamily_atGeneric (m.uniformisation.surjective.comp S)).hom_ext ?_⟩,c,m.torsionPoint_comp m' ?_ <;>
    simp [← assoc (m.uniformisation.expMap _),← equivariant,atGeneric,← Over.comp_left,F, *]
end ThetaObject.TorusModel
structure AnalyticFamily (D:PEL E) where
 U:TopologicalSpace.Opens (BallBase D.Index)
 isConnected:_root_.IsConnected U.1
 (frame) reflection:_→ _
 torus b:ThetaTorus D frame (reflection b) (BallFibre E D.Index)
 analyticAt:∀ b₀∈U,∀ w,AnalyticAt ℂ (torus · |>.Q w) b₀
 eq_zero_of_linear:∀ b∈U,∀ v,let d y:=fderiv ℂ (torus · |>.Q ((torus b).Q.symm y)) b v
  (∀ y,d (Complex.I•y)=Complex.I•d y)→ v=0
 form_const b' b:(torus b).β = (torus b').β∧∀ w,(torus b).B ((torus b).Q w)=(torus b').B ((torus b').Q w)
 re_pos b:∀ u≠0,0 < ((torus b).B u u).re
attribute [local fun_prop] ContinuousLinearMap.analyticAt analyticAt_fst analyticAt_snd
lemma AnalyticFamily.exists_analytic_thetaCoord (f:AnalyticFamily D) {b₀} (h₀:b₀∈f.U):∃ c:_→ ℂ,(∀ z t,AnalyticAt ℂ (fun p↦(c p.1•((f.torus p.1).thetaCoord · p.2)) t) (b₀,z))∧∀ᶠ b in nhds b₀,IsUnit (c b):=by
 let Q b:=(f.torus b₀).Q.symm.trans (f.torus b).Q
 choose _ _ S _ w hz using
  (f.torus · |>.isAppellHumbert_latticeOver_lagrangian.poincareSeries_spec <| f.re_pos _)
 choose c hc using fun b↦((PeriodMap.exists_thetaSpace_lagrangian_le_span _).2.2 ⟨_,S b (Q b (w b₀))⟩).imp fun _↦congrArg (·.1);have a w (z : BallFibre E D.Index):=(f.analyticAt (_,z).1 h₀ w).comp analyticAt_fst;have hφ z:=(((f.torus b₀).isAppellHumbert_latticeOver_lagrangian.summable_and_analyticAt_tsum (T:=(Q ·)) ((f.U.2.eventually_mem h₀).mono (by solve_by_elim [Q,analyticAt])) (by simp_all [Q,re_pos]) _).2.comp (x:=(_,z)) (f:=fun p↦(p.1,(f.torus b₀).B (w b₀),p.2 - Q _ (w b₀),p.2)) (by simp [Q];fun_prop)).congr (.of_forall fun p↦(tsum_congr (by simp [Q,IsAppellHumbert.poincareTerm,f.form_const b₀,canonicalMultiplier,PeriodMap.intAction,PeriodMap.riemannForm_eq,mem_classLattice])).trans ((((Q p.1).subtypeEquiv (by simp [Q,mem_classLattice,ContinuousLinearEquiv.eq_symm_apply])).tsum_eq _).trans congr($(hc p.1) p.2).symm));use c,fun _ _↦?_,((hφ _).curry_left.continuousAt.eventually_ne (by simpa [hc,Q] using hz _)).mono (by aesop);simp [PeriodMap.thetaCoord,normalizedShift,PeriodMap.torsionLift,thetaShift,f.form_const b₀,canonicalMultiplier,PeriodMap.intAction,PeriodMap.riemannForm_eq,mul_left_comm (c _)];refine .mul ?_ (.mul ?_ ((hφ _).comp₂ analyticAt_fst (.add ?_ (a ..)))) <;> fun_prop
lemma ThetaObject.TorusModel.exists_model_over_arc {E V} [Field E] [CMBase E] [FinComplexSpace V] {D:PEL E} {g ℓ Z τ O} {X:ThetaFamily D Z τ} [CommRing O] [ValuativeArc O] {y x:ThetaObject X _} {Y:PeriodMap D g ℓ V} (m:x.TorusModel Y) (h:x.IsPullbackAlong (@genericPt O _ _) y):∃ m':y.TorusModel Y,∀ w,genericPt ≫ (m'.π w).left=(m.π w).left ≫ h.schemeMap.left:=by
  let j:=LinearEquiv.ofBijective h.isGroupBaseChange.pullSection
    (h.isGroupBaseChange.pointEquiv.symm.bijective.comp bijective_restrict_genericPt)
  have E w:atGeneric (j.symm∘m.uniformisation.expMap) w=_ :=
    h.isGroupBaseChange.pullSection_comp _ ▸ congr($(j.4 _).1 ≫ _)
  refine ⟨⟨((@genericPt_eq O .. ▸ h).baseHom_eq_comp ▸ m.baseHom_eq :),⟨.comp j.symm m.uniformisation.expMap,_,by simpa using m.uniformisation.surjective, ?_,
    _root_.funext E ▸ m.uniformisation.immersive_of_isPullback h.isGroupBaseChange.1,fun γ k↦
    (k.exists_isHomogCoords y.isProjEmbedding.1).elim fun _ ⟨a,b⟩↦
    (m.uniformisation.universal (.comp j γ) (.of_isHomogCoords x.isProjEmbedding a (b.mono fun _ c↦h.lineBundle_eq_pull ▸ .pull_iff.2 (h.isGroupBaseChange.pullSection_comp _ ▸ c)))).imp ?_⟩,_,_,by simpa [_root_.funext E] using {h.lineBundle_eq_pull ▸ m.hasThetaCoords with isLinearSystem:=y.isProjEmbedding.1}, ?_,(j.eq_symm_apply.2 <| h.levelPoints_eq_pullSection _ ▸ m.level_eq ·),m.lattice_eq⟩,E∘' _⟩ <;> simp_all [equivariant]
end
seal Finset.univ Finset.sum Finset.prod
open Algebra ThetaObject AlgebraicGeometry CategoryTheory Complex Finset FourierTransform IsArtinianRing LinearMap Matrix NumberField OrzechProperty Category MorphismProperty CategoryTheory.Over NumberField.RingOfIntegers
variable {E k B:Type} [Field E] [CMBase E] {D:PEL E} [Field k] {Z σ} {X:ThetaFamily D Z σ} {x:ThetaObject X (Spec ⟨k⟩)} [CommRing B] [IsLocalRing B] [IsNoetherianRing B]
attribute [-simp] map_smul in
lemma exists_torusModel {τ} {X:ThetaFamily D Z τ} {x:ThetaObject X _} (e:x.FullStructure) (b:∀ c,x.baseHom c = Φ v₀ c.val):∃ g ℓ d,∃ᵉ (Y:PeriodMap D g ℓ (Fin d→ ℂ)) (m:x.TorusModel Y),m.fullStructure.torsionPoint=e.torsionPoint∧IsReflection ℓ := by
  obtain ⟨⟨u⟩,⟨d,hb⟩,q,_,_,_,J,R⟩ :=
    x.isProjEmbedding.neUnif x.smoothOfRelativeDimension,(exists_mixedEquiv.imp' (mixedEmbedding.latticeBasis E).map (by aesop):∃ d,∀ i,d i=cmEmbedding ↑(basis E i)),by
    simpa [conj_eq_iff_im] using D.emb_star_beta_ne,X.signature 0 x
  choose F hF using fun i↦u.universal ((IsAddMonHom.addMonoidHom (basis E i•𝟙 x.groupScheme) _).comp u.expMap) (atGeneric_eq _ ▸ (u.immersive 0).1.comp_hom _);let G:=d.constr ℝ F
  have he (c : 𝓞 E) z:u.expMap (G (cmEmbedding c) z)=c•u.expMap z :=
    (basis E).sum_repr c ▸ by simp [G,← hb,hF,↓sum_smul, -zsmul_eq_mul,↓map_sum]
  choose l hl using (u.surjective <| e.torsionPoint <| frameTorsionClass 1 <| Pi.single · 2⁻¹);let P:=∑ j,(ContinuousLinearMap.coeLM ℝ).flip (2•l j)∘ₗ G∘ₗ .proj j
  have h y (h:2•y∈(frameTorsionClass 1).ker):u.expMap (P (toRealVectors y))=e.torsionPoint (frameTorsionClass 1 y):=by
    choose c hc using (by simpa [kerFTC] using h);simp [P,toRealVectors,hc,← he,← hl,two_mul,congrArg (frameTorsionClass 1) (by simp [funext_iff,Algebra.smul_def, *,field]:y=∑ j,c j•Pi.single j 2⁻¹)]
  have T:=by simpa [Submodule.eq_bot_iff] using (isIntegral_of_smul_mem_submodule (u.L.map ((P.toAddMonoidHom.comp toRealVectors).toRatLinearMap.range.mkQ.restrictScalars ℤ)) · .of_finite (2⁻¹:ℚ) (Set.forall_mem_image.2 ((MulAction.surjective₀ (two_ne_zero' ℚ)).forall.2 fun z _↦(frameTorsionClass_surjective (g:=1).exists.1 (x.exists_apply_eq_of_torsion e.injective (u.expMap z) ⟨2,by simp_all [two_smul]⟩)).elim fun y a↦⟨z - P (toRealVectors y),by simp_all [h y (e.injective _),two_smul],by simp⟩))
    |> IsIntegrallyClosed.isIntegral_iff.1 |>.imp fun _↦congrArg Rat.den)
  let Q:=(LinearEquiv.ofBijective P (bijective_of_surjective_of_finrank_le P (range_eq_top.1 (eq_top_mono (Submodule.span_le.2 fun _↦by simp;grind) u.3.2.1)) (by simp [abelianDim.eq_1 E,mul_assoc]))).toContinuousLinearEquiv
  have K c w:Q (c•w)=G c (Q w):=by simp [Q,P,G.map_mul_iff.2 (ext_basis d d fun i j↦u.linear_ext (by simp [← map_mul,mul_smul, *]))]
  obtain ⟨X,o,_, ξ,s⟩:=(reindex_equiv Q).2.1.1
    (u.hasSignature_iff he J x.isGroupBaseChange (by simp) (ρ := x.baseHom).1 R)
  have H c:G c (Q X)=c v₀•Q X:=d.sum_repr c ▸ by simp [sum_smul,mul_smul, *]
  have A (w:RealVectors E D.Index):=by
    simpa [H,← K,smul_comm (w _),← map_sum,← smul_sum,smul_smul (ξ _),← dotProduct.eq_1,← pi_eq_sum_univ',← sum_smul] using congr(∑ k,G (w k) $(s (Q (Pi.single k 1))))
  choose f v using fun y↦x.exists_apply_eq_of_torsion e.injective (u.expMap (Q (toRealVectors y)))
    ((exists_nsmul_adelicTorsion_eq_zero (frameTorsionClass 1 y)).imp fun m k↦by simpa [k, -nsmul_eq_mul] using! h (m•y))
  obtain ⟨⟨m,Y⟩,⟨ε,P⟩,B, χ, θ,h,hp⟩:=exMatTC (by use! f <;> simp [← e.injective.eq_iff, *]),e.weil_pairing 1,u.appell_humbert x.isProjEmbedding x.hasClassLaws.1
  simp [← e.injective.eq_iff,v] at Y;let R:=BilinForm.congr Q.1.symm B.riemannForm;let M:=finAdeleIncl ℚ E ε•mᴴ * m
  have W y z : 𝐞 (R (toRealVectors y) (toRealVectors z)) = ψf _ (xiForm D.ξ (M *ᵥ frameCoords 1 y) (frameCoords 1 z)):=Circle.ext (by
    have ⟨N,hN,H⟩:=exists_forall_mul_mem_Ô (m *ᵥ frameCoords 1 y⊕ᵥ m *ᵥ frameCoords 1 z)
    obtain ⟨_,⟨⟩⟩:=DivisibleBy.surjective_smul _ ℤ (Nat.cast_ne_zero.2 hN) (y,z)
    simp [← nsmul_eq_mul,smul_smul,← @torsionClass_eq_zero _ D.Index,← Pi.smul_def] at H
    obtain ⟨⟨⟨_,a⟩,_,b⟩,_,rfl,c⟩ :=
      H.imp e.exists_isTranslationLift e.exists_isTranslationLift,H.elim (P _ _ _)
    simpa [star_trivial,xiForm,M,star_mulVec_dotProduct,R,← nsmul_eq_mul,mul_smul,mul_left_comm]
      using ((lift_commutator_iff_weil_pairing u h (Y _ ▸ a) (Y _ ▸ b)).1 (c _ _ a b)).symm)
  choose r a using fun z y↦(⟨_,mod_cast (eq_add_of_sub_eq (fourierChar_eq_one.1 ((𝐞).toAddMonoidHom.sub_mem_ker_iff.2 (W ..))).choose_spec).symm⟩:∃ q:ℚ,q=R (toRealVectors y) (toRealVectors z));choose β k using fun i j↦by simpa [DFunLike.ext_iff,BilinForm.toDual] using (BilinForm.toDual _ (traceForm_nondegenerate ℚ E)).surjective (AddMonoidHom.mk' (r (Pi.single i 1) <| Pi.single j <| D.ξ⁻¹ * ·) (by simp [a,mul_add,Pi.single_add,← @Rat.cast_inj ℝ])).toRatLinearMap
  have hβ : (of β).map (↑)=M:=Matrix.ext fun i j↦eq_of_ψf (denseRange_algebraMap_finAdele.eq fun t↦by
    simp [ψf_eq,← map_mul,mul_comm t,xiForm,frameCoords,entrywise,apply_ite,mul_comm (M ..),← mul_assoc,ne_zero_of_map (ne_of_apply_ne im (D.xi_im_pos_and_re_eq_zero v₀).1.ne'), *])
  have rf:R=polarisationForm D (of β):=LinearMap.ext (isClosed_property drTRV (R.eqLocus _).closed_of_finiteDimensional fun y↦sub_eq_zero.1 (eq_zero_of_exp_eq_one _ (drTRV.eq (by simp [W,← hβ, 𝐞.map_sub_eq_div,← ψf_eq,xiForm,frameCoords,entrywise]))));obtain ⟨m,rfl⟩:IsUnit m:=isUnit_of_mul_isUnit_right (hβ.subst (.map (RingHom.mapMatrix _) (mulVec_injective_iff_isUnit.1 fun _ _ _↦toRealVectors_injective (R.ker_eq_bot.1 (hp.nondegenerate.congr _).ker_eq_bot (LinearMap.ext (drTRV.eq (by simp [*])))))))
  have v y:e.torsionPoint (frameTorsionClass m⁻¹ y)=_ :=
    .trans (by simp [frameCoords,frameTorsionClass]) (Y y)
  refine ⟨m⁻¹,_,_,⟨_,Q,B,⟨ε,gram_inv_of_gram_eq (by simp [*,M])⟩,fun w↦Q.eq_symm_apply.1 (Matrix.ext fun j v↦_root_.cast ?_ congr(Q.symm $(A w) j v)),h.2.1,congr_fun₂ rf,hp⟩,⟨b,u, χ, θ,h,by simp [*],by simp [e.3,PeriodMap.torsionLift,← v],
    Submodule.ext ?_⟩,LinearMap.ext (by simp [TorusModel.fullStructure,← v]),(X · v₀),(I / (Φ v₀ D.β.val).im)•(ξ <| Q <| Pi.single · 1), ?_,rfl⟩
  · by_cases v=v₀ <;> simp [D.emb_beta_eq_of_ne, *, -K,vecMulVec_mulVec,← by simpa [← K] using
      (H <| Pi.single v₀ ·),Complex.ext_iff,smul_re_im (Φ v₀ _)] <;> clear * - q <;> grind
  · simp [mem_classLattice,← e.injective.eq_iff,v,Q];clear * - T;grind
  simp [← by simpa [smul_left_inj, *,← sub_smul] using A X,Complex.ext_iff,← two_mul,field]
lemma ThetaObject.IsRigid.eq_zero_of_pairing_eq_zero (hx:x.IsRigid) {l} [hl:Fact l.Prime] [CharP k l] {S b} {w:ThetaObject X S} (hb:w.IsPullbackAlong b x) {t:Spec ⟨B⟩ ⟶ _} (y : .mk t ⟶ w.groupScheme) m {C} (a:Spec C ⟶ _) [Nontrivial C] (hm:l^m•(homMk a : .mk (a ≫ t) ⟶ _) ≫ y=0) (h:∀ ⦃T⦄ a z,w.lineBundle.picClass.pairing (T:=T) (a ≫ y) z=0):y=0:=by
 choose u hp using w.exists_isPullbackAlong t;obtain ⟨z,rfl⟩:=hp.isGroupBaseChange.pointEquiv (T := .mk (𝟙 _)).surjective y
 have:=u.obj_isThetaStructure.card_nsmul_eq_zero_of_lift (hx (hp ▸ hb ▸ assoc t b x))
  u.isProjEmbedding (exists_isTranslationLift_iff.2 (by simpa [hp.lineBundle_eq_pull,Pic.pairing,hp.isGroupBaseChange.atPoint_picClass_pull] using! h (homMk _ rfl) hp.schemeMap)).choose_spec
 exact section_eq_zero_of_torsion u.smoothOfRelativeDimension u.obj_isThetaStructure.4 this
  ((nsmul_eq_zero_iff_of_coprime (hl.1.coprime_pow_of_not_dvd ((CharP.isUnit_natCast_iff hl.1).1 x.obj_isThetaStructure.4))).1 ⟨by simp_all [← comp_nsmul],hp.isGroupBaseChange.pointEquiv.injective (by simpa)⟩) ▸ map_zero _
lemma ThetaObject.IsRigid.eq_of_hom (hx:x.IsRigid) {x₁ x₂:ThetaObject X (Spec ⟨B⟩)} {b} (hb:x₁.IsPullbackAlong b x) (hρ : x₁.baseHom=x₂.baseHom) j [hl:IsLinear j] (hN:∀ ⦃T⦄ y z,x₁.lineBundle.picClass.pairing (T:=T) y z=x₂.lineBundle.picClass.pairing (y ≫ j) (z ≫ j)) (hη : ∀ l,x₁.levelPoints l ≫ j=x₂.levelPoints l):x₁=x₂∧j.left ≫ x₂.toFamily.left=x₁.toFamily.left:=by
  have e:=x₁.obj_isThetaStructure.pull_eq_of_picClass_eq (hx hb) x₂.obj_isThetaStructure
    D.odd_card j (by tauto) ((x₁.hasClassLaws.2 0 (𝟙 _)).2.trans (by simpa [*] using! (x₂.hasClassLaws.2 0 j).2.symm))
  have:=X.eq_of_list_eq _ _ (by simpa [baseHom,specMap] using congr(specMap $hρ)) (by simp_all
    [← levelPoints_comp_toFamily,← hη,lineBundle])
  use this,X.embeds.ext e (by aesop)
open DualNumber
variable [IsAlgClosed k] {Y:ThetaFamily D Z σ} {x₀:ThetaObject Y _} {x x':ThetaObject Y (Spec ⟨k[ε]⟩)} {hq:IsPullbackAlong (sqZeroReduction k k) x₀ x} {hq':IsPullbackAlong _ x₀ x'} (f) [IsAdditive f] {a : 𝓞 E} (hf:hq.schemeMap ≫ f=a•hq'.schemeMap) [Fact (ringChar k).Prime]
instance : Module.Finite k k[ε] := .prod
include hf
lemma isLinear_and_pairing_eq_of_reduction:IsLinear f∧(∀ {T} y,y ≫ f=0→ AgreeModEps hq hq T (a•y) 0)∧∀ {s},x.IsPullbackAlong s x₀→ ∀ ⦃T⦄ (y z:T ⟶ _),x'.lineBundle.picClass.pairing (y ≫ f) (z ≫ f)=x.lineBundle.picClass.pairing (y ≫ (a•𝟙 _)) (z ≫ (a•𝟙 _)):=by
  have F {T}:∀ v,v ≫ f=hq'.isGroupBaseChange.pointEquiv (T:=T) (hq.isGroupBaseChange.pointEquiv.symm (a•v))∧x'.lineBundle.picClass.atPoint (v ≫ f)=x.lineBundle.picClass.atPoint (a•v):=(reindex_equiv hq.isGroupBaseChange.pointEquiv).1.2
    (by simp;simp [IsGroupBaseChange.pointEquiv_apply,← (IsPullbackAlong.isGroupBaseChange _).2.2,Pic.atPoint,← IsPullbackAlong.lineBundle_eq_pull, *])
  cases by exact_mod_cast x.finite_flat_surjective_smul (a:=ringChar k) NeZero.out
  use ⟨fun c↦(epi_of_epi_left (ringChar k•𝟙 _)).1 _ _ (sub_eq_zero.1 (by simpa
    [← smul_sub] using (AgreeModEps.ringChar_smul_and_smul_eq_zero hq' (by simp [AgreeModEps,← assoc,F,smul_comm c])).1))⟩,fun _ h _ _ t↦by simpa [← assoc,F, -map_smul] using t ≫= h,(pairing_eq_of_fpqc_cover ·.isGroupBaseChange.1 (ringChar k•𝟙 _) f f _ _ fun T y z↦?_)
  let X:=Over.mk (T.hom ≫ (specOver k _).hom);have U {x:ThetaObject Y _} y:_•x.lineBundle.picClass.atPoint y=x.lineBundle.picClass.atPoint ((homMk _ (by rw [absFrobenius_comm 1 X (specOver ..),← Category.id_comp (absFrobenius ..),comp_absFrobenius];simpa [X] using _ ≫= Spec.homEquiv.injective (by aesop (add simp CharP.cast_eq_zero))):Over.map (sqZeroReduction k k) (Over.mk (X.hom ≫ specMap (frobPow (natCast_eq_zero_of_over_charP (𝟙 _)) 1))) ⟶ T) ≫ y):=picClass_pull_absFrobenius 1 X (x.isProjEmbedding.1.pull _);simp_all [(ThetaObject.hasClassLaws _).1.pairing_nsmul_left];simp [Pic.pairing,smul_sub,U,← AddMonObj.add_comp,← assoc,(F _).2]
lemma exists_lift_of_kills_ker (ha:a≠0) {x₁} (hq₁:IsPullbackAlong _ x₀ x₁) F [IsAdditive F] c (hF:hq.schemeMap ≫ F=(c*a)•hq₁.schemeMap) (h:∀ S [CommRing S] [IsLocalRing S] [Algebra k[ε] S] [Module.Finite k[ε] S] [IsNoetherianRing S] (y:specOver _ S ⟶ _),y ≫ f=0→ a•a•y=0→ y ≫ F=0):∃ μ,IsAdditive μ∧hq'.schemeMap ≫ μ = c•hq₁.schemeMap:=by
  obtain ⟨e,⟨_,L, -⟩⟩:=by simpa [← hf] using congr($(hq'.isGroupBaseChange.2.2 a (𝟙 _)).1),isLinear_and_pairing_eq_of_reduction f hf,of_finite k k[ε],x₀.finite_flat_surjective_smul ha,of_isPullback hq'.isGroupBaseChange.1.flip isSqZeroExt_fstHom.surjective,of_isPullback
    hq'.isGroupBaseChange.1.flip (IsClosedImmersion.spec_of_surjective _ isSqZeroExt_fstHom.1.1)
  obtain ⟨G⟩:=finite_flat_of_quasiFinite f (.of_finite_preimage_singleton _ fun z↦.of_preimage (e ▸ (_ ≫ hq'.schemeMap.1).finite_preimage_singleton z :) (of_isPullback hq.isGroupBaseChange.1.flip isSqZeroExt_fstHom.surjective).1)
    (@.of_comp _ _ _ hq.schemeMap.1 _ (e ▸ inferInstance)),epi_of_epi_left (a•𝟙 x₀.groupScheme)
  refine (exists_factor_through_isogeny f F fun _↦fun y g↦h _ y g ?_).imp fun _↦.imp_right
    (by simp [← hF,← cancel_epi ((Over.map (sqZeroReduction k k)).map (a•𝟙 x₀.groupScheme)),← assoc,(IsPullbackAlong.isGroupBaseChange _).2.2,smul_smul,← ·,hf])
  choose S ι _ _ _ h₀ H using exists_finite_kernel_ring G.2
  obtain ⟨⟨z,rfl⟩,⟨⟨γ⟩,⟨o⟩⟩,_, ψ,b,w, -,⟨e⟩⟩ :=
    H y g,by simpa [specOver.map_bijective.2.exists,h₀] using
    (⟨H (a•ι), @H (specOver _ k[ε]) 0⟩:_∧_),exists_isSqZeroExt_mod_eps (specOver k[ε] S).hom
  let u : .mk (b ≫ sqZeroReduction k k) ⟶ specOver _ S:=homMk _ w
  choose d e using
    fun s↦by simpa [specOver.map,u,← RingHom.sub_mem_ker_iff,e,dvd_def, -map_sub,sub_eq_iff_eq_add] using congr(Spec.preimage ($((mono_of_mono_left ι).1 (u ≫ specOver.map γ) (u ≫ specOver.map (ofId ..) ≫ specOver.map o) (by simpa [-map_smul, *] using L _ h₀ ..))).1 s)
  simpa [← specOver.map_comp_assoc, *] using congr(z ≫ specOver.map $(show γ.comp γ = ((ofId ..).comp o).comp γ by ext s;simp [e s,e (d _),← Algebra.smul_def,smul_smul]) ≫ ι)

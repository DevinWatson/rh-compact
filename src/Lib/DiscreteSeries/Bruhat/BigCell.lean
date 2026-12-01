import Lib.General.Measure.SubgroupIntegral -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.DiscreteSeries.Bruhat.FloorGroups
import Lib.General.Measure.HaarModulus
import Lib.DiscreteSeries.Bruhat.EichlerMaps
section
class TraceOne A [CommRing A] [StarRing A] where (τ : A) (tau_add_star : τ + star τ = 1)
instance {A} [Field A] [CharZero A] [StarRing A]:TraceOne A:=⟨2⁻¹,by norm_num⟩
open Matrix MeasureTheory Measure ENNReal Sum Ring Units Function Set TraceOne
variable (A:Type) [CommRing A] [StarRing A] [TopologicalSpace A] [MeasureSpace A]
class Place extends IsTopologicalRing A,ContinuousStar A,LocallyCompactSpace A,PolishSpace A,
  BorelSpace A,(@volume A _).IsAddHaarMeasure,TraceOne A where
 (skewUnit:Aˣ) (skewMeasure:Measure (skewAdjoint A)) (md:A→* ℝ≥0∞) (ψ : AddChar A ℂ) (c)
 [haar:IsAddHaarMeasure skewMeasure] (continuous_psi:Continuous ψ) (measurable_md :
  Measurable md) star_skewUnit:star skewUnit.1 = -skewUnit
 measurePreserving_split :
  MeasurePreserving (fun p↦τ * skewUnit⁻¹*p.1+p.2) (skewMeasure.prod skewMeasure)
 md_star_and_neg x:md (star x)=md x∧md (-x)=md x
 map_mulVec_volume (n:Type) [Fintype n] (M:Matrix n n A):IsUnit M.det→
  volume.map (M *ᵥ ·)=(md M.det)⁻¹•volume
 ae_isUnit:∀ᵐ t:A,IsUnit t
 exists_locallyIntegrable_bound:∃ g:A→ ℝ,LocallyIntegrable g∧∀ u:Aˣ,
  (md u)⁻¹≤ ‖g u‖ₑ ^ 2
 norm_psi x : ‖ψ x‖ = 1
 exists_plancherel_kernel:∃ G:A→ ℝ,Continuous G∧Integrable G∧0≤ G∧G 0=1∧
  ∫⁻ z, ‖∫ v,G v * ψ (star v*z)‖ₑ≤ c
section
variable {A} [IsTopologicalRing A] [ContinuousStar A] [PolishSpace A]
abbrev skewPart (x:A):skewAdjoint A:=⟨x - star x,by simp [skewAdjoint]⟩
instance isClosed_skewAdjoint:IsClosed (skewAdjoint A:Set A) :=
 isClosed_eq (by fun_prop) continuous_neg
instance : PolishSpace (skewAdjoint A):=isClosed_skewAdjoint.polishSpace
instance [LocallyCompactSpace A]:LocallyCompactSpace (skewAdjoint A):=isClosed_skewAdjoint.locallyCompactSpace
end
variable {A} [P:Place A] {ι : Type} [Fintype ι] (u:Aˣ) (T:Matrix ι ι A) (b:skewAdjoint A) (μ : Measure (ι→ A)) {Z κ} [MeasurableSpace Z] {ζ : Measure Z} [Fintype κ]
lemma measurableEmbedding_units_val:MeasurableEmbedding (@val A _):=continuous_val.measurableEmbedding val_injective
@[fun_prop] private lemma b8:Measurable (@inverse A _) :=
 measurableEmbedding_units_val.measurable_extend continuous_coe_inv.measurable (by simp)
lemma lintegral_eq_mul_lintegral_map {f c g} (h : ζ.map f=c⁻¹•ζ) (n:c≠0∧c≠∞):lintegral ζ g=c*lintegral (ζ.map f) g:=by simp [*,ENNReal.mul_inv_cancel_left]
lemma lintegral_congr_of_ae_imp {p:Z→ _} {f g} (h:∀ᵐ x ∂ζ,p x) (k:∀ x,p x→ f x=g x):lintegral ζ f=lintegral ζ g:=lintegral_congr_ae (h.mono k)
lemma lintegral_le_of_ae_imp {p:Z→ _} {f g} (h:∀ᵐ x ∂ζ,p x) (k:∀ x,p x→ f x≤ g x):lintegral ζ f≤ lintegral ζ g:=lintegral_mono_ae (h.mono k)
omit [MeasureSpace A] [Place A] in
lemma continuous_lintegral_and_lt_top [TopologicalSpace Z] [T2Space Z] [BorelSpace Z] [IsFiniteMeasureOnCompacts ζ] {k} {F:skewAdjoint A→ Z→ NNReal} (h:IsCompact k) (c:Continuous ↿F) (s:∀ x y,F x y≠0→ y∈k):Continuous (∫⁻ y,F · y ∂ζ)∧∀ x,∫⁻ y,F x y ∂ζ < ∞ := by simpa [fun x↦lintegral_coe_eq_integral (μ := ζ) (F x) (HasCompactSupport.integrable (.intro h (mod_cast by grind)))] using! continuous_ofReal.comp (continuousOn_univ.1 (continuousOn_integral_of_compact_support h (by fun_prop) (mod_cast by grind)))
lemma measurePreserving_sumElim:MeasurePreserving fun p:(ι→ A)×(κ→ A)↦p.1⊕ᵥ p.2:=volume_measurePreserving_sumPiEquivProdPi_symm fun _↦A
@[fun_prop] private lemma b4:Measurable fun p:(ι→ A)×(κ→ A)↦p.1⊕ᵥ p.2:=measurePreserving_sumElim.1
lemma measurePreserving_pair_sumElim:MeasurePreserving fun r:A×A×(ι→ A)↦![r.1,r.2.1]⊕ᵥ r.2.2:=(measurePreserving_sumElim.comp ((volume_preserving_finTwoArrow A).symm.prod (.id _))).comp volume_preserving_prodAssoc.symm
abbrev planeSumGram:=fromBlocks !![0,1;1,0] 0 0 T
instance : BorelSpace (U T):=inferInstance
namespace Place
attribute [instance] haar
instance : SigmaFinite P.skewMeasure:=inferInstance
attribute [simp] norm_psi md_star_and_neg
attribute [fun_prop] continuous_psi measurable_md
attribute [simp,grind! .] tau_add_star
attribute [local grind! .] inverse_mul_cancel star_form inv_mul
noncomputable def flatChart:(A×(ι→ A))×skewAdjoint A→ Fin 2⊕ι→ A
 | ((t,w),a) => ![(star t)⁻¹ʳ * τ * (skewUnit⁻¹.1*b - star w ⬝ᵥ T *ᵥ w)+t*a,t]⊕ᵥ w
noncomputable abbrev quadricMeasure:=(volume.prod skewMeasure).map (flatChart T b)
structure IsDisintegration J (l:skewAdjoint A→ Measure (ι→ A)) where
 continuousOn_lintegral {f:_→ NNReal}:Continuous f→ HasCompactSupport f→
  Continuous (∫⁻ x,f x ∂l ·)∧∀ b,∫⁻ x,f x ∂l b < ∞
 lintegral_eq f:Measurable f→ ∫⁻ x,f (star x ⬝ᵥ J *ᵥ x,x) ∂μ = ∫⁻ b,∫⁻ x,
  f (skewUnit⁻¹.1*b,x) ∂l b ∂skewMeasure
lemma measurePreserving_mulVec (h:star T.det*T.det=1):MeasurePreserving (T *ᵥ ·) :=
  ⟨by fun_prop,by simp [map_mulVec_volume,by
   simpa [toReal_eq_one_iff] using congr((√(md $h).toReal,IsUnit $h))]⟩
variable {T b μ}
@[simp] lemma md_inv:P.md ↑u⁻¹=(P.md u)⁻¹:=ENNReal.eq_inv_of_mul_eq_one_left (u.map _).4
@[simp] lemma md_ne_zero_and_ne_top:P.md u≠0∧P.md u≠∞ := isUnit_iff.1 ⟨u.map _,rfl⟩
lemma map_mul_volume:volume.map (u.1 * ·)=(P.md u)⁻¹•volume:=by
 have e:=volume_preserving_funUnique (Fin 1) A
 simpa using!
  ((e.smul_measure _).comp (.comp ⟨by fun_prop,map_mulVec_volume _ !![↑u] (by simp)⟩ e.symm)).2
@[simp] lemma d1:star skewUnit⁻¹.1 = -P.skewUnit⁻¹.1:=congrArg inv (ext star_skewUnit:star skewUnit = -_)
lemma map_skewMeasure_mul_unit (h:star u.1=u):skewMeasure.map (skewPart <| P.τ * u * ·.1)=(P.md u^(2⁻¹:ℝ))⁻¹•skewMeasure:=by
  ext;apply rpow_left_injective two_ne_zero;simp [↓mul_pow,← inv_rpow,↓← rpow_mul_natCast,sq,← prod_prod];refine congr($((measurePreserving_split.1.measurableEmbedding fun a b e↦by grind
   [by simpa using (star_inj.2 e)]).map_injective
   ((measurePreserving_split.smul_measure (_:ℝ≥0∞)).2.trans ?_).symm) _)
  simp (disch:=with_unfolding_all fun_prop) [map_prod_map,↓← map_mul_volume,← measurePreserving_split.2,Measure.map_map,comp_def];grind
@[fun_prop] lemma s11_b6:Measurable fun p:_×_↦flatChart T p.1 p.2:=by fun_prop [flatChart]
@[simps] def skewUnitMul (Γ : A) (e:star Γ = Γ := by apply IsHermitian.apply IsHermUnit.conjTranspose_eq):skewAdjoint A :=
  ⟨P.skewUnit * Γ,by simp [skewAdjoint,star_skewUnit,e]⟩
lemma form_flatChart (hT:Tᴴ = T) {p} (h:IsUnit p.1.1):star (flatChart T b p) ⬝ᵥ planeSumGram T *ᵥ flatChart T b p=skewUnit⁻¹.1*b:=by simp [flatChart,fromBlocks_mulVec,star_sumElim,inverse_star];grind
lemma skewMeasure_le_of_sub_mem {S C x} (h:∀ p∈S×ˢ S,∀ q∈S×ˢ S,u*(P.τ * skewUnit⁻¹.1*(p - q).1.1+(p - q).2.1)∈C) (e:(P.md u)⁻¹*volume C≤ x^2):skewMeasure S≤ x:=by
  grw [← ENNReal.pow_le_pow_left_iff,← ((MeasurePreserving.comp ⟨by fun_prop,map_mul_volume u⟩
   measurePreserving_split).measure_preimage_le C).trans e,sq,← prod_prod,measure_le_of_sub_mem] <;> tauto
lemma IsDisintegration.unique {l l'} (h:IsDisintegration μ T l) (k:IsDisintegration μ T l'):l b=l' b:=have F {l} (h:IsDisintegration μ T l) b:IsFiniteMeasureOnCompacts (l b) :=
  ⟨fun _ k↦have ⟨_,⟨⟨_,c⟩,s⟩,o,_⟩:=rieszContentAux_image_nonempty 0 ⟨_,k⟩
  (meas_le_lintegral₀ (by fun_prop) (mod_cast o)).trans_lt ((h.1 c s).2 b)⟩
 have:=F h;have:=F k;ext_of_integral_eq_on_compactlySupported_nnreal fun f↦by
   obtain ⟨⟨c, -⟩,d, -⟩:=h.1 f.1.2 f.2,k.1 f.1.2 f.2
   repeat erw [← f.toBoundedContinuousFunction.toReal_lintegral_coe_eq_integral]
   exact congr(($(eq_of_ae_eq (ae_eq_of_forall_setLIntegral_eq_of_sigmaFinite c.measurable
    d.measurable (by rintro _ ⟨s,m,rfl⟩ -;simpa (disch:=fun_prop) [↓lintegral_mul_const,← lintegral_indicator (measurable_subtype_coe m),indicator] using (fun m↦(h.2 (fun (x,y)
    ↦f y*s.indicator 1 (skewUnit.1*x)) m ▸ k.2 _ m :)) (by fun_prop))) c d) b).toReal)
lemma IsDisintegration.map {l M} {J:Matrix κ κ A} {L:Matrix ι κ A} (h:IsDisintegration μ T l) (hJ:Mᴴ * J*M=T) (hL:L*M=1):IsDisintegration (μ.map (M *ᵥ ·)) J fun Γ↦(l Γ).map (M *ᵥ ·):=by
  have e:=LeftInverse.isClosedEmbedding (mulVec_mulVec · L M |>.trans (by simp [*]))
   (by fun_prop) (by fun_prop)
  constructor <;> intros <;> simp [e.measurableEmbedding.lintegral_map,star_mulVec_dotProduct,← Matrix.mul_assoc, -Subtype.forall, *]
  exacts [h.1 (by fun_prop) (.comp_isClosedEmbedding ‹_› e),h.2 (_∘Prod.map id _) (by fun_prop)]
lemma isDisintegration_quadricMeasure (hT:Tᴴ = T):IsDisintegration volume (planeSumGram T) (quadricMeasure T):=by
 obtain ⟨⟨g,i,e⟩,u:∀ᵐ p:A×(ι→ A),_⟩:=P.exists_locallyIntegrable_bound,
  quasiMeasurePreserving_fst.ae ae_isUnit
 constructor <;> intro f c <;> simp (disch:=fun_prop) [lintegral_map,lintegral_prod]
 intro s
 have ⟨r,d⟩:=ENNReal.exists_nat_gt (P.lt_top_of_isCompact (((s.prod s).prod
  (s.prod s)).image_auto fun (x,y)↦((P.τ * skewUnit⁻¹.1)•(x - y).1+(x - y).2) (inl 0))).ne
 refine have B Γ := u.mono fun p h↦?_;have N:=((lintegral_const_mul' ↑(iSup f) _
  coe_ne_top).trans_lt (mul_lt_top coe_lt_top ((lintegral_indicator_le ..).trans_lt (((i.integrableOn_isCompact (s.image_auto (· (inl 1)))).mul_prod ((locallyIntegrable_const
  √r).integrableOn_isCompact (s.image_auto (·∘inr)))).mono_measure (prod_restrict ..).ge).2)));⟨.of_at fun _↦tendsto_lintegral_filter_of_dominated_convergence _
   (.of_forall (by fun_prop)) (.of_forall B) N.ne (u.mono fun p h↦
   (continuous_lintegral_and_lt_top (s.image_auto (skewPart <| star τ * p.1⁻¹ʳ * · (inl 0)))
  (c.comp (continuous_pi (by simp;continuity))) fun _ _ n↦⟨_,subset_closure n,by
  simp [skewPart,flatChart,inverse_star];grind⟩).1.tendsto _),fun _ _↦N.trans_le' (lintegral_mono_ae (B _))⟩
 grw [← setLIntegral_eq_of_support_subset (s:=(flatChart T Γ ⟨p,·⟩) ⁻¹' tsupport f) fun _ h↦subset_closure (by tauto),le_ciSup (s.isCompact_range c).bddAbove,setLIntegral_const]
 exact mul_right_mono (le_indicator_apply (fun _↦skewMeasure_le_of_sub_mem h.unit (fun _ h _ k↦
  .intro ((_,_),_,_) ⟨⟨h,k⟩,by simp;ring⟩) ((mul_le_mul' (e _) d.le).trans (by
  simp [← enorm_pow,mul_pow]))) fun n↦(skewMeasure.mono_null (by aesop) skewMeasure.empty).le)
 erw [lintegral_lintegral_swap,← measurePreserving_pair_sumElim.lintegral_comp,lintegral_prod_symm,lintegral_congr_of_ae_imp u] <;> try fun_prop
 rintro ⟨_,w⟩ ⟨t,rfl⟩
 erw [← lintegral_sub_right_eq_self _ (star t⁻¹ * τ * star w ⬝ᵥ T *ᵥ w),lintegral_eq_mul_lintegral_map (map_mul_volume t),lintegral_map,← measurePreserving_split.lintegral_comp,lintegral_prod,lintegral_eq_mul_lintegral_map (map_skewMeasure_mul_unit (t⁻¹*star t⁻¹) (star_mul_star ..)),lintegral_map] <;> first
  | fun_prop | simp [← sq,← rpow_natCast_mul,ENNReal.mul_inv_cancel_left]
 congr! 5;grind [form_flatChart,flatChart,inverse_unit]
end Place
end
section
seal Finset.univ Finset.sum Finset.prod
variable {R:Type} [CommRing R] [StarRing R] {𝔰 : Shape} {T : 𝔰.Form R} {h u:T.G}
noncomputable abbrev Shape.Form.besselH:=T.GT 𝔰.n
noncomputable abbrev Shape.Form.besselS:=T.unitriGroup 𝔰.n
export Shape.Form (besselH besselS)
instance [h:IsHermUnit T]:IsHermUnit T.splitGram:=⟨by simp [splitGram,h.1], .of_mul_eq_one _ (splitGram_mul h.2.mul_val_inv)⟩
attribute [local simp] FI.level entrywise
omit [StarRing R] in lemma frameImage_mul_of_mem_agreeWithOneOn {g} (h:g∈agreeWithOneOn (fun _ j↦floorOf j < 𝔰.n) R) x:frameImage (x*g.1) = @frameImage _ 𝔰 x:=by simp_all [Fin.forall_fin_succ']
variable (s:T.G) {Q g}
lemma frameMatrix_mul_besselH : h∈besselH→ frameMatrix (s*h)=frameMatrix s:=(congr($(frameImage_mul_of_mem_agreeWithOneOn · s)∘_))
lemma besselU0_sup_besselH_le_besselS:T.besselU0 ⊔ besselH≤ besselS:=sup_le (fun _↦(mem_unitriGroup_of_mem_besselU ·.1)) fun _↦mem_unitriGroup_of_mem_floorGroup
lemma besselS_le_normalizer_besselU:T.besselS≤ .normalizer T.besselU:=Subgroup.le_normalizer_iff.2 fun s h _↦(conj_mem_unitriangular ((parabolic _).2 (x:=s) fun _↦by have:=(unitriGroup_dual_row h (a := ·) (by lia));simp_all [mem_unitriGroup];grind) ·.out)
def simpleRootSum:=∑ a,s.1 (𝔰.besselFrame (.castSucc a)) (𝔰.besselFrame a.succ)
lemma simpleRootSum_mul (a:h∈besselS) (b:u∈besselS):simpleRootSum (h*u)=simpleRootSum h+simpleRootSum u:=(Finset.sum_congr rfl fun i _↦(Fintype.sum_eq_add (𝔰.besselFrame i.succ) (𝔰.besselFrame i.castSucc) (by grind [level_besselFrame]) (by grind
 [Matrix.one_apply_ne])).trans (by grind [@Matrix.one_apply_eq _ R])).trans Finset.sum_add_distrib
lemma inv_mul_simpleRootSum_mem (k:u∈unitaryLevel Q g _):g⁻¹*simpleRootSum u∈Q:=(Finset.mul_sum ..).substr (sum_mem fun a↦by
 simpa [besselFrame_injective.ne,ne_of_lt,← besselFrame_castSucc] using!
  k.2 (.inl a) (𝔰.besselFrame a.succ))
lemma simpleRootSum_eq_zero_of_mem_besselH (hh:h∈besselH):simpleRootSum h=0:=Finset.sum_eq_zero (by grind [Matrix.one_apply_ne])
lemma besselH_apply_eq_or (hu:u∈besselU) (hh:h∈besselH):∀ i j,h.1 i j=(u*h).1 i j∨h.1 i j=(1:Matrix ..) i j:=by simp [floorGroup_apply hh,apply_inr_of_mem_besselU hu]
lemma mem_unitaryLevel_of_besselU_mul (hu:u∈besselU) (hh:h∈besselH):u*h∈unitaryLevel Q g _→ h∈unitaryLevel Q g _:=by
 obtain ⟨⟩:=besselH_apply_eq_or hu hh,besselH_apply_eq_or ((besselS_le_normalizer_besselU (mem_unitriGroup_of_mem_floorGroup (inv_mem hh)) _).1 (inv_mem hu)) (inv_mem hh)
 simp_all [unitaryLevel,mem_intGL,IsIntMatrix, -Sum.forall]
 grind [one_mem,zero_mem,smul_zero,sub_self]
end
noncomputable section
open MeasureTheory Measure Fin Classical Fintype
variable {V Y X I A} [MeasurableSpace Y] {μ : Measure Y} [NormedAddCommGroup V] [NormedSpace ℝ V] [MeasurableSpace X] [Monoid A] (c:Aˣ)
lemma lintegral_pi_prod {ι} [Fintype ι] {X : ι→ _} [∀ i,MeasurableSpace (X i)] [∀ i,Nonempty (X i)] μ [∀ i,SigmaFinite (μ i)] {f:∀ i,X i→ _} (hf:∀ i,Measurable (f i)):∫⁻ x,∏ i,f i (x i) ∂.pi μ = ∏ i,∫⁻ x,f i x ∂μ i:=(lintegral_eq_lmarginal_univ ofNonempty).trans (Finset.univ.induction (by simp) (by simp +contextual (disch:=first
  | fun_prop | grind) [↓lmarginal_insert',lmarginal,lintegral_mul_const]))
lemma enorm_toReal_smul_le x (v:V) : ‖x.toReal•v‖ₑ≤ x * ‖v‖ₑ := by
 cases x <;> simp [enorm_smul]
lemma integrable_toReal_smul {φ} {F:_→ V}:Measurable φ→ AEStronglyMeasurable F μ→ ∫⁻ y, φ y * ‖F y‖ₑ ∂μ < ⊤→ Integrable (fun y↦(φ y).toReal•F y) μ := (⟨·.ennreal_toReal
 |>.aestronglyMeasurable.smul ·,by grw [HasFiniteIntegral,enorm_toReal_smul_le,·]⟩)
@[fun_prop] lemma measurable_integral [SFinite μ] [MeasurableSpace V] [BorelSpace V] [SecondCountableTopology V] {f:X→ Y→ V}:Measurable ↿f→ Measurable (∫ y,f · y ∂μ):=(·.stronglyMeasurable.integral_prod_right.measurable)
def IsL2Contraction [Fintype I] m (μ n:Measure Y) (k:I→ X→ Y→ ℂ):=∀ φ C,Measurable φ→ (∀ y, ‖φ y‖≤ C)→ ∫⁻ x,∑ i, ‖∫ y, φ y*k i x y ∂μ‖ₑ ^ 2 ∂m≤ ∫⁻ y, ‖φ y‖ₑ ^ 2 ∂n
lemma IsL2Contraction.pi {ι : Type} [Fintype ι] {I : ι→ _} [∀ v,Fintype (I v)] {m μ n} [∀ v,SigmaFinite (m v)] [∀ v,SigmaFinite (μ v)] [∀ v,SigmaFinite (n v)] {k:∀ _ _,X→ Y→ _} (hk:∀ v i,Measurable ↿(k v i)) (hi:∀ v i x,Integrable (k v i x) (μ v)) (h:∀ v,IsL2Contraction (m v) (μ v) (n v) (k v)):IsL2Contraction (.pi m) (.pi μ) (.pi n) fun (i:∀ v,I v) x y↦∏ v,k v (i v) (x v) (y v):=by
 have ⟨e⟩:=Finite.of_fintype ι;induction' ‹ℕ› with _ ih generalizing ι <;> repeat intro
 have:=e.isEmpty;simp [pi_of_empty _,prod_empty];simp_rw [← pi_map_piCongrLeft e.symm,← (measurePreserving_piFinSuccAbove _ 0).symm.2,lintegral_map_equiv,integral_map_equiv];refine' (fun φ C _ hC↦_:IsL2Contraction ..) _ ‹_› ..;simp (disch:=exact (((hi ..).mul_prod (.fintype_prod (by tauto))).bdd_mul (by fun_prop) (.of_forall hC))) [← ((consEquiv _).trans (e.symm.piCongrLeft I)).sum_comp,← e.symm.prod_comp,integral_prod_symm,prod_univ_succ,sum_prod_type,MeasurableEquiv.piCongrLeft];grw [lintegral_prod_le,lintegral_prod_symm,← h _ _ C,(lintegral_finsetSum ..).le,lintegral_lintegral_swap (Measurable.aemeasurable _),← (lintegral_finsetSum ..).ge,← ih _ _ (by tauto) 1 _ _ _ fun _↦norm_integral_le_of_norm_le ((hi ..).norm.const_mul _) (.of_forall (by grw [norm_mul,hC ⟨·,_⟩]))]
 repeat first | fun_prop | grind [integral_mul_const]
def padTuple {C n} [One C] (c:Fin n→ C) t a:=dite _ (c ⟨a,·⟩) fun _↦ite (a=n) t 1
def unitOrOne (c:A):=if h:IsUnit c then h.unit else 1
@[simp] lemma unitOrOne_val:unitOrOne ↑c=c:=by simp [unitOrOne]
lemma continuousAt_unitOrOne [TopologicalSpace A] [h:IsOpenUnits A]:ContinuousAt unitOrOne c.1:=h.1.continuousAt_iff.1 (by convert continuousAt_id;aesop)
namespace Filling
open Matrix Finset
variable {A:_} {𝔰 : Shape} [CommRing A] (T : 𝔰.Form A)
def besselCharMatrix:=of fun y x↦∑ a,(ite (.inl a=x) (ite (𝔰.besselFrame a.succ=y) 1 0) 0+ite (eStar a=y) (T.splitGram (𝔰.besselFrame a.succ) x) 0)
variable {T} [StarRing A] (u:T.G)
lemma trace_besselCharMatrix_mul:(besselCharMatrix T*u.1.1).trace=simpleRootSum u+star (simpleRootSum u⁻¹):=by have:=congrFun₂ (U.form_mul_inv_eq u⁻¹);simp_all [mul_apply,sum_mul,add_mul,simpleRootSum, @Finset.sum_comm (Fin _), -Sum.forall,besselCharMatrix,trace]
lemma simpleRootSum_inv:u∈besselS→ simpleRootSum u⁻¹ = -simpleRootSum u:=by simp_all
  [eq_neg_iff_add_eq_zero,← simpleRootSum_mul,simpleRootSum_eq_zero_of_mem_besselH]
end Filling
seal CStarMatrix
open Matrix Sum Function ENNReal Filter TraceOne Place U Subgroup
variable {A:Type} [CommRing A] [StarRing A] {𝔰 : Shape} {l}
attribute [local simp ↓] star_form mconv_dirac dirac_mconv lintegral_prod lintegral_map comp_def
section
variable [TraceOne A] {T : 𝔰.Form A} (a:Fin 𝔰.ϱ) {g s:T.G} [H:IsHermUnit T.splitGram] (p q:({i : 𝔰.BesselIndex // a+1≤ floorOf i}→ A)×skewAdjoint A)
attribute [local simp] ext_iff_mulVec mulVec_neg IsHermUnit.conjTranspose_eq inclMatrix_val_mulVec eichlerMap vecMulVec FI.level
attribute [local simp ←] mulVec_mulVec
def TraceOne.heisenbergElem:=let v:=inclMatrix A (↑) *ᵥ p.1;U.of H.2 (eichlerMap T.splitGram (Pi.single (inl a) 1) (-v) (τ * star v ⬝ᵥ T.splitGram *ᵥ v - p.2)) (by apply (exists_unitary_eq_eichlerMap ..).elim fun e↦(· ▸ e.2) <;> simp [v];grind)
@[local simp ↓] lemma heisenbergElem_mulVec w:let v:=inclMatrix A (↑) *ᵥ p.1;heisenbergElem (T:=T) a p *ᵥ w=w+w (eStar a)•v+((p.2 - τ * star v ⬝ᵥ T.splitGram *ᵥ v)*w (eStar a) - star v ⬝ᵥ T.splitGram *ᵥ w)•Pi.single (inl a) 1:=by simp [heisenbergElem,eichlerMap_mulVec, -eichlerMap];module
lemma heisenbergElem_mem_floorUnipotent:heisenbergElem (T:=T) a p∈floorUnipotent a:=by constructor <;> simp [mem_floorGroup,mem_unipotentBelow,heisenbergElem] <;> grind [star_zero]
variable {a p q}
lemma mul_heisenbergElem (h:s∈GT (a+1)):s*heisenbergElem a p=heisenbergElem a (s.1.1.toSquareBlockProp _ *ᵥ p.1,p.2)*s:=by
  obtain _:=(mem_unitriGroup_succ_iff (b:=a.castSucc) (by grind)).1
    (mem_unitriGroup_of_mem_floorGroup h),form_mulVec_mulVec s (Pi.single (inl a) 1)
  ext:2;simp_all [inclMatrix_mulVec_floor_block,form_mulVec_mulVec,orbitPoint_eq_iff]
lemma heisenbergElem_mul:(heisenbergElem a p*heisenbergElem a q:T.G)=heisenbergElem a (p.1+q.1,p.2+q.2+skewPart (τ * star (inclMatrix A (↑) *ᵥ q.1) ⬝ᵥ T.splitGram *ᵥ inclMatrix A (↑) *ᵥ p.1)):=by ext:2;simp [funext_iff];grind
lemma ecH i c (h:g∈GT a) (k:floorOf i=a) (e:g.1 (eStar a) i*c=1):∃ p,g *ᵥ Pi.single i c=(heisenbergElem (T:=T) a p).1.1 *ᵥ Pi.single (eStar a) 1:=by obtain _:=(floorGroup_apply h · i),form_mulVec_mulVec g (Pi.single i c) (Pi.single i c);set w:=g.1.1 *ᵥ _;let ⟨v,d,f⟩:∃ v d,w=Pi.single (eStar a) 1+inclMatrix A (@Subtype.val _ (a+1≤ floorOf ·)) *ᵥ v+d•Pi.single (inl a) 1:=⟨(w ·),w (inl a),by simp_all [w,funext_iff];grind [floorOf]⟩;use ⟨v,skewPart (star τ * d)⟩;simp_all;grind [oppositeIndex_spec]
lemma ehF (h:g∈unitriGroup (a+1) ⊓ GT a):∃ p,g⁻¹*heisenbergElem a p∈GT (a+1):=(ecH (eStar a) 1 h.2 rfl (by grind [unitriGroup_dual_row h.1,one_apply_eq])).imp fun p f↦mem_floorGroup.2 fun i j _↦by
  have:=mul_mem (inv_mem h) ⟨unipotentBelow_le_unitriGroup (heisenbergElem_mem_floorUnipotent a p).2,(heisenbergElem_mem_floorUnipotent ..).1⟩;by_cases j=eStar a;simpa [↓mulVec_mulVec, *] using congr((g⁻¹ *ᵥ $f) i).symm;grind [level_le_or_exists_dual,mem_inf,Fin.ext_iff]
lemma exists_floorGroup_mul_floorUnipotent (h:s∈unitriGroup (l+1) ⊓ GT l):∃ g∈GT (l+1),∃ ν∈floorUnipotent l,s=g * ν := if k:_ then ⟨_,(ehF (a:=⟨l,k⟩) (inv_mem h)).choose_spec,by simp [← inv_mul_eq_iff_eq_mul,heisenbergElem_mem_floorUnipotent ⟨l,k⟩]⟩ else ⟨s,by simp_all;grind⟩
lemma exists_floorGroup_mul_unipotentBelow {j}:s∈unitriGroup j→ ∃ γ∈GT j,∃ ν∈unipotentBelow j,s = γ * ν := j.rec (fun _↦⟨s,by simp⟩) fun j i h↦have ⟨γ,a, ν,b,e⟩:=i (by grind);(exists_floorGroup_mul_floorUnipotent ⟨by simp_all [mul_mem_cancel_right,unipotentBelow_le_unitriGroup b],a⟩).imp fun g ⟨c,n,k,d⟩↦⟨c,n * ν,mul_mem k.2 (by grind),by grind⟩
lemma mem_besselS:s∈besselS↔∃ u∈besselU,∃ h∈besselH,s=u*h:=⟨(exists_floorGroup_mul_unipotentBelow · |>.elim fun h ⟨a,_,b,e⟩↦⟨_,unipotentBelow_le_besselU (conj_mem_unipotentBelow a b),h,by simp [*]⟩),by grind [mul_mem,mem_unitriGroup_of_mem_besselU]⟩
lemma besselS_le_normalizer_besselU0:T.besselS≤ .normalizer T.besselU0:=le_normalizer_iff.2 fun s a u h↦by
 obtain ⟨⟨_,_,⟨⟩⟩⟩:=mem_besselS.1 (inv_mem a),mul_inv_cancel s ▸ one_mem T.besselU0,besselS_le_normalizer_besselU a u;simp_all [mem_besselU0_iff,← mul_assoc,frameMatrix_mul_besselH,frameMatrix_mul]
lemma unipotentBelow_induction {C:ℕ→ T.G→ Prop} (o:C 0 1) (h:∀ j,∀ γ∈floorUnipotent j,∀ ν,C j ν→ C (j+1) (γ * ν)) j:∀ s∈unipotentBelow j,C j s:=j.rec (fun _ k↦by simpa [eq_one_of_mem_floorGroup_inf ⟨floorGroup_zero.ge ⟨⟩,k⟩]) fun j i _ k↦(exists_floorGroup_mul_unipotentBelow (unipotentBelow_le_unitriGroup k)).elim fun _ ⟨a,_,b,e⟩↦e ▸ h j _ ⟨a,(mul_mem_cancel_right (by grind:_∈unipotentBelow _)).1 (e ▸ k)⟩ _ (i _ b)
lemma exists_eq_heisenbergElem_of_mem (h:g∈floorUnipotent a):∃ p,g=heisenbergElem a p:=(ehF ⟨unipotentBelow_le_unitriGroup h.2,h.1⟩).imp fun p e↦inv_mul_eq_one.1 (eq_one_of_mem_floorGroup_inf ⟨e,(mul_mem (inv_mem h) (heisenbergElem_mem_floorUnipotent ..)).2⟩ (by simp))
lemma heisenbergElem_inv:(heisenbergElem (T:=T) a p)⁻¹=heisenbergElem a (-p.1,skewPart (τ * star (inclMatrix A (↑) *ᵥ p.1) ⬝ᵥ T.splitGram *ᵥ inclMatrix A (↑) *ᵥ p.1) - p.2):=inv_eq_of_mul_eq_one_right (by ext;simp [↓heisenbergElem_mul,heisenbergElem])
lemma simpleRootSum_conj_heisenbergElem (k:s∈GT (a+1)):simpleRootSum (s*heisenbergElem a p*s⁻¹) = -(star (inclMatrix A (↑) *ᵥ p.1) ⬝ᵥ T.splitGram *ᵥ orbitPoint a.succ s):=by rw [← form_mulVec_mulVec s,mul_heisenbergElem k,mul_inv_cancel_right,← inclMatrix_mulVec_floor_block a.2 k,orbitPoint_eq_iff.1 rfl,simpleRootSum,sum_eq_single a (floorUnipotent_superdiag_eq_zero · (heisenbergElem_mem_floorUnipotent ..)∘by lia)];simp [heisenbergElem,↓dotProduct_mulVec,neg_vecMul];grind [floorOf,fBF]
end
variable [TopologicalSpace A] [MeasureSpace A] [P:Place A] (ι : Type) [Fintype ι] (T : 𝔰.Form A) (m:ℕ) {n k Z:Type} [Fintype n] [Fintype k]
abbrev floorVolume (l:ℕ):Measure (𝔰.BesselIndex→ A):=map (inclMatrix A (@Subtype.val _ (l≤ floorOf ·)) *ᵥ ·) volume
structure HyperbolicBasis where
 basisMatrix:Matrix 𝔰.MiddleIndex (_⊕SplitIndex m ι) A
 gram_eq:basisMatrixᴴ * T*basisMatrix=planeSumGram (hyperbolicGram _ 1)
 card_eq : 𝔰.k+1=card ι + 2*m+2
 md_det:P.md T.det=1
attribute [local simp ←] Matrix.ext_iff
variable {ι T m} (F:HyperbolicBasis ι T m) (b:Fin 𝔰.n) [MeasurableSpace Z] {ζ : Measure Z}
abbrev Place.weylLaw (l:ℕ):Measure T.G:=(volume.withDensity (md · ^ (𝔰.k+1+2*(𝔰.ϱ - (l+1))))).map fun c↦(floorWeyl l c)⁻¹
lemma mpI (g:n≃k):MeasurePreserving (inclMatrix A g *ᵥ ·):=by simpa [inclMatrix,submatrix_mulVec_equiv] using! (measurePreserving_piCongrLeft _ g.symm).symm
omit [TopologicalSpace A] [MeasureSpace A] [Place A] in
lemma gram_inclMatrix {n} (g:n→ k) (J:Matrix k k A):(inclMatrix A g)ᴴ * J*inclMatrix A g=J.submatrix g g:=by simp [inclMatrix,mul_apply]
lemma map_inclMatrix_eq_floorVolume (f:n→ 𝔰.BesselIndex) (hf:Injective f:=by intro;simp)
  (h:∀ i,i∈Set.range f↔l≤ floorOf i:=by simp):volume.map (inclMatrix A f *ᵥ ·)=floorVolume l:=by simp (disch:=fun_prop) [floorVolume,← (mpI (.trans (.ofInjective f hf) (.subtypeEquivRight h))).2,Measure.map_map,mul_inclMatrix];rfl
abbrev FloorPairs m:=Fin m⊕{i:Fin 𝔰.ϱ // b.1≤ i}
def HyperbolicBasis.floorBasis:Matrix 𝔰.BesselIndex (Fin 2⊕FloorPairs b m⊕ι⊕FloorPairs b m) A:=inclMatrix A (inr∘inl⊕ᵥ .map (↑) (inr∘(↑)))*F.basisMatrix.fromBlocks 0 0 (diagonal 1)*inclMatrix A (inl∘inl⊕ᵥ (.map (inr∘inl) inl⊕ᵥ (inl∘inr∘inr∘inl⊕ᵥ .map (inr∘inr∘inr) inr)))
lemma HyperbolicBasis.gram_floorBasis:(F.floorBasis b)ᴴ * T.splitGram*F.floorBasis b=planeSumGram (hyperbolicGram _ 1):=by rw [floorBasis,gram_mul,gram_inclMatrix,gram_mul,gram_inclMatrix,(?_:submatrix _ _ _=T.fromBlocks 0 0 (fromBlocks 0 1 1 0))] <;> simp [F.gram_eq,splitGram]
lemma HyperbolicBasis.measurePreserving_mulVec:MeasurePreserving (F.basisMatrix *ᵥ ·) :=
  let e:=equivOfCardEq (α := 𝔰.MiddleIndex) (by simp +arith [F.card_eq]);have d:=congr($(gram_mul F.basisMatrix T (inclMatrix A e))^2).trans (c:=1) (by simp [sq,gram_inclMatrix,F.gram_eq,↓reindex_equiv e.symm])
  ⟨by fun_prop,by simp (disch:=fun_prop) [← (mpI e).2,Measure.map_map,P.map_mulVec_volume _ _ (isUnit_det_of_left_inverse ((mul_assoc ..).trans
    d)),by simpa [F.md_det,← sq,toNNReal_eq_one_iff, -conjTranspose_mul] using congr((P.md ($d).det).toNNReal)]⟩
lemma HyperbolicBasis.map_floorBasis_volume:volume.map (F.floorBasis b *ᵥ ·)=floorVolume b:=by simp [floorBasis,← mulVec_mulVec,fromBlocks_mulVec];apply (MeasurePreserving.comp ⟨by fun_prop,map_inclMatrix_eq_floorVolume _ _ _⟩ (measurePreserving_sumElim.comp ((F.measurePreserving_mulVec.prod (.id _)).comp ((measurePreserving_sumPiEquivProdPi _).comp (mpI (.ofBijective ..)))))).2 <;> simp [Bijective,Injective,Surjective,b.is_le]
variable {μ ν : Measure T.G} [SFinite μ] [SFinite ν] (σ : ℕ→ Measure T.G) [∀ l,SFinite (σ l)] {i j} {s:T.G} {S:Subgroup T.G} {f:T.G→ ℝ≥0∞}
def Place.heisenbergMeasure [H:IsHermUnit T.splitGram] l:=if h:l < 𝔰.ϱ then (volume.prod P.skewMeasure).map (heisenbergElem (T:=T) ⟨l,h⟩) else dirac 1
lemma measurableSet_floorGroup:MeasurableSet (T.GT l:Set T.G):=(isClosed_of_entries_eq_one mem_floorGroup).measurableSet
@[simp] lemma heisenbergMeasure_eq_dirac_one [H:IsHermUnit T.splitGram] (h : 𝔰.ϱ≤ l):heisenbergMeasure l=dirac (1:T.G):=dite_eq_right h.not_gt
@[fun_prop] lemma continuous_orbitPoint:Continuous (orbitPoint b:T.G→ _):=by fun_prop [orbitPoint]
variable [H:IsHermUnit T.splitGram] in
instance : SFinite (heisenbergMeasure l:Measure T.G):=by fun_cases heisenbergMeasure <;> infer_instance
lemma isClosedEmbedding_unitary_coe [H:IsHermUnit T.splitGram]:Topology.IsClosedEmbedding (·.1.1:T.G→ _):=isClosedEmbedding_mat H.2
lemma measurable_unitary_of_coe [H:IsHermUnit T.splitGram] {f:Z→ T.G}:Measurable (f · |>.1.1)→ Measurable f:=isClosedEmbedding_unitary_coe.measurableEmbedding.measurable_comp_iff.1
@[fun_prop] lemma continuous_weylElem [H:IsHermUnit T.splitGram]:Continuous (weylElem 𝔰.ϱ : _→ T.G):=isClosedEmbedding_unitary_coe.continuous_iff.2 (continuous_matrix fun _ _↦by simp [weylElem,weylOn];split_ifs <;> fun_prop)
@[fun_prop] lemma measurable_floorWeyl [H:IsHermUnit T.splitGram]:Measurable (floorWeyl l:A→ T.G):=measurable_unitary_of_coe (by
 have : Measurable (@IsUnit A _):=measurableEmbedding_units_val.measurableSet_range.mem
 repeat apply measurable_pi_lambda <;> intro
 simp [floorWeyl,weylOn,eq_ite_iff];apply_rules [Measurable.ite] <;> measurability)
@[fun_prop] lemma continuous_heisenbergElem [H:IsHermUnit T.splitGram] {a}:Continuous (heisenbergElem (T:=T) a):=isClosedEmbedding_unitary_coe.continuous_iff.2 (by simp [heisenbergElem,eichlerMap];fun_prop)
lemma measurePreserving_floor_block_mulVec [H:IsHermUnit T.splitGram] (h:s∈GT l):MeasurePreserving (s.1.1.toSquareBlockProp (l≤ floorOf ·) *ᵥ ·):=measurePreserving_mulVec _ (by simpa [U.det,twoBlockTriangular_det' s.1.1 (l≤ floorOf ·) (by grind [one_apply_ne]),show toSquareBlockProp s.1.1 (¬l≤ floorOf ·)=toBlock 1 _ _ by ext;apply h;grind] using (det (H.2.map detMonoidHom) s).2.1)
lemma ae_mem_floorUnipotent [H:IsHermUnit T.splitGram]:∀ᵐ x:T.G ∂heisenbergMeasure l,x∈floorUnipotent l:=by fun_cases heisenbergMeasure;exacts [(ae_map_iff (by fun_prop) (measurableSet_floorGroup.inter (isClosed_of_entries_eq_one mem_unipotentBelow).measurableSet)).2 (.of_forall (heisenbergElem_mem_floorUnipotent _)),by simp]
lemma heisenbergMeasure_mconv_dirac [H:IsHermUnit T.splitGram] (h:s∈floorUnipotent l):heisenbergMeasure l ∗ₘ dirac s=heisenbergMeasure l∧dirac s ∗ₘ heisenbergMeasure l=heisenbergMeasure l:=by
 fun_cases heisenbergMeasure;obtain ⟨⟨v,t⟩,rfl⟩:=exists_eq_heisenbergElem_of_mem (a:=⟨_, ‹_›⟩) h;constructor <;> apply ext_of_lintegral <;> intro Φ _ <;> simp (disch:=fun_prop) [heisenbergElem_mul,add_assoc,add_comm t,fun w↦lintegral_add_right_eq_self (μ := skewMeasure) (Φ <| heisenbergElem _ ⟨w,·⟩)] <;> rw [← lintegral_add_right_eq_self _ (-v)] <;> simp
 simp_all [eq_one_of_mem_floorGroup_inf h]
lemma dirac_mconv_heisenbergMeasure_comm [H:IsHermUnit T.splitGram] (h:s∈GT (l+1)):dirac s ∗ₘ heisenbergMeasure l=heisenbergMeasure l ∗ₘ dirac s:=by
 fun_cases heisenbergMeasure;nth_rw 2 [← ((measurePreserving_floor_block_mulVec h).prod (.id _)).2];repeat simp (disch:=fun_prop) [↓Measure.map_map,mul_heisenbergElem (a:=⟨l,_⟩) h,Prod.map_def]
def descConv | _,0 => dirac 1 | a,i+1 => descConv (a+1) i ∗ₘ σ a
def ascConv | 0 => dirac 1 | j+1 => ascConv j ∗ₘ σ j
instance (a i):SFinite (descConv σ a i):=by fun_induction descConv <;> infer_instance
instance : SFinite (ascConv σ j):=by fun_induction ascConv <;> infer_instance
variable {σ}
lemma lintegral_mconv_dirac f:lintegral (μ ∗ₘ dirac s) f=∫⁻ x,f (x*s) ∂μ := by simpa using lintegral_map_equiv f (.mulRight s)
lemma lintegral_dirac_mconv f s:lintegral (dirac s ∗ₘ μ) f=∫⁻ x,f (s*x) ∂μ := by simpa using lintegral_map_equiv f (.mulLeft s)
lemma lintegral_eq_of_dirac_mconv_eq {t} (h : dirac s ∗ₘ μ = μ ∗ₘ dirac t) : lintegral μ f=∫⁻ x,f (s⁻¹*x*t) ∂μ := by simpa [↓lintegral_dirac_mconv,↓lintegral_mconv_dirac,mul_assoc] using congr(∫⁻ x,f (s⁻¹*x) ∂$h)
lemma lintegral_mconv_symm (hf:Measurable f):lintegral (μ ∗ₘ ν) f=∫⁻ y,∫⁻ x,f (x*y) ∂μ ∂ν := (lintegral_mconv hf).trans (lintegral_lintegral_swap (by fun_prop))
lemma mconv_apply_eq_lintegral {Y} (o:MeasurableSet Y):(μ ∗ₘ ν) Y=∫⁻ y, μ {x | x*y∈Y} ∂ν := map_apply measurable_mul o ▸ prod_apply_symm (measurable_mul o)
omit [SFinite μ] in
lemma ae_mem_mconv (h:∀ᵐ x ∂μ,x∈S) (k:∀ᵐ x ∂ν,x∈S) (m:MeasurableSet S.carrier:=by
  exact measurableSet_floorGroup):∀ᵐ x ∂μ ∗ₘ ν,x∈S:=(ae_map_iff (by fun_prop) m).2
 (.mono (measure_prod_compl_eq_zero h k) fun _↦And.elim S.mul_mem)
lemma mconv_comm_of_ae (h:∀ᵐ s ∂μ,dirac s ∗ₘ ν = ν ∗ₘ dirac s) : μ ∗ₘ ν = ν ∗ₘ μ := ext_of_lintegral _ fun f a↦by rw [lintegral_mconv a,lintegral_mconv_symm a,lintegral_congr_of_ae_imp h];simp +contextual [← lintegral_dirac_mconv,← lintegral_mconv_dirac]
lemma descConv_add i j a:descConv σ a (i+j)=descConv σ (a+i) j ∗ₘ descConv σ a i:=by fun_induction descConv <;> simp_all +arith [descConv,mconv_assoc]
lemma descConv_succ i:descConv σ 0 (i+1) = σ i ∗ₘ descConv σ 0 i:=by simp [↓descConv_add,descConv]
omit [TopologicalSpace A] [Place A] [SFinite μ] in
lemma exists_ne_zero_of_ae {p:_→ _} (h:∀ᵐ x ∂μ,p x) (k:lintegral μ f≠0):∃ x,p x∧f x≠0:=by contrapose! k;simp [lintegral_congr_of_ae_imp h k]
abbrev HyperbolicBasis.floorQuadric [H:IsHermUnit T.splitGram] (β := skewUnitMul (T.splitGram (𝔰.besselFrame b) (𝔰.besselFrame b))):=(quadricMeasure (hyperbolicGram _ 1) β).map (F.floorBasis b *ᵥ ·)
lemma HyperbolicBasis.isDisintegration_floorVolume [H : IsHermUnit T.splitGram] {μ} (v : μ = floorVolume b) : IsDisintegration μ T.splitGram (F.floorQuadric b ·):=have k:=F.gram_floorBasis b;v ▸ F.map_floorBasis_volume b ▸ (isDisintegration_quadricMeasure (by simp)).map k ((Matrix.mul_assoc ..).trans (congr($k * $k).trans (by simp)))
lemma exists_factor_orbitPoint [StandardBorelSpace Z] [Nonempty Z] {Φ : T.G→ Z} (hF:Measurable Φ) (hi:(unitriGroup (b+1) ⊓ GT b).FixesLeft Φ):∃ A,Measurable A∧∀ σ∈GT b, Φ σ = A (orbitPoint b σ):=have:=(measurableSet_floorGroup (l:=b)).standardBorel;((factorsThrough_iff (Φ∘(·.1):GT b→ _)).1 fun σ τ h↦by simpa using (hi _ (inv_mul_mem_of_orbitPoint_eq σ⁻¹.2
    τ⁻¹.2 h) τ)).elim fun _ f↦((Measurable.measurable_comp_iff_restrict (by fun_prop)).1 (f ▸ hF.comp (by fun_prop))).exists_eq_measurable_comp.imp (by aesop (add simp funext_iff))
lemma ae_descConv_mem (h:∀ {l},∀ᵐ x ∂σ l,x∈GT l):∀ᵐ x ∂descConv σ l i,x∈GT l:=by fun_induction descConv;simp;exact ae_mem_mconv (.mono ‹_› (by grind)) h
variable [H:IsHermUnit T.splitGram]
lemma ascConv_heisenbergMeasure_dirac_comm:∀ s∈T.GT j,dirac s ∗ₘ ascConv heisenbergMeasure j=ascConv heisenbergMeasure j ∗ₘ dirac s:=j.rec (by simp [ascConv]) (by grind [ascConv,_=_ mconv_assoc,dirac_mconv_heisenbergMeasure_comm])
lemma ascConv_heisenbergMeasure_succ:(ascConv heisenbergMeasure (j+1):Measure T.G)=heisenbergMeasure j ∗ₘ ascConv heisenbergMeasure j:=(mconv_comm_of_ae (ae_mem_floorUnipotent.mono (ascConv_heisenbergMeasure_dirac_comm · ·.1))).symm
lemma ascConv_heisenbergMeasure_invariant:s∈unipotentBelow j→ let α := ascConv heisenbergMeasure j; α ∗ₘ dirac s = α∧dirac s ∗ₘ α = α := by apply unipotentBelow_induction;simp;grind [ascConv,ascConv_heisenbergMeasure_succ,_=_ mconv_assoc, =_ dirac_mconv_dirac,→ heisenbergMeasure_mconv_dirac]
lemma ae_ascConv_mem_unipotentBelow:∀ᵐ x ∂ascConv heisenbergMeasure j,x∈T.unipotentBelow j:=j.rec (by simp [ascConv]) fun _ h↦ae_mem_mconv (h.mono (by grind)) (ae_mem_floorUnipotent.mono fun _↦(·.2)) (isClosed_of_entries_eq_one mem_unipotentBelow).measurableSet
lemma Place.plancherel_inequality (η : Aˣ) {f:(ι→ A)→ ℂ} (hf:Integrable f) (k:Measurable f):∫⁻ v, ‖∫ w,P.ψ (η * star v ⬝ᵥ w)*f w‖ₑ ^ 2≤ (P.c / P.md η)^card ι * ∫⁻ w, ‖f w‖ₑ ^ 2:=by
  obtain ⟨G,m,i,p,o,b⟩:=P.exists_plancherel_kernel;grw [lintegral_mono fun v↦((by fun_prop:Continuous fun x↦‖(‖∫ w,P.ψ (η * star v ⬝ᵥ w)*f w‖ ^ 2*∏ i,G (star x*v i):ℂ)‖ₑ).tendsto' 0 _ (by simp [enorm,o])).liminf_eq.ge,lintegral_liminf_le,liminf_le_of_frequently_le' ((mem_closure_iff_frequently.1 (dense_of_ae ae_isUnit 0)).mono _)];rintro _ ⟨u,rfl⟩;let g v (x:_×_):=(∏ i,G (v i)) * ψ (η * u⁻¹*star v ⬝ᵥ (x.2 - x.1))*(star (f x.1)*f x.2);have J:Integrable g.uncurry := .mono (.smul_prod (.fintype_prod fun _↦i) (hf.mul_prod hf)) (Measurable.aestronglyMeasurable (by fun_prop)) (by simp [g,uncurry])
  have e v : ‖∫ w,P.ψ (η * u⁻¹*star v ⬝ᵥ w)*f w‖ ^ 2*∏ i,↑(G (v i))=∫ x,g v x:=by simp [← Complex.conj_mul',← integral_conj,← integral_prod_mul,mul_assoc,g,mul_sub, ψ.map_sub_eq_div,division_def,Complex.inv_eq_conj];ac_rfl
  grw [lintegral_eq_mul_lintegral_map (map_mulVec_volume _ (star u⁻¹.1•1) _),lintegral_map,← b,lintegral_eq_mul_lintegral_map (map_mul_volume (η * u⁻¹)) (md_ne_zero_and_ne_top _),lintegral_map] <;> try simp [← mul_assoc,mul_pow,ENNReal.mul_div_right_comm,ENNReal.div_self,← star_mul,e,IsUnit.pow]
  grw [← ofReal_integral_norm_eq_lintegral_enorm (by exact J.integral_prod_left),mul_assoc,card,Real.ofReal_le_enorm,show ‖_‖ₑ = ‖∫ (v) (x),g v x‖ₑ by
    simp [← e,abs_of_nonneg (p _),enorm];norm_cast,integral_integral_swap J,enorm_integral_le_lintegral_enorm,volume_eq_prod,← (measurePreserving_prod_add_swap ..).lintegral_comp,lintegral_prod_le,← Finset.prod_const (lintegral ..),← lintegral_pi_prod,← lintegral_mul_const]
  gcongr _*∫⁻ z, ?_;any_goals fun_prop
  simpa [g,lintegral_add_right_eq_self (‖f ·‖ₑ ^ 2),lintegral_const_mul',← sq,← rpow_mul_natCast] using mul_le_mul' (by simp [enorm,← ofNNReal_finsetProd,dotProduct,← nnnorm_prod,← integral_fintype_prod_volume_eq_prod, -AddChar.toMonoidHom_apply,mul_assoc,Finset.mul_sum,mul_left_comm,show ⇑ψ = ψ.toMonoidHom∘.ofAdd from
    rfl]) (lintegral_mul_le_Lp_mul_Lq _ .two_two hf.1.enorm (hf.comp_add_right z).1.enorm)
lemma measurePreserving_shuffle_coords [SFinite ζ]:MeasurePreserving (fun (((t,x),w),y,z)↦(((t,x⊕ᵥ (w⊕ᵥ y)):A×(n⊕ι⊕n→ A)),z)) ((volume.prod volume).prod (volume.prod ζ)) (volume.prod ζ):=⟨by fun_prop,ext_of_lintegral _ fun f _↦by simp (disch:=with_unfolding_all fun_prop) [volume_eq_prod,← measurePreserving_sumElim.lintegral_comp]⟩
namespace Filling
variable {A:_} [Field A] [StarRing A] {𝔰 : Shape} {T : 𝔰.Form A} {γ σ : T.G} {p q:ℕ→ Aˣ} (hσ : σ∈GT 𝔰.ϱ)
attribute [local simp] entrywise weylOn FI.level frameGram diagonal toBlocks₂₂ toBlocks₁₁ mul_assoc
lemma exists_big_cell_decomp [IsHermUnit T.splitGram] [TraceOne A] (h:∀ l,leadingMinor (T.frameGram γ) l≠0) (j:Fin 𝔰.n:=⟨_, .refl⟩):∃ᵉ (u∈besselU) (u'∈besselU) (p) (σ∈GT j), γ = u⁻¹*(weylElem j p * σ)*u':=j.induction ⟨1,by simp,1,by simp⟩ (by
  rintro j ⟨u,a,u',a',p, σ,s,rfl⟩;let x:=Units.mk0 (σ.1 (eStar j) (inl j)) fun z↦h ⟨_,by lia⟩
    ((leadingMinor_frameGram_besselU_mul a a' _).trans (det_eq_zero_of_column_eq_zero ⊤ ((show ∀ c≤ j,T.frameGram _ c.castSucc j.castSucc=0 by simp_all [le_iff_eq_or_lt,↓(commute_weylElem
    s).eq,weylElem,floorGroup_apply s]) ⟨_,by lia⟩ ·.is_le)))
  have ⟨v,e⟩:=ecH _ _ s rfl x.3;have ⟨q,k⟩:=ehF (inv_mul_mem_of_orbitPoint_eq s (mul_mem (heisenbergElem_mem_floorUnipotent j v).1 (floorWeyl_mem_floorGroup (c := ↑x))) (by simp_all [orbitPoint,floorWeyl,funext_iff,field]) :)
  exact ⟨_,mul_mem (inv_mem (unipotentBelow_le_besselU (heisenbergElem_mem_floorUnipotent j v).2)) a,_,mul_mem (inv_mem (unipotentBelow_le_besselU (heisenbergElem_mem_floorUnipotent j q).2)) a',update p j x,_,k,by simp [weylElem_succ,weylElem_mul_left_comm,Subgroup.mem_inf.1 (heisenbergElem_mem_floorUnipotent ..)]⟩)
include hσ
lemma coe_weylElem_mul:(weylElem 𝔰.ϱ p * σ).1.1=fromBlocks 0 (fromCols 0 (diagonal fun a↦(star (p a.1).1)⁻¹)) (fromRows 0 (diagonal (p ·.1))) (σ.1.1.toBlocks₂₂.toBlocks₁₁.fromBlocks 0 0 0):=by simp [weylElem,floorGroup_apply hσ];lia
lemma frameGram_weylElem_mul:T.frameGram (weylElem 𝔰.ϱ p * σ).1=diagonal (n:=Fin (𝔰.ϱ + 1)) (snoc (p · |>.1) (T.frameGram σ 𝔰.top 𝔰.top)):=by simp [↓coe_weylElem_mul hσ,↓forall_fin_succ',eq_comm]
lemma big_cell_unique {v w:besselU×besselU} (e:v.1.1*(weylElem 𝔰.ϱ p * σ)*v.2.1⁻¹=w.1.1*(weylElem 𝔰.ϱ q * σ)*w.2.1⁻¹):(∀ a:Fin 𝔰.ϱ,p a=q a)∧v=w:=by
 obtain ⟨⟨⟨u,hu⟩,u',hu'⟩,rfl⟩:=mul_left_surjective v w;simp [↓eq_mul_inv_iff_mul_eq] at e
 have k b : (∀ i,u.1 i (eStar b)=ite (i=eStar b) 1 0)∧p b=q b:=by replace e i:=congr($e.1 i (inl b));simp [weylElem,Units.ext_iff,floorGroup_apply hσ,mem_besselU] at *;simp [*] at e;grind [Units.ne_zero]
 cases eq_one_of_mem_besselU_of_fix hu (B:=fromRows 0 (fromRows 0 1)) (by simp [k]) rfl;simp_all [show weylElem 𝔰.ϱ q * σ = weylElem 𝔰.ϱ p * σ by ext;simp [weylElem, *]]

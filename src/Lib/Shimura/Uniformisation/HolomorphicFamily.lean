import Lib.Shimura.ComplexTheta.CanonicalMultiplier -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.General.LinearAlgebra.CommonEigenvectors
import Lib.Shimura.Uniformisation.Frames
import Lib.Shimura.AbelianScheme.KernelRing
import Lib.Adelic.Adeles.AdditiveCharBasic
section
noncomputable section
open AddSemigroupIdeal Finsupp Set
variable {ι κ J A k K:Type} [CommRing A] [Field k] (φ : A→+* k) {d:ℕ} (T:Ideal (MvPolynomial J A)) [Finite J] [IsLocalHom φ]
instance : Fintype (@degree J ℕ _ ⁻¹' {d}):=(finite_of_degree_eq d).fintype
def IsCutDegree (J:Type) d r (σ : ℕ→ ℕ):=∀ M:AddSemigroupIdeal (J→₀ ℕ),(∀ i≤ d,(degree ⁻¹' {r^i} \ M.1).ncard≤ σ i)→ ∀ i,(degree ⁻¹' {r^i} \ M.1).ncard≤ σ i
def thetaRanks {G} [AddGroup G] (T:AddSubgroup G) (r j:ℕ):=(Nat.card {y // r^j•y∈T}).sqrt
lemma eventually_isCutDegree J [Finite J] r σ : ∀ᶠ d in .atTop,IsCutDegree J d r σ := .mono (by
 induction' (⊥ : AddSemigroupIdeal (J→₀ ℕ)) using WellFoundedGT.fix with _ ih
 obtain h | ⟨i,h⟩:=forall_or_exists_not _
 · exact .of_forall fun _ _ l _ k↦(ncard_le_ncard (sdiff_le_sdiff_left l)).trans (h k)
 filter_upwards [(finite_of_degree_eq _).sdiff.eventually_all.2 fun m a↦ih _ (left_lt_sup.2 (a.2 <| closure_le.1 · (mem_singleton m))),Filter.mem_atTop i] with d H l M _ a using
  (not_subset.1 (h <| ncard_le_ncard · |>.trans (a i l))).elim
  (H · ·.1 M (by simp_all [closure_le]) a)) fun _ (h:∀ M≥ ⊥,_)↦(h · bot_le)
open MvPolynomial Module Submodule Ideal.Quotient Classical Matrix LinearMap Finite
abbrev imageMod:=Submodule.map (mkₐ A T).toLinearMap
structure IsCutOut r i (σ : ℕ→ ℕ) c (p : ι→ _) (I:Ideal (MvPolynomial J k)) where
 X_sub_one_mem:X c - 1∈I
 rank j:finrank k (imageMod I (homogeneousSubmodule J k (r^j))) = σ j
 mem_iff_vanish:∀ j≤ i,∀ f∈homogeneousSubmodule J k (r^j),f∈I↔∀ a,eval (p a) f=0
omit [Finite J] in
lemma restrictSupport_le_homogeneousSubmodule {M}:restrictSupport A (degree ⁻¹' {d} \ M)≤ homogeneousSubmodule J A d:=homogeneousSubmodule_eq_finsupp_supported _ A _ ▸ restrictSupport_mono A sdiff_le
attribute [local simp] map_eval coeff_map eq_zero_iff_mem coeff_sum Matrix.map RingHom.map_det Finset.prod_eq_zero_iff
instance : Module.Finite A (homogeneousSubmodule J A d):=of_fg (homogeneousSubmodule_fg ..)
lemma map_eq_and_flat_of_isCutOut [Field K] {ψ : κ→ A→+* K} {r i σ c I₀} (Z:∀ c,(∀ n, ψ n c=0)→ c=0) (hr:1 < r) (hc:IsCutDegree J i r σ) {P : ι→ _} {I : κ→ _} (h₀:IsCutOut r i σ c (φ∘P ·) I₀) (h:∀ n,IsCutOut r i σ c (ψ n∘P ·) (I n)) (V:∀ f,f∈T↔∀ n,map (ψ n) f∈I n) (o := @MonomialOrder.lex J (exists_wellFoundedLT J).choose _):I₀=T.map (map φ)∧Flat A (_ ⧸ T):=by
  let U:=T ⊓ I₀.comap (map φ)
  let W:=SubAddAction.mk {m | ∃ g∈U,m=o.degree (g.map φ)∧g.IsHomogeneous m.degree∧m∈
    (g.map φ).support} fun n _ ⟨g,_,_,_⟩↦⟨monomial n 1*g,by simp_all [U.mul_mem_left, -coeff_map,o.degree_mul,o.degree_monomial,IsHomogeneous.mul,isHomogeneous_monomial]⟩
  have div {d B} [CommRing B] ρ {I} (hI:∀ f∈U,f.map ρ∈I):imageMod I _=imageMod .. := (map_mono (@restrictSupport_le_homogeneousSubmodule J B _ d W)).antisymm' fun _ ⟨f,F,_⟩↦by
    choose g hT E G s using fun m : ↥(degree ⁻¹' {d}∩W.1)↦m.2.2
    let:=o.toSyn.linearOrder
    have ⟨c,e⟩:=vecMul_surjective_iff_isUnit.2 (((of (g · |>.coeff ·.1)).isUnit_iff_isUnit_det.2
      (.of_map φ _ ((φ.map_det _).trans (det_of_isLowerTriangular _ fun i _↦o.coeff_eq_zero_of_lt∘(congrArg _ (E i)).ge.trans_lt) ▸ by simpa using! s))).map
      ρ.mapMatrix) (f.coeff ·)
    use f - ∑ m,C (c m)*(g m).map ρ,(mem_restrictSupport_iff B).2 fun k h↦(fun D↦⟨D,(by
      simp [← congrFun e ⟨k,D,·⟩,vecMul_eq_sum] at h)⟩) ((sub_mem F (sum_mem fun m _↦.C_mul ((m.2.1 ▸ G m).map ρ) _)).degree_eq_sum_deg_support h).symm,by simpa [eq_zero_iff_mem.2, *]
  have E j:=(div φ (fun _↦(·.2)) ▸ h₀.2 j).symm
  have M:=hc _ fun j l↦by
    obtain ⟨e, -,li⟩:=by simpa [skolem,← _root_.funext_iff, -Subtype.exists] using ((E j).trans
      (by rw [restrictSupport_eq_span,imageMod,← span_image,image_image,image_eq_range,← Fintype.coe_image_univ]) ▸ exists_fun_fin_finrank_span_eq .. :)
    refine (Nat.card_le_card_of_surjective e fun m↦?_).trans (by simp)
    by_contra! hm
    let w R [CommRing R] j :=
      Subtype.mk _ (monomial_mem_restrictSupport R (r:=1).2 (.inl (vecCons m e j).2))
    have N {F} [Field F] {p : ι→ _} {I n} (H:IsCutOut r i σ c p I) (u:Fin n→ _) (v:=Set.inclusion restrictSupport_le_homogeneousSubmodule∘w F∘u):=(minors_eq_zero_iff (v:=domRestrict (.pi (p · |> aeval |>.toLinearMap)) _∘v)).trans (show _↔¬LinearIndependent F ((mkₐ F I).toLinearMap.submoduleMap _∘v) by simp [linearIndependent_iff,← apply_linearCombination,_root_.funext_iff,H.3 _ l,Subtype.ext_iff])
    have ⟨a,ha⟩:=not_forall.1 ((N h₀ .succ).1 · (li.of_comp (imageMod ..).subtype))
    let g:=∑ j,((of fun s b↦eval (P (a s)) (w A (.succAbove j b))).det*(-1)^j.1)•w A j
    have t {F} [Field F] {ρ : A→+* F} {I} (H:IsCutOut r _ σ c (ρ∘P ·) I):=(H.3 _ l _ ((restrictSupport_le_homogeneousSubmodule g.2).map ρ)).2 (by simpa [det_succ_row_zero',Function.comp_def,← C_mul',mul_rotate (det _),g,w] using! (N H id).2 (by simpa [H.2] using ·.fintype_card_le_finrank) <| vecCons · a)
    exact (fun s↦(g.2 (g.1.support_map_subset _ s)).elim fun D↦(· ⟨_,by simp [*,U],rfl,D.symm ▸ restrictSupport_le_homogeneousSubmodule g.2,s⟩)) (o.degree_mem_support (ne_zero_iff.2 ⟨m,by simpa [g,w,Fin.sum_univ_succ,SetCoe.ext_iff,hm] using! ha⟩))
  have K {R j} [CommRing R] {ρ N} H x a:=(div ρ H).le ((exists_homogenization
    (isHomogeneous_X ..) x ((@Nat.lt_pow_self j _ hr).le.trans' a)).imp fun _↦.imp_right
    (· (mkₐ R N) (by simpa [U,V,h₀.1,(h _).1,mk_eq_one_iff_sub_mem] using (H (X c - 1) :))))
  have R {F} [Field F] {I j} h (b:=basisRestrictSupport F _):=have:=of_basis b
    disjoint_def.1 (disjoint_ker_of_finrank_le (mkₐ F I).toLinearMap ((finrank_eq_nat_card_basis b).trans_le ((M j).trans_eq h)))
  have L {j s} H a:=ext s 0 (Z _ fun n↦congr(AddMonoidAlgebra.coeff
    $((R (div _ (V · |>.1 ·.1 n) ▸ (h n).2 j).symm) _ (Subset.trans (support_map_subset ..) a) (eq_zero_iff_mem.2 ((V _).1 H n))) ·))
  have le:=T.map_le_of_le_comap fun f h↦(K (map_id · ▸ ·) f le_rfl).elim fun s ⟨hs,e⟩↦by
    simpa [U,L ((T.sub_mem_iff_left h).1 (SModEq.sub_mem.1 e).1) hs,h] using! e.symm
  refine ⟨le.antisymm' fun f h↦(K (inf_le_of_left_le T.le_comap_map) f le_rfl).elim fun s e↦by simpa [(R (E _)) _ e.1 ((SModEq.mono le e.2).trans (eq_zero_iff_mem.2 h))] using e.2.symm, .of_forall_isTrivialRelation @fun _ b x hx↦?_⟩
  choose s E F using fun l↦mk_out (x l) ▸ K (map_id · ▸ ·.1) _
    (le_ciSup (x · |>.out.totalDegree) l)
  exact (Flat.isTrivialRelation_of_sum_smul_eq_zero (L (by simpa [← F,← eq_zero_iff_mem] using! hx) (sum_smul_mem _ b (fun _↦E ·)))).imp fun _ ⟨a,y,h⟩↦⟨a,mk T∘y,by simp [← F,h]⟩
end
noncomputable section
open CategoryTheory NumberField Submodule MonoidalCategory Over
variable {E:Type} [Field.{0} E] [CMBase E] {m:Type} [Fintype.{0} m]
def xiForm {E:Type} [Field.{0} E] [NumberField E] [IsCMField E] {m:Type} [Fintype.{0} m] ξ (x y:m→ 𝔸f E):=algebraMap E _ ξ * Star.star y ⬝ᵥ x
def HasPadding E [Field.{0} E] [NumberField E] [IsCMField E] r c:=∃ a:Fin (r - 3)→ 𝓞 E,span ℤ (.range a) = ⊤∧Star.star c*c+3+∑ l,Star.star (a l)*a l=r
structure PEL (E) [Field.{0} E] [CMBase E] where
 (β 𝔑 : 𝓞 E) ξ : E
 (rank r i) (T lagrangian:AddSubgroup (_root_.AdelicTorsion E (Fin rank))) star_beta:Star.star β = 1 - β
 three_le_r:3≤ r
 level_ne_zero : 𝔑≠0
 degree_spec:IsCutDegree T i r (thetaRanks T r)∧∀ j≤ i,∀ y,r^j•y∈T→ y∈torsionBy _ _ 𝔑
 odd_card:Odd (Nat.card T)
 mem_T y:torsionClass y∈T↔∀ z,torsionClass z=0→ ψf E (xiForm ξ y z)=1
 mem_lagrangian y:torsionClass y∈lagrangian↔∀ z,torsionClass z∈lagrangian→ ψf E (xiForm ξ y z)=1
 torsion_mem_lagrangian s:r•s=0→ s∈lagrangian
 exists_padding:HasPadding E r 1∧HasPadding E r β
 nonempty:Nonempty (Fin rank)
 xi_im_pos_and_re_eq_zero v:0 < (Φ v ξ).im∧(Φ v ξ).re=0
 emb_beta_eq_of_ne:∀ v≠v₀, Φ v β.val = Φ v₀ (Star.star β.val)
 emb_star_beta_ne : Φ v₀ (Star.star β.val)≠Φ v₀ β.val
abbrev PEL.Index (D:PEL E):=Fin D.rank
def PEL.levelTorsion (D:PEL E):=torsionBy _ (_root_.AdelicTorsion E D.Index) D.𝔑
variable (D:PEL E) {S S':AlgebraicGeometry.Scheme} {b:S' ⟶ S} {O:Type} [CommRing O] {A':Over S'} {A:Over S} [@AddObj S' A'] [@AddObj S A] [ModuleObj O A'] [ModuleObj O A] {p:(Over.map b).obj A' ⟶ A} (h:IsGroupBaseChange (A:=A) (B:=A') b p)
lemma PEL.T_le_levelTorsion:D.T≤ D.levelTorsion.toAddSubgroup:=by simpa using! D.degree_spec.2 0
attribute [instance] PEL.nonempty
instance PEL.instFiniteSubtypeTor'FinRkMemAddSubgroupT:Finite D.T:=by grind [odd_card,Nat.card_pos_iff]
def PEL.IsGoodAt w:=(↑D.r∉w∧↑(Nat.card D.T)∉w)∧∃ p b,Nat.Prime p∧↑p∈w∧D.β - (b:ℤ)∈w∧IsCoprime (D.β - b) (Star.star D.β - b)∧Ideal.span {D.𝔑} ⊔ w * .span {↑p,Star.star D.β - b} = ⊤∧∃ v:FinPlace E,v≠w∧↑p∈v.1∧D.β - b∈v.1
def PEL.HasClassLaws [ModuleObj (𝓞 E) A] (c:Pic _):=c.ParallelogramLaw∧∀ ⦃T⦄ (x y:T ⟶ A),c.pairing (D.β•x) y=c.pairing x ((1 - D.β)•y)∧c.atPoint y=c.pairing (D.β•y) y+c.atPoint 0
@[simps! -isSimp apply] def IsGroupBaseChange.pointEquiv {T}:=LinearEquiv.mk (@h.2 T).mk' (homMk <| h.1.lift _ _ ·.w) (by have := @h.1.hom_ext;cat_disch) (by cat_disch)
def IsGroupBaseChange.pullSection:(𝟙_ _ ⟶ A)→ₗ[O] 𝟙_ _ ⟶ A':=h.pointEquiv.symm.1∘ₗ ⟨⟨_,comp_add (SemiCartesianMonoidalCategory.toUnit _)⟩,by simp⟩
@[reassoc] lemma IsGroupBaseChange.pullSection_comp z:(h.pullSection z).left ≫ p.left=b ≫ z.left:=by simp [pullSection,pointEquiv]
lemma IsGroupBaseChange.atPoint_picClass_pull {T ι N} x : @Pic.atPoint _ A' T (N.pull p.1).picClass x=(@LineBundle.picClass _ ι N).atPoint (h.pointEquiv x):=rfl
include h
lemma IsGroupBaseChange.smul_id_comp (m : O) : (m•𝟙 A').left ≫ p.left=p.left ≫ (m•𝟙 A).left:=congr($(h.2.2 ..).1).trans (by simp [← comp_left])
lemma IsGroupBaseChange.nsmul_id_comp (m:ℕ):(m•𝟙 A').left ≫ p.left=p.left ≫ (m•𝟙 A).left:=mod_cast h.smul_id_comp m
lemma IsGroupBaseChange.translation_comp z : (_root_.translation (h.pullSection z)).left ≫ p.left=p.left ≫ (_root_.translation z).left:=congr($(h.2.1 ..).1).trans (by simp [← comp_left,← h.pointEquiv_apply,pullSection])
lemma IsGroupBaseChange.exists_hom_baseChange {c B' B} [AddObj B'] [AddObj B] [ModuleObj O B'] [ModuleObj O B] {q} (k:IsGroupBaseChange c q) (F:Over.map c ⟶ _) χ [IsLinear χ]:∃ ψ : _ ⟶ B',(∀ {T} u,k.pointEquiv (u ≫ ψ)=F.1 T ≫ h.pointEquiv u ≫ χ)∧IsLinear ψ∧∀ z,h.pullSection z ≫ ψ = k.pullSection (z ≫ (χ : _ ⟶ B)):=(k.pointEquiv.surjective (F.1 _ ≫ p ≫ χ)).imp fun _ _↦have G:=by simp_all [pointEquiv]
  ⟨G,by use {isAdditive_of_universal ?_ with smul_id_comp := ?_} <;> simp [pullSection,← k.pointEquiv.apply_eq_iff_eq,G,← G (𝟙 _)]⟩
end
end
section
noncomputable section
open CategoryTheory AlgebraicGeometry TrivSqZeroExt CommRingCat Spec Over Matrix IsLocalRing
variable {S X:Scheme} {A:Over S} {ι O R M:Type} {B C C' D:CommRingCat} {V} (f:X ⟶ S) [AddObj A] {t:Spec C ⟶ S} {s:Spec B ⟶ S} (ψ : C ⟶ C') (z : ι→ Γ(A.1,V)) (y : .mk t ⟶ A) [CommRing O] [ModuleObj O A] [CommRing R] [AddCommGroup M] [Module R M] [Module Rᵐᵒᵖ M] [IsCentralScalar R M]
lemma exists_isAffineOpen_landsIn [IsLocalRing B] (t:Spec B ⟶ X):∃ V,IsAffineOpen V∧LandsIn t V:=by simpa [landsIn_iff_mem] using @exists_isAffineOpen_mem_and_subset _ _ ⊤ ⟨⟩
class IsSqZeroExt where surjective_and_mul_eq_zero:(⇑ψ).Surjective∧∀ a b, ψ a=0→ ψ b=0→
 a*b=0
def IsInfinitesimal:=(homMk _:mk (map ψ ≫ t) ⟶ _) ≫ y=0
def tangentCoords i:=PointFn.ofSection (z i) C y.1 - PointFn.ofSection (z i) C (0:mk t ⟶ A).1
def IsEtaleChart V (z : ι→ Γ(X,V)):=∀ ⦃C D ψ⦄ [@IsSqZeroExt C D ψ] ⦃t⦄ x l,LandsIn x V→ x ≫ f=map ψ ≫ t→ ψ∘l=(PointFn.ofSection · _ x)∘z→ ∃! y:mk t ⟶ mk f,map ψ ≫ y.1=x∧(PointFn.ofSection · C y.1)∘z=l
variable (R M) in
abbrev sqZeroReduction:=specMap (fstHom R R M).1
instance isSqZeroExt_fstHom:IsSqZeroExt (ofHom (fstHom R R M).1):=⟨fst_surjective,by aesop⟩
variable (A) in
def IsLieChart [Fintype ι] s V z (m:O→ Matrix ι ι B):=IsEtaleChart A.hom V z∧∀ ⦃C φ t⦄,map φ ≫ s=t→ LandsIn (0:mk t ⟶ A).left V∧∀ ⦃D ψ⦄ [@IsSqZeroExt C D ψ] ⦃y:mk t ⟶ A⦄,IsInfinitesimal ψ y→ (∀ a,tangentCoords z (a•y)=(m a).map φ *ᵥ tangentCoords z y)∧∀ x,IsInfinitesimal ψ x→ tangentCoords z (y+x)=tangentCoords z y+tangentCoords z x
def HasSignature [Fintype ι] (ρ : O→+* R) b b' (m:O→ Matrix ι ι R):=∃ X ξ k,IsUnit (X k)∧(∀ a,m a *ᵥ X = ρ a•X)∧m b - ρ b'•1=vecMulVec X ξ
variable {ψ z f y}
attribute [local simp] dotProduct funext_iff sq
lemma IsSqZeroExt.surjective (h:IsSqZeroExt ψ):Surjective (map ψ):=⟨(PrimeSpectrum.isHomeomorph_comap _ (⟨1,by simp [h.1.1 ·]⟩) fun _ _↦⟨2,by simp_all [h.1]⟩).3.2⟩
lemma IsSqZeroExt.r4 (h:IsSqZeroExt ψ) {y V} : @LandsIn X _ (map ψ ≫ y) V→ LandsIn y V:=(h.surjective.1.forall.2 ·)
open MvPolynomial Algebra FormallySmooth FormallyUnramified RingHom in
lemma exists_isEtaleChart x {d} (H:SmoothOfRelativeDimension d f):∃ V,∃ z:Fin d→ _,x∈V∧IsEtaleChart f V z:=have ⟨U,hU,V,hV,hx,e,H⟩:=H.1 x
  H.exists_etale_mvPolynomial.rec fun g ⟨hg,H⟩↦⟨V,g∘.X,hx,fun C C' ψ h t x l i w k↦by
    have K {C ρ σ l}:=(by simp [-map_comp,map_inj,hg,← hU.SpecMap_appLE_fromSpec _ hV e,← map_comp_assoc,cancel_mono,CommRingCat.hom_ext_iff,comp_assoc,MvPolynomial.ringHom_ext'_iff]:let y:=map ρ ≫ hV.fromSpec;y ≫ f=map σ ≫ hU.fromSpec
      ∧(PointFn.ofSection · C y)∘g∘.X=l↔ρ.hom.comp g=eval₂Hom σ.hom l).trans RingHom.ext_iff
    obtain ⟨⟨σ,rfl⟩, ξ,rfl⟩:=landsIn_opensRange.1 (hU.opensRange_fromSpec ▸ h.r4 (w ▸ landsIn_preimage.1 (i.mono e))),landsIn_opensRange.1 (hV.opensRange_fromSpec ▸ i)
    algebraize [g,eval₂Hom σ.1 l,eval₂Hom (σ ≫ ψ).1 (ψ∘l)]
    have n:IsNilpotent (ker ψ.hom):=⟨2,by simp_all [h.1,← le_bot_iff,Ideal.mul_le]⟩
    obtain ⟨ρ,rfl⟩ : ∃ ρ : AlgHom ..,ofHom ρ.1 ≫ ψ = ξ := ⟨_,congr(ofHom $(comp_liftOfSurjective ⟨ξ.1,K.1 (by simp [*])⟩ ⟨ψ.1,map_eval₂Hom _ _ _⟩ h.1.1 n).1)⟩
    refine ((K (ρ := ofHom ρ)).2 ρ.2).rec (⟨homMk _ ·,⟨by simp,·⟩,fun ⟨y,_,a⟩ ⟨b,c⟩↦?_⟩)
    obtain ⟨ρ',rfl⟩:=landsIn_opensRange.1 (h.r4 (landsIn_opensRange.2 ⟨_,b.symm⟩))
    exact ext' _ n ⟨ρ'.1,K.1 ⟨a,c⟩⟩
      ρ (by simpa [← map_comp_assoc, -map_comp] using! congr(PointFn.ofSection · _ $b)) ▸ rfl⟩
@[simp] private lemma r7:tangentCoords z (0:mk t ⟶ A)=0:=sub_self _
lemma HasSignature.of_points [Fintype ι] {ρ : O→+* B} {b b' N} {m:O→ Matrix ι ι B} {σ : N→ (B ⟶ D)} (h:∀ r,(∀ n, σ n r=0)→ r=0) (H:∀ n,HasSignature ((σ n).hom.comp ρ) b b' (m · |>.map (σ n))) (φ : B ⟶ C) [IsLocalRing C] (u:IsUnit (φ (ρ b - ρ b'))) :
 HasSignature (φ.hom.comp ρ) b b' (m · |>.map φ):=by
 choose X ξ k v e f using H
 obtain ⟨⟨q,Q⟩,_⟩:=add_left_surjective (ρ b'•1) (m b),(e · b)
 simp [HasSignature,← Q,Matrix.map_add,map_smul',entrywise,vecMulVec, -map_sub] at *
 rw [sub_eq_zero.1 (h (_ - _ - ∑ k,q k k) (v · |>.mul_left_eq_zero.1 (by
  simp [sub_mul,Finset.sum_mul];grind))),map_sum] at u
 exact (exists_of_isUnit_sum u).rec fun k ⟨_,c,u⟩↦⟨_,⟨k,c,u⟩,fun a i↦by simpa using (congrArg φ (h (_ ⬝ᵥ qᵀ k - _ *_) (by simp_all [← mul_assoc,← Finset.sum_mul]))),(c.2 * φ ·)∘q k,fun i j↦by grind [congrArg φ (h (q k k*q i j - q i k*q k j) (by grind)),c.3]⟩
variable (hz:IsEtaleChart A.hom V z) (i:LandsIn (0:mk t ⟶ A).left V) (hy:IsInfinitesimal ψ y) {χ}
include hy
lemma IsInfinitesimal.smul (c:O):IsInfinitesimal ψ (c•y):=by simp_all [IsInfinitesimal]
variable {t':Spec D ⟶ S} (a:mk t' ⟶ mk t) (e:a.left=Spec.map χ) [h:IsSqZeroExt ψ]
include e in
omit [IsSqZeroExt ψ] in
lemma IsInfinitesimal.precomp {φ : D ⟶ B} κ (w : χ ≫ φ = ψ ≫ κ) : IsInfinitesimal φ (a ≫ y):=by ext;simpa [*,Hom.zero_def,← dsimp% a.w,← map_comp_assoc, -map_comp] using congr(map κ ≫ $hy.1)
namespace IsEtaleChart
include hz i
omit hy h in
lemma existsUnique_tangentCoords_eq (h:IsSqZeroExt ψ) l (e:∀ k, ψ (l k)=0):∃! y:mk t ⟶ A,IsInfinitesimal ψ y∧tangentCoords z y=l:=(existsUnique_congr fun _↦by exact OverMorphism.ext_iff.and sub_eq_iff_eq_add).2
  (hz _ _ (i.comp _) (by simp) (by simp [PointFn.isRegularOn_ofSection _ ψ, *]))
include e in
lemma tangentCoords_comp : tangentCoords z (a ≫ y) = χ∘tangentCoords z y:=have _:=hz;by simp [← comp_zero a, -comp_zero,tangentCoords,PointFn.isRegularOn_ofSection _ χ,h.r4 (congr(LandsIn $hy.1 V).ge (i.comp _)), *]
lemma map_tangentCoords_eq_zero k : ψ (tangentCoords z y k)=0:=congrFun ((hy ▸ hz.tangentCoords_comp i hy _ rfl) ▸ r7) k
lemma eq_zero_of_tangentCoords:tangentCoords z y=0→ y=0:=((hz.existsUnique_tangentCoords_eq i h 0 (by simp)).unique ⟨hy,·⟩ ⟨rfl,r7⟩)
end IsEtaleChart
omit hy in
lemma exists_isLieChart {g} (hd:SmoothOfRelativeDimension g A.hom) [IsLocalRing B] s:∃ V z,∃ m:O→ Matrix (Fin g) _ B,∀ {C t} {φ : B ⟶ C},map φ ≫ s=t→ IsLieChart A t V z (m · |>.map φ):=(exists_isEtaleChart ((0:mk s ⟶ A).1 (closedPoint B)) hd).imp fun V ⟨z,i,hz⟩↦by
  have i {C φ}:LandsIn (0:mk (@map B C φ ≫ s) ⟶ A).1 V:=(landsIn_iff_mem.2 i).comp _
  choose Y hY e using fun c↦(hz.existsUnique_tangentCoords_eq (@i _ (ofHom (inlHom B (Fin g⊕Fin g→ B)))) isSqZeroExt_fstHom (inr∘(Pi.single · 1)∘c) (by simp)).exists
  let b (c:O):=snd∘tangentCoords z (c•(Y .inl+Y .inr))
  have H c {C C' φ ψ} [u : @IsSqZeroExt C C' ψ] {y:mk (map φ ≫ s) ⟶ A} y' (hy:IsInfinitesimal ψ y) (hy':IsInfinitesimal ψ y'):tangentCoords z (c•(y+y'))=(φ∘b c · ⬝ᵥ (tangentCoords z y⊕ᵥ tangentCoords z y')):=by
    set L:=_⊕ᵥ _
    have N:=IsInfinitesimal.smul ((comp_add ..).trans ((add_eq_left.2 (hY .inr)).trans (hY .inl))) c
    have hl m : ψ (m ⬝ᵥ L)=0:=by simp [L,hz.map_tangentCoords_eq_zero, *]
    algebraize [φ.1]
    let q:=(map s).2 (specOver.map (liftEquivOfComm ⟨Fintype.linearCombination B L,by bound [u.1]⟩))
    have E c {y} hy (k:tangentCoords z y=L∘c):=(hz.existsUnique_tangentCoords_eq i u (tangentCoords z y) (hz.map_tangentCoords_eq_zero i hy)).unique ⟨(hY c).precomp
      q rfl (φ ≫ ψ) (by ext;exact (map_add ..).trans (add_eq_left.2 (hl _))),
      by simp [hz.tangentCoords_comp i (hY c) q rfl, *]⟩ ⟨hy,rfl⟩
    simpa [b,E .inl hy rfl,E .inr hy' rfl,lift, -dotProduct,
      by simpa using hz.map_tangentCoords_eq_zero i N] using! hz.tangentCoords_comp i N q rfl
  use z,toCols₁∘b,(· ▸ ⟨hz,fun _ _ _↦(· ▸ map_comp_assoc .. ▸ ⟨i,fun _ _ _ _ hy↦⟨(by simpa using! H · 0 hy rfl),fun _ hx↦by
    simpa using congr($(H 1 _ hy hx) - ($(H 1 0 hy rfl) + $(H 1 _ (comp_zero _) hx)))⟩⟩)⟩)
lemma IsInfinitesimal.nsmul_injective_and_eq_zero {g} (hd:SmoothOfRelativeDimension g A.hom) [IsLocalRing B] (a:mk t ⟶ mk s)
  (m:ℕ):(IsUnit (m:C)→ m•y=0→ y=0)∧((m:C)=0→ m•y=0):=by
  have ⟨_,z,_,J⟩:=exists_isLieChart hd s
  obtain ⟨_,_,J⟩:=(J (map_preimage a.left ▸ a.w)).imp_right (@· _ (𝟙 _) t (by simp))
  grind [(by induction m <;> simp [add_smul, @J _ ψ, *] <;> simp_all [IsInfinitesimal] :
    IsInfinitesimal ψ (m•y)∧tangentCoords z (m•y)=(m:C)•tangentCoords z y),IsEtaleChart.eq_zero_of_tangentCoords,IsUnit.smul_eq_zero,zero_smul]
end
end
seal Finset.univ Finset.sum Finset.prod
noncomputable section
open CategoryTheory AlgebraicGeometry MonoidalCategory PointFn
class ValuativeArc O [CommRing.{0} O] extends Algebra O ℂ,IsDomain O,ValuationRing O,IsFractionRing O ℂ where
 genericPt:_ ⟶ Spec ⟨O⟩
 genericPt_eq:genericPt=specMap algebraMap:=by rfl
attribute [instance 100] ValuativeArc.toAlgebra
instance : ValuativeArc ℂ := ⟨𝟙 _,by simp [specMap]⟩
instance (V:ValuationSubring ℂ):ValuativeArc V:=⟨_,rfl⟩
abbrev ComplexPoint (A:Over (Spec ⟨ℂ⟩)) := 𝟙_ _ ⟶ A
open ValuativeArc Over OverMorphism UniversallyClosed CartesianMonoidalCategory
variable {O} [CommRing O] [ValuativeArc O] {A:Over (Spec ⟨O⟩)}
instance : IsSchemeTheoreticallyDominant ‹ValuativeArc O›.genericPt:=genericPt_eq.substr
 (@.of_isDominant _ _ _ ⟨(PrimeSpectrum.denseRange_comap_iff_ker_le_nilRadical _).2 (by simp)⟩ _)
lemma bijective_restrict_genericPt [IsProper A.hom] : (toUnit (Over.mk genericPt) ≫ · : _→ (_ ⟶ A)).Bijective:=⟨fun _ _ e↦ext (ext_of_isDominant_of_isSeparated A.hom (by simp) genericPt congr($e.1) :),(have ⟨⟨l⟩⟩:=(eq_valuativeCriterion.le _ _ _ inferInstance).1 ⟨O,ℂ,_,_,⟨·.w.trans genericPt_eq⟩⟩;⟨homMk _ l.3,ext ((genericPt_eq =≫ _).trans l.2)⟩)⟩
def atGeneric {Z} (s:Z→ (𝟙_ _ ⟶ A)) (z:Z):Spec ⟨ℂ⟩ ⟶ A.left:=(toUnit (.mk genericPt) ≫ s z).left
@[simp] lemma atGeneric_eq {A Z} (s:Z→ ComplexPoint A):atGeneric s=(s · |>.left):=rfl
variable (A) [AddObj A] {X ι P T M} [FinComplexSpace.{0} P] (V) [FinComplexSpace.{0} V] [AddCommGroup M] [Module ℂ M] [Module ℂᵐᵒᵖ M] [IsCentralScalar ℂ M] (L) (φ : P→ (Spec ⟨ℂ⟩ ⟶ X)) (w₀)
def HasGermAt [TopologicalSpace T] (Q:(T→ ℂ)→ _) (φ : T→ _) w₀:=∀ ⦃U f⦄, @IsRegularOn X f U→ LandsIn (φ w₀) U→ (∀ᶠ w in nhds w₀,LandsIn (φ w) U)∧Q (f ⟨ℂ⟩ <| φ ·)
abbrev HolomorphicAt:=HasGermAt (AnalyticAt ℂ · w₀) φ w₀
def IsJet (ℓ : (P→ₗ[ℂ] ℂ)→ₗ[ℂ] M) τ := ∀ U s,LandsIn (φ w₀) U→ LandsIn τ U∧@PointFn.ofSection X U s ⟨TrivSqZeroExt ℂ M⟩ τ = .inl (PointFn.ofSection s _ (φ w₀)) + .inr (ℓ (fderiv ℂ (PointFn.ofSection s _ <| φ ·) w₀))
abbrev IsFirstOrderConst v:=IsJet φ w₀ (.applyₗ v) (specMap (algebraMap ..) ≫ φ w₀)
def IsHolImmersionAt:=HolomorphicAt φ w₀∧∀ v,IsFirstOrderConst φ w₀ v→ v=0
structure Uniformisation where
 expMap:V→+ (_ ⟶ A)
 L:Submodule ℤ V
 [isZLattice:IsFullRankLattice L]
 surjective:(⇑expMap).Surjective
 eq_zero_iff z:z∈L↔expMap z=0
 immersive z:IsHolImmersionAt (atGeneric expMap) z
 universal {W} [FinComplexSpace W] (γ : W→+ _):HolomorphicAt (atGeneric γ) 0→ ∃ F:W→L[ℂ] V,∀ z,expMap (F z) = γ z
attribute [instance] Uniformisation.isZLattice
attribute [simp,grind =] Uniformisation.eq_zero_iff
structure HasThetaCoords (N:LineBundle X ι) B χ (θ : P→ ι→ ℂ) where
 isLinearSystem:N.IsLinearSystem
 isAppellHumbert : @IsAppellHumbert P _ L B χ
 mem_thetaSpace i:(θ · i)∈B.thetaSpace χ
 hasFieldCoords z:N.IsHomogCoords (φ z) (θ z)
open Limits Filter Topology CommRingCat TrivSqZeroExt Spec LineBundle ContinuousLinearMap Fint Matrix
variable {X:_} {Y S} {ι P T:_} {U Q} [FinComplexSpace P] {N:LineBundle X ι} [TopologicalSpace T] {s:X ⟶ S} {φ ψ : _→ (_ ⟶ X)} {w₀:T}
attribute [local simp] IsHomogCoords landsIn_basicOpen algebraMap_eq_inl TrivSqZeroExt.ext_iff fderiv_fun_mul Hom.zero_def LandsIn.comp funext_iff IsJet
class GermClass (Q:_→ _) w₀ where
 comp {ι : Type} [Fintype ι] {p:T→ ι→ ℂ}:(∀ i,Q (p · i))→ ContinuousAt p w₀∧∀ {g f},AnalyticAt ℂ g (p w₀)→ g∘p =ᶠ[𝓝 w₀] f→ Q f
instance : GermClass (ContinuousAt · w₀) w₀:=⟨fun _↦⟨by fun_prop,fun _↦.congr (by fun_prop)⟩⟩
namespace HasGermAt
lemma comp_hom (h:HasGermAt Q φ w₀) (f:X ⟶ Y):HasGermAt Q (φ · ≫ f) w₀:=fun _ _ a↦h (a.pull f)
lemma exists_isHomogCoords (h:HasGermAt Q φ w₀) (hN:N.IsLinearSystem):∃ p:T→ ι→ ℂ,(∀ i,Q (p · i))∧∀ᶠ w in 𝓝 w₀,N.IsHomogCoords (φ w) (p w):=have ⟨i,a⟩:=N.exists_landsIn _
 ⟨_,fun j↦(h (hN.1 i j).1 a).2,(h (isRegularOn_ofSection 0) a).1.mono fun _↦hN.2⟩
variable [hQ:GermClass Q w₀] [Finite ι] {R} {p:T→ ι→ _}
lemma of_affine (hU:IsAffineOpen U) (h:∀ᶠ w in 𝓝 w₀,LandsIn (φ w) U) (k:∀ s,Q (@PointFn.ofSection X U s _ <| φ ·)):HasGermAt Q φ w₀:=fun V f hf hV↦by
  have ⟨H,l,m⟩:=hU.exists_basicOpen_le ⟨_,hV ⟨⟩⟩ (landsIn_iff_mem.1 h.self_of_nhds)
  cases (hf.mono l).exists_ofSection;have ⟨n,G,e⟩ :=
    exists_eq_pow_mul_of_isAffineOpen _ _ hU _ ‹_›
  simp [← (landsIn_iff_mem),h.self_of_nhds] at m
  have c:=hQ.1 (k <| ![G,H] ·)
  refine .imp_right (c.2 (((proj 0).analyticAt _).div (((proj 1).analyticAt _).pow n) (by aesop)))
    (eventually_and.1 ((h.and ((c.1.apply_nhds 1).eventually_ne m)).mono fun w _↦?_))
  have:=congr(PointFn.ofSection $e.symm _ (φ w))
  erw [ofSection_eq,map_mul,map_pow,← ofSection_eq,ofSection_map,ofSection_map,← ofSection_eq] at this <;> simp_all [LandsIn.mono _ l,field]
lemma of_isHomogCoords {s b} (hN : @IsProjEmbedding X (Spec R) ι N s) (hp:∀ i,Q (p · i)) (h:∀ᶠ w in 𝓝 w₀,N.IsHomogCoords (φ w) (p w)) (hb:∀ w, φ w ≫ s=b:=by intro;apply Over.w):HasGermAt Q φ w₀ :=
  h.self_of_nhds.ne_zero.elim fun i a↦have ⟨u,_,s,V⟩:=hN.exists_affine_chart i;have E:=(((hQ.1 hp).1.apply_nhds i).eventually_ne a).and h
  of_affine u (E.mono (by aesop)) (s.forall.2 fun F↦(hQ.1 hp).2 (.aeval_mvPolynomial (proj ·
  |>.analyticAt _ |>.div ((proj i).analyticAt _) a) (F.map (preimage b).1)) (E.mono (by aesop)))
lemma of_jointly_mono {W:Over (Spec R)} [p:IsProper W.hom] {Z : ι→ _} (π : ∀ l,W ⟶ Z l) [e:∀ l,HasProjEmbedding (Z l).hom] (H:∀ {T} {x y:T ⟶ W},(∀ l,x ≫ π l=y ≫ π l)→ x=y) {φ b} (h:∀ l,HasGermAt Q (φ · ≫ (π l).left) w₀) (o:∀ w, φ w ≫ W.hom=b:=by intro;apply Over.w):HasGermAt Q φ w₀:=by choose ν N _ hN using ((hasProjEmbedding_iff _).1 <| e ·);choose p hp k using (h · |>.exists_isHomogCoords (hN _).1);exact of_isHomogCoords (isProjEmbedding_pi π hN H) (fun i↦(hQ.1 (hp · (i _))).2 (g:=(∏ l,· l)) (ContDiffAt.analyticAt (by fun_prop)) .rfl) (.mono (.all k) (by simp_all [landsIn_iInf,Finset.prod_eq_zero_iff])) o
lemma lift {A N} (e : @IsProjEmbedding _ _ ι N A.hom) {φ ψ : _→ ComplexPoint A} (h:HasGermAt Q (φ · |>.left) w₀) (h':HasGermAt Q (ψ · |>.left) w₀):HasGermAt Q (fun w↦(CartesianMonoidalCategory.lift (φ w) (ψ w)).left) w₀:=of_jointly_mono (p:=e.2.rec (by simp;tauto)) ![fst A A,snd A A] (e:=fun _↦⟨e⟩) (by aesop) (by simp [↓← comp_left, *])
end HasGermAt
variable {w₀:P} {V M A:_} [FinComplexSpace V] [AddObj A] (u:Uniformisation (O:=ℂ) A V) [AddCommGroup M] [Module ℂ M] [Module ℂᵐᵒᵖ M] [IsCentralScalar ℂ M] {ℓ τ τ' v₀ b v g'} {g:V→ P}
instance : GermClass (AnalyticAt ℂ · w₀) w₀:=⟨fun h↦⟨(AnalyticAt.pi h).continuousAt,(·.comp (.pi h) |>.congr)⟩⟩
namespace IsJet
variable (h:IsJet (M:=M) φ w₀ ℓ τ)
include h
lemma unique:IsJet φ w₀ ℓ τ'→ τ = τ':=have ⟨U',a⟩:=exists_isAffineOpen_landsIn (φ w₀)
 (by apply point_eq_of_ofSection_eq a.1 <;> simp_all [h U' 0,· U' 0])
lemma comp_hom (p:X ⟶ Y):IsJet (φ · ≫ p) w₀ ℓ (τ ≫ p):=(h _ <| p.app · ·)
lemma congr (e : φ =ᶠ[𝓝 w₀] ψ):IsJet ψ w₀ ℓ τ := (by erw [← (e.fun_comp _).fderiv_eq,← e.eq_of_nhds];apply h · ·)
lemma fst_comp:specMap (fstHom ℂ ℂ M).1 ≫ τ = φ w₀:=have ⟨U',a⟩:=exists_isAffineOpen_landsIn (φ w₀)
 by apply point_eq_of_ofSection_eq a.1 <;> simp_all [isRegularOn_ofSection _ _,h U' 0]
lemma comp_base_eq (e:∀ w, φ w ≫ s=b) : τ ≫ s=specMap (algebraMap ..) ≫ b:=(h.comp_hom s).unique (by simp_all [isRegularOn_ofSection _ _])
end IsJet
lemma HolomorphicAt.comp (h:HolomorphicAt φ (g v₀)) (hg:AnalyticAt ℂ g v₀):HolomorphicAt (φ <| g ·) v₀:=(.imp (hg.continuousAt ·) (·.comp hg)∘@h · · ·)
lemma HolomorphicAt.exists_isJet (h:HolomorphicAt φ w₀) ℓ : ∃ τ,IsJet (M:=M) φ w₀ ℓ τ :=
  have H {U} a s := @h U _ (isRegularOn_ofSection s) (landsIn_iff_mem.2 a)
  have C {f g} (e : f =ᶠ[𝓝 w₀] g):=congr(inl $e.eq_of_nhds+inr (ℓ $e.fderiv_eq.1))
  let j {U} (a:_∈U) : Γ(X,U)→+* _:=by
    use! fun s↦inl (PointFn.ofSection s _ (φ w₀))+inr (ℓ (fderiv ℂ (PointFn.ofSection s _ <| φ ·) w₀)) <;> simp [C ((H a 0).1.mono fun _↦(ofSection_eq · 1 ▸ map_one _)),fderiv_fun_add,(H a _).2.differentiableAt]
  ⟨map (colimit.desc _ ⟨_,by use (ofHom <| j ·.1.2),fun _ V _↦by ext;exact C ((H V.1.2 0).1.mono fun _↦ofSection_map _ _)⟩) ≫ X.fromSpecStalk _,fun _ _ b↦have a :=
      (landsIn_fromSpecStalk (landsIn_iff_mem.1 b));⟨a.comp _,by erw [isRegularOn_ofSection,ofSection_fromSpecStalk,colimit.ι_desc_apply] <;> tauto⟩⟩
lemma isJet_comp_iff (hg:HasFDerivAt (𝕜 := ℂ) g g' v₀) (h:HolomorphicAt φ (g v₀)):IsJet (φ <| g ·) v₀ (.applyₗ v) τ↔IsJet φ (g v₀) (.applyₗ (g' v)) τ := forall₃_congr fun _ _↦(h (isRegularOn_ofSection _) · |>.2.differentiableAt.hasFDerivAt.comp _ hg |>.fderiv ▸ .rfl)
lemma isFirstOrderConst_iff:IsFirstOrderConst φ w₀ v↔∀ U s,LandsIn (φ w₀) U→ fderiv ℂ (@PointFn.ofSection X U s _ <| φ ·) w₀ v=0:=by simp_all [isRegularOn_ofSection _ _]
attribute [local simp ←] map_comp_assoc ofHom_comp
lemma Uniformisation.immersive_of_isPullback {p c} (H:IsPullback p A.hom s c) z:IsHolImmersionAt (atGeneric u.expMap · ≫ p) z :=
 (u.immersive z).imp (·.comp_hom p) fun i v k↦have ⟨_,h⟩:=(u.immersive z).1.exists_isJet _
 i v ((H.hom_ext ((h.comp_hom p).unique k :) (by simp [h.comp_base_eq])).subst h)
lemma HolomorphicAt.isFirstOrderConst_of_nsmul {𝒜 : Over X} [AddObj 𝒜] {φ d n} (h : HolomorphicAt φ w₀) (hd : SmoothOfRelativeDimension d 𝒜.hom) (hn : n≠0) (k : IsFirstOrderConst (φ · ≫ (n•𝟙 𝒜).left) w₀ v) : IsFirstOrderConst φ w₀ v:=(h.exists_isJet _).elim fun τ t↦(by simpa using! (congr($(sub_eq_zero.1 ((IsInfinitesimal.nsmul_injective_and_eq_zero (y:=homMk _ ((t.comp_hom _).unique (by simpa using k.comp_hom 𝒜.hom)) ≫ 𝟙 _ - homMk _ ≫ 𝟙 _) (by erw [IsInfinitesimal,AddGrpObj.comp_sub,sub_eq_zero];ext;exact t.fst_comp.trans (by simp)) hd (𝟙 _) n).1 (by simpa [isUnit_iff_isUnit_fst]) (by
            simp_rw [smul_sub,sub_eq_zero,← comp_nsmul]
            ext;exact (t.comp_hom _).unique k))).1)) : τ = _).subst t
lemma Uniformisation.hasSignature_iff {O g} [CommRing O] [ModuleObj O A] {F:O→ V→L[ℂ] V} (hF:∀ a w,u.expMap (F a w)=a•u.expMap w) {𝒜} [AddObj 𝒜] [ModuleObj O 𝒜] {s U z m p} (J:IsLieChart (ι := Fin g) 𝒜 s U z m) (h : @IsGroupBaseChange S _ s 𝒜 _ O _ _ A _ _ p) (hd:Module.finrank ℂ V=g) {ρ b c}:HasSignature ρ b c m↔∃ Y≠0,(∀ a,F a Y = ρ a•Y)∧∃ ξ : V→ₗ[ℂ] ℂ,∀ w,F b w - ρ c•w = ξ w•Y:=by
  choose τ k using ((u.immersive 0).1.exists_isJet <| .applyₗ ·);let τ v:specOver .. ⟶ A:=homMk _ (by simpa using (k v).comp_base_eq (u.expMap · |>.w))
  have Z:=by simpa [↓map_zero] using h.pullSection_comp 0
  have N v:IsInfinitesimal _ (h.pointEquiv (τ v)) :=
    OverMorphism.ext (((k v).fst_comp =≫ _).trans (by simp [Z]))
  let D:=LinearMap.pi fun j↦(fderiv ℂ (PointFn.ofSection (z j) _ <| atGeneric u.expMap · ≫ p.1) 0).1
  have d v:tangentCoords z (h.pointEquiv (τ v))=inr∘D v:=by simp [isRegularOn_ofSection _ _,tangentCoords, τ,Z,D,(k v).comp_hom _ U,IsGroupBaseChange.pointEquiv,by simpa using (J.2 (map_id _ =≫ s)).1]
  let D:=D.linearEquivOfInjective (.of_ker _ fun v _↦(u.immersive_of_isPullback h.1 0).2 v ((congr($(J.1.eq_zero_of_tangentCoords (J.2 rfl).1 (N v) (by simp [*])).1).trans (by simp [Z])).subst ((k v).comp_hom _))) (by simpa)
  have M a v:D (F a v)=m a *ᵥ D v:=by simpa [d,mulVec_eq_sum,snd_sum,← map_smul,← (by ext;exact ((isJet_comp_iff (by fun_prop) (u.immersive _).1).2 ((F a).map_zero ▸ k _)).unique (by simpa [hF,← comp_left] using (k v).comp_hom (τ := (τ v).1) (a•𝟙 A).1) :
    τ (F a v)=a•τ v)] using! congr(snd∘$(((J.2 rfl).2 (N v)).1 a))
  simp [HasSignature,↓reindex_equiv D.symm,← D.apply_eq_iff_eq,M,ext_iff_mulVec,reindex_equiv (D.symm.dualMap ≪≫ₗ (dotProductEquiv ..).symm).symm,vecMulVec_mulVec]

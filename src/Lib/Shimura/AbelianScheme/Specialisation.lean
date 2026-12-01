import Lib.Shimura.Uniformisation.HolomorphicFamily -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
section
open CategoryTheory AlgebraicGeometry IsLocalRing PointFn Algebra Spec Limits Set Over LineBundle equalizer
variable {P} [FinComplexSpace P] {U:Set P} {X R} (s:X ⟶ Spec R) [Countable R] [LocallyOfFiniteType s]
include s
lemma countable_sections {W} (h:IsAffineOpen W):Countable Γ(X,W):=(HasRingHomProperty.Spec_iff.1 (map_preimage (h.fromSpec ≫ s) ▸ locallyOfFiniteType_comp ..) |> (@FiniteType.iff_quotient_mvPolynomial _ _ _ _ (_)).1).choose_spec.choose_spec.comp AddMonoidAlgebra.coeffEquiv.3.surjective |>.countable
lemma exists_countable_residue_point {K} [Field K] t:∃ᵉ (z) (φ : X.residueField z→+* K),specMap φ ≫ X.fromSpecResidueField z=t∧Countable (X.residueField z):=⟨_,_,(X.SpecToEquivOfField _).3 t,(exists_isAffineOpen_landsIn t).elim fun _ ⟨W,h⟩↦have:=countable_sections s W;(residue_surjective.comp (W.isLocalization_stalk (id ⟨_,h ⟨⟩⟩)).mk'_surjective).countable⟩
lemma exists_generic_member {φ : P→ (_ ⟶ X)} (u:IsOpen U) (n:IsConnected U) (h:∀ b∈U,HolomorphicAt φ b):∃ b∈U,∀ c∈U, φ b (closedPoint ℂ) ⤳ φ c (closedPoint ℂ):=have ⟨c,m⟩:=n.1
 have K {V} hV c (hc:c∈closure V∩U):∃ b∈V,_:=have ⟨W,hW,h0⟩:=exists_isAffineOpen_landsIn _
  have:=countable_sections s hW
  have ⟨N,⟨o,m,k⟩,H⟩:=(LocallyConnectedSpace.open_connected_basis c).mem_iff.1 ((u.eventually_mem hc.2).and (h _ hc.2 (isRegularOn_ofSection 0) h0).1)
  have A f:AnalyticOnNhd .. := fun _ w↦((H w).elim (h _ · (isRegularOn_ofSection f))).2;((dense_of_mem_residual (eventually_countable_forall.2 fun f↦closure_residualEq ((A f).continuousOn.isOpen_inter_preimage o isOpen_ne).isLocallyClosed)).exists_mem_open (o.inter hV) (by grind [mem_closure_iff])).imp fun b ⟨D,hb,v⟩↦⟨v,interior_maximal (fun e he↦specializes_iff_forall_open.2 fun O p a↦(hW.exists_basicOpen_le (V:=⟨O,p⟩) ⟨_,a⟩ ((H he).2 ⟨⟩)).elim fun f ⟨l,a⟩↦l ((landsIn_basicOpen (H hb).2 f).2 ((D f).mp (o.inter_closure ⟨hb,(Filter.not_eventually.1 (((A f).eqOn_zero_of_preconnected_of_eventuallyEq_zero k.2 hb · he).mt ((landsIn_basicOpen (H he).2 f).1 (landsIn_iff_mem.2 a)).ne_zero)).mem_closure⟩)).2.isUnit ⟨⟩)) o m⟩
 (K u c ⟨subset_closure m,m⟩).imp fun _ ⟨v,e⟩↦⟨v,(n.2.subset_of_closure_inter_subset isOpen_interior ⟨c,m,e⟩ (K isOpen_interior · · |>.elim fun d ⟨v,e⟩↦interior_mono (fun _↦Specializes.trans (interior_subset v)) e)).trans interior_subset⟩
omit s
variable {Z ι} {X Y S:Scheme} {ξ : Z→ (_ ⟶ X)} {η : Z→ (Spec _ ⟶ S)} [Finite ι] {v:Z→ ι→ ℂ}
lemma IsDenseFamily.surjective (h : IsDenseFamily ξ) f [@UniversallyClosed Y X f] (y : Z→ _) (H : ∀ z,y z ≫ f = ξ z) : Surjective f:=⟨isClosed_property h f.isClosedMap.isClosed_range (⟨_,congr($(H ·) _)⟩)⟩
namespace IsSeparatingFamily
lemma pointFn_ext (hξ : IsSeparatingFamily ξ) {U f g} (hf:IsRegularOn f U) (hg:IsRegularOn g U) (h:∀ z,LandsIn (ξ z) U→ f _ (ξ z)=g _ (ξ z)) A t:LandsIn t U→ f A t=g A t :=
 by_contra fun _↦have ⟨_,x⟩:=hξ.2.exists_mem_open (X.basicOpen (hf.exists_ofSection.choose - hg.exists_ofSection.choose)).2 (by simp [nonempty_iff_ne_empty,hξ.1];grind)
 by grind [landsIn_iff_mem.2 x,landsIn_basicOpen,ofSection_eq,LandsIn.mono,X.basicOpen_le,isUnit_iff_ne_zero]
variable {X G:Over S} {e:∀ z,mk (η z) ⟶ X} (he:IsSeparatingFamily (e · |>.left)) {p:∀ z,mk (η z) ⟶ G}
include he
lemma hom_ext [IsSeparated G.hom] {f g:X ⟶ G} (h:∀ z,e z ≫ f=e z ≫ g):f=g:=have:=he.1
 have:=he.2.surjective _ _ (congr($(lift_ι _ <| h ·).1));by ext;exact ext_of_isDominant_of_isSeparated G.hom (by simp) _ congr($(condition f g).1)
lemma exists_map_of_coords {W M} (hW:IsLinearSystem W) (hM:IsProjEmbedding M G.hom) (h:∀ z,W.IsHomogCoords (e z).1 (v z)) (k:∀ z,M.IsHomogCoords (p z).1 (v z)):∃ d,(∀ z,e z ≫ d=p z)∧M.pull d.left=W:=by
 obtain ⟨⟨f,b,rfl⟩,⟨_,D⟩,j,_,a,rfl⟩:=hW.exists_hom_projSpace X.hom,he,hM.exists_isClosedImmersion
 have E z:_ ≫ j=_ ≫ f:=isProjEmbedding_projSpace.eq_of_isHomogCoords (by aesop) (k z) (h z)
 obtain ⟨d,rfl⟩ :=
  exists_lift_of_dense_preimage j f (D.mono (forall_mem_range.2 (⟨_,congr($(E ·) _)⟩)))
 exact ⟨homMk d,by simp_all [OverMorphism.ext_iff,← cancel_mono j]⟩
end IsSeparatingFamily
end
open CategoryTheory AlgebraicGeometry MonoidalCategory Scheme Over Limits.pullback Pullback Set
variable {k X} [Field k] [IsAlgClosed k] (s:X ⟶ Spec ⟨k⟩) [l:LocallyOfFiniteType s]
lemma exists_point_mem {S} (hS:IsLocallyClosed S) (h:S.Nonempty):∃ x : 𝟙_ _ ⟶ Over.mk s,x.left (default:Spec _)∈S:=(@nonempty_inter_closedPoints X _ l.jacobsonSpace _ h hS).elim
 fun x ⟨_,h⟩↦⟨homMk _ (pointOfClosedPoint_comp s x h),by simpa [pointOfClosedPoint]⟩
lemma exists_point_over {S} (f:X ⟶ S) [LocallyOfFiniteType f] {t:Spec ⟨k⟩ ⟶ S} (e:t (IsLocalRing.closedPoint k)∈range f):∃ y,y ≫ f=t:=(exists_point_mem (snd ..) isOpen_univ.isLocallyClosed ⟨((range_snd ..).ge e).choose,⟨⟩⟩).elim fun x _↦⟨_ ≫ _,x.w_assoc t ▸ _ ≫= condition⟩
lemma IsDenseFamily.of_fibres {A S κ Z η} (d : @IsDenseFamily κ S η) f [s : @Smooth A S f] {ξ : Z→ _} (h:∀ i y,y ≫ f = η i→ ∃ z, ξ z=y):IsDenseFamily ξ := (d.preimage f.isOpenMap).induction (fun x ⟨i,e⟩↦mem_closure_iff.2 fun U u m↦(exists_point_over (Opens.ι ⟨U,u⟩ ≫ f) (by tauto)).elim
  fun y e↦(h i (y ≫ Opens.ι _) e).elim fun z e↦⟨_,(y _).2,z,congr($e _)⟩) (by simp)
lemma AddObj.of_chart {P Q} [HasRingHomProperty P Q] (_:AddObj (.mk s)) {Y} (i:Y ⟶ X) [IsOpenImmersion i] (v:Nonempty Y) (h:P (i ≫ s)):P s:=(exists_point_mem s i.isLocallyClosed_range (range_nonempty _)).elim fun y e↦
 let t z:=i ≫ (translation (A := .mk s) z).1
 IsZariskiLocalAtSource.of_openCover (.mkOfCovers _ _ t (by simpa using (exists_point_mem s (⨆ z,(t z).opensRange).compl.2.isLocallyClosed).mt (by simpa using (⟨· - y,e.imp (by simp_all [← Hom.comp_apply,← comp_left,t])⟩)))) fun z↦i ≫= (translation z).w ▸ h
lemma AddObj.smoothOfRelativeDimension_of_fibres {S κ g A} [IsAbelianScheme A] {η : κ→ (Spec ⟨ℂ⟩ ⟶ S)} {y:∀ i, .mk (η i) ⟶ A} (d:IsDenseFamily (y · |>.left)) (H:∀ i n,SmoothOfRelativeDimension n (snd A.hom (η i))→ n=g):SmoothOfRelativeDimension g A.hom:=⟨by
 peel Smooth.exists_isStandardSmooth A.hom with x _ u V v m _ h
 obtain ⟨⟨ι, σ,a,b,⟨P⟩⟩,i,_⟩:=h,d.exists_mem_open V.2 ⟨x,m⟩
 use ι, σ,a,b,P,H i _ ((pullbackAddObj _).of_chart _ (snd v.fromSpec _) ((range_snd ..).ge (by
  simpa [← Hom.comp_apply,lift_fst]:lift _ (𝟙 _) (y i).w _∈_)).nonempty
  ((smoothOfRelativeDimension_isStableUnderBaseChange _).1 (.paste_vert (.of_hasPullback ..) (.of_hasPullback ..)) (u.SpecMap_appLE_fromSpec .. ▸ smoothOfRelativeDimension_comp _ 0 (hf:=HasRingHomProperty.Spec_iff.2 (RingHom.locally_of RingHom.isStandardSmoothOfRelativeDimension_respectsIso _ (by use! ι, σ,a,b,P,rfl))) ..)))⟩
open RingHom.FaithfullyFlat Flat
def AllSpecializeTo S (Q:∀ {k} [Field.{0} k],(Spec ⟨k⟩ ⟶ S)→ _):=∀ s,∃ᵉ (k) (_:Field k) (_:IsAlgClosed k) (t),s ⤳ t (IsLocalRing.closedPoint k)∧Q t
instance {Z} s:Flat (fromSpecStalk Z s):=(SpecMap_iff.2 ((isAffineOpen_opensRange _).isLocalization_stalk (id ⟨s,Cover.covers ..⟩)).flat).comp ..
lemma stalkMap_injective_of_flat {X Y} q [@Flat X Y q] y:(⇑(q.stalkMap y)).Injective:=injective (@.of_flat_of_isLocalHom _ _ _ _ (_) _ _ (stalkMap ..) (q.prop _))

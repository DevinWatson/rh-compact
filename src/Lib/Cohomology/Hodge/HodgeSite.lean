import Lib.Cohomology.Etale.RelativeChains -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.General.Geometry.OpenSubfunctors
section
section
open CategoryTheory Subfunctor CartesianMonoidalCategory Fin Comparison LongExactSeq
variable {C} [Category C] {V X:C ⥤ Type 1} (U:Subfunctor V) {A B:Subfunctor V} (h:A≤ B)
abbrev relFreeAb.restrict:relFreeAb (U.preimage A.ι) ⟶ relFreeAb (U.preimage B.ι):=map (homOfLe h) (id le_rfl)
attribute [local simp ←] H.map_comp
attribute [local simp] contravariant exists_fin_succ
lemma relFreeAb.exists_glued_class {r F d} S (hS:InfClosed S) (h:∀ A∈S,∀ n < d,Subsingleton (H (relFreeAb (U.preimage A.ι)) F n)) (W:Fin r→ _) (hW:∀ i,W i∈S) (hd:IsCohomDense F (iSup W ⊔ U)) (x:∀ _,_) (hx:∀ i j, .map F (restrict U inf_le_left) d (x i)=H.map F (restrict U inf_le_right) d (x j)):∃ y,∀ i, .map F (map (W i).ι le_rfl) d y=x i:=have t {A B D:Subfunctor V} (e:A ⊓ B=D):∃ w,ShortComplex.ShortExact ⟨restrict U _,_,w⟩:=(by delta toFunctor homOfLe;aesop:range (homOfLe (e ▸ inf_le_right))=A.preimage B.ι) ▸ shortExact_triple ..;have : (∀ n≤ d,∀ {z},(∀ i,H.map F (restrict U (le_iSup W i)) n z=0)→ z=0)∧∃ y,∀ i, .map F (restrict U (le_iSup ..)) d y=x i:=(by clear hd;induction' r with _ ih;simp;intros;apply (H.subsingleton_of_id_eq_zero (hom_ext nofun) ..).1;obtain ⟨J,I,y,hy⟩:=(ih (W ·.succ ⊓ W 0) (by tauto) 0 (by simp)).1,ih _ (by tauto) _ (hx ·.succ ·.succ);have m:=(by simpa [-contravariant] using (pull_hom_contravariant (t (inf_of_le_left (iSup_comp_le W succ))).2 (t (iSup_min ..)).2 (.id F) ⟨restrict U (iSup_mono (by simp)),restrict U (le_iSup W 0),map (homOfLe (le_iSup ..)) le_rfl,hom_ext,hom_ext⟩));exact have:=excision _ (.of_top_le fun _ x _↦(by simpa using x.2 :).imp (⟨⟨_,·⟩,rfl⟩) (by aesop)) rfl;⟨fun n hn z hz↦m.rotate.eq_zero_of_delta_eq_zero (fun _↦⟨0,sub_eq_zero.1 (by cases n;exacts [rfl,J _ (by lia) fun _↦(h _ (by tauto) _ hn).1 ..])⟩) (this n).1 z (hz 0) (I n hn (by simpa +instances using! hz ·.succ)),(m.exists_preimage (this d).2 (this _).1 _ y (sub_eq_zero.1 (J d .refl (by simpa +instances [← hy] using! hx ·.succ 0)))).imp fun _ ⟨hz,rfl⟩↦cases hz (by simpa +instances using! hy)⟩);by simpa using (excision _ (by simpa) rfl d).2.exists.1 this.2
def relFreeAb.prod W:relFreeAb (U.preimage (fst _ X) ⊔ preimage W (snd ..)) ⟶ abTensor (relFreeAb U) (relFreeAb W):=abCoker.desc (freeAb.prod .. ≫ abTensor.map (π U) _ ≫ (abTensor _).map (π W)) (freeAb.hom_ext fun _ x↦show mk ..⊗ₜ mk .. = 0 by cases x.2 <;> [rw [mk_eq_zero];nth_rw 2 [mk_eq_zero]] <;> aesop)
end
noncomputable section
open CategoryTheory MonoidalCategory CartesianMonoidalCategory Algebra TensorProduct EtaleChart CommAlgCat MvPolynomial Ideal IsLocalization.Away KaehlerDifferential Set Functor Fin Quotient AlgHom FormallyUnramified
variable {k} [CommRing k] {X Y:CommAlg k ⥤ Type 1} {A B R:CommAlg k} {d n} (x:Fin d→ R) (a:EtaleChart d X) (b:EtaleChart n Y) (u:Y ⟶ X) [Mono u]
instance [IsSepFunctor X] [IsSepFunctor Y]:IsSepFunctor (X⊗Y):=⟨fun _ _ _↦⟨_,fun _ _↦by
 erw [Prod.ext_iff,sup_le_iff];repeat erw [(IsSepFunctor.exists_ideal ..).choose_spec]⟩⟩
abbrev CommAlg.toAway (g:A):=ofHom (IsScalarTower.toAlgHom k A (Localization.Away g))
lemma CommAlg.exists_toAway_comp_iff g (φ : A ⟶ B):(∃ χ,toAway g ≫ χ = φ)↔IsUnit (φ g):=⟨fun ⟨χ,e⟩↦e ▸ (algebraMap_isUnit g).map χ.1,(⟨ofHom <| liftAlgHom _ ·,by aesop⟩)⟩
lemma EtaleChart.point_mem_locus:a.point∈a.locus _:=⟨_,X.map_id_apply ..⟩
abbrev polyEval:=(aeval (R:=k) x).1
local instance : Algebra (MvPolynomial (Fin d) k) a.R:=(polyEval a.coordinate).toAlgebra
instance : Smooth k a.R := @.comp k _ _ _ _ _ _ _ _ _ {} a.etale.instSmooth
variable {x} [IsNoetherianRing k]
lemma etale_polyEval_iff [FiniteType k R]:(polyEval x).Etale↔∀ ⦃A B⦄ (π : B ⟶ A),IsSquareZero π→ ∀ ζ (b:_→ B),(∀ i, π (b i) = ζ (x i))→ ∃! s,s ≫ π = ζ∧∀ i,s (x i)=b i:=have E:=aeval_X x;⟨fun v A B π ⟨l,h⟩ ζ b hb↦by
 algebraize [polyEval x,polyEval b,polyEval (π∘b)]
 have e:=FormallySmooth.liftOfSurjective_apply ⟨_,(funext hb ▸ comp_aeval_apply _ ζ.1 :)⟩ ⟨_,comp_aeval_apply _ _⟩ l ⟨2,h⟩
 exact ⟨ofHom (.restrictScalars ..),⟨hom_ext (ext e),(by erw [← E ·,AlgHom.commutes,aeval_X])⟩,fun t ⟨p,q⟩↦congr(ofHom ⟨$(ext' _ ⟨2,h⟩ ⟨_,(funext q ▸ comp_aeval_apply _ _ :)⟩ _ (e · ▸ congr($p _))),_⟩)⟩,fun h↦let:=(polyEval x).toAlgebra;⟨.iff_comp_bijective.2 fun _ _ j I i↦.of_existsUnique _ fun ζ↦by
 algebraize [j.2.comp C]
 exact (h (ofHom (mkₐ ..)) ⟨exists_rep,I.mk_ker ▸ i⟩ (ofHom (.restrictScalars ..)) _ (E · ▸ (ζ.2 _).symm)).elim fun s ⟨c,_⟩ H↦⟨⟨_,AlgHom.congr_fun (by aesop : s.1.comp (aeval x)=algHom ..)⟩,congr(⟨$c.1,_⟩),fun t _↦congr(⟨$(H (ofHom (.restrictScalars ..)) ⟨by
  bound,(E · ▸ t.2 _)⟩).1,_⟩)⟩, .of_finiteType.1 (.of_restrictScalars_finiteType k ..)⟩⟩
namespace EtaleChart
lemma lift_unique {π : B ⟶ A} (h:IsSquareZero π) {s t} (e:s ≫ π = t ≫ π) (H:∀ i,s (a.coordinate i)=t (a.coordinate i)):s=t:=(etale_polyEval_iff.1 a.etale _ h _ _ (by simp)).unique ⟨e,H⟩ (by simp)
def restrict [FiniteType k R] {φ y} (e:X.map φ a.point=y) i h:=mk R y (φ∘_) (etale_polyEval_iff.2 fun _ _ _ S _ _ l↦have ⟨s,hs,H⟩:=etale_polyEval_iff.1 a.etale _ S (_ ≫ _) _ l;by obtain ⟨⟨⟩,⟨t⟩,ht⟩:=e,h.mem_of_isSquareZero _ S _ ⟨_,e ▸ X.map_comp_apply .. ▸ hs.1 ▸ map_comp_apply ..⟩;cases a.eq_comp_of_map_point_eq _ ht.symm;use t;simp_rw [← (i _).eq_iff,← map_comp_apply,(injective ..).eq_iff];bound) i h
lemma isOpenSub_of_le_locus {V} (h:V≤ a.locus) (o:IsOpenSub (V.preimage a.locus.ι)):IsOpenSub V:=le_antisymm (a:=fieldLocus V.1) (o.fieldLocus_le · (a:=⟨·,a.isOpenSub.fieldLocus_le _ (by tauto)⟩) ·) (V.rec (by tauto)) ▸ isOpenSub_fieldLocus fun A x↦⟨span {f | ∀ B ψ,IsUnit (ψ f)→ X.map ψ x∈V B},fun _ φ k↦let:=k.toField;by simpa [span_le,not_subset] using ⟨fun e↦have ⟨f,H,E⟩:=a.isOpenSub.exists_basicOpen φ x k (h _ e);((A.exists_toAway_comp_iff ..).2 H.isUnit).rec fun | χ,rfl => (o.exists_basicOpen χ ⟨_,E _ (A.toAway f) (algebraMap_isUnit _)⟩ k (by aesop) |>.imp' ((f * ·.1)∘sec f) (by simp [← A.exists_toAway_comp_iff f,← sec_spec];aesop)),by aesop⟩⟩
def away g:=a.restrict (φ := CommAlg.toAway g) rfl (fun _ _ _ e↦by ext;congrm $(a.eq_comp_of_map_point_eq _ ((map_comp_apply ..).trans e)) _) (a.isOpenSub_of_le_locus (fun | _,_,⟨_,rfl⟩ => a.locus.2 _ ⟨_,rfl⟩) fun | _,⟨_,_,rfl⟩ => ⟨span {_},fun _ φ↦ULift.exists.trans (by simpa [← (injective ..).eq_iff] using! CommAlg.exists_toAway_comp_iff g (_ ≫ φ))⟩)
lemma mem_locus_away g φ : X.map φ a.point∈(a.away g).locus B↔IsUnit (φ g):=by simp [← CommAlg.exists_toAway_comp_iff,← (injective ..).eq_iff];bound
end EtaleChart
lemma IsOpenSub.exists_chart_le {U x} (o:IsOpenSub U) (l:IsField A) [IsChartCovered d X] (m:x∈U A):∃ a:EtaleChart d X,x∈a.locus A∧a.point∈U _:=(IsChartCovered.exists_chart _ l x).rec fun _ ⟨_,e⟩↦(o.exists_basicOpen _ _ l (e ▸ m)).imp' _ fun f ⟨h,H⟩↦⟨e ▸ (mem_locus_away ..).2 ((l.3 h).rec .of_mul_eq_one),H _ (CommAlg.toAway f) (algebraMap_isUnit f)⟩
abbrev tensorInl:A ⟶ of k (A⊗[k] B):=ofHom includeLeft
abbrev tensorInr:B ⟶ of k (A⊗[k] B):=ofHom includeRight
omit [IsNoetherianRing k] in lemma existsUnique_tensor_desc (φ : A ⟶ R) (ψ : B ⟶ R):∃! χ,tensorInl ≫ χ = φ∧tensorInr ≫ χ = ψ := ⟨ofHom (productMap φ.1 ψ.1),by aesop⟩
omit [IsNoetherianRing k] in lemma range_pointMap_prod : .range (pointMap (X.map tensorInl a.point,Y.map tensorInr b.point))=a.locus.preimage (fst ..) ⊓ b.locus.preimage (snd ..):=le_antisymm (fun | _,_,⟨_,rfl⟩ => ⟨a.locus.2 _ ⟨_,rfl⟩,b.locus.2 _ ⟨_,rfl⟩⟩) (by rintro _ ⟨⟩ ⟨⟨⟨⟩,⟨⟩⟩,⟨⟩,⟨⟩⟩;exact (existsUnique_tensor_desc ‹_› ‹_›).imp' .up (by aesop))
def EtaleChart.prod:=mk _ _ (append (a.coordinate ·⊗ₜ 1) (1⊗ₜ b.coordinate ·)) (have:=Smooth.comp k a.R (a.R⊗[k] b.R);etale_polyEval_iff.2 fun _ _ π e ζ _ h↦by
 simp_all [forall_fin_add]
 obtain ⟨⟨s,_⟩,t,_⟩:=etale_polyEval_iff.1 a.etale π e (tensorInl ≫ ζ) _ h.1,etale_polyEval_iff.1 b.etale π e (tensorInr ≫ ζ) _ h.2
 obtain ⟨χ,⟨⟨⟩,⟨⟩⟩,_⟩:=existsUnique_tensor_desc s t
 use χ,⟨(existsUnique_tensor_desc ..).unique ?_ ⟨rfl,rfl⟩, ?_⟩ <;> bound) (fun _ _ _ e↦(existsUnique_tensor_desc ..).unique (by simpa [← (injective ..).eq_iff] using! Prod.mk.inj e) ⟨rfl,rfl⟩) (range_pointMap_prod a _ ▸ (a.isOpenSub.preimage _).inf (b.isOpenSub.preimage _))
instance HasAtlas.isChartCovered [h:HasAtlas d X]:IsChartCovered d X:=⟨by choose _ _ _ _ using h.2;tauto⟩
instance IsChartCovered.prod [IsChartCovered d X] [IsChartCovered n Y]:IsChartCovered (d+n) (X⊗Y):=⟨fun _ k _↦⟨.prod ..,(range_pointMap_prod ..).ge _ ⟨(exists_chart _ k _).choose_spec,(exists_chart _ k _).choose_spec⟩⟩⟩
namespace EtaleChart
lemma exists_locus_eq_inf [IsSepFunctor X] (b : EtaleChart n X) : ∃ c : EtaleChart n X,c.locus=a.locus ⊓ b.locus:=(IsSepFunctor.exists_ideal (a.prod b).R ..).rec fun J h↦have e {B} χ := ((X⊗X).map_comp_apply ..).trans (congr((X⊗X).map (Y:=B) χ ($((h _ (ofHom (mkₐ k J))).2 mk_ker.ge),_)))
 suffices _=_ from ⟨b.restrict (map_comp_apply ..) (fun _ _ _ H↦hom_ext (algHom_ext _ congr($(injective _ _ ((e _).trans ((Prod.ext H H).trans (e _).symm))).1))) (this.symm.subst (a.isOpenSub.inf b.isOpenSub)),this⟩
 by ext B x;exact .trans ⟨(·.choose_spec ▸ ⟨_,e _⟩),fun ⟨_,H⟩↦⟨⟨ofHom (liftₐ J _ ((h ..).1 (H ▸ mem_diagonal x)))⟩,X.map_comp_apply .. ▸ congr($H.2)⟩⟩ congr((x,x)∈$(range_pointMap_prod ..).1 _)
omit [IsNoetherianRing k] in lemma nonempty_basis_kaehler:Nonempty (Module.Basis (Fin d) a.R Ω[a.R⁄k]):=have:=a.etale.1;⟨(isBaseChange_of_formallyEtale ..).basis (mvPolynomialBasis ..)⟩
lemma exists_eq_iff_coordinate_eq:∃ e,∀ C (χ : a.R⊗a.R ⟶ C),X.map χ (a.prod a).point.1=X.map χ (a.prod a).point.2↔IsUnit (χ e)∧∀ i, χ (a.coordinate i⊗ₜ 1 - 1⊗ₜ a.coordinate i)=0:=have:=a.etale.toAlgebra;(elem (MvPolynomial (Fin d) k) _).exists_finset.rec fun T e↦⟨∑ j∈T,j.1⊗ₜ j.2,fun C χ↦by
 have ⟨⟨⟨p,q⟩,_⟩,h⟩:=liftEquiv.surjective χ.hom
 algebraize [polyEval (p∘a.coordinate)];simp [← h,prod,← map_comp_apply, -Functor.map_comp,(injective ..).eq_iff,CommAlgCat.hom_ext_iff]
 use (· ▸ by simpa [lmul_elem] using congr(IsUnit (p (lmul' _ $e)))),fun ⟨u,E⟩↦
  ext fun s↦u.mul_right_cancel (by simpa [e] using (congr(productMap ⟨_,comp_aeval_apply
  _ _⟩ ⟨_,(funext E ▸ comp_aeval_apply _ q :)⟩ $(one_tmul_mul_elem s))).symm)⟩
omit [IsNoetherianRing k] in lemma locus_comap {y} (h:u _ y=a.point) : .range (pointMap y)=a.locus.preimage u:=by ext;simp [← h,(injective_of_mono _).eq_iff,← pointMap_comp]
def comap y h:=mk _ y _ a.etale (fun _ _ _ e↦a.injective _ (by
 simpa [h] using congr(u _ $e))) (a.locus_comap u h ▸ a.isOpenSub.preimage _)
end EtaleChart
lemma IsChartCovered.comap [h:IsChartCovered d X] (o:IsOpenSub (.range u)):IsChartCovered d Y:=⟨fun _↦(o.exists_chart_le · ⟨·,rfl⟩ |>.rec fun a ⟨m,_,h⟩↦⟨a.comap _ _ h,(locus_comap _ u h).ge _ m⟩)⟩
def IsCharting (V:Subfunctor X):=IsLocallyEverything (forget₂ ..) V∧∀ P,IsClosedClass P→ (∀ {d} (b:EtaleChart d X),(∀ j,IsUnit (b.coordinate j))→ P (freeAb (reprBy b.R)))→ P (freeAb V.toFunctor)
lemma HasAtlas.exists_isCharting:HasAtlas d X→ ∃ V, @IsCharting k _ X V:=fun ⟨_,a,ha⟩↦let x i j:=(a i.1).coordinate j+ite (j∈i.2) 1 0
 let u i:=away {a _ with coordinate:=x i,etale:=etale_polyEval_iff.2 fun _ _ π h _ _ _↦by simpa [x,eq_sub_iff_add_eq] using (etale_polyEval_iff.1 (EtaleChart.etale _) π h _ (_ - _) (by aesop))} (∏ j,x i j)
 ⟨_,isLocallyEverything_of_open_cover (Θ := 𝟭 _) (ha · · · |>.rec fun i ⟨⟨φ⟩,l⟩↦⟨_,isOpenSub _,l ▸ (mem_locus_away ..).2 (by simp;let:=IsField.toField ‹_›;aesop),le_iSup (locus∘u) (i, φ.hom∘(a i).coordinate ⁻¹' {0})⟩),fun _ p h↦p.freeAb_iSup (locus '' {b | ∃ i,b.locus≤ (u i).locus}) (fun | _,⟨b,⟨_,e⟩,rfl⟩ => ((e _ b.point_mem_locus).rec fun ⟨φ⟩ l↦⟨(p.iff_of_isIso (freeAb.map (Subfunctor.toRange _))).1 (h (EtaleChart.restrict _ l b.injective b.isOpenSub) (by simpa using! (CommAlg.exists_toAway_comp_iff ..).1 ⟨φ,rfl⟩)),fun _ ⟨c,_⟩↦by grind [b.exists_locus_eq_inf c,inf_le_left]⟩)) (⟨_,⟨·,le_rfl⟩,rfl⟩)⟩
end
end
open Function Pi AddCommGrpCat CategoryTheory ExteriorAlgebra IsLocalization LinearMap TotalH Limits
  ShortComplex
set_option backward.isDefEq.respectTransparency false
variable {C} [Category C] {F G : AbFunctor C} {T T' M M' : Type} [CommRing T] [CommRing T']
  [AddCommGroup M] [AddCommGroup M'] [Module T M] [Module T' M'] {a : T →+* T'} (m : M →ₛₗ[a] M')
lemma TotalH.extClass_sign_comm {Ψ Ξ Φ : _ ⥤ AbFunctor C} [IsExactFunctor Φ] [IsExactFunctor Ψ]
  [Ξ.Additive] {i : Ψ ⟶ Ξ} {p : Ξ ⟶ Φ} {w : ∀ _, _}
  (h : ∀ K, ShortExact ⟨i K, p K, w K⟩) {a} x : comp (map Φ (.of _ a x)) (h G).extClass.toTotalH =
  (-1) ^ a • comp (h F).extClass.toTotalH (map Ψ x.toTotalH) := by
  induction' x with _ f T t
  simp [comp_of, (h _).extClass_naturality (h _) ⟨_, _, _, i.2 f, p.2 f⟩]
  convert comp_assoc_of_eq ‹_› (-map Ψ t.extClass.toTotalH) using 1 <;> simp [← comp_of, map_comp,
    pow_add, comp_assoc]
  rcases (h · |>.2), (h · |>.3), t.2, t.3
  have N {S A B} (h : ShortExact S) α [@Mono (AbFunctor C) _ A B α] a {b} w := have := h.3
    (h.1.desc' _ (by simp [← reassoc_of% w])).imp fun c e ↦
            Exists.intro e (h.extClass_naturality ⟨exact_cokernel α⟩ ⟨a, b, c, w, e.symm⟩)
  obtain ⟨⟨u, hu, _⟩, v, hv, _⟩ := N (h _) (_ ≫ _) (𝟙 _) (i.2 T.f), N (t.map Ψ)
    (Ψ.map _ ≫ i _) (𝟙 _) rfl
  obtain ⟨⟨c, _, _⟩, b, hb⟩ := N (h _) (pushout.inl ..) v pushout.condition,
    (h _).1.desc' (cokernel.π _ ≫ pushout.inl v _ -
    Ξ.map T.g ≫ pushout.inr _ (i _)) (by simp [← reassoc_of% hv, pushout.condition])
  simp_all [comp_of, ← Abelian.Ext.comp_assoc_of_second_deg_zero, (t.map Φ).extClass_naturality
    ⟨exact_cokernel _⟩ (by use u, b, -c <;> simp [← cancel_epi (p _), ← p.naturality_assoc,
    *, reassoc_of% hu, ← Ξ.map_comp_assoc, reassoc_of% hb])]
lemma abTensor_shortExact {G' : AbFunctor C} [HasFlatValues G] {E f g w} (hS :
  ShortExact (@mk _ _ _ G' E G f g w)) K : ShortExact ⟨abTensor.flip.map f K, abTensor.flip.map g K,
  zero (ShortComplex.map ⟨f, g, w⟩ _)⟩ := have := HasFlatValues.flat
  by apply (shortExact_of_app ..).2 <;> intro c <;> have r := hS.map_of_exact ((evaluation ..)
    c) <;> apply_rules [lTensor_exact, r.ab_surjective_g, lTensor_surjective, r.ab_injective_f,
                  (g c).hom.toIntLinearMap.lTensor_injective_of_exact_of_flat,
    LongExactSeq.exact_of_shortComplex_exact r.1]
def Gm : AbFunctor CommRingCat :=
  liftCoeff (forget₂ .. ⋙ CommMonCat.units ⋙ CommGrpCat.toAddCommGrp)
lemma Gm.ext {A} {u v : Gm A} : u = v ↔ u.1.1 = v.1.1 := ULift.ext_iff.trans Units.ext_iff
structure Cocycle (F G : AbFunctor C) where
  component {c d} : (c ⟶ d) → (F c ⟶ _)
  cocycle_comp {c d e} f g : component (f ≫ g) =
    @component c d f ≫ G.map g + F.map f ≫ @component d e g
@[local simp] def Cocycle.extension (D : Cocycle F G) : ShortComplex (AbFunctor C) := .mk (X₂ :=
  ⟨_, fun f ↦ ofHom (((G.map f).hom.coprod (D.component f).hom).prod
  ((F.map f).hom.comp (.snd ..))), by have := (D.cocycle_comp (𝟙 _) <| 𝟙 ·); aesop, by
  aesop (add simp [cocycle_comp, add_assoc])⟩) {app _ := ofHom (.inl ..)} {app _ := ofHom (.snd ..)}
lemma Cocycle.shortExact_extension (D : Cocycle F G) :
  D.extension.ShortExact := by apply (shortExact_of_app ..).2 <;> aesop_cat
noncomputable abbrev Cocycle.cohomClass (D : Cocycle F G) : TotalH F G :=
  Abelian.Ext.toTotalH D.shortExact_extension.extClass
lemma Cocycle.cohomClass_comp_eq_extClass (D : Cocycle F G) {S} (hS : ShortExact S) (α :
  F ⟶ S.X₃) β (σ : ∀ _, _) (h : ∀ c, σ c ≫ S.g c = α c) (h' : ∀ c d f, σ c ≫ S.X₂.map f =
  D.component f ≫ β d ≫ S.f d + F.map f ≫ σ d) : D.cohomClass.comp (.homClass β) = pullbackAlong α
  hS.extClass.toTotalH := by simp [comp_of, D.shortExact_extension.extClass_naturality hS (by use β,
  ⟨fun c ↦ ofHom (((β ≫ S.f) c).hom.coprod (σ c).hom),
  ?_⟩, α <;> intros <;> ext <;> simp [add_assoc, ← h, elementwise_of% h', ← S.f.comp_app_apply])]
variable {F' G' : AbFunctor C} (D : Cocycle F G) (D' : Cocycle F' G') {k : Type} [CommRing k]
lemma Cocycle.cohomClass_naturality α β (h : ∀ c d f, α c ≫ D'.component f = D.component f ≫ β d) :
  D.cohomClass.comp (.homClass β) = pullbackAlong α D'.cohomClass :=
  D.cohomClass_comp_eq_extClass D'.shortExact_extension _ _ (α · ≫ ofHom (.inr ..)) (by tauto)
  (by simp_all [AddCommGrpCat.ext_iff])
lemma Cocycle.map_cohomClass_restrict {φ : C ⥤ C} : D.cohomClass.map (restrictAlong φ) = cohomClass
  ⟨(by exact D.component <| φ.map ·), by simp [cocycle_comp]⟩ := map_extClass D.shortExact_extension
def exteriorMap := letI := Algebra.compHom (ExteriorAlgebra T' M') a
       (ExteriorAlgebra.lift T ⟨⟨_, (ι _ ∘ₛₗ m).2⟩, by simp⟩).1
@[simp] lemma exteriorMap_iota x : exteriorMap m (ι T x) = ι _ (m x) := @lift_ι_apply ..
@[simp] lemma exteriorMap_smul r x : exteriorMap m (r • x) =
  a r • exteriorMap m x := by simp [exteriorMap]; rfl
attribute [local simp] Algebra.algebraMap_eq_smul_one ιMulti_apply Finsupp.single_apply
  Set.powersetCard.ofFinEmbEquiv map_list_prod
lemma exteriorMap_iotaMulti {d} v : exteriorMap m (ιMulti _ d v) =
  ιMulti _ d (m ∘ v) := by simp [comp_def]
instance : Category (HodgeTest k) where
  Hom X Y := Σ a : X.baseAlg ⟶ _,
    (_ → X.baseAlg) →ₛₗ[(a.hom : X.baseAlg →+* Y.baseAlg)] Y.Index → Y.baseAlg
  id _ := ⟨𝟙 _, .id⟩
  comp f g := ⟨f.1 ≫ g.1, g.2.1.comp f.2.1, by simp⟩
variable (ι : Type) [Fintype ι] {k' : Type} [CommRing k']
abbrev HodgeTest.withIndex [LinearOrder ι] : CommAlg k ⥤ HodgeTest k := .mk (⟨·, ι⟩) fun a ↦
  ⟨a, ⟨(a ∘ ·), by simp⟩, by aesop⟩
variable (a) {ι} (v : ι → M') {C : Type _} [Category C] {A B : CommAlg k} (f : A ⟶ B)
def semilinearOfBasis : (ι → T) →ₛₗ[a] M' := ∑ i,
  .toSpanSingleton _ _ (v i) ∘ₛₗ a.toSemilinearMap ∘ₛₗ .proj i
@[simp] lemma semilinearOfBasis_single i : semilinearOfBasis a v (Pi.single i 1) =
  v i := by simp [semilinearOfBasis]
def HodgeTest.sqZeroExt : HodgeTest k ⥤ CommAlg k :=
  .mk (.of k <| TrivSqZeroExt _ <| _ → ·.baseAlg) fun f ↦ CommAlgCat.ofHom (by
  refine' { toFun x := (f.1 x.fst, f.2 x.snd), .. } <;> simp [TrivSqZeroExt.ext_iff])
def exteriorAlg : HodgeTest k ⥤ AlgCat
  k := by refine' ⟨fun X ↦ .of k (ExteriorAlgebra X.baseAlg (X.Index → X.baseAlg)), fun f ↦
  AlgCat.ofHom (.mk' (exteriorMap f.2) (by simpa using exteriorMap_smul f.2 <| · • 1)), _, _⟩ <;>
  intros <;> ext <;> induction ‹_› using induction <;> aesop
abbrev hodgeCoeff := moduleCoeff (@exteriorAlg k _ ⋙ forget₂ _ (ModuleCat k))
def CategoryTheory.Functor.mulPairing (Φ : C ⥤ AlgCat k) : let F := moduleCoeff (Φ ⋙ forget₂ _
    (ModuleCat k)); abTensor F F ⟶ F := ⟨fun c ↦ ofHom (mul' ℤ (ULift (Φ c))).toAddMonoidHom,
  fun _ _ f ↦ addCommGrp_tensor_hom_ext fun _ _ ↦ congrArg _ (map_mul (Φ.map f).1 ..).symm⟩
noncomputable abbrev HodgeTest.formBasis {c : HodgeTest k} :=
  (basisFun c.baseAlg c.Index).ExteriorAlgebra
variable [LinearOrder ι] {P Q : HodgeTest k} {N : AbFunctor (CommAlg k)} {q : ℕ} {N' :
  AbFunctor (CommAlg k)} {q : ℕ} (α : N' ⟶ N) (t : k) {E : Type}
lemma exteriorMap_formBasis (f : P ⟶ Q) (j : _ ↪o _) (h : ∀ i, f.2 (Pi.single i 1) = Pi.single (j i)
  1) s : exteriorMap f.2 (P.formBasis s) = Q.formBasis (s.map j.1) := by simp [basis_apply_ofCard,
  h, comp_def, ← Finset.orderEmbOfFin_unique' (f := (s.orderEmbOfFin _).trans j)]
lemma HodgeTest.repr_withIndex_map x s : formBasis.repr (exteriorMap ((withIndex ι).map f).2 x) s =
  f (formBasis.repr x s) := formBasis.sum_repr x ▸ by simp [-Module.Basis.sum_repr,
  exteriorMap_formBasis ((withIndex _).map f) (.refl _), funext_iff]
abbrev HodgeTest.baseProj C : @sqZeroExt k _ C ⟶ C.baseAlg :=
  CommAlgCat.ofHom (TrivSqZeroExt.fstHom ..)
lemma HodgeTest.hom_ext : ∀ {f g : P ⟶ Q}, f.1 = g.1 → (∀ i, f.2 (Pi.single i 1) =
  g.2 (Pi.single i 1)) → f = g := by rintro ⟨⟩ _ ⟨⟩ _; congrm ⟨_, $((basisFun ..).ext (by simpa))⟩
abbrev HodgeH N q := H (@HodgeTest.sqZeroExt k _ ⋙ N) hodgeCoeff q
noncomputable abbrev HodgeH.map : HodgeH N q →ₗ[k] HodgeH N' q :=
  H.mapₗ _ _ (Functor.whiskerLeft _ α) q
def HodgeTest.scaleModule {C} [Category C] (F : HodgeTest k ⥤ C) : F ⟶ F :=
  Functor.whiskerRight (⟨fun _ ↦ ⟨𝟙 _, t • .id⟩, fun _ _ f ↦ hom_ext rfl fun _ ↦ by simpa using!
  (f.2.2 (t • 1) _).symm⟩ : 𝟭 (HodgeTest k) ⟶ 𝟭 (HodgeTest k)) F
noncomputable abbrev HodgeH.scale : HodgeH N q →+ HodgeH N q :=
  H.map _ (HodgeTest.scaleModule t _) _
lemma HodgeTest.existsUnique_lift_away g (h : (Submonoid.powers g).IsLocalizationMap f) Z φ (u :
  IsUnit (φ.1 g)) :
  ∃! y : _ ⟶ Z, (withIndex ι).map f ≫ y = φ := have s i : f ∘ _ = Pi.single i 1 := by bound
  let := f.1.toAlgebra; have : Away g B := ⟨h⟩
    Injective.existsUnique_of_mem_range (fun _ _ e ↦ hom_ext (CommAlgCat.Hom.ext
      (algHom_ext (.powers g) (by congrm $e.1.1))) (s · ▸ congr($e.2 _))) ⟨⟨CommAlgCat.ofHom
      (Away.liftAlgHom _ u), semilinearOfBasis ..⟩,
      hom_ext (by ext; apply lift_eq) (s · ▸ semilinearOfBasis_single ..)⟩
def HodgeTest.baseComparison [CommRing E] [Algebra E k] : Comparison (@hodgeCoeff E _)
  (@hodgeCoeff k _) := ⟨.mk (⟨_, ·.Index⟩) fun f ↦ ⟨(restrictAlg ..).map f.1, f.2⟩, by apply 𝟙⟩
noncomputable def HodgeH.baseChange [CommRing E] [Algebra E k] {N : AbFunctor (CommAlg E)} :
  HodgeH N q →+ HodgeH (restrictAlg E k ⋙ N) q := HodgeTest.baseComparison.pull
  (Functor.whiskerRight (𝟙 (HodgeTest.sqZeroExt ⋙ restrictAlg E k)) N) q
@[simp] lemma HodgeH.baseChange_map [Algebra k' k] {N N' : AbFunctor (CommAlg k')} (α : N' ⟶ N) (x :
  HodgeH N q) : baseChange (k := k) (map α x) = map (Functor.whiskerLeft _ α) x.baseChange :=
  (Comparison.map_pull_eq_pull_map (by aesop) ..).symm
lemma EtaleChart.exists_univPoint [Field E] {X : CommAlg E ⥤ Type 1} (a : EtaleChart q X) : ∃ u : _
  ⟶ HodgeTest.sqZeroExt ⟨_, Fin q⟩, LeftInverse TrivSqZeroExt.fst u ∧ AllBijective (pointMap (Y := _
  ⋙ reprBy a.R) ⟨u⟩ ·) := have ⟨u, ⟨h, e⟩, _⟩ := etale_polyEval_iff.1 a.etale (HodgeTest.baseProj _)
                            fst_surjective_and_kerIdeal_sq (𝟙 _) (_, Pi.single · 1) (by tauto)
  ⟨u, (congr($h ·)), fun c ↦ bijective_iff_has_inverse.2 ⟨(⟨·.1 ≫ c.baseProj, semilinearOfBasis
    ..⟩), fun f ↦ congrArg _ (HodgeTest.hom_ext (h =≫ _) (by simpa using! congr(f.1.2 $(e ·).2))),
    fun _ ↦ congrArg ULift.up (lift_unique _ (π := c.baseProj) fst_surjective_and_kerIdeal_sq
    (h =≫ _ ≫ c.baseProj) (congr(HodgeTest.sqZeroExt.map _ $(e ·)).trans
    (TrivSqZeroExt.ext rfl (semilinearOfBasis_single ..))))⟩⟩
instance [Field E] [CharZero E] (F) : HasFlatValues (@moduleCoeff E _ C _ F) :=
  ⟨(.trans ℤ E <| ULift <| F ·)⟩

import Lib.GaloisRep.LocalGlobal.LabelCompatibility -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import New.Selmer.LevelPlacesChosen
import New.Exchange.ChainNorms
section
open Matrix Polynomial Finset minpoly
variable {P n} (D:Data P) {s:D.RowIndex→ ℤˣ} (V:Space D.E _ s) [Fintype n]
lemma Data.isEigenform_of_hasHeckePolyAt {M} {f:Gf _ n→M→ ℂ} (h0:f≠0) {Q} (h:∀ w (h:D.IsSplitOffLevel w),HasHeckePolyAt f w h.1 (Q w)):IsEigenform f Q:=⟨h0,(eventually_notMem_star_notMem 1 (image D.chosen ⊤)).mono fun w _ q↦⟨_,h w ⟨isSplit_of_q_prime q,by simp_all⟩⟩⟩
lemma Data.occurringLabels_subsingleton {v:_ ↪ n} {S J χ' κ ν} {L:_→ₗ[ℂ] LevelPlaces.LevelForm S J χ' κ ν} [Nonempty n] (hL:(⇑L).Injective) {p} {F:_→_} (hF:∀ y∈D.eigenPart V p,∀ w (h:D.IsSplitOffLevel w),IsSphericalWith (rightRegular ..) h.1 (F w) (L y).toSmoothForm.1) x {m b} χ ψ (hk:∀ y,HasParahoricType (s:=m) (L y).toSmoothForm.1 (D.isConjApart_chosen.2 x x) v b ψ χ fun g↦(L (D.principalRep V (Pi.mulSingle x g) y)).1.1) (hχ : χ.Injective) (hψ : ψ ^ P.Mω D.s=1) (hM:∀ l, χ l^P.Mω D.s=1):(D.occurringLabels V p x).Subsingleton:=fun _ J _ J'↦by
 choose! t e using fun w (h:_≠w)↦exists_heckeSplit_eq_smul (hw:=h) (π := rightRegular ℂ (Gf _ n) (WeylIndex n κ→ ℂ)) (F w)
 let T:=faithfulChar (ResField (D.chosen x))
 obtain ⟨_:ThePrime 2,_:PadicIso 2,s,G⟩:={},
  ⟨(exists_ringEquiv_extend mk_complex_eq_mk_padicAlgCl (Rat.castHom _) (algebraMap ..)).choose⟩,
  (exists_isTameExponent T (D.chosen x).isPlaceOver_placeOver _).1
 have k {c} (J:c∈D.occurringLabels V p x):=J.2.elim fun y a↦
  have z:=J.1.scaleRoots _ (charName_pow_eq_one hψ) (D.dvd_card_resField_sub_one x).2.1
  have H:=(hk y).hasProductLabel ((AlgForm ..).subtype.domRestrict _∘ₗ L) (fun _ _ h↦hL congr(⟨⟨$h,_⟩,_⟩)) a.2 hχ fun _↦
   z.2.1.not_isRoot_of_natDegree_ne_one (z.1.2.2.1▸D.nat_lt_of_hasLogBound.ne')
  have E:=D.isEigenform_of_hasHeckePolyAt (H.2.2.2.2 <| by simp [·]) (hF y a.1 · · |> fun b↦⟨b.1,_,rfl,e _ _ _ b⟩)
  (⟨z,(sphericalCompat_std x.2 (L y).toSmoothForm.2 E).1,fun {r} h↦(Attached.isLabelledAt (r:=r) (L y).toSmoothForm.2 E h H G.1).2.2 G⟩:_∧_∧_)
 obtain ⟨⟨i,⟨r,h⟩,B⟩,⟨i', -,B'⟩,l⟩:=k J,k J',G.1.valuation_natCast_eq_one_iff.2
  (Nat.not_dvd_of_pos_of_lt two_pos D.nat_lt_of_hasLogBound∘(FinPlace.natCast_mem_iff_dvd _ x.2.2.2).1)
 have e j:=by simpa using congr(ιℓ (T (algebraMap _ _ (charName T $(hM j)).1)))
 refine (scaleRootsEquiv (charName T ψ)).injective (by_contra fun hN↦i.isPrimitiveRoot_prod_roots.1.pow_ne_one_of_pos_of_lt NeZero.out (D.dvd_card_resField_sub_one x).2.2.le_pred (IsFaithfulMulChar.injective (ιℓ.injective ?_)))
 simpa [← det_eq_prod_roots_charpoly,Multiset.nsmul_singleton,roots_multiset_prod,roots_mul,e,Polynomial.map_prod,map_multiset_prod,Multiset.map_bind,prod_eq_zero_iff,roots_prod,aroots,X_ne_C,List.prod_ofFn,i.2.1.ne_zero,← prod_pow,← pow_mul,pow_mul',mul_pow,T,(B h).2 l] using (MonoidHom.mker (powMonoidHom (P.Mω D.s))).multiset_prod_mem _ fun _↦by
  clear * - hN i i' e
  simp_all [eval_multiset_prod,prod_eq_zero_iff,← eq_iff_aeval_eq_zero,IsPrimitiveLabel,IsLabel,scaleRootsEquiv]
  grind [IsFaithfulMulChar]∘imp_and.2 ⟨isRoot_of_isRoot_charpoly ((B h).1.1 l),isRoot_of_isRoot_charpoly ((B' h).1.1 l)⟩∘isRoot_of_mem_roots
end
set_option backward.isDefEq.respectTransparency false
lemma Data.hasParahoricType_chosenGLRep {P} (D:Data P) {n} [Fintype n] {r} [Fintype r] {O:AuxPair D.E r n} {S:Submodule ℂ (_→ WeylIndex n O.κ→ ℂ)} {π : Representation ℂ _ S} {u i v f} (e:∀ k,(π (atSplit v k) u.1).1=rightRegular ℂ _ _ (atSplit v k) f):HasParahoricType f v O.incl (if ·∈Set.range O.incl then 0 else 1) (O.ψ _)⁻¹ (s:=1) 1 fun g↦(O.chosenGLRep π (Pi.mulSingle i g) u).1.1:=by
  use by simp,fun k g a b↦e _ ▸ congr($(O.smul_chosenGLRep_eq u (Sum.rec (Pi.mulSingle i g) 1) (reduceFamily_atSplit (.inl i) k) (Sum.rec (fun j↦?_) (by simp))).1).symm.trans (by
    simp +contextual [Finset.prod_eq_single i, -Matrix.GeneralLinearGroup.val_det_apply];rfl)
  obtain rfl | _:=eq_or_ne j i <;> simp [*];erw [← b,mul_inclMatrix,eq_inclMatrix_mul_iff];aesop
abbrev Data.HasRigidLabels {P} (D:Data P) {s} (V:Space D.E D.RowIndex s):=∀ p x,(D.occurringLabels V p x).Subsingleton
lemma Data.hasRigidLabels_spaceW {P} (D:Data P) (j:D.LiftIndex):D.HasRigidLabels (D.spaceW j):=fun p x↦D.occurringLabels_subsingleton _ (D.auxLift_injective .one) (fun _ h _ a↦D.lifts_auxLift _ h _ a.1 (by simp_all [auxPair,levelPlaces,IsSplitOffLevel];tauto)) x 1 _
  (fun _↦by simpa [auxLift_principalRep] using! D.hasParahoricType_chosenGLRep fun _↦rfl)
  (fun _↦by lia) (by simpa using! D.omega_zpow_mul_pow_eq_one _ rfl) (by simp)
lemma Data.hasRigidLabels_spaceY_zero {P} (D:Data P):D.HasRigidLabels (D.spaceY 0):=fun p x↦by
  refine D.occurringLabels_subsingleton _ (D.iotaAtLevel_injective 1) (D.exists_isSphericalWith_iota p).choose_spec x _ 1 (fun y↦⟨blockNumber_eq_zero _,fun k g h e↦congr($(D.algFormRep_iota _ _ y _ _ (reduceFamily_atSplit (.inl x) k) (Sum.rec ?_ (by simp)) ?_).1).trans (by rw [Finset.prod_eq_single (.inl x)] <;> simp_all [-Finset.prod_mul_distrib,Matrix.toSquareBlock,Matrix.toSquareBlockProp, -Matrix.GeneralLinearGroup.val_det_apply];rfl)⟩) (fun a b h↦by_contra fun e↦((D.omega_zpow_ne_one (a - b)) _).2 x.2.2.1 ?_)
    (by simp) fun _↦D.omega_zpow_mul_pow_eq_one _ (one_pow _)
  iterate 2 exact (by cases eq_or_ne · x <;> aesop)
  simp_all [TameChar.pow,(1:D.MFoldTwist).1.ψ_eq_one x.2.1 nofun,chosen,sub_eq_add_neg,zpow_add]

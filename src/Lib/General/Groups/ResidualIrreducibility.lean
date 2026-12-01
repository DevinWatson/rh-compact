import Lib.General.NumberTheory.QuadFieldSplitting -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.ClassField.Places.SelmerDefs
section
open ENNReal IsDiscreteValuationRing NeZero Real ZMod
variable {p} [ThePrime p] {f ℓ : ℕ} [ThePrime ℓ] {x y:PadicAlgCl ℓ} {c:NNReal}
lemma apply_eq_self_of_mem_inertiaGroup [NeZero f] {g:Gp p} (h : ¬p∣f) (m:g∈inertiaGroup _ (intQpBar p)) ζ : ζ ^ f=1→ g ζ = ζ := by grind [apply_eq_pow_of_isFrob m]
instance [NeZero f]:NeZero (p^f - 1):=by simp [of_pos,Fact.out,ne]
lemma not_dvd_pow_sub_one [NeZero f] : ¬p∣p^f - 1:=by simp [← natCast_eq_zero_iff,pos,ne]
attribute [local simp] ofReal_add_le ofReal_le_ofReal ne logb_mul logb_pow ellVal
lemma ellVal_le_add_iff (hy : ‖y‖≤ 1):ellVal x≤ c+ellVal y↔ℓ ^ (-c.toReal) * ‖y‖≤ ‖x‖ := by simp;split_ifs <;> simp_all [← le_div_iff₀,← le_logb_iff_rpow_le,logb_nonpos,rpow_pos_of_pos,pos,logb_div,ofReal_le_iff_le_toReal,toReal_add,Fact.out]
lemma ellVal_le_iff:ellVal x≤ c↔ℓ ^ (-c.toReal)≤ ‖x‖ := by simpa using ellVal_le_add_iff norm_one.le
lemma dvd_iff_ellVal_le {x y:intQpBar ℓ}:x∣y↔ellVal x.1≤ ellVal y.1:=(Valuation.integer.integers _).dvd_iff_le.trans (by simpa [-ellVal] using! (ellVal_le_add_iff (c:=0) y.2).symm)
lemma ellVal_le_ellVal (h : ‖y‖≤ ‖x‖):ellVal x≤ ellVal y:=by aesop (add simp Fact.out)
lemma ellVal_mul_le:ellVal (x*y)≤ ellVal x+ellVal y:=by aesop (add simp add_comm)
variable {O:CoeffRing ℓ} (x : ↑O) (k:ℕ)
@[simp] private lemma d6:ellVal (y^k)=k*ellVal y:=by simp [← mul_neg];aesop
lemma ellVal_natCast (h:f≠0) : @ellVal ℓ _ f=padicValNat ℓ f:=have:=PadicAlgCl.norm_extends ℓ f
 by simp_all [Padic.norm_eq_zpow_neg_valuation,Fact.out]
@[simp] lemma s11_d7 : @ellVal ℓ _ ℓ = 1:=by simp [norm_p_eq_inv,Fact.out]
namespace CoeffRing
lemma isUnit_iff_norm_eq_one:IsUnit x↔‖x.1‖ = 1:=by simp [isUnit_iff_dvd_one,dvd_iff_norm_le,le_antisymm_iff]
noncomputable def normLength:ℕ∞→+ ℝ≥0∞ := .ENatMap
 ⟨⟨(· * (-logb ℓ ‖(exists_irreducible O).choose.1‖).toNNReal),by simp⟩,by simp [add_mul]⟩
@[simp] lemma normLength_addVal:O.normLength (addVal O x)=ellVal x.1:=by
 have i:=(exists_irreducible O).choose_spec
 obtain rfl | ⟨n,u,rfl⟩:=(eq_or_ne x 0).imp_right (eq_unit_mul_pow_irreducible · i) <;>
  simp_all [← mul_neg,i.ne_zero,(isUnit_iff_norm_eq_one _).1] <;> rfl
@[simp] lemma normLength_natCast_mul g:O.normLength (k*g)=k*O.normLength g:=by simp [← nsmul_eq_mul]
@[gcongr] lemma normLength_mono:Monotone O.normLength:=by simp [Monotone,le_iff_exists_add]
lemma eventually_primitiveRoot [NeZero k]:∀ᶠ O:CoeffRing ℓ in .atTop,∃ ζ : ↑O,IsPrimitiveRoot ζ k:=HasEnoughRootsOfUnity.prim.elim fun _ h↦(eventually_mem (h.isOfFinOrder out).norm_eq_one.le).mono fun _↦(⟨⟨_,·⟩, .coe_submonoidClass_iff.1 h⟩)
noncomputable instance : PadicIntegerRing O ℓ where
 finiteQuotient _:=AddSubgroup.quotient_finite_of_isOpen _ (isOpen_iff.2 ‹_›)
end CoeffRing
end
open Matrix IsLocalRing Fintype Module Submodule Set End
lemma IsLatticeIn.span_eq_top_of_tame_pair {G n} [Group G] [Fintype n] {γ φ q ℓ} [ThePrime ℓ] {O:CoeffRing ℓ} {R} {u:G→* Matrix n n O} {ζ : ↑O} (h:IsLatticeIn R u) (hφ : R γ ^ q=R (φ⁻¹ * γ * φ)) (hq:∀ i < card n,∀ j < card n,i≠j→ ‖ζ.1^q^i - ζ ^ q^j‖ = 1) (hζ : (R γ).1.charpoly.IsRoot ζ) (hγ : R (γ ^ q^card n)=R γ):Submodule.span O (range u) = ⊤∧∃ α : ↑O,u (φ⁻¹^card n) = α•1:=by
 have U {a b} (e:_=R b):=map_injective (by simp) (h.choose_spec a ▸ e ▸ h.choose_spec b)
 let τ := (toLinAlgEquiv'.toRingHom.comp (residue _).mapMatrix).1.comp u
 obtain ⟨I,v,hv⟩:=iterate_injective (Representation.apply_bijective τ φ).1,((hasEigenvalue_iff_isRoot_charpoly (τ γ) _).2 (by erw [charpoly_toLin',charpoly_map];exact .map (.of_map (h.charpoly_eq_map γ ▸ hζ) (by simp)))).exists_hasEigenvector
 have S k:R (γ * φ ^ k)=R (φ ^ k * γ ^ q^k):=by induction k <;> simp_all [pow_succ,pow_mul',← mul_assoc,inv_inv (R φ) ▸ conj_pow]
 have he j : HasEigenvector .. := ⟨by simpa [hv.pow_apply] using (congr(.map $(U (S j)) _ *ᵥ v) : τ _ v = τ _ v),by simp [I,hv.2]⟩
 specialize S (card n)
 refine (fun H↦⟨eq_top_mono (span_mono (by grind)) H,by simpa [eq_comm,smul_one_eq_diagonal] using (centralizer_subset H.ge (Commute.span_left fun _ ⟨_,e⟩↦e ▸ by simpa [commute_iff_eq,← map_mul] using U (by simp_all [← commute_iff_eq,Commute.pow_pow])))⟩) (((stdBasis ..).reindex ((equivFin n).prodCongr (equivFin _))).is_basis_iff_det (v:=u∘Prod.rec (φ ^ ·.1 * γ ^ ·.1)).2 (.of_map _ _ (((residue _).map_det _).substr (.map detMonoidHom (linearIndependent_col_iff_isUnit.1 <| linearIndependent_iff.2 fun c H (a,b)↦congrFun (eq_zero_of_forall_index_sum_mul_pow_eq_zero ?i fun l↦linearIndependent_iff.1 (eigenvectors_linearIndependent' _ _ ?i _ (he ·)) (∑ k,c ⟨·,k⟩*_^k.1) (I l ?_) a) b))))).2
 · exact .of_lt_imp_ne (by simp_all [← sub_ne_zero,← map_pow,← map_sub,O.isUnit_iff_norm_eq_one,ne_of_lt])
 · simpa [sum_prod_type,Finset.sum_smul,mul_smul,(he l).pow_apply,← mul_apply (_^l.1),pow_mul_comm _ l] using congr($(((by ext;simpa [τ] using! congr($H (equivFin _ _,equivFin _ _)) : ∑ p,c p•τ _=0) :)) ((τ φ ^ l.1) v))

import Lib.Adelic.CuspForms.BaseLevel -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import New.Selmer.BlocksAndCocycles
import New.Selmer.LevelPlacesChosen
section
section
noncomputable section
open Module Finset IsAlgClosed Matrix MvPolynomial Real Submodule Algebra.IsAlgebraic
instance localChart (ℓ : ℕ) [ThePrime ℓ] (E) [Field E] [UnramCMField E] (v:placesDividing E ℓ):PadicPlaceEmbedding E (placeOver v.1) ℓ := have loc:=(exists_inducesPlace E _ (exists_comap_intQpBar_eq (v.1.isPlaceOver_placeOver.valuation_natCast_lt_one_iff.2 v.2)).choose_spec).choose_spec
 {isOpen_range:=⟨loc.2.1.2⟩,inducesPlace:=loc, ..}
variable {ℓ : ℕ} [ThePrime ℓ] {n} [Fintype n] {E} [Field E] [UnramCMField E] (v:placesDividing E ℓ) {O:CoeffRing ℓ} (u:Gal(Ω/E)→* Matrix n n O) (O':CoeffRing ℓ) (g:Gp ℓ) {E'} [Field E'] {P} (D:Data P)
def t0:=((IsScalarTower.toAlgHom _ _ ℂ_[ℓ]).comp (g.toAlgHom.restrictScalars _)).comp O'.1.val
def ZfAt:=crysCocycles (actionRep O (n→ ↑O) (u.comp (decompGroup _ (placeOver v.1)).subtype))
def crysRels := ⋃ v,Finsupp.mapDomain Subtype.val '' relationsOn (ZfAt v u)
abbrev s7 {X σ} [Fintype σ] (w:X→ Gal(Ω/E)→* Matrix σ σ O) (M:ℕ):=relLength (obeyingCocycles w u (ℓ ^ M)) (obeying (crysRels u) _)
lemma s23_c6 {a : ↑O}:obeying (crysRels u) (QuotSpan a) = ⨅ v:placesDividing E ℓ,(obeying (relationsOn (ZfAt v u)) _).comap (.funLeft O _ (↑)):=by ext;simp [crysRels,obeying, @forall_comm (_→₀ _)];rfl
def cmSign {E} [Field E] [c:PlaceEmbedding E] σ := ite (σ = c.1 (.mk σ)) 1 (-1:ℤˣ)
def s23_z1 {ℓ} [Fact ℓ.Prime] [PadicIso ℓ] e (g:Gp ℓ) := ιℓ.symm.toRingHom.comp (g⁻¹.toRingHom.comp (α := E') e)
structure IsRowType (r t) (J:_→ Multiset ℤ) where
 rank_mem:r∈Set.Icc 1 D.r
 t_le:t≤ D.t
 low_or_high:∃ j≤ D.m,∀ σ,∀ u∈J σ,
  D.h₂≤ 2*u.natAbs∧u.natAbs≤ D.h₂^2∨|cmSign σ * u+D.w j (.mk σ)|≤ D.t
 card_low_le σ : (J σ).countP (·.natAbs≤ 2*D.h₂^2)*D.k≤ r*D.m
 card_neg_le σ : (J σ).countP (· < 0)+(J (star σ)).countP (· < 0)≤ r
@[irreducible] def lambdaLoss (h b l:ℕ):=padicValNat l ((2*b).factorial*(∏ k∈.Ioc (b - 30*h^3) (b+30*h^3),k)^h^3)
def loss (l:ℕ):NNReal:=10^6*(D.m / D.k*(D.b₁*padicValNat l D.gProd+lambdaLoss D.h₂ D.b₁ l))
lemma s23_w8:(t0 O).Surjective:=(let := ·.toAlgebra;have:=isAlgebraic_iff_top ℤ_[ℓ] O (A:=PadicAlgCl ℓ).1 inferInstance;have:=(faithfulSMul_tower_top ℤ_[ℓ] O ℂ_[ℓ]).to_isTorsionFree;(exists_gp_eq_algHom (lift.restrictScalars (S:=O) _)).imp fun _ h↦AlgHom.ext ((h _).symm.trans <| lift.2 ·))
lemma s23_n5 {A} {h:PadicPlaceEmbedding E A ℓ} c g (x:Unit→ ↑O):tateTwist ℓ E O c g.1•x=cyclotomicGp (h.toGp g)^(-c:ℤ)•x:=by simp [_root_.funext_iff,h.cyclotomicGp_eq_cycChar,tateTwist,cycInv,Units.smul_def,Algebra.smul_def]
lemma IsCompletionGroup.w7 {E Γ} [Field E] [Group Γ] [TopologicalSpace Γ] {e:E→+* PadicAlgCl ℓ} {j : Γ→* Gp ℓ} [PadicIso ℓ] (hj:IsCompletionGroup e j) {g g'}:s23_z1 e g=s23_z1 e g'↔g*g'⁻¹∈j.range:=by simp [s23_z1,g.symm_apply_eq,eq_comm,RingHom.ext_iff,hj.2]
variable {Γ} [Group Γ] [TopologicalSpace Γ] {e:E'→+* PadicAlgCl ℓ} {j : Γ→* Gp ℓ} [PadicIso ℓ]
lemma IsCompletionGroup.p5 (hj:IsCompletionGroup e j):j.range.index = .card (Set.range (s23_z1 e)):=Nat.card_congr ((Quotient.congr (.inv _) (by
 simp [hj.w7,QuotientGroup.leftRel_eq])).trans (Setoid.quotientKerEquivRange _))
lemma s23_f4 (a : _→ ℕ) : ∑ v,∑ σ with ∃ g,s23_z1 ((localChart ℓ E v).e.comp (algebraMap E Ω)) g = σ,a σ≤ ∑ σ,a σ := (sum_biUnion fun _ _ _ _↦(disjoint_filter.2 fun _ _ ⟨_,H⟩ ⟨_,K⟩↦· (by ext;simpa [← ((localChart ℓ E _).inducesPlace.1.1 ▸ FinPlace.isPlaceOver_placeOver _) _,val_comap_lt_one,s23_z1,← smul_coe_Cp] using congr(‖(ιℓ ($(H.trans K.symm) _) : ℂ_[ℓ])‖ < 1)))).ge.trans (by gcongr;simp)
lemma s23_d3 {V W:Type} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W] {A Z} (hZ:span ℂ A=Z) [Module.Finite ℂ Z] (j:V→ₗ[ℂ] W) (η : Fin (finrank ℂ Z)→ Dual ℂ V) {x:_→ V} (hx:∀ b,x b∈Z) {γ} m (h:∀ p∈A,p≠0→ ∃ G:V→ₗ[ℂ] W,(∀ v∈A,∃ l:ℂ,G v=l•j v)∧(∀ l,G p=l•j p→ exp (-γ)≤ ‖ιℓ l*m‖)∧∀ a b,∀ w∈Z,j w=G (x b)→ ‖m * ιℓ (η a w)‖≤ 1) : ‖ιℓ (of fun a b↦η a (x b)).det‖≤ exp (finrank ℂ Z * γ):=by
 subst Z;let ⟨ω,hω,e,i⟩:=exists_fun_fin_finrank_span_eq ℂ A;choose G l hl h using (h _ (hω _) <| i.ne_zero ·);choose l hG using (l · _ <| hω ·);let ⟨d,hd⟩:=exists_val_coeff_le_val_eval NormedField.valuation (∑ p,(ιℓ∘l p) ·•C m*X p);have hd k:=by simpa [coeff_sum,← norm_mul] using NNReal.coe_mono (hd k (.single k 1))
 choose P hP using by simpa [← e,mem_span_range_iff_exists_fun] using hx
 have t : ‖_‖≤ 1:=IsIntMatrix.det_mem (M:=of (ιℓ∘η ·∘ω)*diagonal (fun k↦∑ p, ιℓ (l p k)*(m*d p))*(of P)ᵀ.map ιℓ) fun a b↦by
  convert Subring.sum_mem _ (t:=univ) fun p _↦mul_mem (d p).2 (h p a b (∑ k,P b k•l p k•ω k) (sum_mem (by bound)) (by simp [← hP,hG]));simpa [mul_apply,diagonal,mul_sum,sum_mul] using sum_comm.trans (by ac_rfl)
 grw [det_mul_right_comm,det_mul,det_diagonal,norm_mul,norm_prod,← hd,← hl _ _ (hG ..)] at t;simpa [det_apply',← hP,mul_apply,exp_neg,exp_nat_mul,field,mul_comm (P ..)] using t
end
end
section
noncomputable section
variable {ℓ} [ThePrime ℓ] {P} (D:Data P) [PadicIso ℓ] {n} [Fintype n] (t) (J:(D.E→+* ℂ)→ Multiset ℤ) (ψ : AbsGal D→* PadicAlgCl ℓ) (S) (R:GalRep ℓ D.E n)
structure IsConjSelfDual {D:Data P} {n} [Fintype n] t (R:GalRep ℓ D.E n) where
 continuous:Continuous R
 nondeg:IsTraceNondeg R
 trace_conj g:(R (conjGal g)).1.trace=cycInv ℓ _ _ g^(t - 1)*(R g⁻¹).1.trace
def crudeUnit (ℓ : ℕ) {P} (D:Data P):NNReal:=padicValNat ℓ D.chosenGroupOrder+(1 / 2) ^ ℓ
variable {D} in
def SelmerLengthLe Q m γ (z:intQpBar ℓ):=∀ᶠ O:CoeffRing ℓ in .atTop,∃ u ψ' y,y.1 = ↑z∧IsLatticeIn R u∧(∀ g, ψ' g = ψ g)∧let ρ := twistRep (.id O) ψ' u; ρ γ = (y : ↑O)•1∧IsUnit (y - 1)∧cycChar Ω ℓ γ = 1∧O.normLength (Module.length O ↥(selmerModule ρ (placesDividing _ ℓ∪placesAboveG D∪.conjClosure Q) (crysRels ρ) (QuotSpan (ℓ ^ m : ↑O)) ⊓ (LinearMap.proj γ).ker))≤ 10*D.f*Fintype.card n*crudeUnit ℓ D+crudeUnit ℓ D
structure IsColumn extends IsConjSelfDual t R where
 local_conditions:∀ v∉S \ (placesDividing _ ℓ∪placesAboveG D),∀ ⦃A:ClosurePlace⦄,
  IsPlaceOver A v→ IsFiniteTypeAt R A∧HasJumpsAt R A J∧(v∉placesAboveG D→ IsGoodAt R A)
structure IsRow extends IsColumn D t J ∅ R,IsRowType D (Fintype.card n) t J where
 inertia_above_g:∀ v∈placesAboveG D \ placesDividing _ ℓ,
  ∀ ⦃A:ClosurePlace⦄ (h:IsPlaceOver A v),∃ γ N,(D.IsChosen v→ γ = h.tameGenerator)∧
  A.valuation N.cast=1∧(∀ i∈inertiaGroup _ A,R (i^N)=1)∧
  ∀ b,ellVal ((R (idOrConjInv b γ)).1 - 1).det≤ Fintype.card n*crudeUnit ℓ D
 span_and_scalar:∀ᶠ O in .atTop,∀ u,IsLatticeIn (O:=O) R u→ Submodule.span O
  (.range u) = ⊤∧∃ g i α,(cycChar Ω ℓ g).1=D.g i^Fintype.card n∧u g=(α : ↑O)•1
 exists_scalar_inertia:∃ᵉ (γ∈inertiaAbove (placesAboveG D \ placesDividing _ ℓ)) (y :
  PadicAlgCl ℓ),(R γ).1=y•1∧
  ∀ᵉ (a) (j∈Set.Icc 1 (4*Fintype.card n+2)), ‖(y ^ ℓ ^ a)^j - 1‖ = 1
open Polynomial Fintype Set AlgHeckeChar AutChar
variable {ℓ : _} [ThePrime ℓ] {P:_} {D:Data P} [PadicIso ℓ] {r} {n:_} {m} [Fintype r] [Fintype n] [Fintype m] (O:AuxPair D.E r n) (k) (J:_) (c:∀ i,(ResField (O.chosenPlace i))[X]) (S:_) (z) (R:_)
abbrev chiOneInv:=(HasWeight.inv (μ := O.a).toAlgebraic (-card r) 0).avatar
lemma chiOneInv_spec {O:AuxPair D.E r n} {w:FinPlace _} {A:ClosurePlace} (a:IsPlaceOver A w) (l : ↑ℓ∉w.1) k {s} (h :
 IsFrob A (w.q^k) s⁻¹):chiOneInv O s = ιℓ (O.a.frobValue r w)⁻¹^k:=by
 choose z _ e using a.exists_localArtin_eq h k
 simp [avatar_localArtin _ a _ e,↓CharUnramifiedAt.apply_locIdele_eq_zpow _ z, *,frobValue,AutChar.spaceChar,HasWeight.toAlgebraic,HeckeChar.atUnif,↓HasWeight.charUnramifiedAt_toAlgebraic];ring
abbrev normalisedRep:=twistByChar (m:=n) (chiOneInv O) R
def twistedLabel i:=(c i).scaleRoots (charName (faithfulChar (ResField (O.chosenPlace i))) (O.ψ _)⁻¹).1
structure IsApt (ϑ : D.Twist) where
 toLevelPlaces_eq:O.toLevelPlaces=D.levelPlaces ϑ
 tame_part_eq:∃ j∈Icc 1 D.m,O.ψ = D.ω ^ (j:ℤ) * ϑ.ψ
 odd:Odd (card r)∧Odd O.rankDiff
 rank_le:card r≤ D.r∧O.rankDiff≤ D.t
 isLabel i:IsLabel (card r) (c i)
 exists_primitive k:∃ i,↑(D.g k)∈(O.chosenPlace i).1∧
  (card r=D.r∧IsPrimitiveLabel (card r) (c i)∨card r=1∧c i=X - 1)
 isLabel_twistedLabel i : ¬(twistedLabel O c i).IsRoot 1
abbrev tupleProj:=O.groupAlgAction (tupleIdem r c)
def HasRow:=(∃ τ,IsRow (n:=r) D O.rankDiff τ R)∧∀ {ϑ : D.TameChar} {V:AuxPair _ r n} {y H S},V.μ = O.μ * ϑ.toAutChar→ V.Lifts y z→ IsEigenform y H→ Attached H S→ ∀ g,(normalisedRep V S g).1.trace = ϑ.invAvatar g*(R g).1.trace+∑ e∈.range V.rankDiff,cycInv ℓ _ _ g^e
structure IsLabelledColumn extends IsColumn (n:=m) D k J S R where
 labelled ⦃i A⦄ : IsLabelledAt A (faithfulChar (ResField (O.chosenPlace i))) (card r).factorial
  (PolyKillsAt R A) (c i)
end
end
open Data Finset Fint Gf LinearMap Matrix NeZero
variable {P} (D:Data P) (ℓ : ℕ) [ThePrime ℓ]
lemma g_pow_sub_one_dvd_chosenGroupOrder {i d} (hd:d∈Set.Icc 1 (D.r*D.t)) :
 D.g i^d - 1∣D.chosenGroupOrder:=by
 grw [← D.card_GL_dvd_chosenGroupOrder (card_fin d ▸ hd.2),Nat.card_pi,← dvd_prod_of_mem _ (mem_univ ⟨i,D.chosenEquiv i 1⟩),Subsingleton.elim (Classical.decEq _),card_GL_field,← dvd_prod_of_mem _ (mem_univ ⟨0,hd.1⟩)]
 grind [chosen,Fintype.card_eq_nat_card,card_ResField,q_eq_g,dvd_rfl]
lemma ellVal_le_crudeUnit i {d} (h:d∈Set.Icc 1 (D.r*D.t)) : @ellVal ℓ _ (D.g i^d - 1)≤ crudeUnit ℓ D:=by simpa [pos,crudeUnit,ellVal_natCast,ne] using le_add_right (dvd_iff_ellVal_le.1 (g_pow_sub_one_dvd_chosenGroupOrder D h).natCast)
lemma card_le_of_subset_placesAboveG {T:Finset (FinPlace D.E)} (s : ↑T⊆placesAboveG D) :
  #T≤ 4*D.f:=(univ.card_le_card_of_surjOn (D.chosen⊕ᵥ star∘D.chosen) (s.trans fun _ ⟨_,a⟩↦by simp [Set.range_comp,range_chosen,D.isChosen_star_iff a,em])).trans
 (by simp +arith [card_chosenPlace])
lemma exists_chosen_notMem_placesDividing:∃ w i,D.IsChosen w∧w∈placesAboveG D \ placesDividing _ ℓ∧w.q=D.g i:=(D.g_injective.exists_ne ℓ).elim fun i h↦⟨_,i,(D.chosenEquiv i 1).2.imp_right fun b↦⟨⟨⟨i,b⟩,h∘(FinPlace.charP_quotient _ b).eq _∘FinPlace.charP_quotient _⟩,D.q_eq_g b⟩⟩
variable {D ℓ} {n} [Fintype n] {O:CoeffRing ℓ} {R} {u:AbsGal D→* Matrix n n O} (h:IsLatticeIn R u)
include h in
lemma IsLatticeIn.exists_algHom:∃ F:_→ₐ[O] Matrix n n _,(⇑F).Injective∧(∀ g,F (u g)=R g)∧∀ A,(F A).det=A.det.1∧(F A).trace=A.trace:=h.elim fun (P:ConjAct _) h↦⟨(MulSemiringAction.toAlgHom O _ P).comp (Algebra.ofId ..).mapMatrix,fun _↦by
 simp [smul_left_cancel_iff,← ext_iff],(eq_inv_smul_iff.1 <| h · |>.symm),fun A↦by erw [det_units_conj,trace_units_conj];simp [Matrix.trace,det_apply]⟩
lemma IsLatticeIn.continuous (h:IsLatticeIn R u) (_:Continuous R):Continuous u:=Topology.IsInducing.subtypeVal.matrix_map.continuous_iff.2 (.congr (by fun_prop) h.choose_spec)
lemma IsLatticeIn.eq_one (h:IsLatticeIn R u) {g} (e:R g=1):u g=1:=h.exists_algHom.elim (by aesop)
lemma IsLatticeIn.trace_eq (h:IsLatticeIn R u) g:(u g).trace.1=(R g).1.trace:=h.exists_algHom.elim (by grind)
variable {r} {n:Type} [Fintype r] [Fintype n] {O:AuxPair D.E r n} {c:(i:O.ChosenIndex)→ Polynomial (ResField (O.chosenPlace i))} {ϑ y w} (hw:_≠w) (hS:w∉O.places.conjClosure)
namespace IsApt
lemma card_le:IsApt O c ϑ→ Fintype.card n≤ 2*D.n D.m:=by
 grind [IsApt,Data.n,mul_le_mul_left D.le_m D.t]
lemma isSymmetric_tupleProj:(tupleProj O c).IsSymmetric:=O.innerAt_groupAlgAction (isCentralProj_tupleIdem _) _
lemma tupleProj_eq_self_of_mem_range:y∈(tupleProj O c).range→ tupleProj O c y=y:=((isCentralProj_tupleIdem _).1.map _).mem_range_iff.1
lemma range_tupleProj_mem_invtSubmodule X:(tupleProj O c).range∈(O.heckePolyOnForms hw hS X).invtSubmodule:=O.range_groupAlgAction_mem_invtSubmodule fun _ _↦(map_smul ..).trans
 (congrArg _ (map_heckePolyOp (algFormRep _ _ _) X fun _ h↦by rw [← Module.End.mul_apply,
 ← (commute_supportedOn_trivialOn h (by grind [liftResidue,mem_trivialOn,mem_supportedOn])).map,Module.End.mul_apply]).symm)
lemma _root_.frequently_isSplit_notMem_places (O:AuxPair D.E r n):∃ᶠ w in .cofinite,w.IsSplit∧w∉O.places.conjClosure:=frequently_prime_q.mp
 ((eventually_notMem_star_notMem 1 O.places.toFinset).mono (by grind [isSplit_of_q_prime]))
end IsApt
end
open Finset Fint Fintype Matrix NumberField Polynomial Submodule LevelPlaces.LevelForm
variable {P} (D':Data P) (ϑ':D'.Twist) {D:Data P} (ϑ : D.Twist) {p:D.Pair} {j} (H:p.IsRankOne j) {r n} [Fintype r] [Fintype n] {O:AuxPair D.E r n} {Z:Submodule ℂ O.FormV}
lemma s23_n9 (j:D'.LiftIndex) {c} (h:c∈D'.goodTupleFamilies):IsApt (D'.auxPair ϑ' j) c ϑ':=have h i:=(mem_filter.1 (mem_piFinset.1 (Finset.mem_map_equiv.1 h) i)).2;by refine ⟨rfl,by bound, ?_, ?_,((h _).1 ·.2
    |>.1),(h · |>.2.elim fun w h↦⟨⟨_,w⟩,w.2.2, .inl ⟨D'.card_rowIndex,h⟩⟩),fun i↦by
    erw [IsRoot.def,← Units.mul_inv,scaleRoots_eval_mul]
    simp
    exact ((h _).1 _).2 _ (charName_pow_eq_one (k:=ResField _) (D'.omega_zpow_mul_pow_eq_one _ (s23_q2 rfl _).2.1))⟩ <;> simp [D'.card_rowIndex,D'.r_odd,D'.t_odd,AuxPair.rankDiff]
lemma isApt_rank_one:IsApt (p.lValueData H.1 ϑ).auxPair (fun _↦X - 1) ϑ := by cases id H;refine
  ⟨rfl, ?_, ?_, ?_,by simp [IsLabel,← C_1,Monic, -map_one,separable_X_sub_C.squarefree],(⟨⟨·,_⟩,(D.chosenEquiv _ 1).2.2,by simp⟩),by simp [MulEquiv.map_eq_one_iff,twistedLabel,← C_1, *, -map_one, -map_pow,s23_q2 rfl,by simpa using D.omega_zpow_ne_one j (by grind)]⟩ <;> grind [card_unique]
lemma s23_k5:(p.lValueData H.1 ϑ).trivialLift∈(tupleProj _ fun _↦X - 1).range:=by
 set Y:=p.lValueData H.1 ϑ
 have K s Ξ := (Y.inner_trivialLift 1 (Y.auxPair.formAction s Ξ)).trans (.trans (by
  simp [← AuxPair.theta_mul_eq_theta_formAction _ _ (reduceFamily_liftResidue s)];rfl) (Y.inner_trivialLift ..).symm)
 have (w:FinPlace D.E)
  (g : GL Unit (ResField w)):=congr($(labelChar_X_sub_C (faithfulChar (ResField w)) 1).evalGL g).trans ((ite_eq_left (by simp)).trans ((evalGL_detChar ..).trans (MulChar.one_apply_coe g.det)))
 use Y.trivialLift,ext_inner_right ℂ (by simp_all [↓IsApt.isSymmetric_tupleProj _ _,asAlgebraHom_eq_sum,tupleIdem,inner_sum,inner_smul_right,labelIdem,prod_ne_zero_iff,↓(isApt_rank_one _ H).isLabel])
lemma s23_v5 [ThePrime j] [PadicIso j] {M} {f:Gf D.E n→ M→ ℂ} {Q} {r:GalRep j _ n} (he:IsEigenform f Q) (hr:Attached Q r):IsConjSelfDual (Fintype.card n) r:=⟨hr.1,hr.2.1,fun g↦by
 cases' e:Fintype.card n with k;simp_all [card_eq_zero_iff]
 have:=tendsto_nhds_unique ((hr.tendsto_charpoly_coeff g 0).mul (have o:=(Homeomorph.mk ⟨_,_,conjGal_conjGal,conjGal_conjGal⟩).isOpenEmbedding;conjGal_conjGal g ▸ Attached.tendsto_charpoly_coeff (P:=(Q <| star ·)) ⟨hr.1,hr.2.1,o.isOpenMap,(hr.2.2.2
   · · |> mostFrobenii_push o star |>.mono fun y B x e↦B ⟨_,_,x,by simp [y.prime_q],y.isPlaceOver.conjPlace_star,by simpa [← e] using y.isFrob.conjPlace_conjGal⟩ (by simp) e _ rfl)⟩ _ k)) (((hr.tendsto_charpoly_coeff g 1).mul (tendsto_mostFrobeniiAt (cycInv j _ _ · ^ k))).congr' (Filter.mem_inf_of_left (eventually_mostFrobenii (he.2.and (.and (eventually_notMem_star_notMem j ∅) (star_injective.tendsto_cofinite he.2))) fun y a↦by
  obtain ⟨⟨a,c,s,x⟩,_,d,u,z⟩:=a.1 y.prime_q,a.2.2 (by simp [y.prime_q]);have:=(heckeSplit_dual a · · c (v_uniformizer _));simp [smul_left_inj,smul_smul,he.1,heckeGL_zero ((mem_sphericalAt_iff _).1 d) ▸ this 0,s23_w6 y,Nat.choose, *] at *;grind)))
 cases k.even_or_odd <;> simp_all [trace_eq_neg_charpoly_nextCoeff,nextCoeff,field,coeff_zero_eq_eval_zero,by simpa using (r g⁻¹).1.charpoly_inv]⟩
attribute [local simp] Units.ext_iff Units.smul_def cycInv in
lemma s23_v4 {ℓ : ℕ} [ThePrime ℓ] [PadicIso ℓ] {R:GalRep ℓ D.E r} {A:ClosurePlace} (hd:IsConjSelfDual j R) (hf:IsFiniteTypeAt R (conjPlace A)):IsFiniteTypeAt R A∧(∀ κ,HasJumpsAt R (conjPlace A) (jumps κ j)→ HasJumpsAt R A (jumps κ j))∧∀ s∈inertiaGroup _ (conjPlace A),∀ Q,PolyKillsAt R (conjPlace A) s Q→ PolyKillsAt R A (conjGal s⁻¹) Q:=by
  let r':=twistByChar (cycCharIn _ Ω ℓ ^ j.pred)⁻¹ (.mk' (transposeGL <| R ·⁻¹) (by simp))
  choose P h using (.twist (fun x hx h↦transpose_injective (hd.2 _ (span_mono (by simp [-map_inv]) (apply_mem_span_image_of_mem_span (transposeLinearEquiv ..).1 hx)) (by simpa [← trace_transpose_mul x] using h ·⁻¹))) _:IsTraceNondeg r').exists_conj_of_trace_eq _ (.id ..)
    (hd.2.comp conjGal ⟨fun _ _ _↦⟨_,conjGal_conjGal _⟩⟩).hasSemiprimeSpan (by simp [hd.3])
  choose a b d using local_clauses_of_retract cmConj starRingAut.toRingHom (by simp)
    (by simp [conjGal]) (Homeomorph.mk ⟨_,_,conjGal_conjGal,conjGal_conjGal⟩).isOpenEmbedding Filter.univ_mem (fun g _↦h g) P.4
  choose z q t using fun [H : PadicPlaceEmbedding D.E (conjPlace A) ℓ]↦(fun e↦And.intro (jump_eq_of_pairing (σ := decompRep r' _) hf.2 (dotProductEquiv ..) (-j.pred) e (γ := ·) (u := ·)) (hf.2.of_pairing le_rfl _ _ e)) (by simp [r',H.cyclotomicGp_eq_cycChar,mulVec_transpose,← dotProduct_mulVec, @Algebra.smul_def ℤ_[ℓ]]);refine ⟨a ⟨(hf.1 · |>.mono fun s b h↦by simp [b h,cycChar_of_mem_inertiaGroup ℓ h ‹_›]), @q⟩,fun κ h↦b P.3 fun H γ τ hτ u↦?_,fun s hs Q h↦d _ ⟨⟩ ⟨fun l↦?_, @fun H _ n w↦?_⟩⟩;erw [@z H,← h hτ];simp [jumps,Multiset.count_map,conjPlace];erw [← IsCMField.isConj_complexConj];clear * -;congr! 2;grind [Φ_eq_or,InfinitePlace.mk_conjugate_eq,Multiset.mem_range];simpa [cycChar_of_mem_inertiaGroup ℓ hs l,aeval_eq_sum_range,transpose_sum] using congr($(h.1 l)ᵀ);cases (ℓ.pow_right_inj Fact.out).1 (w.eq_pow_of_isFrob (H.isWeilPair_zero_iff.2 (inv_mem hs)));apply @t H _ _ w.inv (@h.2 H _ _ w.inv)
lemma s23_g4 {N:Submodule ℂ O.FormV} (hT:∀ w hw hS X,Z∈(O.heckePolyOnForms (w:=w) hw hS X).invtSubmodule) (h:∀ᵉ (x:Isotypic ..) (v∈Z),v.toSmoothForm∈x.1∧v.toSmoothForm≠0→ v∈N):Z≤ N:=(gciMapComap (f:=toSmoothForm) Subtype.val_injective).l_le_l_iff.1 (.trans (le_span_isSphericalOff _ (S := .image O.placeAt ⊤) (by simp [LE.le];intros;use algFormRep_eq_self_of_mem _ (inf_trivialOn_le_levelOf (by aesop))) fun w h _ _ i _ ⟨y,m,e⟩↦e ▸ heckeSplit_mem_of_heckePolyOp ((Submodule.map ..).comap (.applyₗ _)) (⟨_,hT w h (by aesop) · m,rfl⟩) i) (span_le.2 fun _ ⟨⟨v,_⟩,_,k⟩↦⟨v,(exists_isotypic_of_isSphericalOff k).rec (by aesop)⟩))

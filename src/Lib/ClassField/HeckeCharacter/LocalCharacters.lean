import Lib.Adelic.Adeles.ExtensionByZero -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.General.LinearAlgebra.PartnerAlgebra
import Lib.ClassField.HeckeL.AutCharLFunction
import Lib.SiegelWeil.SingularForms.AdaptedHom
import Lib.Weil.DualPair.PairReal
section
noncomputable section
variable {F} [SemilocalField F] {χ : MulChar F ℂ} [h:TameLocalChar χ]
lemma TameLocalChar.invOnUnits_unif_mul_add {s} (hs:s∈SemilocalField.O) x:invOnUnits χ (SemilocalField.ϖ.1*s+x)=invOnUnits χ x:=by_cases (by simpa [↓map_add,← h.resChar_spec.2,(h.reduction_spec.2 _).2, *] using h.resChar_spec.2 <| ⟨_,mul_mem SemilocalField.ϖ_mem hs⟩+⟨x,·⟩) (by grind [invOnUnits,add_mem_cancel_left,mul_mem,SemilocalField.ϖ_mem])
lemma TameLocalChar.norm_eq_one {t} (u:IsIntegralUnit t) : ‖χ t‖ = 1:=by simpa [← h.resChar_spec.2,invOnUnits,u] using (h.resChar.isOfFinOrder (((@isIntegralUnit_iff_isUnit _ _ ⟨t,u.1⟩).1 u).map h.reduction).isOfFinOrder).norm_eq_one
lemma TameLocalChar.isLocallyConstant_invOnUnits:IsLocallyConstant (invOnUnits χ):=isLocallyConstant_of_eventually_add (.mono ((SemilocalField.isOpen_O.preimage_of_continuous (f:=(SemilocalField.ϖ.2 * ·))).mem_nhds (by simp)) fun _↦(by simpa [add_comm] using h.invOnUnits_unif_mul_add ·))
lemma invOnUnits_mul {F} [V:SemilocalField F] {χ x y} (hx:x∈V.O) (hy:y∈V.O):invOnUnits χ (x*y)=invOnUnits χ x*invOnUnits χ y:=by simp [invOnUnits,ite_and,mul_comm x,by simpa [← isIntegralUnit_iff_isUnit] using @IsUnit.mul_iff V.O _ _ ⟨_,hy⟩ ⟨_,hx⟩]
open Matrix SemilocalField schwartzBruhat MeasureTheory Fintype Fint MatMul
variable {F:_} [SemilocalField F] {a b n:Type} [Fintype b] [Fintype n] (e:b⊕a≃n) (χ : MulChar F ℂ) (s:Matrix b n F)
def stdColDatum (y:Matrix n b F):=ite (IsIntMatrix O y) (invOnUnits χ (s*y).det) 0
def stdRowDatum x:=stdColDatum χ 1 ((s.fromRows x).submatrix e.symm id)
lemma isPrimitiveMatrix_iff_isIntegralUnit_det {A:Matrix n n F}:IsPrimitiveMatrix O A↔IsIntMatrix O A∧IsIntegralUnit A.det:=⟨fun ⟨a,_,b,c⟩↦⟨a,a.det_mem,_,b.det_mem,by simp [← det_mul,c]⟩,fun ⟨a,_,_,b,_⟩↦⟨a,_,a.adjugate.smul b,by simp [adjugate_mul,smul_smul, *]⟩⟩
variable {χ s} {Ψ : Matrix n b F→ ℂ}
omit [Fintype b] in
lemma Membership.mem.transpose_mem_schwartzBruhat : Ψ∈schwartzBruhat HasLeftInv→ (Ψ ·ᵀ)∈schwartzBruhat (HasLeftInv ·ᵀ):=(comp · _ fun _↦id)
lemma schwartzBruhat.of_support_primitive (h:IsLocallyConstant Ψ) (hs:∀ y, Ψ y≠0→ IsPrimitiveMatrix O y) : Ψ∈schwartzBruhat HasLeftInv:=⟨h,isCompact_O.matrix.closure_of_subset (hs · · |>.1),(hs · · |>.2.imp (by simp))⟩
lemma invOnUnits_eq_mul_of_unit {t x} (h:IsIntegralUnit t):invOnUnits χ x = χ t*invOnUnits χ (x*t):=by grind [invOnUnits_mul,invOnUnits, χ.map_one,→ mul_mem h.2.choose_spec.1]
lemma isIntMatrix_of_stdColDatum_ne_zero (hs:IsIntMatrix O s) {y}:stdColDatum χ s y≠0→ IsIntMatrix O y∧IsPrimitiveMatrix O (s*y):=by grind [stdColDatum,invOnUnits,isPrimitiveMatrix_iff_isIntegralUnit_det,hs.mul]
lemma isPrimitiveMatrix_of_stdColDatum_ne_zero (hs:IsIntMatrix O s) y:stdColDatum χ s y≠0→ IsPrimitiveMatrix O y := .imp_right (fun ⟨_,t,k,_⟩↦⟨_,k.mul hs,by rwa [t.mul_assoc]⟩)∘isIntMatrix_of_stdColDatum_ne_zero hs
lemma isPartner_stdRowDatum_stdColDatum [Fintype a] (hs:IsIntMatrix O s):IsPartner O e χ (stdRowDatum e χ s) (stdColDatum χ s):=⟨fun x h↦(isPrimitiveMatrix_iff.1 (isIntMatrix_of_stdColDatum_ne_zero .one h).2).imp' (·⁻¹) (by aesop),((valPair.exists_firstCols_iff e).2∘isPrimitiveMatrix_of_stdColDatum_ne_zero hs ·),fun k h↦by simp_all [stdRowDatum,stdColDatum,IsIntMatrix,mem_intGL,reindex_equiv e,← det_fromRows_invLastRows,← invOnUnits_eq_mul_of_unit,isPrimitiveMatrix_iff_isIntegralUnit_det.1 ((isPrimitiveMatrix_iff_mem_intGL k).2 h)]⟩
variable (χ) [hχ : TameLocalChar χ]
lemma stdColDatum_mem_schwartzBruhat (hs:IsIntMatrix O s):stdColDatum χ s∈schwartzBruhat HasLeftInv:=of_support_primitive (LocallyConstant.indicator ⟨_,hχ.isLocallyConstant_invOnUnits.comp_continuous (by fun_prop)⟩ ⟨isCompact_O.matrix.isClosed,isOpen_O.matrix⟩).2 (isPrimitiveMatrix_of_stdColDatum_ne_zero hs)
omit [Fintype b] in
lemma stdRowDatum_mem:stdRowDatum e χ s∈schwartzBruhat (HasLeftInv ·ᵀ):=comp (stdColDatum_mem_schwartzBruhat χ .one) _ (fun _ ⟨_,h⟩↦hasLeftInv_invLastRows_transpose e (.mkOfMulEqOne _ _ h)) (continuous_matrix ((reindex_equiv e).1.2 (by
 rintro (_ | _) _ <;> simp <;> fun_prop)))
variable (F:_) [SemilocalField F] (m n p a:Type) [Fintype m] [Fintype n] [Fintype p] {χ : _}
structure IntegralFrame where
 (K L:Matrix m p F) (I:Matrix m n F) (K' L':Matrix p m F) (I':Matrix n m F)
 spec:let P:=fromCols K (fromCols I L);let Q:=fromRows K' (fromRows I' L');IsIntMatrix O P∧IsIntMatrix O Q∧P*Q=1∧Q*P=1
variable {F m n p a} (A:IntegralFrame F m n p)
omit [Fintype p] in
@[simp] lemma submatrix_id_mul {c} (f:c→ a) (M:Matrix a n F) (N:Matrix n p F):M.submatrix f id*N=(M*N).submatrix f id:=rfl
lemma exists_local_gauss_sum (hχ : TameLocalChar χ) {ψ} (hψ : HasIntegralConductor ψ):∃ γ, ‖γ‖ ^ 2=(Nat.card hχ.ResidueRing:ℝ)⁻¹∧∀ t:F,∫ x in ‹SemilocalField F›.O,invOnUnits χ x * ψ (t*x) = γ / invOnUnits χ (ϖ.1*t):=by
 obtain ⟨⟨φ,p,e⟩,_,r,d⟩:=exists_primitive_residue_addChar hχ.reduction_spec hψ.2,hχ.isLocallyConstant_invOnUnits.continuous,hχ.resChar_spec;obtain ⟨⟨E,N⟩,_,w⟩:=matrix_gauss_sum (a:=Unit) p r (hχ.resChar ·.det) (by simp [↓det_mul]),hψ;use ?_ / card hχ.ResidueRing,by simpa [card_congr uniqueEquiv,field] using congr(‖$N‖),fun t↦?_
 have T (s : O.toAddSubgroup):=setIntegral_add_mem (ν := volume) (invOnUnits χ * (ψ <| t * ·)) s.2;by_cases k : ϖ.1*t∈O;simpa [← d,hχ.resChar.inv_apply_eq_inv',field,volume_O,Measure.real,mul_comm] using ((integral_finsetSum _ fun r _↦isCompact_O.integrableOn _).trans congr(∑ r, $(T (hχ.reduction_spec.1 r).choose))).symm.trans (setIntegral_congr_fun isCompact_O.measurableSet fun x hx↦.trans (sum_equiv (.trans (.addRight (hχ.reduction ⟨x,hx⟩)) uniqueEquiv.symm) _ _ fun r↦by
  nth_rw 3 4 [← (hχ.reduction_spec.1 r).choose_spec];simp [trace,← map_add,← map_mul,e,← d,mul_assoc]) (E (hχ.reduction ⟨_,k⟩•1)))
 refine (by_contra fun h↦k ((w _).1 fun s a↦(mul_eq_right₀ h).1 ?_)).trans (by grind [invOnUnits]);simpa [hχ.invOnUnits_unif_mul_add a,mul_add, ψ.map_add_eq_mul,← integral_const_mul,mul_left_comm,mul_assoc] using T ⟨_,O.mul_mem ϖ_mem a⟩
lemma IntegralFrame.blocks_spec:IsIntMatrix O A.L'∧IsIntMatrix O A.I'∧IsIntMatrix O A.K∧IsIntMatrix O A.L∧IsIntMatrix O A.K'∧IsIntMatrix O A.I∧A.K'*A.K=1∧A.I'*A.K=0∧A.L'*A.K=0∧A.K'*A.I=0∧A.I'*A.I=1∧A.L'*A.I=0∧A.K'*A.L=0∧A.I'*A.L=0∧A.L'*A.L=1:=A.7.rec (by simp_all [← ext_iff,IsIntMatrix])
def IntegralFrame.stdDatum (G:_→ ℂ) (x:Matrix a m F):=ite (IsIntMatrix O x) (G (x*A.K.fromCols A.I)) 0
lemma shear_invariant {F b n} [V:SemilocalField F] [Fintype b] [Fintype n] {χ M U} {s:Matrix b n F} (hs:IsIntMatrix O s) {u:Matrix n Unit F} {r:Matrix Unit n F} (h₁:s*u=0∧r*u=0) {Λ : _→ₗ[ℂ] ℂ} (hM:M≤ schwartzBruhat U) (h:∀ Ψ∈M,∀ z:Matrix Unit b F,(Λ fun y↦Ψ (y+u*(z*(s*y)))) = Λ Ψ):let Ψ y:=stdColDatum χ s (y+u*(r*y));stdColDatum χ s∈M→ Ψ∈M→ Λ Ψ = Λ (stdColDatum χ s):=fun p q↦by
 let S := @V.O.toAddSubgroup.matrix n b;let τ (t : S) (y : Matrix n b F):=y+u*(r*t.1*(s*y));have : CompactSpace S:=isCompact_O.matrix.compactSpace;have K {Ψ} a : _ = Λ Ψ := (integral_mem_of_isLocallyConstant _ ((schwartzBruhat.isLocallyConstant_curry (hM a) τ (τ <| -·) (by simp [τ, *,← s.mul_assoc])).comp (Option.elim' _)) (P:=(Λ∘ₗ .funLeft _ _ some).eqLocus (.proj none)) (by bound)).trans (average_const .addHaar _);use K q ▸ K p ▸ congr(Λ fun y↦$((em' (∃ ρ : Matrix Unit b F,stdColDatum χ s (y+u * ρ)≠0)).elim (by simp_all [τ,add_assoc,← Matrix.mul_add]) fun ⟨ρ,k⟩↦(isIntMatrix_of_stdColDatum_ne_zero hs k).elim fun i ⟨_,g,m,_⟩↦.trans (by simp_all [τ,← Matrix.mul_assoc _ u,add_assoc]) (integral_add_right_eq_self _ ⟨_,i.mul m⟩)))
end
end
noncomputable section
open NumberField Pi Space SemilocalField IsLocalRing Classical WithZero MulChar Matrix
section
variable (E:Type) [Field E] [CMType E] [WeilData E] {F n n':Type}
 [Fintype n] [Fintype n'] {s:n→ ℤˣ} {s':n'→ ℤˣ} [SemilocalField F] (A:Set (FinPlace E))
 (π : 𝔸f E→+* F) (S:Space E n s) (T:Space E n' s') (P:Finset (FinPlace E))
structure SplitTameChar e where
 (ν : AutChar E) (ψ) hasWeight : ν.HasWeight e ψ
 S:Finset (FinPlace E)
 nonempty:S.Nonempty
 star_notMem:∀ w∈S,star w∉S
 ne_one_iff w : ψ w≠1↔w∈S
 weight_pos v:0 < e v
attribute [instance] SplitTameChar.hasWeight
variable {E}
structure ReadsAt {E:Type} [Field E] [NumberField E] [IsCMField E] {F:Type} [SemilocalField F]
  (A:Set (FinPlace E)) (π : 𝔸f E→+* F) where
 disjoint_star:A.IsConjDisjoint
 mem_iff x : π x∈O↔idem A*x∈Ô E
 exists_section:Continuous π∧∃ σ : _→+ _,Continuous σ∧(∀ y, π (σ y)=y)∧∀ x, σ (π x) =
  idem A*x
def localChar (ξ : HeckeChar E) (k:ℤ):=ofUnitHom (∏ i:P,(ξ.finPart.comp (locIdele i) *
 .toHomUnits ⟨⟨(√‖·.1‖),by simp⟩,by simp⟩^k).comp (Units.map (evalMonoidHom _ i)))
variable {μ : NumberField.InfinitePlace E→ ℤ} {P} {A} {π} (𝔠 : SplitTameChar E μ) (a:AutChar E)
 (b:AutChar E) (f : 𝒮 (S.hom T))
 (v:Heisenberg.IsVacuum.Model (realHeis (realSigns E (homSigns s s')))) (Ψ : _→ ℂ) (i:P)
omit [WeilData E] in
lemma ReadsAt.star:ReadsAt A π→
 ReadsAt (Star.star ⁻¹' A) (π.comp (starRingEnd _)) | ⟨d,m,c, σ,c',k⟩ => ⟨by
 grind,by grind [idem_mul_mem_Ô,v_star_apply,star_star,starRingEnd_apply, π.comp_apply],c.comp
 continuous_star, .comp (starRingEnd (𝔸f E)) σ,c'.star,by simp [k,star_idem,starRingEnd_apply]⟩
omit [WeilData E] in
lemma SplitTameChar.readsAt:ReadsAt 𝔠.S (evalPlaces 𝔠.S) :=
 ⟨by grind [star_notMem],by simp [mem_O_locProd,idem_mul_mem_Ô],by fun_prop,adeleOfLocal 𝔠.S,
 continuous_adeleOfLocal _,evalPlaces_adeleOfLocal _,adeleOfLocal_evalPlaces _⟩
attribute [local simp] forall_and inv_apply_eq_inv' apply_eq_zero_iff mem_Ô mem_O_locProd funext_iff
 Finset.prod_eq_zero_iff
def residueAt {E:Type} [Field E] [NumberField E] {P:Finset (FinPlace E)} (i:P):O (F:=LocProd P)→+* ResField i.1 :=
 (residue _).comp ((evalRingHom ..).restrict _ _ (by aesop))
abbrev namedVector (_:ReadsAt A π):=(S.hom T).name A (Ψ <| vecToMat · |>.map π) (vacElem _)
abbrev localDatum (r:ReadsAt A π):=integrated _ v (delta% namedVector S T Ψ r)
def thetaIntegral g:=∫ h,pairTheta S T a b f (g,h) ∂T.quotMeasure
omit [WeilData E]
lemma evalPlaces_mem_O:∀ x∈Ô E,evalPlaces P x∈O:=by aesop
@[simp] lemma isUnit_iff_residueAt_ne_zero {u}:IsUnit u↔∀ i:P,residueAt i u≠0:=by
 simp [residueAt,ResField,Subtype.ext_iff,isUnit_iff_exists_inv,skolem];rfl
@[local simp] lemma residueAt_eq_zero {u}:residueAt i u=0↔Valued.v (u.1 i) < 1 :=
 residue_eq_iff_valuation_sub_lt_one.trans (by simp)
lemma isIntegralUnit_iff_v_eq_one {t:LocProd P}:IsIntegralUnit t↔∀ i,Valued.v (t i)=1:=by
 simpa [le_antisymm_iff,← isIntegralUnit_iff_isUnit] using
  exists_congr (isUnit_iff_residueAt_ne_zero (u:=⟨t,·⟩))
namespace SplitTameChar
abbrev χ := localChar 𝔠.S 𝔠.ν.baseChange 0
lemma localChar_apply_of_isUnit k u (hu:IsUnit u):localChar 𝔠.S 𝔠.ν.baseChange k u.1=∏ i,
 𝔠.ψ _ (residueAt i u):=by
 erw [ofUnitHom_coe _ (hu.map O.subtype).unit,← isIntegralUnit_iff_isUnit,isIntegralUnit_iff_v_eq_one] at *
 simp [FinitePlace.norm_def, *];congr!
 apply_rules [𝔠.hasWeight.baseChange_finPart_locIdele] <;> grind [SplitTameChar]
lemma nu_apply_of_integral u (hu:u.1.2∈Ô E) : 𝔠.ν.1 u=(∏ v,u.1.1 v ^ μ v) * 𝔠.χ (evalPlaces _
 u.1.2):=by erw [𝔠.hasWeight.2,finprod_tame_eq_prod_reduceU1 _ (𝔠.ne_one_iff · |>.not_right.2),
 ← 𝔠.S.prod_attach,localChar_apply_of_isUnit _ _ ⟨_,_⟩ (isUnit_iff_residueAt_ne_zero.2 fun _↦(isUnit_reduceAt_unitary ..).ne_zero)] <;> aesop
instance tameLocalChar (k:=0):TameLocalChar (localChar 𝔠.S 𝔠.ν.baseChange k):=⟨_, .pi residueAt,⟨∏ i,(𝔠.ψ _)⁻¹.comp
 (evalMonoidHom _ i),by simp [isUnit_iff]⟩,⟨fun r↦by simpa [skolem] using! (residue_surjective
 <| r ·),by simp [ϖ,← lt_mul_exp_iff_le]⟩,fun a h↦let ⟨i,_⟩:=Function.ne_iff.1 h
 (MulChar.ne_one_iff.1 ((𝔠.ne_one_iff i).2 i.2)).elim fun x _↦
  ⟨(mulSingle i x - 1) / a,by simp_all [Finset.prod_eq_single i]⟩,by simp_all
 [invOnUnits,↓isIntegralUnit_iff_isUnit,localChar_apply_of_isUnit, @eq_comm ℂ 0]⟩
end SplitTameChar
end
variable {E:Type} [Field E] [CMType E] {n b m:Type}
 [Fintype n] [Fintype m] {s:n→ ℤˣ} {r:m→ _} {μ : NumberField.InfinitePlace E→ ℤ}
 (𝔠 : SplitTameChar E μ) (x:Matrix n b (𝔸 E))
def componentsAt:=(evalPlaces 𝔠.S).comp (.snd .. : 𝔸 E→+* _)
def atPlaces {E:Type} [Field E] [NumberField E] [IsCMField E] {n:Type} [Fintype n] P:Gf E n→* GL n (@LocProd E _ _ P):=(GeneralLinearGroup.map (evalPlaces P)).comp (U 1).subtype
structure IsEquivariantLift X (ρ : MulChar (LocProd 𝔠.S) ℂ) (M :
 Submodule ℂ (Matrix m b (LocProd 𝔠.S)→ ℂ)) (𝒟 : (_→ ℂ)→ₗ[ℂ] G E r→ ℂ) where
 le_schwartzBruhat:M≤ schwartzBruhat HasLeftInv
 isAutFunction {Ψ} : Ψ∈M→ _root_.IsAutFunction X (𝒟 Ψ)
 law_on {Ψ} : Ψ∈M→ ∀ g∈Gf.supportedOn m 𝔠.S,let Φ := (Ψ <| (atPlaces 𝔠.S g).1 * ·); Φ∈M∧
  ∀ x, 𝒟 Φ (x*g) = ρ (atPlaces _ g).1.det * 𝒟 Ψ x
 law_off:∀ᵉ (Ψ∈M) (k∈Kf .. ⊓ Gf.trivialOn m 𝔠.S) (x), 𝒟 Ψ (x*(1,k)) = 𝒟 Ψ x
section
variable {E:Type} [Field E] [NumberField E] {n b:Type} [Fintype b] (x:Matrix n b (𝔸 E))
abbrev atRealPlace v:=x.map (·.1 v)
def RepresentedBy t (T:Matrix b b (𝔸 E)):=∀ v,∃ c,cᴴ * signMatrix t*c=atRealPlace T v
end
lemma gram_map_real v:(atRealPlace x v)ᴴ * signMatrix s*atRealPlace x v=atRealPlace
 (xᴴ * stdForm E s*x) v:=by simp [atRealPlace,← funext (evalInf_apply _),stdForm];rfl
variable {E n m:Type} [Field E] [CMType E] [WeilData E] [Fintype n] [Fintype m] {s:n→ ℤˣ}
 {t:m→ ℤˣ} {V':Space E m t} {V:Space E n s} (D:V'.Splitting V Unit)
abbrev lineRadical (q:Matrix n _ (𝔸 E)×_):=D.radicalElt (V.x⁻¹.1*q.1) (toAdele (2:E)•q.2)
def lineLevi:=D.levi.comp (((Matrix.GeneralLinearGroup.scalar _).comp invMonoidHom).prodMap (.id _))
end
section
namespace AutChar.HasWeight
open Matrix Prod IsIntMatrix
variable {E n} [Field E] [CMType E] [Fintype n] {μ : AutChar E} {e ψ} {s:n→ _}
lemma apply_det_eq_prod (h : μ.HasWeight e ψ) {ι} [Fintype ι] {w : ι→ _} (hw:w.Injective) (hψ :
 ∀ u∉Set.range w, ψ u=1) k : μ.1 (detFin s k.1)=∏ i, ψ (w i) (Kf.reduceAt _ k).1.det:=by
 simp +contextual [h.2,det_mem (mem_Kf.1 k.2),↓finprod_tame_eq_prod_reduceU1 (S := .map ⟨w,hw⟩ ⊤), *,reduceU1]
 congr!;convert! RingHom.map_det ..
 simp [det_apply',snd_sum,snd_prod];rfl
lemma apply_det_eq_one (h : μ.HasWeight e 1) {k} (hk:k∈Kf ..) : μ.1 (detFin s k)=1:=by
 ext;simp [h.2,det_mem (mem_Kf.1 hk),↓finprod_tame_eq_prod_reduceU1 (S := ∅)]
end AutChar.HasWeight
end
open Matrix Fintype WeilData Gf Finset
variable {E} [Field E] [CMType E] {n} [Fintype n] {s} {P:Finset _} {μ}
 (𝔠 : SplitTameChar E μ) {k:Gf E n}
@[simp] lemma upsilonU1_det_of_mem_Kf [WeilData E]:k∈Kf ..→ upsilonU1.1 (detFin s k)=1:=upsilonU1_hasWeight.apply_det_eq_one
lemma spaceChar_rankTwist [WeilData E] {ν : AutChar E}:2∣card n→ (rankTwist ν n).spaceChar (card n) =
 ν.baseChange:=by simp_all [dvd_def,AutChar.spaceChar,rankTwist,pow_mul]
lemma atPlaces_of_mem_trivialOn:k∈Gf.trivialOn n P→ atPlaces P k=1:=by
 simp [GeneralLinearGroup.ext_iff,atPlace,atPlaces];aesop
@[simp] lemma localChar_det ξ k (g:Gf E n) :
  localChar P ξ k (atPlaces P g).1.det = ξ.1 (detOn P g.1) * √(ideleAbs (detOn P g.1))^k:=by
 erw [detOn_eq_prod,← prod_attach,MulChar.ofUnitHom_coe _ (atPlaces P g).det,← Circle.coeHom_apply]
 simp [g.1.map_det,atPlaces,atPlace,Real.sqrt_prod,ideleAbs_locFullIdele,prod_zpow]
 tauto
lemma SplitTameChar.exists_atPlaces_eq g:∃ k∈supportedOn n 𝔠.S,atPlaces 𝔠.S k=g:=⟨_,atSplits_mem_supportedOn 𝔠.star_notMem
 (g.map <| Pi.evalRingHom _ ·),by ext : 3;apply congr($(atPlace_atSplits ..) _ _)⟩
lemma SplitTameChar.nu_det_of_mem_Kf (h:k∈Kf ..) : 𝔠.ν.1 (detFin s k) =
 𝔠.χ (atPlaces _ k).1.det:=by
 simp [nu_apply_of_integral,IsIntMatrix.det_mem (mem_Kf.1 h),RingHom.map_det,atPlaces]

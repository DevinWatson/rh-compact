import New.Columns.ColumnDefs -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
section
noncomputable section
namespace Data
open Fintype Function Finset BlockIndex
variable {j:ℕ} {P} (D:Data P) (z:Bool) (o i:ℕ) (τ : D.Φ)
protected def GridIndex j:=BlockIndex (BlockIndex (BlockIndex D.RowIndex Unit z.toNat) (Fin (D.t+z.toNat)) i) (Fin (D.t - z.toNat)) j deriving Fintype
def gridNumber:BlockIndex D.RowIndex Unit z.toNat≃Fin (D.r+z.toNat):=z.rec D.basisNumber ((D.basisNumber.sumCongr finOneEquiv.symm).trans finSumFinEquiv)
def gridBlockEquiv {z i}:=show D.GridIndex z i j≃_ from equivSum (equivSum (D.gridNumber z) i) j
lemma entrySign_eq j a:entrySign o j a=ite ((o+a+min (a - o) j) % 2=1) (-1) 1:=by
 fun_induction entrySign <;> grind [neg_neg,neg_one_pow_eq_ite]
def gridSigns j (x:D.GridIndex z i j):=(D.gridBlockEquiv x).elim (Sum.elim (entrySign o j <| ·.1+1 - D.k) 1) 1
def gridParam j (τ : D.Φ):HCParam (D.gridSigns z o i j):=fun x↦
 let y:=(D.gridBlockEquiv x).elim (Sum.elim (2*D.rowParameter τ ·.1) fun (l,b)↦2*D.w (l+1) τ + D.t - 1 - 2*b) fun (l,b)↦D.t - 1 - 2*(D.w (l+1+o) τ + z.toNat) - 2*b
 bif z then y+1 else ite ((j+i) % 2=1) (y - 1) y
def signsY j:D.Y j→ ℤˣ := D.gridSigns false 0 0 j
def paramY j:D.Φ→ D.Y j→ ℤ := D.gridParam false 0 0 j
variable {z o i}
def gridWeight c l (n:Type) [Fintype n] τ := (((card n+(!c).toNat) / 2 :) - D.w (l+1) τ : ℤ)
def gridHarmonic o d c l z a b i j:=jointHarmonic (D.gridWeight c l (D.GridIndex z a b)) (D.gridWeight c l (D.GridIndex z i j)) (negIf d (D.gridParam z o a b)) (negIf d (D.gridParam z o i j)) (D.gridSigns z o a b) (D.gridSigns z o i j)
lemma card_gridIndex:card (D.GridIndex z i j)=D.r+z.toNat+i*(D.t+z.toNat)+j*(D.t - z.toNat):=by simp [card_congr D.gridBlockEquiv]
lemma card_neg_gridSigns_eq_sum:negCount (D.gridSigns z o i j)=∑ n∈range (D.r+z.toNat),ite
 (entrySign o j (n+1 - D.k) = -1) 1 0:=by simp [negCount,↓Fintype.card_subtype,↓card_filter,reindex_equiv D.gridBlockEquiv.symm,gridSigns,sum_range, -sum_boole];rfl
attribute [local grind] Bool rowParameter sum_range_zero sum_range_succ
lemma card_neg_gridSigns z i j:negCount (D.gridSigns z 0 i j)=(D.m - j+z.toNat) / 2:=by
 rw [card_neg_gridSigns_eq_sum];trans (D.r+z.toNat+1 - D.k - j) / 2;induction D.r+_
 repeat grind [entrySign_eq,units_ne_neg_self]
lemma gridSigns_zero:D.gridSigns true 0 0 0=Sum.elim (D.signsY 0) 1 :=
 funext <| Sum.rec (by tauto) fun _↦Even.neg_one_pow (by erw [Fin.val_natAdd];grind)
def gridDiagEquiv:∀ j,D.GridIndex false j j⊕Unit≃D.GridIndex true j j
  | 0 => .refl _ | j+1 => (exists_equiv_of_card_neg (b:=Sum.elim _ fun _↦(-1)^min (j+1) D.m) (by simp [card_gridIndex];zify [D.t_odd.pos];lia) (by
    rw [negCount_sumElim,card_neg_gridSigns,card_neg_gridSigns,negCount,neg_one_pow_eq_ite]
    split <;> simp <;> grind)).choose.symm
lemma gridDiagEquiv_spec (h:j≤ D.m):Sum.elim (D.gridSigns false 0 j j) (fun _↦(-1)^j)∘(D.gridDiagEquiv j).symm=D.gridSigns true 0 j j:=by cases j;use D.gridSigns_zero.symm;grind [gridDiagEquiv]
attribute [local grind norm] ite_mul card_gridIndex
lemma card_gridIndex_mod_two z i j:card (D.GridIndex z i j) % 2=ite z 0 ((i+j+1) % 2):=by
 induction i <;> induction j <;> grind
lemma w_add_gap_le a b (h:a < b):D.w a τ + ite (a+1 < b) 2 1*D.h≤ D.w b τ := by
 induction h <;> grind [w]
local grind_pattern w_add_gap_le => D.w a τ,D.w b τ
attribute [local typevec] gridParam gridSigns ite_odd_eq_sub_emod entrySign_eq pairSign Equiv.apply_symm_apply Sum.elim Pi.one_apply Injective ite_mul neg_mul one_mul Bool.cond_true Bool.cond_false IsMatchedPair FockDualPair.centredParam gridWeight Pi.neg_apply
lemma gridSigns_eq_one (h:D.m≤ j):D.gridSigns z 0 i j=1 :=
 funext (by simp [reindex_equiv D.gridBlockEquiv.symm,typevec];grind)
lemma hasGap_gridParam z i j (o:=0) (H:o=0∨i=0:=by simp):(D.gridParam z o i j τ).HasGap D.h:=by constructor <;> norm_cast <;> push_cast [typevec,le_abs,reindex_equiv D.gridBlockEquiv.symm,Sum.forall,Int.even_iff] <;> grind -ring (splits:=60) [D.card_gridIndex_mod_two z i j,D.w_add_gap_le τ 0]
lemma gridParam_interlace x:(#{j | x < -D.gridParam true 0 D.m D.m τ j} - #{i | x < D.gridParam false 0 D.m D.m τ i}:ℤ)∈Icc 0 1:=by
 let φ y:ℤ := ite (x < y) 1 0;let g n y:=max 0 (min n ((y - x) / 2))
 have C A n:∑ i∈range n, φ (A - 2*i)=g n (A+1)∧∑ i∈range n, φ (-1 + -(A - 2*i))=g n (2*n - A - 2):=by induction n <;> grind -funext
 apply (by grind:∀ s,Icc (φ s) (φ (-1 + -s))⊆_) (2*D.rowParameter τ D.r)
 push_cast [card_filter];show ∑ _, φ _ - ∑ _, φ _∈_
 simp [reindex_equiv D.gridBlockEquiv.symm,gridParam,sum_prod_type,sum_fin_eq_sum_range,↓← mem_range,sum_range_succ, -neg_sub,← two_mul,C]
 rw [(by grind:D.r=D.k - 1+D.m)];induction D.m
 · simp +contextual [rowParameter,↓← Nat.lt_sub_iff_add_lt,← mem_range,mul_sub, -neg_sub,C];grind
 grind -ring -funext (splits:=40)
lemma abs_gridParam_le:i≤ D.m→ j≤ D.m→ ∀ x, |D.gridParam z 0 i j τ x|≤ ⌈20*D.b⌉₊ := by
 have : 10*D.w (2*D.m) τ≤ ⌈20*D.b⌉₊ := by rify;grind [Nat.le_ceil,w_le_two_mul_b]
 simp [gridParam,reindex_equiv D.gridBlockEquiv.symm];grind
lemma card_gridIndex_le (h:i≤ D.m∧j≤ D.m):card (D.GridIndex z i j)≤ 2*D.n D.m:=by
 grw [card_gridIndex,h.1,h.2,n];grind [mul_tsub]
instance : Nonempty (D.GridIndex z i j):=card_pos_iff.1 (by grind)
lemma paramsCorrespond_grid d z o i j {c l i' j'} (e:(c,l,i',j')=bif d then (z,i,i+1,j) else (!z,j+o,i,j+1)) (hi:i'≤ D.m:=by lia) (hj:j'≤ D.m:=by lia) (H:o=0∨i'=0:=by lia):ParamsCorrespond (D.gridWeight c l (D.GridIndex z i j))
  (D.gridWeight c l (D.GridIndex z i' j')) (negIf d (D.gridParam z o i j))
  (negIf d (D.gridParam z o i' j')) (D.gridSigns z o i j) (D.gridSigns z o i' j'):=fun τ↦by
  refine ⟨?_, .neg ?_, ?_, ?_⟩
  iterate 2 exact .mono (d.rec id .neg (D.hasGap_gridParam τ _ _ _ _ (by lia))) (by
    grw [card_gridIndex_le,card_gridIndex_le] <;> first | lia | use D.le_of_hasLogBound)
  all_goals cases d <;> cases e <;> simp_rw [reindex_equiv D.gridBlockEquiv.symm] <;> use Sum.rec
              (Sum.rec (.inl ⟨.inl <| .inl ·, ?_⟩) fun (l,y)↦(em _).imp (⟨.inl <| .inr ⟨⟨l,·⟩,y⟩, ?_⟩) ?_) (fun (l,y)↦(em _).imp (⟨.inr ⟨⟨l,·⟩,y⟩, ?_⟩) ?_) <;> push_cast
    [typevec,apply_ite Units.val] <;> grind -linarith [D.card_gridIndex_mod_two z i j]
lemma paramsCorrespond_first_arrow z (h:i+j < D.m) :
  let δ n τ := card (D.GridIndex z 0 n) - D.gridWeight (!z) (0+i) (D.GridIndex z 0 n) τ
  let P o j o' j':=ParamsCorrespond (δ j) (δ j') (-D.gridParam z o 0 j) (-D.gridParam z o' 0 j')
   (D.gridSigns z o 0 j)
   (D.gridSigns z o' 0 j');P (i+1) j i (j+1)∧P i (j+1) (i+1) j:=by
 have g o:=D.paramsCorrespond_grid false z o 0 j rfl
 use fun _↦⟨(g ..).1.neg,(g ..).2.neg, ?_, ?_⟩,fun _↦⟨(g ..).2,(g ..).1.neg.neg, ?_, ?_⟩
  <;> simp_rw [reindex_equiv D.gridBlockEquiv.symm] <;> use Sum.rec (Sum.rec (.inl ⟨.inl <| .inl ·, ?_⟩) nofun) (fun (l,y)↦(em _).imp (⟨.inr ⟨.rev ⟨l.rev,·⟩,y⟩, ?_⟩) ?_) <;> push_cast
  [typevec,apply_ite Units.val] <;> grind -linarith [D.card_gridIndex_mod_two z 0 j]
end Data
end
end
section
open Matrix Fintype
variable {R X ι} [Fintype X] [Fintype ι] {s N:ℕ} [CommRing R] (e:(X⊕Unit)⊕Fin s≃ι)
attribute [local simp] gradedGram Matrix.mul_apply diagonal gradedLatticeBasis signMatrix single_apply negCount
attribute [local simp ←] ext_iff submatrix_map
lemma isUnimodular_gradedLatticeBasis_gram {S O} [CommRing S] [StarRing R] {f:S→+* R} {a π : Rˣ} {u} (hN:f N = π * star ↑π):IsUnimodular O
 ((gradedLatticeBasis e a π u)ᴴ * (gradedGram e ↑N).map f*gradedLatticeBasis e a π u):=by
 have (c:Fin s):c=c.rev↔if _:Odd s then c=⟨s / 2,by grind⟩ else False:=by grind
 let v:=e (.inl (.inr ()))
 let H (p q:O):=gradedGram e p+∑ b,ite (b=b.rev)
  (.single v v (q - 1) - .single v (e (.inr b)) 1 - .single (e (.inr b)) v 1) 0
 refine Eq.subst ?_ ⟨?_,_,⟨.mkOfMulEqOne (H N 0) (H 0 N) ?_,rfl⟩,rfl⟩ <;> by_cases Odd s <;>
  simp [H,v, *,reindex_equiv e,← e.sum_comp,apply_ite star,apply_ite Subtype.val] <;> grind [star_mul,star_one,Units.mul_inv,u.2.1,map_natCast]
lemma exists_frame_gradedGram (φ : R→+* ℂ) (hN:0 < N) {ε} (h:negCount ε = (s+1) / 2) :
  ∃ y,yᴴ * (gradedGram e ↑N).map φ * y=signMatrix ε∧(N=1→ yᴴ * y=1):=by
 let σ (b:Fin s):=ite (b < (s+1) / 2) (-1) (1:ℤˣ)
 obtain ⟨f,rfl⟩:=exists_equiv_of_card_neg (b:=1⊕ᵥ σ) (card_congr e.symm) (h.trans (by
  simp (disch:=lia) [σ,↓negCount_sumElim,card_fin_lt_of_le]))
 use gradedBlocks e f.symm 1 (of fun a b↦ite (a=b) ↑(σ b / √2) 0+ite (a=b.rev) ↑(√2⁻¹+ite (a=b) √N⁻¹ 0) 0), ?_,(·.symm ▸ ?_) <;> simp [σ,reindex_equiv f.symm,mul_add,apply_ite star,apply_ite φ] <;> intros <;> split_ifs <;> (try lia) <;> norm_cast <;> grind [Nat.cast_pos]
end
noncomputable section
def Shape.besselIndexEquiv (𝔰 : Shape) : 𝔰.κ⊕Fin (2 * 𝔰.ϱ + 1)≃𝔰.BesselIndex:=by refine .symm (.ofBijective (.elim (.inr ⟨·, ?_⟩) (.elim (.elim .inl fun _↦.inr ⟨𝔰.ϱ, ?_⟩) (.inr ⟨2 * 𝔰.ϱ - ·, ?_⟩))) ?_) <;> simp [↓Fintype.bijective_iff_injective_and_card,Function.Injective] <;> grind
variable {P} (D:Data P) (ϑ : D.TameChar) (j:ℕ) {s} (V:Space D.E D.RowIndex s)
namespace Data
@[grind! .] lemma m_eq_two_mul_varrho_add_two:D.m=2*D.ϱ + 2:=by grind [ϱ]
instance {u}:D.HasLogBound u D.ϱ (D.logX / 2+ite u 2 (-4)) := .of_mem_Icc (D.m / 4) D.m
 (by simpa [field] using mod_cast by grind [le_m])
open Ideal
lemma levelNorm_mem_and_notMem_of_mem_Q {w}:w∈ϑ.Q∨star w∈ϑ.Q→ ↑ϑ.levelNorm∈w.1∧D.piGBar∉w.1∧↑D.N∉w.1:=by grind [mem_of_dvd,Dvd.dvd.natCast,absNorm_mem,Finset.dvd_prod_of_mem,q_star,piGBar_mul_star,w.2.notMem_of_isCoprime_of_mem ϑ.7.cast,mul_mem_left,mul_mem_right]
def levelPlaces:=LevelPlaces.mk _ ϑ.Q D.chosen (↑) (by
 use D.isConjApart_chosen.1.sumElim (by simp) ?_ <;> grind [D.isConjApart_chosen.2,→ levelNorm_mem_and_notMem_of_mem_Q,chosen, ϑ.6,star_star])
abbrev 𝔪 c (b:=true):=(D.levelPlaces ϑ).levelModulus c b
lemma nonempty_modulus_places {D ϑ c b} [NeZero c]:Nonempty (@𝔪 P D ϑ c b).places:=⟨_,mul_le_left.trans ((pow_le_self NeZero.out).trans (prod_places_le_iff.2 ⟨⟨0,chosenEquiv _ 1⟩,rfl⟩))⟩
def chosenIdele:=Modulus.generator ⟨span {D.piGBar},by simp,by simpa [IsChosen] using fun _↦IsChosen.not_star⟩
def ideleA:=WeilData.α / star D.chosenIdele
def piIdele:=principalIdele (.mk0 D.π (by simp):D.Eˣ)
lemma piIdele_spec:IsSplitSquarefree D.piPlaces D.N D.piIdele:=⟨by simp [piIdele,← map_mul,← coe_star_ringOfIntegers, π_mul_star],(⟨by split <;> erw [v_algebraMap_eq_intValuation] <;> simp_all [piPlaces,intValuation_pi],D.isSplitLevel_piPlaces.star_notMem ·⟩)⟩
def latticeScale:=divStar D.ideleA^((D.m - j+1) / 2)
def indexEquivY:∀ j < D.m,D.X j⊕Fin (2*D.ϱ + 1 - j)≃D.Y j
 | 0,_ => D.shape.besselIndexEquiv | _+1,_ => Fintype.equivOfCardEq (by simp;grind [n])
lemma exists_spaceY:∃ V:Space D.E _ (D.signsY j),(D.m≤ j→ V.IsStd)∧∀ h,V.J=gradedGram (D.indexEquivY j h) ↑D.N∧∃ k,(∀ x,intGL.map (reduceAt (D.chosen x)) k=1)∧V.xFin.1=gradedLatticeBasis (D.indexEquivY j h) D.ideleA D.piIdele (D.latticeScale j)*k.1.1:=if a:j < D.m then have (w:D.Φ):=(exists_frame_gradedGram (D.indexEquivY j a) _ D.N_prime.pos (D.card_neg_gridSigns .. ▸ by grind)).choose_spec.1
  (exists_orthonormal_Ô (isUnimodular_gradedLatticeBasis_gram _ D.piIdele_spec.1)).elim fun l
    h↦have H:=(gram_mul ..).trans h.2
    ⟨⟨_,mkAdelicGL ((.mkOfMulEqOne _ _ <| (mul_assoc ..).trans <| this · ▸ signMatrix_mul_self _)⁻¹,(Units.mkOfMulEqOne _ _ H)⁻¹*_),gram_mkAdelicGL this (gram_mul_of_gram_eq H (liftResidue ..).1.2)⟩,by lia,fun _↦⟨rfl,⟨l,h.1⟩*_,by simpa [mul_eq_one_iff_eq_inv'] using! congrFun (reduceFamily_liftResidue _),by apply mul_assoc⟩⟩ else ⟨_,isStd_signedSpace∘gridSigns_eq_one _,by lia⟩
def spaceY:=(D.exists_spaceY j).choose
instance isStd_spaceY:(D.spaceY D.m).IsStd:=by grind [spaceY]
abbrev spaceW:=signedSpace D.E (D.signsW j)
abbrev principalForms:=levelSpace (V.formRep (typeKernel D.paramW s)) _ (.comp 1 (levelOf.reduction D.chosen ⊥))
def principalRep:Representation ℂ D.G (D.principalForms V):=levelRep _ _ (.id _) (by simp)
def goodForms:=((D.principalRep V).asAlgebraHom D.e₀).range
abbrev rows:=D.goodForms (D.spaceY 0)
abbrev rowDim:=Module.finrank ℂ D.rows
def auxPair:=AuxPair.mk (D.levelPlaces ϑ) _ (D.spaceW j) (.inl (β := Fin D.t)) (fun c↦ite (D.signsW j c=1) (D.basisNumber c) (D.r - 1 - D.basisNumber c)) (fun τ h↦(D.rowParameter τ (h - 1) - D.rowParameter τ h ⊔ (D.t / 2 - D.w j τ) - 1).toNat)
 (fun τ h↦(D.rowParameter τ (D.r - h - 1) ⊓ (-D.w j τ - D.t / 2) - D.rowParameter τ (D.r - h) - 1).toNat) (D.liftChar ϑ j) _ _ D.hasWeight_liftChar (by simp_all [liftTamePart,levelPlaces, ϑ.5,range_chosen]) (by simp [D.t_odd.pos])
variable {P:_} (D:Data P) (j:_) (v) {s:_} [hs:∀ v,(toHCParam s (D.paramW v)).HasGap D.h]
instance : (D.spaceW D.m).IsStd:=isStd_signedSpace (funext (by simp [signsW,← r_add]))
lemma varsigma_add_w_gap τ p:ite (p < D.posRank j) (D.h₂≤ D.rowParameter τ p+D.w j τ) (D.rowParameter τ p+D.w j τ≤ -D.h₂):=by obtain _:=D.w_add_gap_le τ j,(D.w_add_gap_le τ · j);grind [rowParameter,(D.nat_le_of_hasLogBound:D.h≤ D.w j τ)]
grind_pattern varsigma_add_w_gap => D.rowParameter τ p,D.w j τ
instance hasGap_signsY_paramW:(@toHCParam D.RowIndex (D.signsY 0) (D.paramW v)).HasGap D.h:=D.hasGap_gridParam v false 0 0
instance hasGap_paramW:(toHCParam (D.signsW j) (D.paramW v)).HasGap D.h:={D.hasGap_signsY_paramW v with gap:=mod_cast by have:=D.varsigma_add_w_gap j v;grind [paramW,signsW]}
lemma isCuspKernel_paramW:IsCuspKernel D.h₂ (typeKernel D.paramW s):=isCuspKernel_typeKernel
 (hs · |>.mono (by simpa [↓card_rowIndex,h,two_mul] using D.le_of_hasLogBound))
instance {V}:Module.Finite ℂ (@D.principalForms _ s V):=V.finite_levelSpace D.isCuspKernel_paramW ⟨_,isOpen_levelOf⟩
end Data
open Finset Fint
lemma Data.isCentralProj_e₀ {P} (D:Data P):IsCentralProj D.e₀:=isCentralProj_sum_tupleIdem
lemma Data.reflectionSum_mul_e₀ {P} (D:Data P) {x} i {χ l} (hχ : χ ^ P.Mω D.s=1) (hl:l≠0) (e:x i=reflectionSum χ l):piTensorElem x*D.e₀=0:=by erw [mul_sum,sum_map,sum_eq_zero fun _ o↦piTensorElem_mul_eq_zero i (e ▸ reflectionSum_mul_labelIdem (((mem_filter.1 (Fintype.mem_piFinset.1 o _)).2.1 _).2 _ (charName_pow_eq_one hχ)) hl)]

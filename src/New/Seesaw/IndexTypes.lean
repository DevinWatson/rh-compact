import Lib.General.Groups.CentralConvolution -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import New.Data.Weights
section
open Polynomial Finset Nat Fint Fintype Real minpoly ComplexOrder AlgebraicClosure
variable {k} [Field k] [Finite k] {c:k[X]} (a:kˣ) {r}
def IsPrimitiveLabel r (c:k[X]):=IsLabel r c∧Irreducible c∧∃ ξ : AlgebraicClosure k,c.aeval ξ = 0∧IsPrimitiveRoot ξ (.card k^r - 1)
lemma IsPrimitiveLabel.scaleRoots {M} (ha:a.1^M=1) (hM:M^2∣.card k - 1):IsPrimitiveLabel r c→ IsPrimitiveLabel r (c.scaleRoots a):=fun ⟨L@⟨_,_,rfl,z⟩,I, ξ,w,h⟩↦⟨L.scaleRoots a,I.map (scaleRootsEquiv a),_,scaleRoots_aeval_eq_zero w,h.eq_orderOf ▸ .iff_orderOf.2 ((Commute.all ..).orderOf_mul_eq_right_of_forall_prime_mul_dvd (h.isOfFinOrder (sub_ne_zero_of_lt (root_pow_card_pow_pred_eq_one I z w).2)) fun _ _ d↦by grw [d,← sq,orderOf_dvd_of_pow_eq_one (by rw [← map_pow,ha,map_one]),hM,← h.eq_orderOf,sub_one_dvd_pow_sub_one])⟩
lemma IsPrimitiveLabel.isPrimitiveRoot_prod_roots (hc:IsPrimitiveLabel r c):IsPrimitiveRoot (c.aroots (AlgebraicClosure k)).prod (.card k - 1)∧∃ e,∀ ξ∈c.aroots (AlgebraicClosure k), ξ ^ e=(c.aroots _).prod:=have ⟨⟨_,_,rfl,z⟩,I,_,w,h⟩:=hc
 have e {ξ} (o:c.aeval ξ = 0) : ξ ^ _=(c.aroots _).prod:=by simp [aroots_eq_frobenius_orbit I o,prod_pow_eq_pow_sum,← range_val]
 ⟨e w ▸ h.pow (by grind [root_pow_card_pow_pred_eq_one I z w]) (geom_sum_mul_of_one_le Fin.pos' _).symm,by aesop⟩
noncomputable def goodTuples {ι} [Fintype ι] {k : ι→ _} [∀ w,Field (k w)] [∀ w,Finite (k w)] M r:={c∈Fintype.piFinset fun w↦monicsOfDegree (k w) r | (∀ w,IsLabel r (c w)∧∀ x,x^M=1→ ¬(c w).IsRoot x)∧∃ w,IsPrimitiveLabel r (c w)}
lemma s23_p8 {k n a} [Field k] [Finite k] [Fintype n] (hr:Fintype.card n=3^(a+1)) (hq:9∣.card k - 1) c {S T:Set k[X]} (hS:S.Subsingleton) (hT:T.Subsingleton):∃ P,(IsPrimitiveLabel (Fintype.card n) c→ IsPrimitiveLabel (Fintype.card n) P∧P∉S∪T)∧∀ g,¬Irreducible g.1.charpoly→ (labelIdem n c).coeff g=(labelIdem n P).coeff g:=by_cases (fun ⟨hc,hi, ξ,hξ,h⟩↦have ⟨χ,m,hx⟩:=(reindex_equiv (charName (faithfulChar k))).2.1.1 (by_contra fun _↦(@Nat.card_le_card_of_injective (rootsOfUnity 3 k) _ _ (c.scaleRoots ·.1∈S) fun x y _↦by
    choose l hl e using exists_pow_card_pow_eq_of_root (hi.map (scaleRootsEquiv _))
      (scaleRoots_aeval_eq_zero hξ) ((by grind
      [Set.Subsingleton]:c.scaleRoots x.1=c.scaleRoots y.1) ▸ scaleRoots_aeval_eq_zero hξ)
    cases frobenius_conj_pow_injOn 1 hq (hr ▸ h) prime_three (by simpa [scaleRootsEquiv,hc.2,hr] using hl) Fin.pos'
      (by simpa [mul_pow,← map_pow,(mem_rootsOfUnity' ..).1] using (e ▸ pow_right_comm _ 3 _ :))
    aesop (add simp [IsLabel,aeval_def])).not_gt (by
    erw [IsCyclic.card_powMonoidHom_ker,Nat.card_units,gcd_eq_right (by lia)];simp) : ∃ x∈rootsOfUnity 3 k,c.scaleRoots x∉_);⟨_,(⟨·.scaleRoots _ congr($m) hq,hx⟩),fun g _↦.symm (by_contra fun z↦by
  simp_all [MulEquiv.map_eq_one_iff,← map_pow,← labelChar_mul_det hc,mul_right_eq_self₀,labelIdem,IsLabel.scaleRoots,hc.1];choose P j i p using isCuspidal_greenTau.exists_charpoly_eq_pow z.1.2;obtain ⟨⟨_ | _⟩⟩:=(dvd_prime_pow prime_three).1 ⟨_,by simpa [hr] using congr(natDegree $p)⟩,g.det_ne_zero <;> simp_all [Matrix.det_eq_sign_charpoly_coeff,pow_add,pow_mul',coeff_zero_eq_eval_zero,← χ.pow_apply',MulChar.one_apply])⟩) (⟨c,·.elim,by simp⟩)
lemma bad_share_le {n ι} [Fintype n] [Fintype ι] {k : ι→ _} [∀ w,Field (k w)] [∀ w,Finite (k w)] {q M r f:ℕ} [NeZero M] (ε L:ℝ) (hq:∀ w, .card (k w)=q) (hr:card n=r) (hf:card ι = f) (hn:1 < r) (h2:r < q) (hε : ε≤ 1) (hs:(1+M+2*r) / q≤ ε) (hL:2*r*(2*(r * .log q)+1)*L≤ f):((1 - ∑ c∈goodTuples M r,tupleIdem (k:=k) n c).coeff 1).re≤ f * ε + exp (-L):=by
  rw [← le_div_iff₀' (by positivity)] at hL;let m:ℝ := (1 - r / q) / q^r;have h1:=hn.trans h2;obtain ⟨_:0≤ m,_⟩:=by simp [field,h2.le],one_lt_pow hn.ne_bot h1
  have B w : #{c∈monicsOfDegree (k w) r | ¬IsPrimitiveLabel r c}•m≤ 1 - L / f:=by
    grw [hL,div_right_comm,div_self_le_one,(by simp [field]:m≤ 1 / ↑(q^r)),nsmul_eq_mul,filter_not,cast_card_sdiff (by simp),sub_mul];gcongr;simp_all [monicsOfDegree,ofEquiv_card,field];field;grw [(by lia:q^r≤ (q^r - 1)*2),cast_mul,le_totient_mul_log,← (@hasEnoughRootsOfUnity (k w) _ _ ⟨by simp [Ne.pos,hn.ne_zero,← hq w]⟩).1.choose_spec.card_primitiveRoots,sub_le] <;> simp [field,← cast_mul, *];apply card_le_mul_card_image_of_maps_to (f:=minpoly _) <;> simp_intro ξ g [monicsOfDegree,IsPrimitiveLabel,IsLabel, *];obtain ⟨⟨⟩,⟨_,d⟩,i⟩:=hq w,(pow_pred_eq_one_iff ‹_›).1 g.1,(isAlgebraic _).isIntegral.1 ξ
    have:=(g.2 _ (root_pow_card_pow_pred_eq_one (irreducible i) (by aesop) (by simp)).1).antisymm
      (pow_sub_one_dvd_pow_sub_one _ ((root_pow_card_pow_eq_self_iff (irreducible i) (by simp)).1 d))
    simp_all [monic,irreducible];use Nat.pow_right_injective h1 (by lia), ξ,by simp
    grw [card_le_degree_of_subset_roots (p := ξ.map (algebraMap ..)) fun _↦_] <;> aesop
  refine' (_:_→ _) (prod_le_prod₀ (by grind) fun w _↦show 1 - ε≤ #(monicsOfDegree _ r \ ((insert 0 (nthRoots M (1:k w)).toFinset).image₂ ((X - C ·) · * ·) (monicsOfDegree _ (r - 1))∪(range r).biUnion fun d↦(monicsOfDegree _ ((r - d) / 2)).image₂ (· ^ 2 * ·) (monicsOfDegree _ d)))•m by
    grw [← hs,nsmul_eq_mul,← sdiff_inter_self_left,cast_card_sdiff,inter_subset_right,card_union_le,card_image₂_le,card_insert_le,Multiset.toFinset_card_le,card_nthRoots,card_biUnion_le,card_image₂_le,sum_le_card_nsmul _ _ (q^(r - 1))] <;> simp [monicsOfDegree,ofEquiv_card,← hq w,pow_sub₀,hn.le,field,← pow_add,pow_le_pow_iff_right₀ one_lt_card];nlinarith;lia)
  grw [prod_smul,← card_piFinset,card_le_card_sdiff_add_card,add_smul,card_piFinset,← prod_smul,B,card_le_card,card_nsmul_le_sum (goodTuples M r) (tupleIdem n · |>.coeff 1
    |>.re) _ fun c g↦mod_cast (prod_le_prod₀ (by simp_all) fun w _↦show (m:ℂ)≤ _ by
    obtain ⟨⟨⟩,l,_⟩:=hr,(mem_filter.1 g).2.1 w;simpa [labelIdem,m,← hq w,l] using (labelChar_degree_bounds _ l).2).1] <;> simp_all [goodTuples,sq,monicsOfDegree,NeZero.pos,subset_iff,↓← dvd_iff_isRoot]
  grind [one_add_mul_sub_le_pow, @one_sub_div_pow_le_exp_neg f _ (hL.trans (by bound))];refine' fun c g _ _ w↦⟨⟨_,fun Q q↦by_contra (let ⟨_,_,_,h⟩:=Q.exists_monic_irreducible_factor ·;((mul_dvd_mul h h).trans q).rec _),_⟩,_⟩ <;> grind [Irreducible.natDegree_pos,Monic.natDegree_mul,monic_X_sub_C,natDegree_X_sub_C, =_ X_dvd_iff,monic_X,natDegree_X,dvd_def,Monic.mul,→ Monic.of_mul_monic_left]
end
noncomputable section
open Ideal Nat AutChar Finset Fint MulChar NeZero NumberField Parameters Polynomial
variable {P} (D:Data P) {w:FinPlace D.E} (a n j:ℕ) {S T α : Type}
namespace Data
instance hasLogBound_varpi (v:D.Φ) (u) :
 D.HasLogBound u (v (P.ϖ D.s)) (ite u 12 10*D.logX):=by
 obtain ⟨hz,e⟩:=isPrimitiveRoot_zeta.map_of_injective v.embedding.injective,v.pos_iff.2 (P.relDifferentGen_ne_zero _)
 simp [↓infinitePlace_apply_varpi,← v.norm_embedding_eq,← eval_map_apply,← expand_towerDeg_cyclotomic,← derivative_map,derivative_expand,hz.norm'_eq_one out,pos, -norm_pos_iff] at *
 exact Real.exp_log e ▸ .of_mem_Icc (a:=by grind [Data,c,single_le_sum,(mem_primitiveRoots one_le).2 (hz.pow one_le (mul_comm ..))])
instance hasLogBound_rootDisc (u):D.HasLogBound u D.rootDisc (ite u 12 10*D.logX):=have:=(D.hasLogBound_varpi · u |>.1);⟨by split <;> apply le_of_pow_le_pow_left₀ (ne D.f) <;> simp_all [↓pow_abs,↓← prod_varpi_eq_rootDiscr_pow,abs_prod,← Finset.card_univ,← prod_const,prod_le_prod₀,Real.exp_pos,rootDiscr_pos,le_of_lt]⟩
abbrev piGBar:=star (algebraMap _ (𝓞 D.E) D.piG)
def IsChosen (w:FinPlace D.E):=D.piGBar∈w.1
protected abbrev ChosenPlace i:={w:FinPlace _ // D.piGBar∈w.1∧↑(D.g i)∈w.1}
lemma piGBar_mul_star:D.piGBar*star D.piGBar=D.gProd:=by
 ext;simpa [gProd,map_star_CM,mul_comm] using! congr(algebraMap P.K D.E $D.norm_piG)
@[simp] lemma piG_ne_zero:D.piG≠0:=(by simpa [·,ne] using D.norm_piG)
lemma piGBar_ne_zero:D.piGBar≠0:=by simp
lemma exists_cofactor {i}:∃ c:ℕ,D.piGBar*star D.piGBar=D.g i*c∧(D.g i).Coprime c:=⟨D.g i.rev,by rw [piGBar_mul_star,gProd];grind [coprime_primes,g_prime,g_injective]⟩
lemma isChosen_iff:D.IsChosen w↔∃ i,D.IsChosen w∧↑(D.g i)∈w.1:=by
 simpa using (w.2.2 <| mod_cast D.piGBar_mul_star ▸ mul_mem_right _ _ ·)
lemma q_eq_g {i} {w:FinPlace D.E} : ↑(D.g i)∈w.1→ w.q=D.g i:=q_eq_of_modEq_one (g_modEq_one ..)
lemma finite_isChosen :
 {w | D.IsChosen w}.Finite:=by simp [IsChosen,← dvd_span_singleton,finite_factors]
lemma v6 (h:D.IsChosen w):∃ T:MulChar (ResField w) ℂ,orderOf T =
 P.Mω D.s^2:=exists_mulChar_orderOf _ (by grind [isChosen_iff,q_eq_g,dvd_g_sub_one,card_ResField,card_eq_fintype_card]) (Complex.isPrimitiveRoot_exp _ out)
def ω w:=if h:D.IsChosen w then (D.v6 h).choose^P.Mω D.s else 1
lemma orderOf_ω (h:D.IsChosen w):orderOf (D.ω w)=P.Mω D.s:=by
 simp [ω,orderOf_pow,(v6 ..).choose_spec.trans (sq _), *,ne]
@[simp] lemma omega_eq_one_of_not_isChosen : ¬D.IsChosen w→ D.ω w=1:=(dite_eq_right ·)
lemma omega_zpow_mul_pow_eq_one {ψ} (n:ℤ) (h : ψ w=1):(D.ω ^ n * ψ) w^P.Mω D.s=1:=by
 by_cases D.IsChosen w <;> simp_all [← @orderOf_ω _ _ w]
lemma p8:∃ μ,HasWeight μ (-a*D.w 0 ·) (D.ω ^ n):=exists_hasWeight_of_prod_eq_one (S:=D.finite_isChosen.toFinset) (by aesop) fun ⟨_,_⟩ U↦by
  obtain ⟨_, -,rfl⟩:=exists_zeta_pow_eq
    (.of_pow ((pow_torsionOrder_eq_one _ (algebraMap_mem_Ô.1 U)).substr .one) out)
  simp_all [↓← map_pow,w,b₁,b₂, ω,prod_eq_one,↓zpow_mul,↓zpow_natCast,pow_add,roundUp,pow_mul,pow_right_comm,← Submonoid.one_def,pow_apply',ne,pow_right_comm _ _ D.N₁,isPrimitiveRoot_zeta.1,↓inv_pow,pow_eq_pow_of_modEq N₁_mul_d_dvd_M_omega.modEq_zero_nat]
  simp [↓prod_phi_eq_norm,isPrimitiveRoot_zeta.norm_eq_one (by grind [Parameters]:D.N₁≠2) (irreducible_cyclotomic ..)]
def muFlat:=(D.p8 1 0).choose
def χ := (D.p8 0 1).choose
lemma h5:D.muFlat.HasWeight (-D.w 0 ·) 1:=by grind [muFlat,pow_zero]
lemma chi_hasWeight:D.χ.HasWeight 0 D.ω := by rw [Pi.zero_def];grind [χ,pow_one]
structure Pair where
 ν : AutChar D.E
 c:D.Φ→ ℕ
 (ψ z) hasWeight : ν.HasWeight (-c ·) ψ
 ψ_eq_one w : ¬D.IsChosen w→ ψ w=1
 z_mem:z∈Set.Icc 1 D.t
 le_c v:z≤ c v
 c_le v:c v≤ 4*D.b
def rowParameter v i:=ite (i+1 < D.k) (D.k / 2 - 1 - i:ℤ) (D.h₂ - D.w (i+2 - D.k) v)
instance {u}:D.HasLogBound u (P.bigOmega D.s) (ite u 0 (-13*D.logX)):=bigOmega.eq_1 .. ▸ .of_mem_Icc (a:=by grind [Data,c,sum_nonneg])
def logLevelTarget:=D.m*((∑ v, .log (D.nominalWeight v)) / D.f)+(D.m - 1) * .log (D.gProd*D.rootDisc / (2 * .pi)) - 15 / 2*D.logB
lemma p0:D.logLevelTarget∈Set.Icc (D.m*D.logB) (29*D.m*D.logB):=by
 constructor <;> [grw [logLevelTarget,← (D.le_of_hasLogBound:D.b^2≤ _*_ / _),← (D.le_of_hasLogBound:1≤ D.nominalWeight _)];grw [logLevelTarget,(D.le_of_hasLogBound:_*_ / _≤ D.b^27),(D.le_of_hasLogBound:D.nominalWeight _≤ D.b^2)]] <;>
  simp [HasLogBound.pos D] <;> grind [Data,(D.le_of_hasLogBound:99*D.logB≤ D.m*D.logB)]
def N:=(D.exists_prime_window _ (Set.Icc_subset_Icc D.le_of_hasLogBound D.le_of_hasLogBound D.p0)).choose
lemma N_prime:D.N.Prime:=by grind [N]
lemma N_modEq_one:D.N≡1 [MOD D.cycloConductor]:=by grind [N,ModEq.of_dvd,N₁_mul_d_dvd_M_omega,sq]
lemma log_N_mem_window :
 .log D.N∈Set.Icc D.logLevelTarget (D.logLevelTarget + √D.logB):=by grind [N]
lemma log_N_mem_Icc : .log D.N∈Set.Icc (D.m*D.logB) (30*D.m*D.logB):=by
 grind [N,D.p0,(D.le_of_hasLogBound : √D.logB≤ D.m*D.logB)]
instance {u}:D.HasLogBound u (.log D.N) (D.logX / 2+D.logB.log+ite u 32 0) := .of_mem_Icc _ _ D.log_N_mem_Icc
instance : Fact D.N.Prime:=⟨D.N_prime⟩
instance : D.HasLogLower D.N (101*D.logB):=⟨(Real.le_log_iff_exp_le (HasLogBound.pos D)).1 D.le_of_hasLogBound⟩
lemma c5:∃ π : 𝓞 D.E, π * star π = D.N:=(Prime.sq_add_sq ((D.N_modEq_one.of_dvd (by grind [Parameters])).trans_ne nofun)).rec fun a ⟨b,
  h⟩↦StablyUnram.exists_i_c₀.imp' (a+b * ·) (h ▸ by simp;grind)
def π := D.c5.choose
lemma π_mul_star:D.π * star D.π = D.N:=by grind [π]
structure TameChar where
 toAutChar:AutChar D.E
 Q:Finset _
 (ψ) hasWeight:toAutChar.HasWeight 0 ψ
 ψ_eq_one:∀ w∉Q, ψ w=1
 star_notMem:∀ w∈Q,star w∉Q
 coprime:(D.gProd*D.N).Coprime (∏ w∈Q,w.q)
abbrev TameChar.levelNorm {D} (ϑ : @TameChar P D):=∏ w∈ϑ.Q,w.q
structure Twist extends D.TameChar where psi_ne_one:∀ w∈Q, ψ w≠1
instance : One D.Twist:=by use! 1, ∅,1, .one <;> simp
instance : Coe D.Twist D.TameChar:=⟨Twist.toTameChar⟩
abbrev TameChar.one {D} : @TameChar P D:=Twist.toTameChar 1
def μ₀:=D.muFlat*(WeilData.upsilonU1^(-D.h:ℤ)*D.χ)^j
lemma mu₀_hasWeight:(D.μ₀ j).HasWeight (-D.w j ·) (D.ω ^ (j:ℤ)):=by
 convert! D.h5.mul
  (((WeilData.hasWeight_upsilonU1_zpow _).mul D.chi_hasWeight).zpow j) <;> simp;grind
def liftChar ϑ j:=D.μ₀ j*TameChar.toAutChar ϑ
def liftTamePart ϑ (j:ℕ):=D.ω ^ (j:ℤ)*TameChar.ψ ϑ
instance hasWeight_liftChar {ϑ j}:(D.liftChar ϑ j).HasWeight (-D.w j ·)
 (D.liftTamePart ϑ j):=by simpa using! (mu₀_hasWeight ..).mul ϑ.hasWeight
abbrev LiftIndex:=Set.Icc 1 D.m
@[instance_reducible] def _root_.BlockIndex (S T:Type) | 0 => S | j+1 => BlockIndex S T j⊕T
def _root_.BlockIndex.firstBlock:∀ j,S ↪ BlockIndex S T j | 0 => .refl _ | j+1 => (BlockIndex.firstBlock j).trans .inl
def _root_.BlockIndex.equivSum (ν : S≃α):∀ j,BlockIndex S T j≃α⊕Fin j×T
 | 0 => ν.trans (.symm (.sumEmpty ..))
 | j+1 => (Cardinal.eq.1 (by simp! [(BlockIndex.equivSum ν j).cardinal_eq];ring)).some
variable [Fintype S] [Fintype T] {P:Parameters} (D:Data P) (j:ℕ)
instance _root_.instFintypeYT:∀ j,Fintype (BlockIndex S T j) | 0 => ‹_› | j+1 => @instFintypeSum _ T (instFintypeYT j) _
@[simp] lemma _root_.BlockIndex.card:Fintype.card (BlockIndex S T j)=Fintype.card S+j*Fintype.card T:=by simp [Fintype.card_congr (BlockIndex.equivSum (.refl _) j)]
def ϱ := D.m / 2 - 1
abbrev InitIndex:=Fin (D.n j - 1)
abbrev X:=D.InitIndex j⊕Unit
abbrev shape:Shape:=⟨D.ϱ,D.X 0, .inr ()⟩
@[reducible] def RowIndex:=D.shape.BesselIndex deriving DecidableEq,Fintype
abbrev Y:=BlockIndex D.RowIndex (Fin D.t) j
lemma card_rowIndex:Fintype.card D.RowIndex=D.r:=by simp;grind [ϱ,n]
instance {u l} [D.HasLogBound u D.r l]:D.HasLogBound u (Fintype.card D.RowIndex) l:=D.card_rowIndex ▸ ‹_›
def basisNumber:=Fintype.equivFinOfCardEq D.card_rowIndex
def paramW τ i:=2*D.rowParameter τ (D.basisNumber i)
def entrySign:ℕ→ ℕ→ ℕ→ ℤˣ | o+1,0,a => -entrySign o 0 a | o,j,a => (-1)^(o+a+min (a - o) j)
lemma ite_odd_eq_sub_emod (y:ℤ):ite (j % 2=1) (y - 1) y=y - j % 2:=by lia
def signsW i:=ite (D.posRank j≤ D.basisNumber i) (-1:ℤˣ) 1
def chosen (x : Σ i,D.ChosenPlace i):=x.2.1
abbrev G:=∀ x,GL D.RowIndex (ResField (D.chosen x))
instance (i):Fintype (D.ChosenPlace i):=(D.finite_isChosen.sep _).fintype
def goodTupleFamilies:=(Fintype.piFinset fun _↦goodTuples (P.Mω D.s) (Fintype.card D.RowIndex)).map (Equiv.piCurry fun i w↦Polynomial (ResField (D.chosen ⟨i,w⟩))).symm.toEmbedding
def e₀:=∑ c∈D.goodTupleFamilies,tupleIdem D.RowIndex c

import Lib.General.LinearAlgebra.SmoothMatrices -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.DiscreteSeries.FlenstedJensen.FlenstedJensenInvariance
import Lib.DiscreteSeries.Haar.RegularRepL2
import Lib.DiscreteSeries.Rigidity.AnalyticVectors
section
seal Finset.univ Finset.sum Finset.prod
open Matrix Finset Complex Topology Circle Filter MeasureTheory Metric ComplexConjugate Norms.L2Operator ContinuousLinearMap U
variable {n Φ} [Fintype n] [Fintype Φ] (ε ε':n→ ℤˣ) (o:n→ ℤ)
attribute [local simp] norm_coe prod_eq_zero_iff mul_mem Pi.mul_def IsBorelMatrix.mul mul_zpow diagonal_mem_blockDiagAlg IsBorelMatrix
attribute [local simp low] diagChar diagTorus mem_blockDiagAlg BlockTriangular.eq_1
@[simp] noncomputable abbrev lowerMask:=entryMask fun i j↦o j < o i∧ε i = ε j
noncomputable def lowerLiePart (c:ℂ := 2⁻¹):=(1 - mulLeftRight ℝ _ (signMatrix ε) (signMatrix ε)*starL' (A:=Matrix n n ℂ) ℝ)*(lowerMask ε' o+c•entryMask Eq).restrictScalars ℝ
lemma lowerLiePart_mem_unitaryLie c Z:lowerLiePart ε ε' o c Z∈unitaryLie (signMatrix ε) :=
 ext (by simp [lowerLiePart,signMatrix];ring;norm_cast;simp)
lemma exists_borel_chart (L:_→L[ℝ] _) {E} (hE:HasStrictFDerivAt E (.id ℝ _) 0) (m:∀ Z,E (L Z)∈blockDiagAlg ε∧lowerMask ε o (L Z)=lowerMask ε o Z) (z:E 0=1:=by simp):∃ ψ,(HasFDerivAt ψ (.id ℝ _) 1∧ψ 1=0)
  ∧∀ᶠ y in 𝓝 1,y∈blockDiagAlg ε→ letI a:=E (L (ψ y));letI b:=1+(1 - L) (ψ y)
    IsBorelMatrix o b∧(a∈blockDiagAlg ε∧b∈blockDiagAlg ε)∧y=a*b:=by
  have h:=(((L.map_zero ▸ hE).comp 0 L.hasStrictFDerivAt).mul' (.const_add 1 (1 - L).hasStrictFDerivAt)).congr_fderiv (by aesop:_=(1:_≃L[ℝ] _).toContinuousLinearMap);use ?_,by simpa [z] using! And.intro h.to_localInverse.hasFDerivAt h.localInverse_apply_image
  filter_upwards [h.eventually_right_inverse.filter_mono (by aesop),Units.nhds 1] with y
  generalize h.localInverse _ _ _ y=x;rintro rfl d k;have:=mul_mem (blockDiagAlg.inv_mem (m x).1) k;simp_all [isUnit_iff_isUnit_det,funext_iff];grind
variable {ε ε' o M X} [AddCommGroup M] [Module ℂ M] {u ρ x : Φ→ _} {F w P g} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X] (ho:o.Injective)
lemma hFR {E} [NormedAddCommGroup E] [NormedSpace ℂ E] f (D:E→ E→L[ℂ] X) (hD:Continuous D) (h:∀ Y t,HasDerivAt (fun t:ℝ↦f (t•Y)) (D (t•Y) Y) t):HasFDerivAt f (D 0) 0:=by simpa [curveIntegral_segment,AffineMap.lineMap,fun Y↦intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _↦h Y t) (Continuous.intervalIntegrable (by fun_prop) 0 1)] using HasFDerivAt.curveIntegral_segment_source (a:=0) hD
@[fun_prop] lemma continuous_weightMinors {X w} [TopologicalSpace X] {f:X→ Matrix n n ℂ} (hf:Continuous f) (h:∀ a,(f a).det≠0):Continuous (weightMinors w <| f ·) := .of_at (by fun_prop (disch:=tauto))
@[simp] lemma kTypeNormSq_pos (w:HCParam ε):0 < w.kTypeNormSq:=integral_pos_of_integrable_nonneg_nonzero (x:=1)
 (by fun_prop (disch:=simp)) integrable_of_compactSpace (by simp_intro _) (by simp)
@[simp] lemma isBorelMatrix_diagonal (s:Circle):IsBorelMatrix o (diagonal (s^o ·)):=by simp
lemma exists_analytic_path (hε : ε'=1∨ε' = ε) g (hg : ↑g∈blockDiagAlg ε'):∃ c:ℝ→ USign ε,c 0=1∧c 1=g∧(∀ t,AnalyticAt ℝ (c · |>.1.1) t)∧∀ t,↑(c t)∈blockDiagAlg ε':=have := @NormedSpace.exp_analytic
  by obtain ⟨rfl | rfl,X,Y,_⟩:=hε,exists_eq_expU_mul_expU g <;> [use fun t↦expU (t•X)*expU (t•Y);(cases exists_expU_eq_maxCompactU ⟨g,mem_maxCompactU.2 hg⟩;use (expU <| ·•‹_›))] <;>
    simp_all [mem_blockDiagAlg_iff_commute,Commute.exp_right,Commute.smul_right] <;> fun_prop
lemma IsHolOfWeight.continuous:IsHolOfWeight ε o u F→ Continuous F:=fun ⟨_,f⟩↦by
 choose a e using by simpa using (f · 1)
 exact ((AnalyticOnNhd.continuousOn fun _↦id).comp_continuous (by fun_prop) a).congr e
lemma IsHolOfWeight.apply_mul_diagTorus (hF:IsHolOfWeight ε o u F) h t:F (h*fun _↦diagTorus ε t)=(∏ τ,∏ i,(t i).1^u τ i)*F h:=hF.elim fun _ f↦by rcases f h fun _↦diagTorus ε t,f (h*fun _↦diagTorus ε t) 1;simp_all
include ho
lemma isHolOfWeight_weightMinors a (hw:∀ τ,IsKDominant ε' o (u τ)) (ha:a.det≠0:=by simp):IsHolOfWeight ε o u (fun g↦∏ τ,weightMinors (u τ) (a*g τ)) ε':=⟨∏ τ,(weightMinors (u τ) <|
  a*proj (R:=ℂ) τ ·),fun h b T k↦⟨by fun_prop (disch:=aesop),by simp_all [← mul_assoc,(hw _).weightMinors_mul_borel ho,field, -IsBorelMatrix]⟩⟩
lemma IsBorelMatrix.exists_eq_diagonal_exp {t : USign ε} (h : IsBorelMatrix o t) : ∃ θ : n→ ℝ,t=diagonal (cexp <| θ · * I):=⟨fun i↦(t.1 i i).arg,by ext i j;grind [diagonal_apply,ofReal_one,norm_mul_exp_arg_mul_I,norm_nonneg, @h.1 i j,by simpa [signMatrix,h.diag_ne_zero,field,inv_mat] using (And.intro congr(‖$(h.inv_apply_diag ho i)‖) (@h.inv.1 j i))]⟩
lemma HCParam.IsKHighest.isHolOfWeight_coeffMap {c : Φ→ USign ε→ M→ₗ[ℂ] X} (hx:∀ τ,(toHCParam ε' (-o)).IsKHighest (ρ τ) (u τ) (x τ)) (hd:∀ τ,(ρ τ).IsCoeffMap (c τ)) (ℓ : ContinuousMultilinearMap ℂ _ ℂ) (hc:∀ τ y,Continuous (c τ · y):=by dsimp;fun_prop):IsHolOfWeight ε o u (fun h↦ℓ fun τ↦c τ (h τ) (x τ)) ε':=by
  have hD τ Y (_:Y∈blockDiagAlg ε'∧Y.BlockTriangular o) : ρ τ Y (x τ)=(∑ a,u τ a*Y a a)•x τ := by simp [(ρ τ).apply_eq_sum Y,sum_smul];rcongr a;rw [sum_eq_single a] <;> simp_all [IsKHighest];module;grind
  let P x:={(h,b):USign ε×_ | IsBorelMatrix o b∧(↑h∈blockDiagAlg ε'∧b∈blockDiagAlg ε')∧blockDiagPart ε' x=h*b}
  choose G hG using fun τ y↦((P y).pairwise_eq_iff_exists_eq fun (h,b)↦diagChar (u τ) b•c τ h (x τ)).1 fun (h',_) ⟨q,_,f⟩ (h,_) ⟨p,_,e⟩ _↦by
    obtain ⟨t,rfl⟩:=mul_left_surjective h h';simp [e,mul_assoc] at f;have ⟨θ,z⟩:=(by simpa [q.2,f, -IsBorelMatrix] using p.mul q.inv :).exists_eq_diagonal_exp ho;let Y:unitaryLie (signMatrix ε):=⟨diagonal (θ · * I),by simp [unitaryLie,signMatrix,mul_comm]⟩;have d {c} s:=((hasDerivAt_mul_const c).const_sub c).cexp.comp_ofReal.smul (hd τ h Y (x τ) s);have:=is_const_of_deriv_eq_zero (d · |>.differentiableAt) (d · |>.deriv.trans (by
      simp [*,Y];module)) 1 0
    simp_all [exp_sum,exp_int_mul,show expU Y=t by
      ext:2;simp [*,Y,exp_diagonal,exp_eq_exp_ℂ]];module
  obtain ⟨V, ψ,⟨d,z⟩,r⟩:=lowerLiePart_mem_unitaryLie ε ε' o 0,exists_borel_chart ε' o (lowerLiePart ε ε' o 0) hasStrictFDerivAt_exp_zero
    fun Z↦by use mem_blockDiagAlg_iff_commute.2 (.exp_right (ext ?_)) <;> simp [lowerLiePart,signMatrix] <;> grind
  have K τ y:=fun (⟨(h,b),p,m,f⟩:(P y).Nonempty)↦
    let A:=blockDiagPart ε'∘L mulLeftRight ℂ _ h.1.1⁻¹ b⁻¹;have a:A y=1:=by simp_all [A, -mem_blockDiagAlg]
    And.imp_left ((a ▸ (z ▸ DifferentiableAt.smul (c:=fun Z↦diagChar (u τ) ((1+Z) ⊙ b)) (by simp;fun_prop (disch:=simp)) (hFR (fun Z↦c τ (h*expU ⟨_,V Z⟩) (x τ)) (fun Z↦(c τ (h*expU ⟨_,V Z⟩)∘ₗ (ρ τ).ρ.flip (x τ)).toContinuousLinearMap∘L lowerMask ε' o) (by simp [continuous_clm_apply];fun_prop) (by simpa (disch:=simp;lia) [lowerLiePart,hD τ (_*_),signMatrix] using! (hd τ h ⟨_,V ·⟩ (x τ)))).differentiableAt).comp 1 ⟨1, .of_isLittleO d.isLittleO⟩).comp y A.differentiableAt).congr_of_eventuallyEq (eventually_and.1 (.mono (A.cont.tendsto' y 1 a r) fun y r↦have ⟨t,k,e⟩:=r (blockDiagPart_mem _)
      have q : (h*expU ⟨_,V _⟩,_)∈P y:=⟨t.mul p,k.imp (mul_mem m.1) (mul_mem · m.2),by simpa [A,m,p.2,mul_assoc] using congr(h * $e*b)⟩
      ⟨(hG τ _ _ q).symm.trans (by simp [↓t.mul_apply_diag ho p,lowerLiePart,signMatrix,a]),Exists.intro _ q⟩))
  use (ℓ fun τ↦G τ <| · τ),fun h b c k↦have q τ : (_,_)∈P _:=⟨c τ,k τ,by simp [k]⟩
    ⟨analyticAt_of_eventually_differentiable (nhds_pi.le ((eventually_pi fun τ↦(K τ _ ⟨_,q τ⟩).2.mono (K τ · · |>.1)).mono fun y d↦ℓ.analyticAt.differentiableAt.comp y (by fun_prop))),by simp [← hG _ _ _ (q _), ℓ.map_smul_univ]⟩
lemma eventually_exists_torus_entire_factor (hw:IsKDominant ε o w) (hP:P∈𝓝 1):∀ᶠ x in 𝓝 1,x∈blockDiagAlg ε→ ∃ A:ℂ→ _,∃ b∈blockDiagAlg ε,IsBorelMatrix o b∧(∀ s,AnalyticAt ℂ A s)∧A 0=1∧(∀ s∈closedBall 0 |1|,A s∈P)∧weightMinors w x=diagChar w b∧∀ s:Circle,letI d:=diagonal (s.1^o ·);d*x=A s*(d*b):=by
  let A Z s:=1+of fun i j↦s^(o i - o j).toNat*lowerMask ε o Z i j;have ⟨ψ,⟨d,z⟩,r⟩:=exists_borel_chart ε o ((lowerMask ε o).restrictScalars ℝ) (hasStrictFDerivAt_sub_const (-1))
    (by simp;grind);filter_upwards [r,d.continuousAt ((isCompact_closedBall 0
    |1|).eventually_forall_mem A P fun s _↦by convert hP;aesop)] with x r p hx
  have ⟨b,⟨a,c⟩,e⟩:=r hx;refine ⟨_,_,c,b,Differentiable.analyticAt (differentiable_pi.2 (by simp [A,differentiable_pi, -entryMask])),ext (by simp [A];lia),p, ?_, ?_⟩ <;> nth_rw 1 [e]
  simpa [↓hw.weightMinors_oppBorel_mul ho b.2 a (by rw [IsBorelMatrix,det_eq_prod_diag_of_blockTriangular (neg_injective.comp ho)] <;> simp <;>
    bound)] using hw.weightMinors_mul_borel ho (IsHermInvolution.det_ne_zero 1) c b
  simp_intro s [← mul_assoc];congr 1 with;simp [A,← zpow_natCast]
  grind [zpow_sub₀,coe_ne_zero,zpow_ne_zero]
lemma IsHolOfWeight.circle_mean_weightMinors (hF:IsHolOfWeight ε o u F ε') (hw:∀ τ,IsKDominant ε' o (u τ)) (hg:∀ τ,↑(g τ)∈blockDiagAlg ε') q (hq:AnalyticOnNhd ℂ q (closedBall 0 |1|)) (hε : ε'=1∨ε' = ε := by simp):∫ θ : UnitAddCircle,(letI s := θ.toCircle;F ((fun _↦diagTorus ε (s^o ·))*g)*((∏ τ,∏ i,(s.1^o i)^u τ i)⁻¹*q s.1))=q 0*(∏ τ,weightMinors (u τ) (g τ))*F 1:=by
  choose c z e m hc using (exists_analytic_path hε _ <| hg ·)
  obtain ⟨rfl,_,F',f⟩:=funext e,(hq ·),hF;have H s t:=f (diagTorus ε (s^o ·)*c · t);choose y a e using (by simpa [*] using And.intro (f 1 1) (H · · 1));have ⟨_,V,d,v⟩:=mem_pi'.1 (nhds_pi.ge y.1.eventually_analyticAt);simp [← e];refine congrFun (AnalyticOnNhd.eq_of_eventuallyEq (fun t _↦((IsAnalyticFamily.of_analyticAt (ι := fun θ↦(_,_,_)) ?_ (fun (a,b,c,z)↦F' (b*a)*(c*q z)) ?_).analyticAt_integral _).restrictScalars.comp (.pi (m · t))) (fun t _↦(?_:AnalyticAt ℂ (fun a↦q 0*(∏ τ,weightMinors (u τ) (proj (R:=ℂ) τ a))*F 1) _).restrictScalars.comp (.pi (m · t))) (.mono (.all fun τ↦(z τ ▸ (m τ 0).continuousAt.tendsto) (eventually_exists_torus_entire_factor ho (hw τ) (d τ))) fun t h↦?_)) 1 <;> try fun_prop (disch:=simp)
  choose A b k tb dA _ _ _ _ using (h · (hc _ _));have j s:=(H s t _ (tb · |> (isBorelMatrix_diagonal s).mul |>.inv) (by simp [hc,k])).2
  simp [-Matrix.mul_inv_rev,(tb _).2,IsBorelMatrix.inv_apply_diag ho,↓e, -IsBorelMatrix, *] at j ⊢;have:=(tb · |>.diag_ne_zero ho)
  convert integral_toCircle (hq.const_smul (R:=ℂ).mul fun s h↦.comp (v (by tauto)) (.pi
    (dA · s))).differentiableOn using 3 <;> simp [field, *]
lemma IsHolOfWeight.integral_mul_conj_weightMinors {w:HCParam ε} (hw:IsKDominant ε o w) (hF:IsHolOfWeight ε o (fun ()↦w) F ε) (c:Continuous F:=by simp;fun_prop (disch:=simp_all)):∫ k,F (fun _↦k)*conj (weightMinors w k.1) ∂haarK ε = w.kTypeNormSq*F 1:=(integral_eq_of_circle_mean (fun θ↦map_mul_left_eq_self _ (diagTorusK
  (_^o ·))) integrable_of_compactSpace fun k↦by simpa [← coe_inv_eq_conj] using (hF.circle_mean_weightMinors ho (by simpa) (by simp [← mem_maxCompactU]) _
  analyticOnNhd_const)).trans (by simp [← integral_complex_ofReal,conj_mul'])
end
section
open Matrix MeasureTheory ComplexConjugate ComplexOrder U
variable {n} [Fintype n] {ε l h} (hg : @HasGap n _ ε l h) (g:USign ε)
attribute [local simp] flenstedJensen dsCoeff ne_of_gt
attribute [local simp↓ ←] maxCompactU.coe_inv principalMinor_coe_inv integral_conj
lemma wUI w:weightMinors w g.1.1⁻¹=conj (weightMinors w g):=by simp [↓conj_weightMinors,weightMinors,← principalMinor_of_forall (p := ⊤)]
instance {J:Matrix n n ℂ}:SigmaCompactSpace (U J):=inferInstance
@[simp] lemma dsCoeff_one:l.dsCoeff 1=1:=by simp [RCLike.mul_conj,field];norm_cast
include hg
lemma dsCoeff_polar (p q:maxCompactU ε) {z:USign ε} (hz:z.1.1.PosDef):l.dsCoeff (p*z*q⁻¹ :)=(∫ u,weightMinors l.lowestKType (p*u.1)*conj (weightMinors l.lowestKType (q*u)) / weightMinors (-paramAddRho l) (u.1.1.1ᴴ * z*u) ∂haarK ε) / l.lowestKType.kTypeNormSq:=by rw [dsCoeff_eq_flenstedJensen hg (mem_maxCompactU.1 (p*q⁻¹).2),flenstedJensen,← integral_mul_left_eq_self _ q];simp [mul_assoc];simpa [mul_assoc] using hz.isAccretive.conjTranspose_mul_mul (k := ↑q⁻¹)
lemma dsCoeff_inv:l.dsCoeff ↑g⁻¹=conj (l.dsCoeff g):=by obtain ⟨k,z,⟨hz⟩⟩:=exists_polar g;obtain ⟨⟩:=dsCoeff_polar hg 1 k (z:=z⁻¹) (by simpa),dsCoeff_polar hg k 1 hz,(wUI <| ·⁻¹*z * ·);simp_all [mul_assoc,mul_comm]
@[simp] lemma dsCoeff_neg:(-l).dsCoeff g=conj (l.dsCoeff g):=by obtain ⟨k,z,⟨b⟩⟩:=exists_polar g;obtain ⟨⟩:=dsCoeff_polar hg k 1 b,dsCoeff_polar hg.neg k 1 b;simp_all [kTypeNormSq,(by grind [two_mul_paramAddRho,hg.neg,twoRho_neg,Pi.neg_def]:paramAddRho (-l) = -paramAddRho l)];norm_cast;simp [↓weightMinors_neg,↓wUI]
lemma dsCoeff_of_mem_maxCompactU {k} (hk:k∈maxCompactU ε):l.dsCoeff k=weightMinors l.lowestKType k:=by simp_all [mem_maxCompactU,
  by simpa using (isHolOfWeight_weightMinors hg.neg.1 k fun ()↦hg.isKDominant_lowestKType).integral_mul_conj_weightMinors hg.neg.1 hg.isKDominant_lowestKType]
end
section
open Matrix Norms.L2Operator MatrixOrder CStarAlgebra Finset Real Unitary Complex U CStarRing Sgn
variable {n} [Fintype.{0} n] {ε} (σ) (g : @USign n _ ε)
lemma norm_det_blockDiagPart : ‖(blockDiagPart ε g).det‖ = ‖principalMinor g (ε · = σ)‖ ^ 2:=by rw [twoBlockTriangular_det₀ _ (ε · = σ),(_:_*_=principalMinor g (ε · = σ)*principalMinor g (ε ·≠σ)),principalMinor_compl] <;> congr 2 <;> aesop (add simp [blockDiagPart,toSquareBlockProp,sq])
@[simp] lemma U.principalMinor_sign_ne_zero:principalMinor g (ε · = σ)≠0:=(by simpa [·] using norm_det_blockDiagPart σ g)
lemma sq_le_norm_det_blockDiagPart [Nonempty n]:(‖g.1.1‖ / 2)^2≤ ‖(blockDiagPart ε g).det‖ := by have ⟨k,z,hz,_⟩:=exists_polar g;have:=(cosh_log <| hz.eigenvalues_pos ·);simp_all [-prod_mul_distrib,← mem_maxCompactU,star,show blockDiagPart ε z=hz.1.cfc fun x↦2⁻¹*(x+x⁻¹) by rw [← hz.1.cfc_eq,cfc_const_mul ..,cfc_add ..,cfc_id' ..,cfc_inv_id _];simp [blockDiagPart_eq,inv_mat,hz.1.eq,← ext_iff],norm_mem_unitary_mul,mem_iff,← maxCompactU.coe_inv,IsHermitian.cfc, -conjStarAlgAut_apply, -ofReal_mul];have ⟨⟨i,_⟩,j,_⟩:=hz.1.spectrum_real_eq_range_eigenvalues ▸ And.intro (norm_mem_spectrum_of_nonneg z.1.1) (spectrum.inv₀_mem (norm_inv z ▸ norm_mem_spectrum_of_nonneg _ (CFC.inv_nonneg_of_nonneg _)));grw [← subset_univ {i,j},(by simp : ∀ a, ‖a‖≤ ‖a‖ + ‖a‖⁻¹)] <;> grind [one_le_cosh,sq]
end
section
open Set Matrix.Norms.L2Operator
attribute [-simp] finsum_eq_sum_of_fintype
variable {n:Type} [Fintype n] {ε} (l : @HCParam n ε)
@[simps] noncomputable def HCParam.dsCoeffSmooth:SmoothU ε ℂ := ⟨(l.dsCoeff ·),(SmoothPartitionOfUnity.exists_isSubordinate _ isClosedEmbedding_U.2 _ (fun _↦isOpen_analyticAt ℂ l.dsCoeff) (subset_iUnion_of_subset () (range_subset_iff.2 aDC))).elim fun f h↦⟨⟨_,(f.contMDiff_finsum_smul fun i _ x↦(h i x).restrictScalars.contDiffAt.contMDiffAt).contDiff⟩,
 funext (by simp [↓← finsum_smul,f.sum_eq_one])⟩⟩
@[fun_prop] lemma continuous_dsCoeff {X} [TopologicalSpace X] {f:X→ USign ε}:Continuous f→ Continuous (l.dsCoeff <| f ·):=(SmoothU.continuous l.dsCoeffSmooth).comp
end
section
open Matrix Filter Norms.L2Operator ContinuousMap GlModule U HCParam
variable {n} [Fintype n] {ε h} {l:n→ ℤ}
lemma exists_equiv_fin_lt_iff (hl:l.Injective):∃ e:Fin (Fintype.card n)≃n,∀ a b,l (e a) < l (e b)↔a < b:=⟨_,fun _ _↦lt_iff_lt_of_le_iff_le (@monoEquivOfFin n _ (.lift' l hl) _ rfl).2⟩
lemma casimir_dsCoeffSmooth {l : @HCParam n ε} [hg:l.HasGap h]:(rightDeriv ε ℂ).casimirK 1 l.dsCoeffSmooth=(l.casimirValue:ℂ)•l.dsCoeffSmooth:=by
  ext g;have ⟨_,hF,e⟩:=iAF g l analyticAt_const rfl;obtain ⟨⟨_,d,e'⟩,_⟩:=exists_contDiff_eventuallyEq hF.restrictScalars.contDiffAt,hg.neg.signs_one;let f:SmoothU ε _:=⟨_,⟨_,d⟩,rfl⟩
  have ⟨L, ψ⟩:∃ L:StrongDual ℂ _,l.dsCoeffSmooth.1 =ᶠ[_] L∘f.1:=⟨l.lowestKType.kTypeNormSq⁻¹•strongIntegral (haarK ε) (evalCLM ℂ), .mono (continuous_mat.tendsto _ (e.and (e'.and (tendsto_id.const_mul _ (isAccretive_blockDiagPart_inv_mul g).2.setOf_mem_nhds)))) (by simp +contextual [f,strongIntegral_eval,dsCoeff_eq_flenstedJensen hg (blockDiagPart_mem g),flenstedJensen,
    field])⟩
  suffices ((rightDeriv ε C(_,ℂ)).casimirK 1 f).1 g=((-l).compactForm.casimirKValue (paramAddRho l) : ℂ)•f.1 g by convert congr(L $this) <;> simp [casimir,(rDC _ (rDC _ ψ)).eq_of_nhds,↓ψ.eq_of_nhds,casimirKValue,casimirValue,twoRho_neg,← sub_eq_of_eq_add (two_mul_paramAddRho hg _)];grind [twoRho]
  ext k;exact ((rightDeriv ε _).onRange ⟨⟨(Germ.ofFun <| evalCLM ℂ k∘·.1),by simp⟩,by tauto⟩ fun _ _ h↦(rDC (f':=0) _ (Quotient.exact h.symm)).germ_eq.symm.trans (by simp)).rec fun σ s↦congr($((by simp [↓casimirK_one_adTwist,casimir,s] : LinearMap.rangeRestrict _ (casimirK _ _ f)=_).trans (IsKHighest.casimirK_eq_smul (σ := σ.adTwist k) (.of_E_eq_smul fun a b q o↦(s _ f).trans (Subtype.ext (Quot.sound (.mono (continuous_mat.tendsto _ ((e.and e').eventually_nhds.and (hF.congr e'.symm).eventually_analyticAt)) fun y ⟨hy,_,D⟩↦congr($(rDF D.hasFDerivAt (by tauto) _) k).trans (fBE 1 ((evalCLM ℂ k).hasFDerivAt.comp _ D.hasFDerivAt) o q ((y * ·)∘(k * · * k⁻¹)) (hy.mono (by intros;simp_all [hy.self_of_nhds,← mul_assoc,diagChar,
    field,hg.iKN.weightMinors_mul_borel hg.1]))))))))).1.value)
end
section
open Matrix MeasureTheory Finset Real ComplexOrder Norms.L2Operator PosDef U
variable {n} [Fintype n] {ε l h} (hg : @HasGap n _ ε l h) {c:ℕ} (hc:c≤ h) (g:USign ε)
lemma weightMinors_pos {z} (hz:PosDef z) w:0 < @weightMinors n _ w z:=by apply finprod_induction <;> simp_all [principalMinor,toSquareBlockProp,toBlock,det_pos,hz.submatrix,apply_ite]
include hg hc
lemma norm_dsCoeff_sq_mul_det_pow_le_one : ‖l.dsCoeff g‖ ^ 2 * ‖(blockDiagPart ε g).det‖ ^ c≤ 1:=by
 have d (g:USign ε) (p:g.1.1.PosDef) : ‖(blockDiagPart ε g).det‖ ^ c≤ ‖weightMinors (-paramAddRho l) g‖ ^ 2:=by
  let v i:=paramAddRho l i+ite True ↑c 0;have q:(blockDiagPart ε g).PosDef:=p.1 ▸ (by simp [blockDiagPart_eq,← inv_mat,p,PosDef.add,PosDef.smul])
  suffices ‖weightMinors v (blockDiagPart ε g)‖≤ ‖_*weightMinors (paramAddRho l) g*weightMinors v g⁻¹‖ by simpa [v,principalMinor_of_forall,↓weightMinors_add_ite,weightMinors_neg,wUI,q.isAccretive,field]
  obtain ⟨⟨⟩,⟨B⟩⟩:=hg.mono hc,Finite.exists_le (|paramAddRho l| ⊔ |v|);norm_cast at *;simp_all [abs_le,jacobi_complementary_minor,weightMinors_eq_det_zpow_mul_prod _ (-B) B,mul_assoc,← prod_mul_distrib];gcongr;grw [← fischer_inequality p.posSemidef (e:=fun _↦not_not),principalMinor_compl];simp;apply (fischer_inequality q.posSemidef ..).trans_eq congr(_ * ‖$(ext fun _ _↦ite_eq_left _).det‖)
  repeat grind [paramAddRho]
 obtain ⟨I,k,z,⟨p⟩⟩:=Integrable.of_integral_ne_zero (kTypeNormSq_pos l.lowestKType).ne',exists_polar g;simp [*,by simpa using dsCoeff_polar hg k 1 p,← maxCompactU.coe_inv];grw [norm_integral_le_of_norm_le (((I.comp_mul_left k).add I).div_const (2 * √(‖(blockDiagPart ε g).det‖ ^ c))) (.of_forall fun x↦?_),integral_div,integral_add' integrable_of_compactSpace,← integral_mul_left_eq_self _ k⁻¹,← div_div] <;> simp [field, *,div_self_le_one];grw [← mul_rotate,two_mul_le_add_sq,sqrt_le_iff.2];swap;simpa [← mem_maxCompactU] using d (x⁻¹*z*x) (by simp [maxCompactU.coe_inv,p.conjTranspose_mul_mul_same,mulVec_injective_of_isUnit])
 repeat simp [← mem_maxCompactU]
lemma norm_dsCoeff_le_pow [Nonempty n] : ‖l.dsCoeff g‖≤ (2 / ‖g.1.1‖)^c:=by grw [← sq_le_sq₀,pow_right_comm,← inv_div,inv_pow,sq_le_norm_det_blockDiagPart] <;> simp [field,norm_dsCoeff_sq_mul_det_pow_le_one hg hc]
end
section
open Matrix MeasureTheory ComplexConjugate Norms.L2Operator ComplexOrder
attribute [local simp] diagTorus Pi.star_def ne_of_gt wUI
lemma integral_conj_weightMinors_mul_dsCoeff {n} [Fintype n] {ε l h} (hg : @HasGap n _ ε l h) (x b:USign ε) {ν} (hν : IsKDominant ε (-l) ν) (hz : ν = l.lowestKType∨ν - l.lowestKType∉l.rootCone):∫ k,conj (weightMinors ν k.1)*l.dsCoeff ↑(x*k*b) ∂haarK ε = if ν = l.lowestKType then l.lowestKType.kTypeNormSq*(l.dsCoeff x*l.dsCoeff b) else 0:=by
  obtain ⟨o,ho,N,hN,hz⟩:∃ o,_∧∃ N:ℕ,N=o ⬝ᵥ (ν - l.lowestKType)∧(N=0↔ν = l.lowestKType):=hz.elim (⟨-l,by simp [·]⟩) (not_forall₂.1 · |>.imp fun o h↦⟨h.1,_,Int.toNat_of_nonneg (by lia),by aesop⟩)
  have oj:o.Injective | i => by have:=ho i;grind [HasGap]
  obtain ⟨⟨T,D⟩,c,_,rfl,ca,_⟩:=(by grind [IsKDominant,mt (ho _ _),HasGap,Pi.neg_apply,paramAddRho]:(Unit→ IsKDominant ε o ν)∧IsKDominant 1 (-o) (-paramAddRho l)),exists_analytic_path (.inl rfl) b (by simp);let S y (k:maxCompactU ε):=k.1.1.1ᴴ * y*k;obtain ⟨I,p,Z⟩:=neg_injective.comp oj,l.aDC,isCompact_univ.eventually_forall_mem (x₀:=1) (fun y k↦S ((blockDiagPart ε x)⁻¹*x) k*y) {z | z.IsAccretive} (by simp [S,IsAccretive.setOf_mem_nhds])
  rw [← mul_boole];generalize (1:ℝ)=t;revert t;refine congrFun (AnalyticOnNhd.eq_of_eventuallyEq (fun t _↦((IsAnalyticFamily.of_analyticAt (.prodMk ?_ ?_) (fun (b,y,z)↦y*l.dsCoeff (z*b)) fun k↦have:=p (x * ↑k*c t); ?_).analyticAt_integral _).restrictScalars.comp (ca t)) (fun t _↦have:=(p (c t)).restrictScalars (𝕜 := ℝ); ?_) (.mono ((ca 0).continuousAt (isCompact_univ.eventually_forall_mem S _ fun k _↦(Z.and (.and PosDef.one.isAccretive.setOf_mem_nhds (eventually_exists_torus_entire_factor I D Z))).filter_mono (by simp [*,S,← maxCompactU.coe_inv]))) fun t h↦?_)) <;> try fun_prop (disch:=simp)
  choose U W A C tC _ _ P _ e using (by simpa [S, -Subtype.forall] using h);let G (j k:maxCompactU ε) y:=weightMinors l.lowestKType (blockDiagPart ε x*j)*conj (weightMinors l.lowestKType k) / weightMinors (-paramAddRho l) (S ((blockDiagPart ε x)⁻¹*x) j*y);have : Continuous (fun j k↦weightMinors ν (k*j⁻¹).1*G j k (S (c t) k)).uncurry:=by unfold G S;fun_prop (disch:=simp [U])
  simp only;rw [dsCoeff,dsCoeff_eq_flenstedJensen hg (one_mem _) (by simpa using W 1),flenstedJensen,flenstedJensen];field_simp;simp_rw [← integral_prod_mul,← integral_mul_const];refine .trans ?_ (((measurePreserving_mul_prod ..).fubini (integrable_of_compactSpace this)).2.trans (integral_eq_of_circle_mean (fun θ↦map_mul_right_eq_self _ (1,diagTorusK (θ.toCircle^o ·))) (integrable_of_compactSpace this) fun (j,k)↦.trans ?_ (((isHolOfWeight_weightMinors oj k T).circle_mean_weightMinors oj T (fun _↦mem_maxCompactU.1 j⁻¹.2) (fun s↦s^N*G j k (A k s) / diagChar (-paramAddRho l) (C k)) ?_).trans ?_)))
  · congr with k;rw [dsCoeff_eq_flenstedJensen hg (mul_mem (blockDiagPart_mem x) (mem_maxCompactU.1 k.2)),flenstedJensen] <;> simp [G,S,mul_assoc,← maxCompactU.coe_inv]
    simpa [S,mul_assoc,← maxCompactU.coe_inv] using U 1 k
  · congr with θ;set s := θ.toCircle;have:=D.weightMinors_mul_borel I (P k s s.norm_coe.le j).det_ne_zero
      (by simp) (((isBorelMatrix_diagonal s).mul (tC k)).mul (isBorelMatrix_diagonal s⁻¹))
    simp at this;rw [mul_assoc,← (A k s).mul_assoc,← e] at this;simp [G,S,mul_assoc,conj_weightMinors,dotProduct,diagChar,hN,← _root_.zpow_mul,← zpow_sum_of_ne_zero,mul_sub,zpow_sub₀,← s.coe_inv_eq_conj,← zpow_natCast s.1] at *;simp [*];field_simp;simp
  simp_intro s r;fun_prop (disch:=simp [*,S, -det_mul,IsAccretive.det_ne_zero]);simp [zero_pow_eq];grind
end
section
noncomputable section
open MeasureTheory ContinuousLinearMap Set Matrix Norms.L2Operator
variable {n} [Fintype n] (ε : n→ _) {E} [NormedAddCommGroup E] [NormedSpace ℂ E]
abbrev Bumps:Submodule ℂ (SmoothU ε ℂ):=⟨⟨⟨{β | HasCompactSupport β.1}, .add⟩, .zero⟩,fun _↦.smul_left⟩
variable {ε} (F:USign ε→ E) (α : Bumps ε) (hF:Continuous F:=by fun_prop)
def bumpDeriv:=(rightDeriv ..).restrictTo (Bumps ε) fun _ f↦(.intro · fun _ h↦(rDC (f:=f) 0 (notMem_tsupport_iff_eventuallyEq.1 h)).eq_of_nhds)
include hF
lemma integrable_bump_inv_smul:Integrable fun y↦α.1.1 y⁻¹•F y:=(α.2.comp_homeomorph (.inv _)).smul_right.integrable
@[simps] def smear:Bumps ε→ₗ[ℂ] USign ε→ E:=by use! fun α g↦∫ y, α.1.1 y⁻¹•F (g*y) <;> simp [add_smul,integral_add,mul_smul,fun g↦(integrable_bump_inv_smul (F <| g * ·) ·),integral_smul,funext_iff]
lemma hasDerivAt_smear {γ : ℝ→ USign ε} {t X} (h:HasDerivAt (γ · |>.1.1) ((γ t).1*X) t):HasDerivAt (smear F hF α <| γ ·) (smear F hF (bumpDeriv X α) (γ t)) t:=by
  obtain ⟨⟨A,a⟩,⟨C,c⟩,N,k,m⟩ := α.1.2,h.isBigO_sub.bound,exists_compact_mem_nhds (γ t);obtain ⟨K,n⟩ := α.2.mul k.inv,mem_of_mem_nhds m;let ⟨L,l⟩:=(contDiff_infty.1 A.2 1).locallyLipschitz.locallyLipschitzOn
    |>.exists_lipschitzOnWith_of_compact ((K.mul k).image_auto (·.1.1))
  have ⟨i,j⟩:=hasFDerivAt_integral_of_dominated_loc_of_lip' (c.and (isClosedEmbedding_U.continuousAt_iff.2 h.continuousAt m)) (by fun_prop) (.congr ((integrable_bump_inv_smul (F <| γ t * ·) α).comp_mul_left (γ t)⁻¹) (by simp))
    (by simp [← smulRight_one_eq_toSpanSingleton];fun_prop) (.of_forall fun y s ⟨p,q⟩↦by
    rw [indicator];split_ifs with b
    · simp [← a,← sub_smul,norm_smul,mul_assoc, -coe_units_inv] at *
      grw [l.norm_sub_le,← mul_sub,norm_mul_le,p,mul_comm] <;> exact ⟨_,mul_mem_mul b ‹_›,rfl⟩
    simp [fun x o↦image_eq_zero_of_notMem_tsupport (b ⟨y⁻¹*x,·,x⁻¹,o,by simp⟩), *])
    ((K.inv.integrableOn fun y↦‖F y‖ * L * ‖y⁻¹.1.1‖ * C).integrable_indicator K.inv.measurableSet) (.of_forall fun y↦(hasDerivAt_curve α.1 (γ := (y⁻¹ * γ ·)) (X:=X) (by simp [mul_assoc,h.const_mul])).smul_const (F y))
  convert ← j.hasDerivAt <;> simp [integral_apply i] <;>
    rw [← integral_mul_left_eq_self] <;> congr! 4 <;> simp
lemma rightDeriv_smear {α f} (e:smear F hF α = f.1) X:smear F hF (bumpDeriv X α)=(rightDeriv ε E X f).1:=have k Y g:=(hasDerivAt_smear F α hF (hasDerivAt_expU Y g 0)).unique (e ▸ hasDerivAt_rightDeriv_expU ..);eq_unitaryLiePart_add_I_smul ε X ▸ by simp_all [funext_iff]
end
end
noncomputable section
open Matrix MeasureTheory ComplexConjugate Complex GlModule InnerProductSpace Real Norms.L2Operator Submodule Lp simpleFunc MemLp
variable {n} [Fintype n] {ε h A} {l : @HCParam n ε}
abbrev HCParam.DsModule:=(rightDeriv ..).filtration 1 l.dsCoeffSmooth 0
def HCParam.dsAction:=(rightDeriv ..).generatedBy l.dsCoeffSmooth
@[simps] def HCParam.dsGenerator:l.DsModule:=⟨_,self_mem_filtration⟩
attribute [local simp] integral_complex_ofReal inner_smul_right_eq_smul conj_mul' mul_assoc ne_of_gt le_of_lt div_pow
lemma isKHighest_dsGenerator (hg:l.HasGap h):l.IsKHighest l.dsAction l.lowestKType l.dsGenerator := .of_E_eq_smul fun a b q k↦by
 ext g;obtain ⟨d,e⟩:=(((-l).aDC g⁻¹).comp_of_eq (aMI g.1.det_ne_zero) (by simp)).differentiableAt.hasFDerivAt,by simpa using dsCoeff_inv hg.neg
 erw [rDF d (by simpa),fBE ε d k q (g * ·) (.of_forall fun _ x m t _↦by simp [*,t.2,by simpa using isAccretive_blockDiagPart_inv_mul g⁻¹,dsCoeff,flenstedJensen,← mul_assoc,weightMinors_neg,hg.isKDominant_lowestKType.weightMinors_mul_borel hg.neg.1,← integral_const_mul,mul_div];ac_rfl)]
 aesop
lemma norm_dsCoeff_le_one (hg:l.HasGap h) (g:USign ε) : ‖l.dsCoeff g‖≤ 1:=by simpa using norm_dsCoeff_sq_mul_det_pow_le_one (c:=0) ⟨hg.1,hg.2,by simp⟩ le_rfl g
variable [Nonempty n] (hg:l.HasLargeGap A)
include hg
omit [Nonempty n] in
lemma iMT {w} (i:Integrable w) (hw:∀ g,∫ k,conj (weightMinors l.lowestKType k)*w (k.1⁻¹*g) ∂haarK ε = l.lowestKType.kTypeNormSq*w g) x a:∫ g,w g*l.dsCoeff (x*g*a :)=l.dsCoeff x*∫ g,w g*l.dsCoeff (g*a :) :=
 by simpa [hw,mul_left_comm (w _),by simpa using fun g↦integral_conj_weightMinors_mul_dsCoeff hg x (g*a) hg.isKDominant_lowestKType] using (_root_.integral_conv (k:=(conj <| weightMinors l.lowestKType ·)) (ν := haarK ε) (↑) integrable_of_compactSpace i (.of ⟨_,(norm_dsCoeff_le_one hg <| x * · * a)⟩)).symm.elim (·.symm.trans)
lemma exists_smear_dsCoeffSmooth_eq (f:l.DsModule):∃ β,(smear l.dsCoeffSmooth.1) β = f:=by
 let b : @ContDiffBump (Matrix n n ℂ) 0:=default;have ⟨P,e⟩:=l.dsCoeffSmooth.2
 let β : Bumps ε := ⟨⟨_,⟨_,(ofRealCLM.contDiff.comp ((b.contDiff.comp (contDiff_id.mul (starL' ℝ).contDiff)).pow 2)).mul P.2⟩,congr(_ * $e)⟩, .intro (isCompact_U_norm_le √b.rOut) (by
  simp +contextual [b.zero_of_le_dist,CStarRing.norm_self_mul_star,sqrt_lt',sq])⟩
 refine mem_sInf.1 f.2 ((smear ..).range.submoduleOf _) ⟨(smul_mem_iff_of_isUnit _ ?_).1 ⟨β,funext (by simpa [mul_comm (dsCoeff ..)] using! iMT hg (integrable_bump_inv_smul 1 β) (by simp [β,star,mul_left_comm,← maxCompactU.coe_inv,by simpa using integral_conj_weightMinors_mul_dsCoeff hg ·⁻¹ 1 hg.isKDominant_lowestKType]) · 1)⟩,fun _ _ _ _ ⟨_,e⟩↦⟨_,rightDeriv_smear _ _ e _⟩⟩
 simpa [β,↓dsCoeff_inv,← ofReal_pow,← ofReal_mul] using (integral_pos_of_integrable_nonneg_nonzero (x:=1) (by clear_value β;fun_prop) (integrable_bump_inv_smul (l.dsCoeff ·) β).norm.abs (abs_nonneg _) (by simp [β,b,ContDiffBump.one_of_mem_closedBall,default])).ne'
namespace HCParam.HasLargeGap
lemma eDB (f:l.DsModule) (c:ℕ) (hc:c≤ gapThreshold n A):∃ K,∀ g, ‖f.1.1 g‖≤ K*(2 / ‖g.1.1‖)^c:=(exists_smear_dsCoeffSmooth_eq hg f).elim fun α e↦e ▸ ⟨_,fun g↦.trans_eq (norm_integral_le_of_norm_le ((integrable_bump_inv_smul (E:=ℂ) (‖·.1.1‖ ^ c) α).norm.mul_const _) (.of_forall (by grw [norm_smul,dsCoeffSmooth,norm_dsCoeff_le_pow hg hc];simp [field];grw [mul_assoc,← mul_pow,← U.norm_inv ·,← norm_mul_le];simp))) (integral_mul_const ..)⟩
lemma integrable_norm_pow_smul (f:l.DsModule) (C:=A) (h:(C:ℝ)≤ A+1:=by grind):Integrable fun g↦f.1.1 g * ‖g.1.1‖ ^ C:=(hg.eDB f (C+(8*Fintype.card n^2).succ) (by simp;nlinarith [one_le_cast_card n])).elim fun K k↦((integral_decay_le _ .monoidHom_id .refl 1).1.const_mul (K*2^C)).mono' (by fun_prop) (.of_forall (by grw [norm_mul,k ·,pow_add];simp [field]))
lemma memLp (f:l.DsModule):MemLp f.1.1 2:=(memLp_two_iff_integrable_sq_norm (by fun_prop)).2 (by simpa [sq] using (hg.integrable_norm_pow_smul f 0).norm.mul_bdd (by fun_prop) (.of_forall (by simpa using (hg.eDB f 0 (by simp;bound)).choose_spec)))
@[simp] lemma _root_.formalDegree_pos:0 < l.formalDegree:=inv_pos.2 (integral_pos_of_integrable_nonneg_nonzero (x:=1) (by fun_prop) (hg.memLp l.dsGenerator).norm.integrable_sq (by aesop_cat) (by simp))
lemma integrable_norm_pow_smul_dsKernel (C:=A) (h:(C:ℝ)≤ A+1:=by grind):Integrable fun g↦l.dsKernel g * ‖g.1.1‖ ^ C:=by simpa [dsKernel] using (integrable_norm_pow_smul hg.neg dsGenerator C).const_mul _
lemma _root_.dsCoeff_schur_orthogonality (x a:USign ε):l.formalDegree*∫ y,l.dsCoeff (x*y*a :)*conj (l.dsCoeff y)=l.dsCoeff x*l.dsCoeff a:=by
  have k:=iMT hg (hg.integrable_norm_pow_smul l.dsGenerator 0).comp_inv
    (by simpa using integral_conj_weightMinors_mul_dsCoeff hg ·⁻¹ 1 hg.isKDominant_lowestKType)
  rcases (integral_div_left_eq_self _ _ a⁻¹).trans (k a 1),formalDegree_pos hg
  simp_all [by simpa using dsCoeff_inv hg,mul_div,mul_comm _ (conj _),formalDegree,← ofReal_pow,
    field]
def toL2 := √l.formalDegree•IsLinearMap.mk' (R:=ℂ) (hg.memLp · |>.toLp) ⟨by tauto,by tauto⟩
lemma toL2_spec:IsDerivedAction rightRegularL2 hg.toL2 l.dsAction∧(∀ y g, ⟪hg.toL2 l.dsGenerator,rightRegularL2 g (hg.toL2 y)⟫_ℂ = y.1.1 g)∧∀ y z x, ⟪hg.toL2 y,rightRegularL2 x (hg.toL2 z)⟫_ℂ = l.formalDegree*∫ g,z.1.1 (g*x)*conj (y.1.1 g):=by
 have i w h z k (x:USign ε) : ⟪toLp w h,rightRegularL2 x (toLp z k)⟫_ℂ = _:=integral_congr_ae (h.coeFn_toLp.comp₂ _ (AEEqFun.coeFn_mk ..));have c:=iUR.1 (hg.toL2 l.dsGenerator);choose β e using exists_smear_dsCoeffSmooth_eq hg
 have B {y β} (e:(smear l.dsCoeffSmooth.1) β = y.1) g:rightRegularL2 g (hg.toL2 y)=smear _ c β g:=(simpleFunc.denseRange (by simp)).eq_of_inner_right ℂ fun w↦toLp_toSimpleFunc w ▸ .trans (by simpa [toL2,i, -map_mul,← e,mul_left_comm,mul_comm] using (_root_.integral_conv (· * g) (((SimpleFunc.memLp_iff_integrable two_ne_zero nofun).1 (simpleFunc.memLp w)).inner_const 1) (integrable_bump_inv_smul 1 β) (.of ⟨_,norm_dsCoeff_le_one hg⟩)).1) (integral_inner (integrable_bump_inv_smul ..) _)
 suffices _ from ⟨fun Y v↦?_,fun y g↦?_,this⟩;erw [B (e y),← integral_inner (integrable_bump_inv_smul ..)];simp [*,← e, -map_mul,by simpa using (dsCoeff_schur_orthogonality hg 1 <| g * ·)];simp [toL2,inner_smul_left_eq_smul,i,smul_smul,← real_smul];simpa [B (e v),↓← @B (l.dsAction Y v) _ (rightDeriv_smear _ _ (e v) _)] using hasDerivAt_smear _ (β v) c (hasDerivAt_expU Y 1 0)
variable [hg]
instance : NormedAddCommGroup l.DsModule := .induced _ _ hg.toL2 fun _↦by grind +extAll [hg.toL2_spec]
instance : InnerProductSpace ℂ l.DsModule:=induced hg.toL2
variable (hg)
lemma isUnitaryCasimirGe_dsAction : IsUnitaryCasimirGe l l.dsAction∧‖l.dsGenerator‖ = 1∧∀ (y : l.DsModule) g, ‖y.1.1 g‖≤ ‖y‖ := by have ⟨d,k,_⟩:=hg.toL2_spec;have u:=(by simpa using congr(√‖$(k l.dsGenerator 1)‖));use ⟨d.form_E_eq_sign_mul iUR,by simp [dsAction,casimirK_generatedBy casimir_dsCoeffSmooth,sq]⟩,u,(k · · ▸ by grw [norm_inner_le_norm,u];simp [rightRegularL2];rfl)

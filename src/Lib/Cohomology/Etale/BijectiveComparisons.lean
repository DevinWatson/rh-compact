import Lib.General.Algebra.TangentNakayama -- Modified in rh-compact from lsernau/grh-lean (Apache-2.0)
import Lib.Cohomology.Hodge.WitnessCocycles
section
structure LongExactSeq.{u} where
 {A B C:ℕ→ Ab.{u}} f n:A n→+ B n
 g n:B n→+ C n
 δ n:C n→+ A (n+1)
 injective_f:Function.Injective (f 0)
 exact_f_g n:Function.Exact (f n) (g n)
 exact_g_delta n:Function.Exact (g n) (δ n)
 exact_delta_f n:Function.Exact (δ n) (f _)
structure LongExactSeq.Hom (L L':LongExactSeq) (a:∀ n,L.A n→+ L'.A n) (b:∀ n,L.B n→+ L'.B n) (c:∀ n,L.C n→+ L'.C n) where
 comm_f n x:b n (L.f n x)=L'.f n (a n x)
 comm_g n x:c n (L.g n x)=L'.g n (b n x)
 comm_delta n x:a _ (L.δ n x)=L'.δ n (c n x)
abbrev LongExactSeq.rotate (L:LongExactSeq) := @mk (·.casesOn (.of PUnit) L.C) _ _
 (·.casesOn 0 L.δ) _ _ (by tauto) (·.casesOn (by simp [Function.Exact,← L.injective_f.eq_iff,eq_comm]) L.exact_delta_f) L.exact_f_g L.exact_g_delta
lemma LongExactSeq.Hom.rotate {L L' a b c} (h:Hom L L' a b c):L.rotate.Hom L'.rotate (·.casesOn 0 c) a b:=⟨(·.casesOn (by simp) h.comm_delta),h.comm_f,h.comm_g⟩
open CategoryTheory Function LongExactSeq Abelian.Ext
variable {A B A' B':ℕ→ Type*} {f:∀ n,A n→ B n} {r C C'} [Category C] [Category C'] {F N F' n N' L L'} {S:ShortComplex (AbFunctor C)} {S':ShortComplex (AbFunctor C')} {a b c} (hS:S.ShortExact) (hS':S'.ShortExact) (h:Hom L L' a b c)
variable (f r) in
def BijectiveUpTo:=∀ n,(2*n < r→ Injective (f n))∧(2*n+1 < r→ Surjective (f n))
lemma forall_bijective_iff_bijectiveUpTo:AllBijective f↔∀ r,BijectiveUpTo f r:=by
 simp [AllBijective,BijectiveUpTo,Bijective,forall_and,forall_comm,← exists_imp,exists_gt]
lemma BijectiveUpTo.congr {g a b} (ha:AllBijective a) (hb:AllBijective b) (w:∀ n x,b n (f n x)=g n (a n x)):BijectiveUpTo f r↔@BijectiveUpTo A' B' g r:=by
 simpa [BijectiveUpTo,(hb _).1,(ha _).2, *,↓← comp_def] using congr(BijectiveUpTo $(funext₂ w) r)
lemma Comparison.bijective_iff_of_comm_sq {A B A' B' f f' g g'} (w:∀ x,f' (g x)=g' (f x)) (h:Bijective g) (h':Bijective g') : @Bijective A B f↔@Bijective A' B' f':=by
 simp [← h'.of_comp_iff',← h.of_comp_iff,comp_def,w]
lemma LongExactSeq.exact_of_shortComplex_exact {S} : @ShortComplex.Exact Ab _ _ S→ Exact S.f S.g:=S.ab_exact_iff_function_exact.1
noncomputable def LongExactSeq.contravariant F:={mk _ _ _ (precomp_mk₀_injective_of_epi F (hg:=hS.3)) (exact_of_shortComplex_exact∘'
 contravariant_sequence_exact₂' hS F) (exact_of_shortComplex_exact <| contravariant_sequence_exact₁' hS F · _ (by lia)) fun _↦exact_of_shortComplex_exact
 (contravariant_sequence_exact₃' ..) with f:=H.map F _,g:=H.map F _}
noncomputable def LongExactSeq.covariant N:=mk _ _ _ (postcomp_mk₀_injective_of_mono N (hf:=hS.2)) (exact_of_shortComplex_exact∘' covariant_sequence_exact₂' N hS) (exact_of_shortComplex_exact <| covariant_sequence_exact₃' _ hS · _ rfl) fun _↦exact_of_shortComplex_exact (covariant_sequence_exact₁' ..)
lemma LongExactSeq.Hom.bijective_succ_family {ι : Type*} {L' a b c:∀ _ : ι,_} (k:∀ i,Hom L (L' i) (a i) (b i) (c i)) (hb:Bijective (swap (b · n ·))) (hc:Bijective (swap (c · n ·))) (h:Surjective (L.δ n)) (h':∀ i,Surjective ((L' i).δ n)):Bijective (swap (a · n.succ ·)):=by use (.of_ker (AddMonoidHom.pi _) ?_),((Surjective.piMap h').comp hc.2 · |>.imp' (L.δ n) ?_) <;> simp [(k _).comm_delta,h.forall,funext_iff,exact_g_delta ..,hb.2.exists,Classical.skolem,(k _).comm_g,← hc.1.eq_iff,swap]
lemma LongExactSeq.Hom.eq_zero_of_delta_eq_zero (h:Hom L _ a b c) (ha:Surjective (a n)) (hb:Injective (b n)) x:c n x=0→ L.δ n x=0→ x=0:=by grind -linarith [exact_g_delta ..,Hom,exact_f_g ..,ha.exists]
lemma LongExactSeq.Hom.exists_preimage_mod_f (h:Hom L _ a b c) (i:Injective (a n.succ)) y x (e:c n x=L'.g n y):∃ z,(∃ w,y=b n z+L'.f n w)∧L.g n z=x:=by
 cases (L.exact_g_delta _ x).1 (i (by grind [Hom,exact_g_delta ..]));grind
  [exact_f_g _ n (y - b n ‹_›),Hom]
lemma LongExactSeq.Hom.exists_preimage (h:Hom L _ a b c) (ha:Surjective (a n)) (i:Injective (a n.succ)) y x (e:c n x=L'.g n y):∃ z,b n z=y∧L.g n z=x:=have ⟨z,e⟩:=h.exists_preimage_mod_f i y x e
 (ha.exists.1 e.1).imp' (z+L.f n ·) (by grind [Hom,exact_f_g ..])
include h in
lemma LongExactSeq.Hom.four_lemma (hb:BijectiveUpTo (b ·) r) (hc:BijectiveUpTo (c ·) (r - 1)):BijectiveUpTo (a ·) r:=by
 rintro ⟨⟩ <;> use fun k↦.of_ker _ (h.rotate.rotate.eq_zero_of_delta_eq_zero ?_ ?_ · ·
  ((hb _).1 k ?_)),fun k y↦((hb _).2 k _).elim (h.rotate.exists_preimage ?_ ?_ y · · |>.imp ?_) <;> first | tauto | simp (disch:=lia) [hb _,hc _,h.comm_f, *]
lemma LongExactSeq.Hom.five_lemma (h:Hom L _ a b c) (k:AllBijective (c ·)):AllBijective (b ·)↔AllBijective (a ·):=⟨by simp_all [forall_bijective_iff_bijectiveUpTo,h.four_lemma],fun _ n↦forall_bijective_iff_bijectiveUpTo.2
 (fun _↦by apply_rules [h.rotate.rotate.four_lemma,forall_bijective_iff_bijectiveUpTo.1];rintro ⟨⟩ <;> aesop) n.succ⟩
set_option backward.isDefEq.respectTransparency false
attribute [local simp] Comparison.pull Surjective H.map H.push LongExactSeq.covariant contravariant
lemma LongExactSeq.f_injective_of_g_surjective (L:LongExactSeq):(∀ m < n,Surjective (L.g m))→ Injective (L.f n):=by cases n <;> simp_all [L.injective_f,injective_iff_map_eq_zero,exact_delta_f ..,exact_g_delta ..]
lemma Comparison.pull_hom_contravariant c (τ : _ ⟶ S.map (restrictAlong («φ» c))):(contravariant hS F).Hom (contravariant hS' F') (c.pull τ.3) (c.pull τ.2) (c.pull τ.1):=by
 constructor <;> simp [← τ.4,← τ.5,← comp_assoc (a₂:=1),add_comm,← hS'.extClass_naturality]
lemma Comparison.pull_hom_covariant {φ} (τ : S.map (restrictAlong φ) ⟶ _) α : Hom (covariant hS N) (covariant hS' N') (pull ⟨φ, τ.1⟩ α) (pull ⟨φ, τ.2⟩ α) (pull ⟨φ, τ.3⟩ α):=by constructor <;> simp_all [τ.4, τ.5,ShortComplex.ShortExact.extClass_naturality,comp_assoc (a₃:=1)]
lemma isCohomEquiv_iff_subsingleton (hS:S.ShortExact):IsCohomEquiv F S.f↔∀ n,Subsingleton (H S.X₃ F n):=by use fun h n↦⟨fun _ _↦(contravariant hS F).f_injective_of_g_surjective (fun _ _↦(h _).2) ((h n).1 ?_)⟩,fun h n↦⟨@f_injective_of_g_surjective n.succ (contravariant hS F).rotate.rotate ?_,(exact_g_delta (contravariant hS F) n · |>.1 ?_)⟩ <;> simp [nontriviality]
lemma isCohomEquiv_quotient_of_acyclic (hS:S.ShortExact) (h:∀ n (x:H S.X₁ F n),x=0):IsCohomEquiv F S.g:=fun n↦⟨(contravariant hS F).f_injective_of_g_surjective (by aesop),(exact_f_g (contravariant hS F) n · |>.1 (h ..))⟩
open Subfunctor ShortComplex CartesianMonoidalCategory witnessed abCoker cech Limits
variable {C C':_} {D} [Category C] [Category C'] [Category D] {Y E:D ⥤ Type 1} (F:_) (p:E ⟶ Y) {P} {A B:D ⥤ Ab.{1}→ ℕ→ Type*} (f:∀ N n,A N n→ B N n)
def IsClosedClass (P:D ⥤ Ab.{1}→ _):=(∀ N, 𝟙 N=0→ P N)∧∀ S,ShortExact S→ P S.X₁→ (P S.X₂↔P S.X₃)
lemma IsClosedClass.iff_of_isIso (hP:IsClosedClass P) {M N:D ⥤ _} (g:M ⟶ N) [IsIso g]:P M↔P N:=hP.2 _ ⟨exact_kernel g⟩ (hP.1 _ ((isZero_kernel_of_mono g).eq_of_src ..))
lemma H.subsingleton_of_id_eq_zero {N} (e : 𝟙 N=0) F n:Subsingleton (@H C _ N F n):=⟨(·.mk₀_id_comp ▸ ·.mk₀_id_comp ▸ by aesop)⟩
structure StepwiseFourLemma where
 step {X r}:ShortExact X→ BijectiveUpTo (f X.X₂) r→ BijectiveUpTo (f X.X₁) (r - 1)→ BijectiveUpTo (f X.X₃) r
structure Devissage extends StepwiseFourLemma f where isClosedClass:IsClosedClass (AllBijective <| f ·)
lemma Comparison.devissage {F F'} (c : @Comparison C C' _ _ F F') (Φ : (D ⥤ _) ⥤ _) {Φ'} (η : Φ' ⟶ Φ ⋙ restrictAlong c.φ) [IsExactFunctor Φ] [IsExactFunctor Φ']:Devissage fun N↦(c.pull (η N) ·):=let L X e:=c.pull_hom_contravariant (.map_of_exact e Φ) (e.map_of_exact _) (mapNatTrans X η)
 ⟨⟨(L _ · |>.four_lemma)⟩,by simp_all [← Φ.3,← Φ'.3,AllBijective,Bijective,Surjective,H.subsingleton_of_id_eq_zero,nontriviality],(L · · |>.five_lemma)⟩
variable {f}
instance : IsIso (proj p 0 0):=(isoOfAppBijective _ fun _↦((Equiv.subtypeUnivEquiv (by simp)).trans (.funUnique (Fin 1) _)).bijective).isIso_hom
lemma cech_descent_step (st:StepwiseFourLemma f) {r} (h₀:BijectiveUpTo (f (freeAb E)) r) (h:∀ m,BijectiveUpTo (f (freeAb (cech p m))) (r - 1)):BijectiveUpTo (f (freeAb (range p).toFunctor)) r:=by
 let R:=Subfunctor.equalizer (ι ⊤ ≫ snd .. ≫ p) (ι ⊤ ≫ fst .. ≫ (range p).ι)
 let e m:witnessed R _≅cech p m:=NatIso.ofComponents fun _↦Equiv.toIso (.mk
  (fun ⟨_,t⟩↦⟨_,(t · |>.2.trans <| t · |>.2.symm)⟩) (⟨(⟨_,_,rfl⟩,_),fun i↦⟨⟨⟩,·.2 i 0⟩⟩) fun t↦congr(⟨(⟨$((t.2 0).2),_⟩,_),_⟩))
 have H {m P K r} (e:_≅P) (t:_≅K) := @st.1 ⟨cokerBoundary R m ≫ e.1,e.2 ≫ π _ ≫ t.1,by simp [reassoc_of% shortExact_cokerBoundary.1]⟩ r (shortExact_of_iso (isoMk (.refl (abCoker _)) e t) shortExact_cokerBoundary.2)
 exact H (freeAb.mapIso (e 0 ≪≫ asIso (proj _ 0 0))) (@asIso _ _ _ _ _ (shortExact_cokerBoundary.2.isIso_f_iff.2 (.of_epi_eq_zero _ (freeAb.hom_ext fun _↦(proj_boundary_of_eq_zero ⟨_,⟨⟩,·.1.1.2.choose_spec⟩)))) ≪≫ freeAb.mapIso (noWitness _)) h₀
  (show BijectiveUpTo (f (abCoker (boundary R (0+2)))) _ from (r - 1).rec (by tauto)
  (fun r i h m↦H (freeAb.mapIso (e _)) (.refl _) (h _) (by grind [BijectiveUpTo])) h 0)
lemma Devissage.bijective_range_of_cech (h:Devissage f) (H:∀ m,AllBijective (f (freeAb (cech p m)))):AllBijective (f (freeAb (range p).toFunctor)):=(h.isClosedClass.iff_of_isIso (freeAb.map
 (proj p 0 0))).rec (by simp_all [forall_bijective_iff_bijectiveUpTo,cech_descent_step,h.1])
def IsCover:=IsCohomEquiv F (freeAb.map (range p).ι)
lemma IsPointwiseSurjective.isCover {F} (hp:IsPointwiseSurjective p):IsCover F p:=have:=(range p).eq_top_iff_isIso.1 (by aesop)
 .of_isIso _
end
section
open CategoryTheory Abelian.Ext Function Comparison LongExactSeq ShortComplex
lemma H.sigma_bijective {C} [Category C] {ι} X F n:Bijective fun x i↦map F (freeAb.map (@sigma.ι C _ ι X i)) n x:=by
 induction n generalizing F
 have e Y:=(homEquiv₀.trans (freeAb.homEquiv Y F)).symm.bijective
 exact (bijective_iff_of_comm_sq (by simp +instances [funext_iff,Adjunction.homEquiv,map,freeAb]) (e _) (.piMap (e∘' X))).1 (Equiv.mk (swap (sigma.ι X · ≫ ·)) sigma.desc).bijective
 simp_all [← id_pull]
 apply Hom.bijective_succ_family fun _↦pull_hom_covariant (φ := 𝟭 C) ⟨exact_cokernel (Injective.ι F)⟩ ⟨exact_cokernel _⟩ (𝟙 _) _ <;> solve_by_elim [(exact_delta_f ..).1,eq_zero_of_injective]
end
open CategoryTheory Abelian.Ext Comparison piAbFunctor LongExactSeq Function AddCommGrpCat Limits cech fibreProd Fin
variable {C} [Category C] {N I} {F:I→ AbFunctor C} {M G:AbFunctor C} (β : M ⟶ G)
def kerComplex:ShortComplex (AbFunctor C) := .mk (X₁ := .mk _ fun f↦ofHom (((M.map f).hom.domRestrict _).codRestrict _ (by simp_all))) {app c:=ofHom (β c).hom.ker.subtype} β (by ext _ ⟨⟩;tauto)
lemma kerComplex_shortExact {α : M ⟶ G} (h:∀ c,Surjective (α c)):(kerComplex α).ShortExact:=(shortExact_of_app (by simp) (by simp [Exact]) h).2
lemma acC M:∃ ι,∃ (c : ι→ C) (g:freeAb (sigma (reprBy <| c ·)) ⟶ M) (h:(kerComplex g).ShortExact),∀ F n,Surjective ((contravariant h F).δ n):=⟨Σ _,_,_,(freeAb.homEquiv ..).2 (sigma.desc (pointMap ·.2)),kerComplex_shortExact (⟨.of ⟨⟨·,_⟩,_⟩,(homReprEquiv ..).right_inv ·⟩),fun _ _ _↦(exact_delta_f ..).1 ((H.sigma_bijective ..).1 (by simp [eq_zero_of_projective]))⟩
def piAbFunctor.lift (f:∀ i,N ⟶ F i):N ⟶ piAbFunctor F:=⟨fun A↦ofHom (.pi (f · A |>.hom)),by aesop (add simp piAbFunctor)⟩
lemma H.pi_bijective n:Bijective fun x i↦push N (π F i) n x:=by induction n generalizing N;exact (bijective_iff_of_comm_sq (funext <| mk₀_comp_mk₀ ·∘' _) (mk₀_bijective ..) (.piMap (mk₀_bijective _∘' F))).1 (Equiv.mk _ lift).bijective;choose _ _ _ h s using acC N;simp_all [← pull_id_eq_push];apply Hom.bijective_succ_family fun _↦pull_hom_contravariant h h ⟨𝟭 C,_⟩ (𝟙 _) <;> tauto
variable {C:_} [Category C] {Y E W V:C ⥤ Type 1} {p:E ⟶ Y} {u:W ⟶ Y} {q:V ⟶ W} {v}
lemma IsCohomEquiv.of_bijective {F} (h:AllBijective (p ·)):IsCohomEquiv F (freeAb.map p):=of_isIso (freeAb.map (isoOfAppBijective p h).1)
@[local simp] lemma isPullback_iff:IsPullback v q p u↔(∀ B z,p B (v B z)=u B (q B z))∧∀ B w x,p B x=u B w→ ∃! z,q B z=w∧v B z=x:=by simp [IsPullback.iff_app,Types.isPullback_iff,ConcreteCategory.hom_ext_iff,ExistsUnique];grind
lemma isPullback_fibreProd:IsPullback (snd u p) (fst ..) p u:=by simp_all [fibreProd,fst,snd,ExistsUnique]
lemma isPullback_cech {m}:IsPullback (proj p _ 0) (Y:=cech ..) {app _ := ↾fun e↦⟨(e.1 ·.succ),by grind⟩} p (proj p m 0 ≫ p):=by simpa [cech,proj,ExistsUnique] using ⟨by tauto,fun _ a _ x _↦⟨cons x a,by simp_all [funext_iff,forall_fin_succ]⟩⟩
open Abelian Functor Subfunctor Ext H IsCohomEquiv ConcreteCategory Arrow BijectiveUpTo sigma IsPointwiseSurjective Iso
variable {C:_} {C' C''} [Category C] [Category C'] [Category C''] {F G N:AbFunctor C} {F' G' N':AbFunctor C'} {F'' N'':AbFunctor C''} {Y E:C ⥤ Type 1} {Y' E' r φ} (c:Comparison F F') {A B} (u:Y' ⟶ c.φ ⋙ reprBy A)
def Comparison.IsBijective {N N'} α := ∀ n,Bijective (c.pull (N:=N) (N':=N') α n)
lemma isCohomEquiv_iff_isBijective {α : N ⟶ G}:IsCohomEquiv F α↔(Comparison.id F).IsBijective α := by simp [IsCohomEquiv,Comparison.IsBijective]
alias ⟨IsCohomEquiv.bij,Comparison.IsBijective.eqv⟩:=isCohomEquiv_iff_isBijective
lemma H.push_bijective_of_isIso {γ : F ⟶ G} (_:IsIso γ) n:Bijective (push N γ n):=bijective_of_isIso ((extFunctorObj ..).map γ)
lemma pointMap_comp y (p:E ⟶ Y):pointMap y ≫ p=pointMap (p A y):=by ext;apply p.naturality_apply
lemma projective_and_eval_bijective F {B} z (hz:AllBijective (pointMap z ·)):Projective (freeAb Y)∧Bijective (· B (.of z):(freeAb Y ⟶ F)→ _):=let e:=freeAb.mapIso (isoOfAppBijective _ hz).symm
 Y.map_id_apply B z ▸ ⟨e.retract.projective,(e.homFromEquiv.trans (homReprEquiv ..).1).bijective⟩
lemma pointMap_id_bijective_of_fullyFaithful (ψ : C ⥤ C') [ψ.Full] [ψ.Faithful] c:AllBijective (@pointMap _ _ (ψ ⋙ reprBy _) c ⟨𝟙 _⟩ ·):=fun _↦ULift.map_bijective.2 ((homFromEquiv (.refl _)).bijective.comp ⟨by grind, ψ.map_surjective⟩)
namespace Comparison
noncomputable def homOfValue:=AddMonoidHom.mk' (fun x↦freeAbMap u ≫ whiskerLeft _ ((homReprEquiv ..).symm x) ≫ c.coeffHom) (by bound)
variable {c} {c':Comparison F' F''} {α : N' ⟶ _ ⋙ N} {α':N'' ⟶ _}
lemma IsBijective.trans_iff (h:c'.IsBijective α') {γ} (e : α' ≫ whiskerLeft _ α = γ := by exact freeAb.hom_ext):(c.trans c').IsBijective γ↔c.IsBijective α := by simp [IsBijective,← (h _).of_comp_iff',comp_def,pull_trans,e]
lemma IsBijective.trans (h:c.IsBijective α) (h':c'.IsBijective α') {γ} (e : α' ≫ whiskerLeft _ α = γ := by exact freeAb.hom_ext):(c.trans c').IsBijective γ := (h'.trans_iff e).2 h
lemma isBijective_iff_of_coeff_iso {β} (γ : F ⟶ G) (γ':_ ⟶ G') [IsIso γ] [IsIso γ'] (w:whiskerLeft _ γ ≫ β = c.coeffHom ≫ γ'):c.IsBijective α↔IsBijective ⟨_, β⟩ α := by simp [IsBijective,bijective_iff_of_comm_sq (c.pull_push _ _ _ w _),push_bijective_of_isIso]
lemma homOfValue_app x B y:c.homOfValue u x B (.of y)=c.coeffHom B (F.map (u B y).down x):=add_zero (F.map ..) ▸ rfl
attribute [instance] subsingleton_of_projective
variable {u}
lemma isBijective_reprBy_iff:c.IsBijective (freeAbMap u)↔Bijective (c.homOfValue u)∧∀ n,Subsingleton (H (freeAb Y') F' (n+1)):=Nat.and_forall_add_one.symm.trans (.and (bijective_iff_of_comm_sq (by aesop (add simp [pull,H.map,H.push])) (homEquiv₀.trans _).symm.bijective (mk₀_bijective ..)).symm ⟨(· · |>.2.subsingleton),by simp_all [Bijective,Surjective,nontriviality]⟩)
lemma isBijective_of_repr z (hz:AllBijective (pointMap z ·)):Bijective (c.coeffHom B <| F.map (u B z).down ·)→ c.IsBijective (freeAbMap u):=let ⟨_,b⟩:=projective_and_eval_bijective F' z hz
 by simp [isBijective_reprBy_iff,comp_def,← b.of_comp_iff',subsingleton_iff,homOfValue_app]
variable {u:Y' ⟶ _ ⋙ Y} {v:E' ⟶ _ ⋙ E} {p:_} {p'} (w:p' ≫ u=v ≫ whiskerLeft _ p) (e:IsCohomEquiv F (freeAb.map p)) (e':IsCohomEquiv F' (freeAb.map p'))
lemma IsBijective.precomp_of_bijective (h:c.IsBijective (freeAbMap u)) {v} (p':E' ⟶ _) (w:p' ≫ u=v):AllBijective (p' ·)→ c.IsBijective (freeAbMap v):=w ▸ (h.trans <| bij <| of_bijective ·)
lemma bijectiveUpTo_of_cech_pred (hp:IsCover F p) (hp':IsCover F' p') (hv:c.IsBijective (freeAbMap v)) (H:∀ m,BijectiveUpTo (c.pull (freeAbMap (Y:=cech p m) (Y':=cech p' m) ((cF m).map (homMk' v u w.symm))) ·) (r - 1)):BijectiveUpTo (c.pull (freeAbMap u) ·) r:=(congr hp hp' map_pull_eq_pull_map).2 (cech_descent_step leftToRight (c.devissage ((whiskeringLeft ..) (toArr (.mk p))) ((whiskeringLeft ..).2 (toArr.2 (homMk' v u w.symm)))).1 (forall_bijective_iff_bijectiveUpTo.1 hv r) H)
lemma isBijective_of_fibres t (s:IsPullback v p' (whiskerLeft _ t) u) (h:∀ A x,c.IsBijective (freeAbMap (snd u (whiskerLeft _ (pointMap (t A x)))))):c.IsBijective (freeAbMap v):=forall_bijective_iff_bijectiveUpTo.2 (by
  induction' · with r ih generalizing Y Y' E E';tauto
  let p:=desc (ι := E.Elements) (pointMap ·.2)
  have k A x:=(pointMap_comp x t ▸ h A x).precomp_of_bijective _
    ((isPullback_fibreProd (p:=whiskerLeft _ (pointMap x)).paste_vert s).isoIsPullback_hom_fst _ _ isPullback_fibreProd) (app _ · |>.toEquiv.bijective)
  let q:=desc fun x:E.Elements↦fst v (whiskerLeft _ (pointMap x.2))
  exact bijectiveUpTo_of_cech_pred (by ext _ ⟨_,⟨⟩⟩;tauto) (isCover p fun _ y↦(⟨⟨⟨y⟩,⟨𝟙 _⟩⟩,E.map_id_apply ..⟩)) (isCover q (⟨⟨⟨v · ·⟩,⟨_,⟨_⟩⟩,(E.map_id_apply ..).symm⟩,rfl⟩))
    (fun n↦(bijective_iff_of_comm_sq (fun _↦funext fun _↦(map_pull_eq_pull_map ..).symm) (sigma_bijective ..) (sigma_bijective ..)).2 (.piMap (k _ ·.2 n))) (v:=desc fun x↦snd .. ≫ whiskerLeft _ (ι _ x)) fun _↦ih (p':=proj .. ≫ q) (proj .. ≫ p) (isPullback_iff.2 ⟨fun _↦(·.1 0 |>.2.2.symm),fun _ _ g e↦⟨⟨(⟨_,⟨_,_⟩,e ▸ g.2 0 ·⟩),by tauto⟩,by tauto,by rintro z ⟨⟨⟩,⟨⟩⟩;congrm ⟨(⟨_,⟨$(z.2 · 0),_⟩,_⟩),_⟩⟩⟩) (k ·∘' _))
variable (c u) in
def HasUnivPoints:=∀ A (y:Y A),∃ B x s,u B x=Y.map s y∧(∀ D z f,u D z=Y.map f y→ ∃! g,Y'.map g x=z∧s ≫ c.φ.map g=f)∧Bijective fun a↦c.coeffHom B (F.map s a)
lemma HasUnivPoints.bijPb (h:c.HasUnivPoints u) w t (s:IsPullback v w (whiskerLeft _ t) u):c.IsBijective (freeAbMap v):=isBijective_of_fibres t s fun _ _↦let ⟨_,x,_,e,H,b⟩:=h ..
 isBijective_of_repr ⟨(x,_),e⟩ (fun D↦.of_existsUnique _ ((Equiv.ulift.existsUnique_congr fun _↦⟨by bound,fun ⟨a,b⟩↦congr(⟨($a,⟨$b⟩),_⟩)⟩).2 <| H D _ _ ·.2)) b
lemma HasUnivPoints.isBijective (h:c.HasUnivPoints u):c.IsBijective (freeAbMap u):=h.bijPb _ (𝟙 _) .of_id_snd
lemma HasUnivPoints.bijSub (h:c.HasUnivPoints u) U:c.IsBijective (freeAbMap (Y:=toFunctor U) ((U.whisker _).fromPreimage u)):=h.bijPb _ U.ι (isPullback_iff.2 (by aesop (add simp [ExistsUnique,toFunctor])))
lemma HasUnivPoints.isCohomEquiv_incl_iff (h:c.HasUnivPoints u) U {S} (e:S=(whisker U _).preimage u):IsCohomEquiv F (freeAb.map U.ι)↔IsCohomEquiv F' (freeAb.map S.ι):=e ▸ forall_congr' (bijective_iff_of_comm_sq (map_pull_eq_pull_map (n:=_)) (h.isBijective _)∘' h.bijSub U)
lemma isBijective_of_adj {U} (a : φ ⊣ U):IsBijective (F := φ ⋙ F) ⟨U,whiskerRight a.2 F⟩ (freeAbMap (𝟙 (U ⋙ Y'))):=HasUnivPoints.isBijective fun A y↦⟨_,_,a.1 A,rfl,fun _ _ f _↦((a.homEquiv ..).bijective.existsUnique f).imp (by aesop (add simp a.homEquiv_unit)),by simpa [← map_comp_apply] using! bijective_id⟩
include w e e'
lemma bijectiveUpTo_congr:BijectiveUpTo (c.pull (freeAbMap u) ·) r↔BijectiveUpTo (c.pull (freeAbMap v) ·) r:=congr e e' (map_pull_eq_pull_map (freeAb.map_commSq ⟨w⟩).1)
lemma isBijective_congr:c.IsBijective (freeAbMap u)↔c.IsBijective (freeAbMap v):=by simp_all
  [IsBijective,forall_bijective_iff_bijectiveUpTo,bijectiveUpTo_congr w]

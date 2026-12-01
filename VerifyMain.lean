import Lean
import Main

/-!
Standalone verification gate for `rh-compact`.
1. Checks that `Main` proves all five verbatim theorem statements from `Challenge.lean`
   and all five expanded Mathlib types (with zero weakening).
2. Prints `#print axioms` for all five headline theorems.
3. Programmatically enforces that every axiom used is strictly a subset of
   `[propext, Classical.choice, Quot.sound]` (zero `sorryAx`, zero `ofReduceBool`,
   zero `trustCompiler`, zero custom axioms).
-/

-- Exact Challenge.lean signature checks
example : RiemannHypothesis := riemannHypothesis
example : RiemannZetaZerosOnLine := riemannZeta_eq_zero_re
example : DirichletLNonvanishingRightOfHalf := LFunction_ne_zero_of_half_lt_re
example : DirichletLZerosOnLine := LFunction_eq_zero_re
example : PrimitiveDirichletLZerosOnLine := LFunction_eq_zero_re_of_isPrimitive

-- Expanded Mathlib statement checks (all 5 theorems, zero hidden wrapper indirection)
example :
    ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2 :=
  riemannHypothesis

example :
    ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2 :=
  riemannZeta_eq_zero_re

example :
    ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
      1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0 :=
  LFunction_ne_zero_of_half_lt_re

example :
    ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
      0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2 :=
  LFunction_eq_zero_re

example :
    ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
      ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2 :=
  LFunction_eq_zero_re_of_isPrimitive

#print axioms riemannHypothesis
#print axioms riemannZeta_eq_zero_re
#print axioms LFunction_ne_zero_of_half_lt_re
#print axioms LFunction_eq_zero_re
#print axioms LFunction_eq_zero_re_of_isPrimitive

open Lean in
#eval show CoreM Unit from do
  let allowed : Std.HashSet Name := ({} : Std.HashSet Name)
    |>.insert `propext |>.insert `Classical.choice |>.insert `Quot.sound
  let targets : List Name :=
    [ `riemannHypothesis
    , `riemannZeta_eq_zero_re
    , `LFunction_ne_zero_of_half_lt_re
    , `LFunction_eq_zero_re
    , `LFunction_eq_zero_re_of_isPrimitive ]
  for t in targets do
    let axioms ← Lean.collectAxioms t
    for ax in axioms do
      unless allowed.contains ax do
        throwError s!"FORBIDDEN AXIOM on {t}: {ax}"
  IO.println "VERIFY_MAIN_OK: all 5 RH/GRH theorems strictly use <= [propext, Classical.choice, Quot.sound]"

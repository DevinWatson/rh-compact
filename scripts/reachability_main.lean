import Lean
import Main

open Lean

def isLocalMod (m : Name) : Bool :=
  let r := m.getRoot
  r == `Lib || r == `New || r == `NonComplex || m == `Statements || m == `Main

def isMetaName (n : Name) : Bool :=
  let r := n.getRoot
  r == `Lean || r == `Aesop || r == `Qq || r == `ProofWidgets ||
  (`Mathlib.Tactic).isPrefixOf n || (`Mathlib.Meta).isPrefixOf n

def kindOf : ConstantInfo → String
  | .axiomInfo _ => "axiom" | .defnInfo _ => "def" | .thmInfo _ => "thm"
  | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot" | .inductInfo _ => "induct"
  | .ctorInfo _ => "ctor" | .recInfo _ => "rec"

def constDeps (ci : ConstantInfo) : Array Name := Id.run do
  let mut s : Array Name := ci.type.getUsedConstants
  match ci with
  | .defnInfo v => s := s ++ v.value.getUsedConstants
  | .thmInfo v => s := s ++ v.value.getUsedConstants
  | .opaqueInfo v => s := s ++ v.value.getUsedConstants
  | .inductInfo v => s := s ++ v.ctors.toArray ++ v.all.toArray
  | .ctorInfo v => s := s.push v.induct
  | .recInfo v =>
      s := s ++ v.all.toArray
      for r in v.rules do s := s ++ r.rhs.getUsedConstants
  | _ => pure ()
  return s

#eval show CoreM Unit from do
  let env ← getEnv
  let out := (← IO.getEnv "RHMIN_OUT").getD "/mnt/math/work/rh-compressed-lean/stage1_reachability.tsv"
  let h ← IO.FS.Handle.mk out .write
  let names := env.header.moduleNames
  let mut localIdx : Std.HashSet Nat := {}
  for i in [:names.size] do
    if isLocalMod names[i]! then localIdx := localIdx.insert i
  let isLocalConst (n : Name) : Bool :=
    match env.getModuleIdxFor? n with
    | some idx => localIdx.contains idx.toNat
    | none => false
  let mut nConst := 0
  let mut nDep := 0
  for i in [:names.size] do
    unless localIdx.contains i do continue
    let md := env.header.moduleData[i]!
    let imps := md.imports.map (fun im => toString im.module) |>.toList
    h.putStrLn s!"M\t{names[i]!}\t{",".intercalate imps}"
    for ci in md.constants do
      let n := ci.name
      let rng ← findDeclarationRanges? n
      let (l0, c0, l1, c1) := match rng with
        | some r => (r.range.pos.line, r.range.pos.column, r.range.endPos.line, r.range.endPos.column)
        | none => (0, 0, 0, 0)
      let isMeta := ci.type.getUsedConstants.any isMetaName
      h.putStrLn s!"C\t{n}\t{names[i]!}\t{kindOf ci}\t{l0}\t{c0}\t{l1}\t{c1}\t{if isMeta then 1 else 0}"
      nConst := nConst + 1
      let mut seen : Std.HashSet Name := {}
      for d in constDeps ci do
        if d != n && !seen.contains d && isLocalConst d then
          seen := seen.insert d
          h.putStrLn s!"D\t{n}\t{d}"
          nDep := nDep + 1
  for r in [`riemannHypothesis, `riemannZeta_eq_zero_re, `LFunction_ne_zero_of_half_lt_re,
            `LFunction_eq_zero_re, `LFunction_eq_zero_re_of_isPrimitive] do
    h.putStrLn s!"R\t{r}"
  h.flush
  IO.println s!"STAGE1_REACH_DUMP: localModules={localIdx.size} localConsts={nConst} localDepEdges={nDep} -> {out}"

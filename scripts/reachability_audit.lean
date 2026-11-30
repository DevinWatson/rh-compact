import Lean
import Statements
import New.Main

/-!
Read-only reachability dump for the RH project.
Writes, for every constant whose defining module is local (`Lib.*`, `New.*`, `NonComplex.*`, `Statements`):
  C <tab> name <tab> module <tab> kind <tab> l0 <tab> c0 <tab> l1 <tab> c1 <tab> meta
  D <tab> name <tab> dep           (dep is a local constant used by the type/value/structure of `name`)
  M <tab> module <tab> import,import,...
  R <tab> root
Output path is taken from env var `RHMIN_OUT`.
-/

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

#print axioms New.grh
#print axioms New.zeros_on_line
#print axioms New.zeta_zeros_on_line

#eval show CoreM Unit from do
  let env ← getEnv
  let out := (← IO.getEnv "RHMIN_OUT").getD "/mnt/math/work/rh-compressed-lean/reachability_dump.tsv"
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
  for r in [`New.grh, `New.zeros_on_line, `New.zeta_zeros_on_line] do
    h.putStrLn s!"R\t{r}"
  h.flush
  IO.println s!"RHMIN dump: localModules={localIdx.size} localConsts={nConst} localDepEdges={nDep} -> {out}"

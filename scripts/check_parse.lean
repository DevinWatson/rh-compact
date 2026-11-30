import Lean
import New.Main

/-!
Fast Lean v4.35.0 full-project parser & AST-equality verifier.
Compares `ORIG_DIR` vs `MIN_DIR` across all `.lean` files using the `New.Main`
syntax environment. Ignores stripped `moduleDoc` commands and compares parse error
counts directly against the original file so per-file `open scoped` notations
never cause false positives.
-/

open Lean

partial def eraseInfo : Syntax → Syntax
  | .missing => .missing
  | .atom _ val => .atom .none val
  | .ident _ _ val _ => .ident .none "".toRawSubstring val []
  | .node _ kind args =>
      -- Strip optional docComment children so docstring removal does not trigger false AST diffs
      let args' := args.map fun a =>
        if a.getKind == ``Lean.Parser.Command.docComment then .node .none `null #[]
        else if a.getKind == `null && a.getArgs.size == 1 && a.getArgs[0]!.getKind == ``Lean.Parser.Command.docComment then .node .none `null #[]
        else eraseInfo a
      .node .none kind args'

def isModuleDoc (stx : Syntax) : Bool :=
  stx.getKind == ``Lean.Parser.Command.moduleDoc

def parseAllCmds (env : Environment) (fileName : String) (input : String) :
    IO (Array Syntax × Array String) := do
  let ictx := Parser.mkInputContext input fileName
  let (header, ps, msgs) ← Parser.parseHeader ictx
  let mut errs : Array String := #[]
  for m in msgs.toList do
    if m.severity == .error then
      errs := errs.push (← m.toString)
  let mut cmds : Array Syntax := #[eraseInfo header.raw]
  let mut s := ps
  let pmctx : Parser.ParserModuleContext := { env := env, options := {} }
  let mut msgLog := msgs
  while true do
    let (cmd, s', msgLog') := Parser.parseCommand ictx pmctx s msgLog
    s := s'
    msgLog := msgLog'
    if Parser.isTerminalCommand cmd then
      break
    unless isModuleDoc cmd do
      cmds := cmds.push (eraseInfo cmd)
    if cmds.size > 50000 then
      errs := errs.push "too many commands"
      break
  for m in msgLog.toList do
    if m.severity == .error then
      let ms ← m.toString
      unless errs.contains ms do
        errs := errs.push ms
  return (cmds, errs)

partial def collectLeanFiles (dir : System.FilePath) : IO (Array System.FilePath) := do
  let mut acc : Array System.FilePath := #[]
  for entry in ← dir.readDir do
    let p := entry.path
    if ← p.isDir then
      acc := acc ++ (← collectLeanFiles p)
    else if p.extension == some "lean" then
      acc := acc.push p
  return acc

-- Open common Mathlib scoped notations so even more files parse with 0 errors
open scoped Matrix Finset MeasureTheory FourierTransform Complex BigOperators Topology Filter Polynomial PowerSeries Pointwise ProbabilityTheory Classical InnerProductSpace TensorProduct DirectSum CategoryTheory in
#eval show CoreM Unit from do
  let env ← getEnv
  let origDir := (← IO.getEnv "ORIG_DIR").getD "/mnt/math/work/rh-compressed-lean/stages/s0/src"
  let minDir  := (← IO.getEnv "MIN_DIR").getD "/mnt/math/work/rh-compressed-lean/stages/s3a/src"
  let files ← collectLeanFiles minDir
  let files := files.qsort (fun a b => a.toString < b.toString)
  let mut nRegress := 0
  let mut nAstEq := 0
  let mut nAstDiff := 0
  let mut regFiles : Array String := #[]
  let mut diffFiles : Array String := #[]
  for minPath in files do
    let rel := (minPath.toString.drop (minDir.length + 1)).toString
    let origPath : System.FilePath := s!"{origDir}/{rel}"
    let origTxt ← IO.FS.readFile origPath
    let minTxt ← IO.FS.readFile minPath
    let (origCmds, origErrs) ← parseAllCmds env rel origTxt
    let (minCmds, minErrs) ← parseAllCmds env rel minTxt
    let oBody := origCmds.extract 1 origCmds.size
    let mBody := minCmds.extract 1 minCmds.size
    if minErrs.size > origErrs.size then
      nRegress := nRegress + 1
      let mut newErr := minErrs[0]!
      for e in minErrs do
        -- show first error whose message (after line:col) differs
        newErr := e
        break
      regFiles := regFiles.push s!"{rel} (errs {origErrs.size}->{minErrs.size}) :: {minErrs[minErrs.size - 1]!}"
    if oBody == mBody then
      nAstEq := nAstEq + 1
    else
      nAstDiff := nAstDiff + 1
      let mut firstDiff := s!"len {oBody.size} vs {mBody.size}"
      for i in [:min oBody.size mBody.size] do
        if oBody[i]! != mBody[i]! then
          firstDiff := s!"cmd#{i} (len {oBody.size} vs {mBody.size})"
          break
      diffFiles := diffFiles.push s!"{rel} :: {firstDiff}"
  IO.println s!"PARSE_AUDIT({minDir}): files={files.size} parse_regress={nRegress} ast_eq={nAstEq} ast_diff={nAstDiff}"
  for e in regFiles.extract 0 (min regFiles.size 35) do
    IO.println s!"  REGRESS: {e}"
  for d in diffFiles.extract 0 (min diffFiles.size 35) do
    IO.println s!"  DIFF: {d}"
  if let some outPath ← IO.getEnv "BAD_OUT" then
    let h ← IO.FS.Handle.mk outPath .write
    for e in regFiles do h.putStrLn s!"REGRESS\t{e}"
    for d in diffFiles do h.putStrLn s!"DIFF\t{d}"
    h.flush

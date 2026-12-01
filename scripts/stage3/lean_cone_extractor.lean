import Lean

open Lean

/-!
# High-Performance Repo-Agnostic Lean 4 Kernel Reachability & DAG Extractor (v2.1)

Supports **both** classic Lean 4 projects (`rh-compact`) and Lean `v4.35.0` `module`-system
repositories (`requiresModuleSystem = true`, e.g. `AxiomMath/CFSG` at 12.5+ GB):

1. **Direct Local `.olean` + `.olean.private` `ModuleData` Graph Walking:**
   Reads only local modules' `.olean` (plus `.olean.server` and `.olean.private` when
   `md0.isModule == true`), traversing **both** `public import` and private `import` edges,
   AND traversing through `isInternal` constants (`_private` lemmas, `._proof_N` subterms)
   during BFS so private helpers never sever reachability to downstream modules.
2. **Zero-Copy Streaming JSON Output (`IO.FS.Handle`):**
   Streams declarations and dependency edges directly to disk in `O(1)` buffer memory.
-/

def hasLocalPrefix (prefixes : List String) (n : Name) : Bool :=
  let s := n.toString
  prefixes.any fun p => s == p || s.startsWith (p ++ ".")

def isAuxShort (last : String) : Bool :=
  last.startsWith "_" ||
  last.startsWith "eq_" ||
  last.startsWith "match_" ||
  last.startsWith "proof_" ||
  last.startsWith "hcongr_" ||
  last.startsWith "congr_" ||
  last == "casesOn" ||
  last == "recOn" ||
  last == "brecOn" ||
  last == "below" ||
  last == "ibelow" ||
  last == "ndrec" ||
  last == "ndrecOn" ||
  last == "noConfusion" ||
  last == "noConfusionType" ||
  last == "toCtorIdx" ||
  last == "inj" ||
  last == "injEq" ||
  last == "sizeOf_spec" ||
  last.endsWith "_sunfold" ||
  last.endsWith "_main"

def isAuxDeclName (n : Name) : Bool :=
  if n.isInternal then true
  else (n.toString.splitOn ".").any isAuxShort

def isInstanceLikeName (n : Name) : Bool :=
  match (n.toString.splitOn ".").getLast? with
  | some last => last.startsWith "inst"
  | none => false

def jsonEscape (s : String) : String := Id.run do
  let mut out := ""
  for c in s.toList do
    match c with
    | '"'  => out := out ++ "\\\""
    | '\\' => out := out ++ "\\\\"
    | '\n' => out := out ++ "\\n"
    | '\r' => out := out ++ "\\r"
    | '\t' => out := out ++ "\\t"
    | _    =>
      if c.toNat < 0x20 then
        out := out ++ " "
      else
        out := out.push c
  return out

def cinfoKind : ConstantInfo → String
  | .axiomInfo _  => "axiom"
  | .defnInfo _   => "def"
  | .thmInfo _    => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _   => "quot"
  | .inductInfo _ => "inductive"
  | .ctorInfo _   => "ctor"
  | .recInfo _    => "recursor"

def loadLocalModuleParts (mod : Name) : IO (Array (ModuleData × CompactedRegion)) := do
  let mFile ← findOLean mod
  unless (← mFile.pathExists) do
    throw <| IO.userError s!"object file '{mFile}' of module {mod} does not exist (run `lake build {mod}` first)"
  let baseParts ← readModuleDataParts #[mFile]
  let some (md0, _) := baseParts[0]? | return #[]
  if !md0.isModule then
    return baseParts
  let sFile := OLeanLevel.server.adjustFileName mFile
  let pFile := OLeanLevel.private.adjustFileName mFile
  if (← sFile.pathExists) && (← pFile.pathExists) then
    readModuleDataParts #[mFile, sFile, pFile]
  else if (← pFile.pathExists) then
    readModuleDataParts #[mFile, pFile]
  else
    return baseParts

def main (args : List String) : IO Unit := do
  let rootModStr :: prefixCsv :: outPath :: _ := args
    | throw <| IO.userError "Usage: lean_cone_extractor.lean <RootModule> <LocalPrefixesCSV> <OutJsonPath>"
  let prefixes := prefixCsv.splitOn "," |>.filter (· != "")
  let rootMod := rootModStr.toName

  initSearchPath (← findSysroot)

  let mut regionPin : Array CompactedRegion := #[]
  let mut importedMods : Std.HashSet Name := {}
  let mut modOrder : Array Name := #[]
  let mut modImports : Std.HashMap Name (Array Name) := {}
  -- Include ALL local constants (including `_private` and `._proof_N` where `isInternal == true`)
  -- in `constMap` so BFS never severs dependency paths through private helpers or proof subterms!
  let mut constMap : Std.HashMap Name ConstantInfo := {}
  let mut constMod : Std.HashMap Name Name := {}
  let mut rootDecls : Array Name := #[]

  importedMods := importedMods.insert rootMod
  modOrder := modOrder.push rootMod
  let mut mHead : Nat := 0
  while mHead < modOrder.size do
    let curM := modOrder[mHead]!
    mHead := mHead + 1
    let parts ← loadLocalModuleParts curM
    for (_, reg) in parts do
      regionPin := regionPin.push reg

    let mut localImps : Array Name := #[]
    let mut localImpSeen : Std.HashSet Name := {}
    for (md, _) in parts do
      for imp in md.imports do
        if hasLocalPrefix prefixes imp.module then
          unless localImpSeen.contains imp.module do
            localImpSeen := localImpSeen.insert imp.module
            localImps := localImps.push imp.module
          unless importedMods.contains imp.module do
            importedMods := importedMods.insert imp.module
            modOrder := modOrder.push imp.module

      for ci in md.constants do
        let n := ci.name
        let shouldInsert := match constMap[n]? with
          | none => true
          | some (.opaqueInfo _) => !(ci matches .opaqueInfo _)
          | some _ => false
        if shouldInsert then
          constMap := constMap.insert n ci
          constMod := constMod.insert n curM
          if curM == rootMod && !n.isInternal then
            rootDecls := rootDecls.push n

    modImports := modImports.insert curM localImps

  -- 2. BFS from `rootDecls` over ALL local constants (traversing through `_private` and `._proof_N`)
  let mut visited : Std.HashSet Name := {}
  let mut queue : Array Name := #[]
  for r in rootDecls do
    unless visited.contains r do
      visited := visited.insert r
      queue := queue.push r

  let mut head : Nat := 0
  while head < queue.size do
    let cur := queue[head]!
    head := head + 1
    if let some ci := constMap[cur]? then
      for dep in ci.getUsedConstantsAsSet do
        if constMap.contains dep && !visited.contains dep then
          visited := visited.insert dep
          queue := queue.push dep

  -- 3. Partition non-internal declarations into live vs dead, while marking modules live if ANY
  --    constant (public or `_private`) in that module was reached!
  let mut liveLocalDecls : Array Name := #[]
  let mut deadLocalDecls : Array Name := #[]
  let mut termLiveMods : Std.HashSet Name := {}
  let mut totalNonInternal : Nat := 0

  for (n, m) in constMod.toArray do
    if visited.contains n then
      termLiveMods := termLiveMods.insert m
      if !n.isInternal then
        totalNonInternal := totalNonInternal + 1
        liveLocalDecls := liveLocalDecls.push n
    else
      if !n.isInternal then
        totalNonInternal := totalNonInternal + 1
        deadLocalDecls := deadLocalDecls.push n

  let mut deadMods : Array Name := #[]
  for m in modOrder do
    unless termLiveMods.contains m do
      deadMods := deadMods.push m

  let h ← IO.FS.Handle.mk outPath .write
  h.putStrLn "{"
  h.putStrLn s!"  \"root_module\": \"{jsonEscape rootModStr}\","
  h.putStrLn s!"  \"total_local_modules\": {modOrder.size},"
  h.putStrLn s!"  \"imported_local_modules\": {modOrder.size},"
  h.putStrLn s!"  \"live_local_modules\": {modOrder.size},"
  h.putStrLn s!"  \"term_live_local_modules\": {termLiveMods.size},"
  h.putStrLn s!"  \"dead_local_modules\": {deadMods.size},"
  h.putStrLn s!"  \"total_local_decls\": {totalNonInternal},"
  h.putStrLn s!"  \"live_local_decls\": {liveLocalDecls.size},"
  h.putStrLn s!"  \"dead_local_decls\": {deadLocalDecls.size},"

  let dmJson := String.intercalate ", " (deadMods.toList.map fun m => s!"\"{jsonEscape m.toString}\"")
  h.putStrLn s!"  \"dead_modules\": [{dmJson}],"

  h.putStrLn "  \"module_deps\": {"
  for i in [:modOrder.size] do
    let m := modOrder[i]!
    let imps := modImports.getD m #[]
    let depStr := String.intercalate ", " (imps.toList.map fun d => s!"\"{jsonEscape d.toString}\"")
    let comma := if i + 1 < modOrder.size then "," else ""
    h.putStrLn s!"    \"{jsonEscape m.toString}\": [{depStr}]{comma}"
  h.putStrLn "  },"

  h.putStrLn "  \"dead_decls\": ["
  for i in [:deadLocalDecls.size] do
    let n := deadLocalDecls[i]!
    let mStr := (constMod[n]?).map Name.toString |>.getD ""
    let kind := (constMap[n]?).map cinfoKind |>.getD "unknown"
    let aux := if isAuxDeclName n then "true" else "false"
    let comma := if i + 1 < deadLocalDecls.size then "," else ""
    h.putStrLn s!"    \{\"name\": \"{jsonEscape n.toString}\", \"module\": \"{jsonEscape mStr}\", \"kind\": \"{kind}\", \"aux\": {aux}}{comma}"
  h.putStrLn "  ],"

  h.putStrLn "  \"live_decls\": ["
  for i in [:liveLocalDecls.size] do
    let n := liveLocalDecls[i]!
    let mStr := (constMod[n]?).map Name.toString |>.getD ""
    let ci? := constMap[n]?
    let kind := ci?.map cinfoKind |>.getD "unknown"
    let aux := if isAuxDeclName n then "true" else "false"
    let inst := if isInstanceLikeName n then "true" else "false"
    let mut depArr : Array String := #[]
    if let some c := ci? then
      for dep in c.getUsedConstantsAsSet do
        if dep != n && !dep.isInternal && visited.contains dep then
          depArr := depArr.push s!"\"{jsonEscape dep.toString}\""
    let depStr := String.intercalate ", " depArr.toList
    let comma := if i + 1 < liveLocalDecls.size then "," else ""
    h.putStrLn s!"    \{\"name\": \"{jsonEscape n.toString}\", \"module\": \"{jsonEscape mStr}\", \"kind\": \"{kind}\", \"aux\": {aux}, \"inst\": {inst}, \"deps\": [{depStr}]}{comma}"
  h.putStrLn "  ]"
  h.putStrLn "}"
  h.flush

  if regionPin.isEmpty then pure ()
  IO.println s!"Wrote {outPath}: imported_mods={modOrder.size}, term_live_mods={termLiveMods.size}/{modOrder.size}, live_decls={liveLocalDecls.size}/{totalNonInternal} (dead_decls={deadLocalDecls.size})"

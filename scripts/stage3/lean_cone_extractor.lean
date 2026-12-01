import Lean

open Lean

/-!
# Repo-Agnostic Lean 4 Kernel Reachability & DAG Extractor

Usage (from any Lake project root after `lake build <RootModule>`):
  lake env lean --run scripts/stage3/lean_cone_extractor.lean <RootModule> <LocalPrefixesCSV> <OutJsonPath>

Example (`rh-compact` — includes `Statements` so all 401 modules are tracked):
  lake env lean --run scripts/stage3/lean_cone_extractor.lean Main Main,Statements,New,Lib rh_cone.json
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
  else
    let parts := n.toString.splitOn "."
    parts.any isAuxShort

def isInstanceLikeName (n : Name) : Bool :=
  let parts := n.toString.splitOn "."
  match parts.getLast? with
  | some last => last.startsWith "inst"
  | none => false

def jsonEscape (s : String) : String :=
  s.foldl (init := "") fun acc c =>
    match c with
    | '"'  => acc ++ "\\\""
    | '\\' => acc ++ "\\\\"
    | '\n' => acc ++ "\\n"
    | '\r' => acc ++ "\\r"
    | '\t' => acc ++ "\\t"
    | _    => acc.push c

def cinfoKind : ConstantInfo → String
  | .axiomInfo _  => "axiom"
  | .defnInfo _   => "def"
  | .thmInfo _    => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _   => "quot"
  | .inductInfo _ => "inductive"
  | .ctorInfo _   => "ctor"
  | .recInfo _    => "recursor"

def main (args : List String) : IO Unit := do
  let rootModStr :: prefixCsv :: outPath :: _ := args
    | throw <| IO.userError "Usage: lean_cone_extractor.lean <RootModule> <LocalPrefixesCSV> <OutJsonPath>"
  let prefixes := prefixCsv.splitOn "," |>.filter (· != "")
  let rootMod := rootModStr.toName

  initSearchPath (← findSysroot)
  let env ← importModules #[{ module := rootMod }] {} 0

  let modNames := env.header.moduleNames
  let getModName (n : Name) : Option Name :=
    match env.getModuleIdxFor? n with
    | some idx => modNames[idx.toNat]?
    | none => some rootMod

  -- Track ALL imported local modules from env.header.moduleNames (never miss import/instance-only modules)
  let mut allLocalMods : NameSet := {}
  for m in modNames do
    if hasLocalPrefix prefixes m then
      allLocalMods := allLocalMods.insert m

  -- Syntactic local import closure from rootMod
  let mut importedMods : NameSet := {}
  let mut modQueue : Array Name := #[rootMod]
  importedMods := importedMods.insert rootMod
  let mut mHead : Nat := 0
  while mHead < modQueue.size do
    let curM := modQueue[mHead]!
    mHead := mHead + 1
    if let some idx := env.getModuleIdx? curM then
      if let some mData := env.header.moduleData[idx.toNat]? then
        for imp in mData.imports do
          if allLocalMods.contains imp.module && !importedMods.contains imp.module then
            importedMods := importedMods.insert imp.module
            modQueue := modQueue.push imp.module

  -- Collect all non-internal local declarations & identify roots in `rootMod`
  let mut allLocalDecls : NameSet := {}
  let mut rootDecls : Array Name := #[]
  for (n, _) in env.constants.map₁.toList do
    if n.isInternal then continue
    if let some m := getModName n then
      if hasLocalPrefix prefixes m then
        allLocalDecls := allLocalDecls.insert n
        if m == rootMod then
          rootDecls := rootDecls.push n

  -- BFS from rootDecls over env.constants
  let mut visited : NameSet := {}
  let mut queue : Array Name := rootDecls
  for r in rootDecls do
    visited := visited.insert r

  let mut head : Nat := 0
  while head < queue.size do
    let cur := queue[head]!
    head := head + 1
    if let some ci := env.find? cur then
      for dep in ci.getUsedConstantsAsSet.toList do
        if !visited.contains dep then
          visited := visited.insert dep
          queue := queue.push dep

  -- Partition local decls into live vs dead, and modules into term-live vs dead
  let mut liveLocalDecls : Array Name := #[]
  let mut deadLocalDecls : Array Name := #[]
  let mut termLiveMods : NameSet := {}

  for n in allLocalDecls.toList do
    if let some m := getModName n then
      if visited.contains n then
        liveLocalDecls := liveLocalDecls.push n
        termLiveMods := termLiveMods.insert m
      else
        deadLocalDecls := deadLocalDecls.push n

  -- Every module in `importedMods` is part of the compiled import graph of `rootMod`;
  -- also expose strictly term-unreachable modules separately in `dead_modules`.
  let mut deadMods : Array Name := #[]
  for m in allLocalMods.toList do
    if !termLiveMods.contains m then
      deadMods := deadMods.push m

  let activeMods := importedMods

  let mut lines : Array String := #["{"]
  lines := lines.push s!"  \"root_module\": \"{jsonEscape rootModStr}\","
  lines := lines.push s!"  \"total_local_modules\": {allLocalMods.size},"
  lines := lines.push s!"  \"imported_local_modules\": {activeMods.size},"
  lines := lines.push s!"  \"live_local_modules\": {activeMods.size},"
  lines := lines.push s!"  \"term_live_local_modules\": {termLiveMods.size},"
  lines := lines.push s!"  \"dead_local_modules\": {deadMods.size},"
  lines := lines.push s!"  \"total_local_decls\": {allLocalDecls.size},"
  lines := lines.push s!"  \"live_local_decls\": {liveLocalDecls.size},"
  lines := lines.push s!"  \"dead_local_decls\": {deadLocalDecls.size},"

  let dmJson := String.intercalate ", " (deadMods.toList.map fun m => s!"\"{jsonEscape m.toString}\"")
  lines := lines.push s!"  \"dead_modules\": [{dmJson}],"

  -- Module-level dependency map across ALL imported local modules (e.g. all 401 modules)
  lines := lines.push "  \"module_deps\": {"
  let activeModList := activeMods.toList
  for i in [:activeModList.length] do
    let m := activeModList[i]!
    let mut mDeps : NameSet := {}
    if let some idx := env.getModuleIdx? m then
      if let some mData := env.header.moduleData[idx.toNat]? then
        for imp in mData.imports do
          if activeMods.contains imp.module then
            mDeps := mDeps.insert imp.module
    let depStr := String.intercalate ", " (mDeps.toList.map fun d => s!"\"{jsonEscape d.toString}\"")
    let comma := if i + 1 < activeModList.length then "," else ""
    lines := lines.push s!"    \"{jsonEscape m.toString}\": [{depStr}]{comma}"
  lines := lines.push "  },"

  lines := lines.push "  \"dead_decls\": ["
  for i in [:deadLocalDecls.size] do
    let n := deadLocalDecls[i]!
    let mStr := (getModName n).map Name.toString |>.getD ""
    let kind := (env.find? n).map cinfoKind |>.getD "unknown"
    let aux := if isAuxDeclName n then "true" else "false"
    let comma := if i + 1 < deadLocalDecls.size then "," else ""
    lines := lines.push s!"    \{\"name\": \"{jsonEscape n.toString}\", \"module\": \"{jsonEscape mStr}\", \"kind\": \"{kind}\", \"aux\": {aux}}{comma}"
  lines := lines.push "  ],"

  lines := lines.push "  \"live_decls\": ["
  for i in [:liveLocalDecls.size] do
    let n := liveLocalDecls[i]!
    let mStr := (getModName n).map Name.toString |>.getD ""
    let ci := env.find? n
    let kind := ci.map cinfoKind |>.getD "unknown"
    let aux := if isAuxDeclName n then "true" else "false"
    let inst := if isInstanceLikeName n then "true" else "false"
    let mut localDeps : NameSet := {}
    if let some c := ci then
      for dep in c.getUsedConstantsAsSet.toList do
        if dep != n && allLocalDecls.contains dep && visited.contains dep then
          localDeps := localDeps.insert dep
    let depStr := String.intercalate ", " (localDeps.toList.map fun d => s!"\"{jsonEscape d.toString}\"")
    let comma := if i + 1 < liveLocalDecls.size then "," else ""
    lines := lines.push s!"    \{\"name\": \"{jsonEscape n.toString}\", \"module\": \"{jsonEscape mStr}\", \"kind\": \"{kind}\", \"aux\": {aux}, \"inst\": {inst}, \"deps\": [{depStr}]}{comma}"
  lines := lines.push "  ]"
  lines := lines.push "}"

  IO.FS.writeFile outPath (String.intercalate "\n" lines.toList ++ "\n")
  IO.println s!"Wrote {outPath}: imported_mods={activeMods.size}, term_live_mods={termLiveMods.size}/{allLocalMods.size}, live_decls={liveLocalDecls.size}/{allLocalDecls.size} (dead_decls={deadLocalDecls.size})"

import Lean

open Lean

/-!
# Repo-Agnostic Lean 4 Kernel Reachability & DAG Extractor

Usage (from any Lake project root after `lake build <RootModule>`):
  lake env lean --run lean_cone_extractor.lean <RootModule> <LocalPrefixesCSV> <OutJsonPath>

Example (RH):
  lake env lean --run lean_cone_extractor.lean Main Main,New,Lib /tmp/rh_cone.json

Example (CFSG):
  lake env lean --run lean_cone_extractor.lean CFSG CFSG,Certificates /tmp/cfsg_cone.json
-/

def hasLocalPrefix (prefixes : List String) (n : Name) : Bool :=
  let s := n.toString
  prefixes.any fun p => s == p || s.startsWith (p ++ ".")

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

  -- Build module name lookup
  let modNames := env.header.moduleNames
  let getModName (n : Name) : Option Name :=
    match env.getModuleIdxFor? n with
    | some idx => modNames[idx.toNat]?
    | none => some rootMod

  -- Collect all local declarations & identify roots in `rootMod`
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

  -- Partition local decls into live vs dead, and modules into live vs dead
  let mut liveLocalDecls : Array Name := #[]
  let mut deadLocalDecls : Array Name := #[]
  let mut liveMods : NameSet := {}
  let mut allLocalMods : NameSet := {}

  for n in allLocalDecls.toList do
    if let some m := getModName n then
      allLocalMods := allLocalMods.insert m
      if visited.contains n then
        liveLocalDecls := liveLocalDecls.push n
        liveMods := liveMods.insert m
      else
        deadLocalDecls := deadLocalDecls.push n

  let mut deadMods : Array Name := #[]
  for m in allLocalMods.toList do
    if !liveMods.contains m then
      deadMods := deadMods.push m

  -- Build JSON summary + module DAG + top-level live decls
  let mut lines : Array String := #["{"]
  lines := lines.push s!"  \"root_module\": \"{jsonEscape rootModStr}\","
  lines := lines.push s!"  \"total_local_modules\": {allLocalMods.size},"
  lines := lines.push s!"  \"live_local_modules\": {liveMods.size},"
  lines := lines.push s!"  \"dead_local_modules\": {deadMods.size},"
  lines := lines.push s!"  \"total_local_decls\": {allLocalDecls.size},"
  lines := lines.push s!"  \"live_local_decls\": {liveLocalDecls.size},"
  lines := lines.push s!"  \"dead_local_decls\": {deadLocalDecls.size},"

  -- Dead modules array
  let dmJson := String.intercalate ", " (deadMods.toList.map fun m => s!"\"{jsonEscape m.toString}\"")
  lines := lines.push s!"  \"dead_modules\": [{dmJson}],"

  -- Module-level dependency map (live modules only)
  lines := lines.push "  \"module_deps\": {"
  let liveModList := liveMods.toList
  for i in [:liveModList.length] do
    let m := liveModList[i]!
    let mut mDeps : NameSet := {}
    if let some idx := env.getModuleIdx? m then
      if let some mData := env.header.moduleData[idx.toNat]? then
        for imp in mData.imports do
          if liveMods.contains imp.module then
            mDeps := mDeps.insert imp.module
    let depStr := String.intercalate ", " (mDeps.toList.map fun d => s!"\"{jsonEscape d.toString}\"")
    let comma := if i + 1 < liveModList.length then "," else ""
    lines := lines.push s!"    \"{jsonEscape m.toString}\": [{depStr}]{comma}"
  lines := lines.push "  },"

  -- Dead decls grouped by module (cap at all local dead decls)
  lines := lines.push "  \"dead_decls\": ["
  for i in [:deadLocalDecls.size] do
    let n := deadLocalDecls[i]!
    let mStr := (getModName n).map Name.toString |>.getD ""
    let kind := (env.find? n).map cinfoKind |>.getD "unknown"
    let comma := if i + 1 < deadLocalDecls.size then "," else ""
    lines := lines.push s!"    \{\"name\": \"{jsonEscape n.toString}\", \"module\": \"{jsonEscape mStr}\", \"kind\": \"{kind}\"}{comma}"
  lines := lines.push "  ],"

  -- Live decls metadata (module + kind + direct local deps)
  lines := lines.push "  \"live_decls\": ["
  for i in [:liveLocalDecls.size] do
    let n := liveLocalDecls[i]!
    let mStr := (getModName n).map Name.toString |>.getD ""
    let ci := env.find? n
    let kind := ci.map cinfoKind |>.getD "unknown"
    let mut localDeps : NameSet := {}
    if let some c := ci then
      for dep in c.getUsedConstantsAsSet.toList do
        if dep != n && allLocalDecls.contains dep && visited.contains dep then
          localDeps := localDeps.insert dep
    let depStr := String.intercalate ", " (localDeps.toList.map fun d => s!"\"{jsonEscape d.toString}\"")
    let comma := if i + 1 < liveLocalDecls.size then "," else ""
    lines := lines.push s!"    \{\"name\": \"{jsonEscape n.toString}\", \"module\": \"{jsonEscape mStr}\", \"kind\": \"{kind}\", \"deps\": [{depStr}]}{comma}"
  lines := lines.push "  ]"
  lines := lines.push "}"

  IO.FS.writeFile outPath (String.intercalate "\n" lines.toList ++ "\n")
  IO.println s!"Wrote {outPath}: live_mods={liveMods.size}/{allLocalMods.size}, live_decls={liveLocalDecls.size}/{allLocalDecls.size} (dead_decls={deadLocalDecls.size})"

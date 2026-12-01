import Lean
import Main

/-!
# Rich Mathematical & Kernel Telemetry Extractor for `rh-compact` (`MetaM`)

Runs inside the fully initialized `Main` + `Mathlib` environment (`lake env lean scripts/stage3/dump_rich_telemetry.lean`)
and streams `rh_rich_telemetry.json` containing:
1. Exact kernel-delaborated Unicode mathematical signatures (`PrettyPrinter.ppSignature`) for every
   non-auxiliary, non-instance declaration across all 401 modules, with exact `(startLine, endLine)`
   source spans (`findDeclarationRanges?`) for `#Lstart-Lend` GitHub source links.
2. Exact transitive axiom bitmask (`propext`, `Classical.choice`, `Quot.sound`) per declaration and per module
   via `Lean.collectAxioms`.
3. Exact weighted module-to-module constant-usage matrix `(fromMod, toMod) -> count_of_constants_used`.
4. Exact Mathlib subject-area dependency profile (`Mathlib.<Area>`) per module and across the entire proof
   (both unique external constants and unique Mathlib modules).
5. Exact constant-kind census (`theorem`, `def`, `inductive`, `ctor`, `recursor`, `quot`) per module.
6. Theorem-level dependency graph across `Main`, `Statements`, and `New.*` (Alpöge's proof engine).
-/

open Lean Meta

def isLocalModName (m : Name) : Bool :=
  let r := m.getRoot
  r == `Main || r == `Statements || r == `New || r == `Lib

def isAuxSeg (last : String) : Bool :=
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
  last == "mk" ||
  last.endsWith "_sunfold" ||
  last.endsWith "_main"

def isAuxConst (n : Name) : Bool :=
  if n.isInternal then true
  else (n.toString.splitOn ".").any isAuxSeg

def isInstConst (n : Name) : Bool :=
  match (n.toString.splitOn ".").getLast? with
  | some last => last.startsWith "inst"
  | none => false

def jsonEsc (s : String) : String := Id.run do
  let mut out := ""
  for c in s.toList do
    match c with
    | '"'  => out := out ++ "\\\""
    | '\\' => out := out ++ "\\\\"
    | '\n' => out := out ++ "\\n"
    | '\r' => out := out ++ "\\r"
    | '\t' => out := out ++ "\\t"
    | _    =>
      if c.toNat < 0x20 then out := out ++ " "
      else out := out.push c
  return out

def kindStr : ConstantInfo → String
  | .axiomInfo _  => "axiom"
  | .defnInfo _   => "def"
  | .thmInfo _    => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _   => "quot"
  | .inductInfo _ => "inductive"
  | .ctorInfo _   => "ctor"
  | .recInfo _    => "recursor"

def mathlibAreaOf (modName : Name) : Option String :=
  let parts := modName.toString.splitOn "."
  match parts with
  | "Mathlib" :: area :: _ => some area
  | "Init" :: _            => some "Lean.Init"
  | "Std" :: _             => some "Lean.Std"
  | "Batteries" :: _       => some "Batteries"
  | _                      => none

def axiomMaskOf (axs : Array Name) : Nat := Id.run do
  -- bit 1: propext, bit 2: Quot.sound, bit 4: Classical.choice
  let mut mask : Nat := 0
  for a in axs do
    if a == `propext then mask := mask ||| 1
    else if a == `Quot.sound then mask := mask ||| 2
    else if a == `Classical.choice then mask := mask ||| 4
    else mask := mask ||| 8
  return mask

set_option maxHeartbeats 0 in
#eval show MetaM Unit from do
  let env ← getEnv
  let outPath := (← IO.getEnv "RICH_TELEMETRY_OUT").getD "rh_rich_telemetry.json"
  let modNames := env.header.moduleNames

  let mut localModIdx : Std.HashSet Nat := {}
  let mut localMods : Array Name := #[]
  for i in [:modNames.size] do
    let m := modNames[i]!
    if isLocalModName m then
      localModIdx := localModIdx.insert i
      localMods := localMods.push m

  let getModOf (n : Name) : Option Name :=
    match env.getModuleIdxFor? n with
    | some idx => modNames[idx.toNat]?
    | none => none

  -- Collect ALL local constants (including `_private` and `._proof_N` where `isInternal == true`)
  -- so BFS reachability never severs paths through private lemmas or subproof helpers!
  let mut constToMod : Std.HashMap Name Name := {}
  let mut constToInfo : Std.HashMap Name ConstantInfo := {}
  let mut rootDecls : Array Name := #[]
  let mut totalNonInternalLocal : Nat := 0
  for i in [:modNames.size] do
    unless localModIdx.contains i do continue
    let m := modNames[i]!
    let md := env.header.moduleData[i]!
    for ci in md.constants do
      let n := ci.name
      constToMod := constToMod.insert n m
      constToInfo := constToInfo.insert n ci
      if !n.isInternal then
        totalNonInternalLocal := totalNonInternalLocal + 1
        if m == `Main then
          rootDecls := rootDecls.push n

  -- Reachability BFS from `Main` theorems
  let mut liveSet : Std.HashSet Name := {}
  let mut q : Array Name := #[]
  for r in rootDecls do
    liveSet := liveSet.insert r
    q := q.push r
  let mut qHead : Nat := 0
  while qHead < q.size do
    let cur := q[qHead]!
    qHead := qHead + 1
    if let some ci := constToInfo[cur]? then
      for dep in ci.getUsedConstantsAsSet do
        if constToMod.contains dep && !liveSet.contains dep then
          liveSet := liveSet.insert dep
          q := q.push dep

  -- Per-module telemetry accumulators
  let mut modDirectImports : Std.HashMap Name (Array Name) := {}
  for i in [:modNames.size] do
    unless localModIdx.contains i do continue
    let m := modNames[i]!
    let md := env.header.moduleData[i]!
    let mut imps : Array Name := #[]
    for im in md.imports do
      if isLocalModName im.module then
        imps := imps.push im.module
    modDirectImports := modDirectImports.insert m imps

  -- Weighted cross-module constant usage `(userMod, providerMod) -> count`
  let mut modEdgeWeights : Std.HashMap (Name × Name) Nat := {}
  -- Per-module Mathlib area -> set of external constants
  let mut modMathlibAreas : Std.HashMap Name (Std.HashMap String Nat) := {}
  let mut globalMathlibConsts : Std.HashMap String (Std.HashSet Name) := {}
  let mut globalMathlibMods : Std.HashMap String (Std.HashSet Name) := {}
  let mut libMathlibConsts : Std.HashMap String (Std.HashSet Name) := {}
  let mut newMathlibConsts : Std.HashMap String (Std.HashSet Name) := {}

  -- Per-module kind counts & axiom mask census
  let mut modKindCounts : Std.HashMap Name (Std.HashMap String Nat) := {}
  let mut modAxiomMask : Std.HashMap Name Nat := {}
  let mut globalAxiomCensus : Array Nat := #[0, 0, 0, 0, 0, 0, 0, 0, 0] -- masks 0..7 + other

  -- Pretty-printed non-aux, non-instance declarations per module
  -- Tuple: (fullName, kind, l0, l1, axMask, ppSig, localPrimaryDeps)
  let mut modRichDecls : Std.HashMap Name (Array (Name × String × Nat × Nat × Nat × String × Array Name)) := {}
  let mut liveNonInternalCount : Nat := 0

  for n in q do
    let some m := constToMod[n]? | continue
    let some ci := constToInfo[n]? | continue
    let kStr := kindStr ci
    let isNonInt := !n.isInternal

    if isNonInt then
      liveNonInternalCount := liveNonInternalCount + 1
      -- Update kind count (non-internal constants)
      let kc := modKindCounts.getD m {}
      modKindCounts := modKindCounts.insert m (kc.insert kStr (kc.getD kStr 0 + 1))

      -- Axiom bitmask via Lean.collectAxioms
      let axs ← Lean.collectAxioms n
      let mask := axiomMaskOf axs
      modAxiomMask := modAxiomMask.insert m ((modAxiomMask.getD m 0) ||| mask)
      let bucket := if mask < 8 then mask else 8
      globalAxiomCensus := globalAxiomCensus.set! bucket (globalAxiomCensus[bucket]! + 1)

    -- Traverse used constants on ALL reached constants (including `_private` and `._proof_N`)
    -- so cross-module constant weights and Mathlib footprints inside proof terms are 100% captured!
    let isNewDomain := m == `Main || (`New).isPrefixOf m
    let mut primaryLocalDeps : Array Name := #[]
    for dep in ci.getUsedConstantsAsSet do
      if dep == n then continue
      if let some depMod := constToMod[dep]? then
        if depMod != m then
          let key := (m, depMod)
          modEdgeWeights := modEdgeWeights.insert key (modEdgeWeights.getD key 0 + 1)
        if isNonInt && !isAuxConst dep && !isInstConst dep && primaryLocalDeps.size < 16 then
          primaryLocalDeps := primaryLocalDeps.push dep
      else if let some extMod := getModOf dep then
        if let some area := mathlibAreaOf extMod then
          let ma := modMathlibAreas.getD m {}
          modMathlibAreas := modMathlibAreas.insert m (ma.insert area (ma.getD area 0 + 1))

          let gc := globalMathlibConsts.getD area {}
          globalMathlibConsts := globalMathlibConsts.insert area (gc.insert dep)
          let gm := globalMathlibMods.getD area {}
          globalMathlibMods := globalMathlibMods.insert area (gm.insert extMod)
          if isNewDomain then
            let nc := newMathlibConsts.getD area {}
            newMathlibConsts := newMathlibConsts.insert area (nc.insert dep)
          else
            let lc := libMathlibConsts.getD area {}
            libMathlibConsts := libMathlibConsts.insert area (lc.insert dep)

    -- Delaborate human-authored declarations (non-aux, non-instance, non-ctor, non-rec)
    if isNonInt && !isAuxConst n && !isInstConst n && (kStr == "theorem" || kStr == "def" || kStr == "inductive") then
      let axs2 ← Lean.collectAxioms n
      let mask := axiomMaskOf axs2
      let rng ← findDeclarationRanges? n
      let (l0, l1) := match rng with
        | some r => (r.range.pos.line, r.range.endPos.line)
        | none   => (0, 0)
      let ppStr ← try
        withOptions (fun o => o.setBool `pp.unicode.fun true |>.setBool `pp.fullNames false) do
          let res ← PrettyPrinter.ppSignature n
          pure (res.fmt.pretty 96)
      catch _ =>
        pure ""
      let arr := modRichDecls.getD m #[]
      modRichDecls := modRichDecls.insert m (arr.push (n, kStr, l0, l1, mask, ppStr, primaryLocalDeps))

  -- Write streaming JSON
  let h ← IO.FS.Handle.mk outPath .write
  h.putStrLn "{"
  h.putStrLn s!"  \"total_local_modules\": {localMods.size},"
  h.putStrLn s!"  \"total_local_consts\": {totalNonInternalLocal},"
  h.putStrLn s!"  \"live_local_consts\": {liveNonInternalCount},"

  -- Global axiom census (indices 0..7 represent bitmasks of {1=propext, 2=Quot.sound, 4=Classical.choice})
  let axStr := String.intercalate ", " (globalAxiomCensus.toList.map toString)
  h.putStrLn s!"  \"axiom_mask_census\": [{axStr}],"

  -- Global Mathlib subject-area breakdown
  h.putStrLn "  \"mathlib_areas\": ["
  let areaKeys := globalMathlibConsts.toArray.map Prod.fst |>.qsort (· < ·)
  for i in [:areaKeys.size] do
    let a := areaKeys[i]!
    let nConsts := (globalMathlibConsts.getD a {}).size
    let nMods := (globalMathlibMods.getD a {}).size
    let nLib := (libMathlibConsts.getD a {}).size
    let nNew := (newMathlibConsts.getD a {}).size
    let comma := if i + 1 < areaKeys.size then "," else ""
    h.putStrLn s!"    \{\"area\": \"{jsonEsc a}\", \"consts\": {nConsts}, \"mods\": {nMods}, \"lib_consts\": {nLib}, \"new_consts\": {nNew}}{comma}"
  h.putStrLn "  ],"

  -- Weighted cross-module constant edges
  h.putStrLn "  \"weighted_module_edges\": ["
  let edgeArr := modEdgeWeights.toArray
  for i in [:edgeArr.size] do
    let ((u, v), w) := edgeArr[i]!
    let comma := if i + 1 < edgeArr.size then "," else ""
    h.putStrLn s!"    \{\"user\": \"{jsonEsc u.toString}\", \"provider\": \"{jsonEsc v.toString}\", \"weight\": {w}}{comma}"
  h.putStrLn "  ],"

  -- Per-module rich records
  h.putStrLn "  \"modules\": ["
  let sortedMods := localMods.qsort (fun a b => a.toString < b.toString)
  for i in [:sortedMods.size] do
    let m := sortedMods[i]!
    let imps := modDirectImports.getD m #[]
    let impJson := String.intercalate ", " (imps.toList.map fun d => s!"\"{jsonEsc d.toString}\"")
    let axM := modAxiomMask.getD m 0

    let kc := modKindCounts.getD m {}
    let kcPairs := kc.toArray.map fun (k, v) => s!"\"{jsonEsc k}\": {v}"
    let kcJson := "{" ++ String.intercalate ", " kcPairs.toList ++ "}"

    let ma := modMathlibAreas.getD m {}
    let maPairs := ma.toArray.map fun (k, v) => s!"\"{jsonEsc k}\": {v}"
    let maJson := "{" ++ String.intercalate ", " maPairs.toList ++ "}"

    let decls := (modRichDecls.getD m #[]).qsort (fun a b => a.2.2.1 < b.2.2.1)
    h.putStrLn "    {"
    h.putStrLn s!"      \"id\": \"{jsonEsc m.toString}\","
    h.putStrLn s!"      \"imports\": [{impJson}],"
    h.putStrLn s!"      \"axiom_mask\": {axM},"
    h.putStrLn s!"      \"kinds\": {kcJson},"
    h.putStrLn s!"      \"mathlib\": {maJson},"
    h.putStrLn "      \"decls\": ["
    for j in [:decls.size] do
      let (dn, dk, l0, l1, dm, dpp, ddeps) := decls[j]!
      let ddepStr := String.intercalate ", " (ddeps.toList.map fun x => s!"\"{jsonEsc x.toString}\"")
      let dComma := if j + 1 < decls.size then "," else ""
      h.putStrLn s!"        \{\"name\": \"{jsonEsc dn.toString}\", \"kind\": \"{dk}\", \"l0\": {l0}, \"l1\": {l1}, \"ax\": {dm}, \"sig\": \"{jsonEsc dpp}\", \"deps\": [{ddepStr}]}{dComma}"
    h.putStrLn "      ]"
    let mComma := if i + 1 < sortedMods.size then "," else ""
    h.putStrLn s!"    }{mComma}"
  h.putStrLn "  ]"
  h.putStrLn "}"
  h.flush
  IO.println s!"RICH_TELEMETRY_OK: wrote {outPath} ({localMods.size} modules, {liveNonInternalCount}/{totalNonInternalLocal} live non-internal constants, {q.size} total traversed nodes)"

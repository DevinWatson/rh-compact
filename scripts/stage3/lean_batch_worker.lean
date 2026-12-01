import Lean

open Lean

/-!
# Persistent In-Process Lean 4 Batch File Validator

Eliminates `lake env lean` process-spawn overhead by running `Elab.runFrontend`
repeatedly inside one persistent Lean process per worker core.

Protocol (stdin -> stdout, one path per line):
  Input line:  <absolute_path_to_candidate.lean>
  Output line: OK <ms> <path>   |   FAIL <ms> <path>
-/

def checkFile (path : System.FilePath) : IO Bool := do
  let input ← IO.FS.readFile path
  let opts := Options.empty
    |>.setBool `autoImplicit false
    |>.setBool `relaxedAutoImplicit false
    |>.setNat `maxSynthPendingDepth 3
    |>.setNat `maxHeartbeats 4000000
  let (_, ok) ← Elab.runFrontend input opts path.toString `TempCandidate
  return ok

def main : IO Unit := do
  initSearchPath (← findSysroot)
  let stdin ← IO.getStdin
  let stdout ← IO.getStdout
  while true do
    let line ← stdin.getLine
    if line.isEmpty then break
    let pathStr := line.trim
    if pathStr.isEmpty then continue
    let t0 ← IO.monoMsNow
    let ok ← try
      checkFile pathStr
    catch _ =>
      pure false
    let dt := (← IO.monoMsNow) - t0
    if ok then
      stdout.putStrLn s!"OK {dt} {pathStr}"
    else
      stdout.putStrLn s!"FAIL {dt} {pathStr}"
    stdout.flush

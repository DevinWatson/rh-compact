# Lean 4 Proof Compaction & Dependency-Cone Guide (Including `AxiomMath/CFSG`)

This document describes the architecture, performance optimizations, and step-by-step usage of the `rh-compact` Lean 4 proof-compaction and reachability suite (`scripts/` and `scripts/stage3/`), including an explicit runbook for multi-gigabyte Lean `v4.35.0` `module`-system repositories such as **[`AxiomMath/CFSG`](https://github.com/AxiomMath/CFSG)** (Classification of Finite Simple Groups, `~12.6 GB`).

---

## 1. Pipeline Architecture (Four Soundness-Preserving Stages)

Every stage treats the Lean 4 kernel and [Palomar Comparator](https://github.com/leanprover/comparator) as the sole source of truth: theorem statement files and challenge harnesses remain **frozen byte-for-byte**, and every transformation is gated by Lean elaboration + final kernel replay.

| Stage | Script(s) | Transformation | Soundness Guarantee |
| :--- | :--- | :--- | :--- |
| **Stage 0: Kernel Cone Extraction** | `scripts/stage3/lean_cone_extractor.lean` | Walks compiled `.olean` (and `.olean.private` under `requiresModuleSystem = true`) from `<RootModule>`, computing exact term-reachable declarations and unreachable modules. | Exact kernel `ConstantInfo.getUsedConstantsAsSet` BFS starting from root exports. |
| **Stage 1: Whole-Module & Dead-Unit Pruning** | `scripts/stage3/lean_parallel_compress.py`, `scripts/rhmin.py` | Deletes unreachable `.lean` modules (forwarding any surviving `import` / `public import` edges to live transitive targets) and strips comments/docstrings/blank lines. | Per-file Lean verification + full `lake build <RootModule>`. |
| **Stage 2: Module Consolidation & AST Line-Folding** | `scripts/consolidate_modules.py`, `scripts/minify_lean.py`, `scripts/ultra_compress.py`, `scripts/check_parse.lean` | Inlines single-consumer local modules (closing open `namespace`/`section` scopes), folds wrapped signatures/tactics, `;`-chains same-indent tactics, and compacts token spacing with per-declaration delta-debugging fallback (`compress_fallback_files.py`). | Verified by `Parser.parseCommand` AST comparison (`check_parse.lean`) and binary-partition `lean` verification. |
| **Stage 3.5: Qualified Pruning & 1-Pass Speculative Golfing** | `scripts/stage3/lean_parallel_compress_v3.py` | Prunes unattributed dead declarations (with `namespace`-qualified matching and binary-partition fallback) and screens multi-line tactic proofs via a **1-pass `lean --json` speculative multi-closer**. | Accepted only if standalone `lean` exits `0` under full `lakefile.toml` options and final `lake build` + Comparator pass. |
| **Stage 4: Telemetry & Scholarly Atlas** | `scripts/stage3/dump_rich_telemetry.lean`, `build_proof_atlas.py`, `build_interactive_atlas.py` | Extracts delaborated `PrettyPrinter.ppSignature` statements, `#Lstart-Lend` source anchors, `Lean.collectAxioms` bitmasks, Mathlib subject census, and `N × N` pillar coupling matrices. | Read-only `MetaM` query over the compiled kernel `Environment`. |

---

## 2. Running the Suite Against `AxiomMath/CFSG`

[`AxiomMath/CFSG`](https://github.com/AxiomMath/CFSG) (`leanprover/lean4:v4.35.0`) differs from `rh-compact` in five critical ways that the v2/v4 scripts in `scripts/stage3/` explicitly handle:

1. **Lean 4.35 Module System (`requiresModuleSystem = true`):**
   Files start with `module` and use `public import`, `meta import`, `public section`, and `public` / `meta` modifiers. Crucially, Lean splits compiled artifacts into `.olean` (exported signatures) and `.olean.private` (private declarations and private theorem proof bodies). Calling `importModules` naively skips non-`public` transitive imports; `lean_cone_extractor.lean` instead calls `readModuleDataParts` directly on `.olean` + `.olean.server` + `.olean.private` so **all** private proof dependencies are traversed.
2. **Repository-Root Layout (`srcDir = "."`):**
   Modules live directly under repo root (`CFSG/`, `Certificates/`, `Comparator/`, `CFSG.lean`, `CFSGWithCertificates.lean`) rather than `src/`. Pass `--src-dir .`.
3. **Comparator Solution Root (`Comparator.Solution`):**
   Per `AxiomMath/CFSG/comparator.json`, the verified target module is `Comparator.Solution` (proving `CFSGComparator.classification : TauCeti.ClassificationStatement.{u}`), **not** the barrel file `CFSG.lean` (which exports dozens of auxiliary modules not needed by `Comparator.Solution`). Extracting the cone from `Comparator.Solution` exposes maximum dead-module savings.
4. **Precompiled Native & `include_str` Certificate Targets (`precompileModules = true`):**
   `lakefile.toml` defines dozens of `Certificates.Data.*` targets with `precompileModules = true` plus `CFSG/Certificates/Kernel/Common/IncludeStrChunks.lean`. Exclude these data blobs from syntactic rewriting via `--exclude-globs` while still letting Stage 0 delete any `Certificates.*` modules completely outside `Comparator.Solution`'s dependency cone.
5. **Per-File `autoImplicit` Settings:**
   `CFSG` modules set `set_option autoImplicit true` locally rather than `autoImplicit = false` in `lakefile.toml`. `lean_parallel_compress_v3.py` dynamically parses `[leanOptions]` and `moreLeanArgs` from `lakefile.toml` so project-appropriate flags are always used.

### Step-by-Step `AxiomMath/CFSG` Runbook

Assume `CFSG` is cloned at `/work/CFSG` with `lake build Comparator.Solution` already built (so `.lake/build/lib` contains `.olean` and `.olean.private` files), and `rh-compact` is cloned at `/work/rh-compact`:

#### Step 1: Extract the Kernel Dependency Cone of `Comparator.Solution`
```bash
cd /work/CFSG

lake env lean --run /work/rh-compact/scripts/stage3/lean_cone_extractor.lean \
  Comparator.Solution \
  Comparator,CFSGWithCertificates,CFSG,Certificates \
  /work/cfsg_cone.json
```
- **Memory & Speed:** Reads *only* local `Comparator.*`, `CFSG.*`, and `Certificates.*` `.olean`/`.olean.private` files (skipping Mathlib and TauCeti `.olean`s completely) and streams `/work/cfsg_cone.json` via a buffered `IO.FS.Handle`.
- Inspect the summary printed to stdout: `dead_local_modules` and `dead_local_decls` quantify the exact unreachable code relative to `CFSGComparator.classification`.

#### Step 2: Prune Unreachable Modules & Compact Comments/Whitespace
Freeze the Comparator boundary (`Comparator/Challenge.lean`, `Comparator/Solution.lean`) and exclude precompiled certificate tables and `include_str` loaders from syntactic rewriting:
```bash
FROZEN="Comparator/Challenge.lean,Comparator/Solution.lean,CFSG.lean,CFSGWithCertificates.lean,Certificates.lean"
EXCLUDE="Comparator/**,Certificates/Data/**,*IncludeStr*"

# Mode A: Keep human formatting, delete dead modules (with `public import` forwarding) & dead decls
python3 -u /work/rh-compact/scripts/stage3/lean_parallel_compress.py \
  --repo /work/CFSG \
  --cone-json /work/cfsg_cone.json \
  --src-dir . \
  --mode readable \
  --workers 32 \
  --frozen "$FROZEN" \
  --exclude-globs "$EXCLUDE"

# Or Mode B (`--mode smallest`): also strip comments, docstrings, and blank lines
```

#### Step 3: Qualified Dead-Declaration Pruning & 1-Pass Speculative Tactic Golfing
```bash
export LEAN_BIN="$(cd /work/CFSG && lake env which lean)"
export LEAN_PATH="$(cd /work/CFSG && lake env printenv LEAN_PATH)"

python3 -u /work/rh-compact/scripts/stage3/lean_parallel_compress_v3.py \
  --repo /work/CFSG \
  --cone-json /work/cfsg_cone.json \
  --src-dir . \
  --workers 32 \
  --frozen "$FROZEN" \
  --exclude-globs "$EXCLUDE" \
  --golf \
  --max-golf-attempts 40
```

#### Step 4: Full Kernel & Palomar Comparator Verification
```bash
cd /work/CFSG
unset LEAN_PATH
lake build Comparator.Solution

# Verify axioms directly in Lean:
lake env lean --stdin << 'EOF'
import Comparator.Solution
#print axioms CFSGComparator.classification
EOF
```
Expected output: `'CFSGComparator.classification' depends on axioms: [propext, Classical.choice, Quot.sound]`. Then run Palomar Comparator against `comparator.json` to confirm challenge/solution equivalence.

---

## 3. Performance Review & Implemented Speedups

Auditing the original `rh-compact` compression scripts identified four major throughput and memory bottlenecks, all of which have been resolved in the current codebase:

| Bottleneck in Original Tooling | Complexity / Cost Before | Implemented Fix | Measured / Asymptotic Gain |
| :--- | :--- | :--- | :--- |
| **1. Sequential `K × 7` `lean` spawns in `lean_parallel_compress_v3.py`** (spawning a fresh `lean` process per theorem × per tactic, with heavy `grind`/`aesop` tested before `<1 ms` `omega`/`ring`) | Up to `40 × 7 = 280` full-file `.olean` loads + elaborations per file (`2,185s` across 401 files even when 87% of proofs were skipped) | **1-Pass `lean --json` Speculative Multi-Closer:** replaces all `K` candidate theorems simultaneously with `by first \| omega \| ring \| positivity \| linarith \| simp_all \| aesop \| grind` and runs `lean --json` **once**; Lean recovers at command boundaries, finishing files with `0` closable proofs in **1 call** | **`25×–50×` fewer `lean` spawns** (completes 0-hit files in `1` pass instead of `140–280`) |
| **2. Full `importModules` + `map₁.toList` + `String.intercalate` in `lean_cone_extractor.lean`** | Deserialized all 9,000+ Mathlib `.olean`s into RAM, allocated millions of `List` cons cells, and built the entire JSON string in heap memory | **Local-only `readModuleDataParts` walker + `Std.HashMap` + streaming `IO.FS.Handle`:** skips external Mathlib/TauCeti `.olean`s entirely and streams JSON directly to disk | **`10×–30×` faster startup & `5×–10×` lower RAM** on `12.6 GB` repos like `CFSG`; `O(1)` output buffer memory |
| **3. Pure-Python char-by-char `['c'] * n` lexer in `rhmin.py`** | Allocated an `8N`-byte Python pointer list per file (`694 ms` on `rh-compact` `5.47 MB`) | **Compiled C-engine regex tokenizer (`_FAST_LEX_RE`)** with fast path when `--`/`/-` are absent and nested scanner only on `/-` spans | **Measured `3.7×–3.8×` faster** on commented files (`694 ms → 189 ms`) and **`35.0×` faster** (`143.6 ms → 4.1 ms / MB`) on comment-free files |
| **4. Workspace disk writes for every rejected trial** | Wrote temporary `.lean` files into `src/**` on every candidate check (SSD write amplification + risk of stray files on `SIGKILL`) | **`/dev/shm` (`tmpfs` RAM disk) routing** whenever `include_str` is not used in the candidate file | **Zero disk write amplification** and clean workspace isolation |

### Next-Level Throughput Ceiling (For `10,000+`-Module Repositories)

If running fine-grained per-line tactic minimization (beyond 1-line closers) on repositories with `5,000–15,000` files:
1. **In-Memory Post-Header `Command.State` Snapshotting (`Lean.Elab.Frontend`):** Even with `/dev/shm` and 1-pass speculative screening, spawning `lean` once per file pays `0.5–3.0s` to `mmap` transitive `.olean` imports. Extending `lean_batch_worker.lean` to cache `(headerImports, Environment)` across trials on the same file eliminates `import` loading on trials `2..N` (`<30 ms` incremental re-elaboration).
2. **Prefix `Command.State` Checkpointing:** When testing candidates near the bottom of a `1,500`-line file, snapshotting `Command.State` at quartile line boundaries avoids re-elaborating the top `1,200` lines.
3. **AST-Only Pre-Filtering for Syntactic Passes:** Always run `check_parse.lean` (pure parser without typechecking, `~100 files/sec`) before invoking kernel elaboration in `ultra_compress.py` so syntactically invalid folds are rejected in `<5 ms`.

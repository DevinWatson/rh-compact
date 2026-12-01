#!/usr/bin/env bash
set -euo pipefail

# Fast Cloud Upgrade Runner (~2–4 min against warm `.lake` build):
# 1. Installs upgraded scripts/ and docs/COMPRESSION_GUIDE.md without invalidating `src/` .olean cache.
# 2. Verifies lake build Main & captures verbatim VerifyMain.lean output.
# 3. Runs v2 local-only .olean cone extractor (lean_cone_extractor.lean).
# 4. Runs dump_rich_telemetry.lean (MetaM PrettyPrinter.ppSignature delaboration, exact #L spans,
#    Lean.collectAxioms constructivity census, Mathlib subject-area census, weighted constant-flow edges).
# 5. Rebuilds the Scholarly Atlas (docs/index.html), STATEMENTS.md, blueprint/src/content.tex,
#    VERIFICATION.md, and README.md, then enforces adversarial_self_check.py --require-headers.

BUNDLE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
TARGET_REPO="${TARGET_REPO:-$BUNDLE_ROOT}"
ELAN_BIN_DIR="${ELAN_BIN_DIR:-$HOME/.elan/bin}"

export PATH="$ELAN_BIN_DIR:/usr/local/bin:/usr/bin:/bin:$PATH"
export LEAN_NUM_THREADS=1

echo "=== [1/5] Installing upgraded scripts/ and docs/COMPRESSION_GUIDE.md into $TARGET_REPO ==="
if [[ "$BUNDLE_ROOT" != "$TARGET_REPO" ]]; then
  mkdir -p "$TARGET_REPO/docs"
  cp -f "$BUNDLE_ROOT/docs/COMPRESSION_GUIDE.md" "$TARGET_REPO/docs/COMPRESSION_GUIDE.md"
  rm -rf "$TARGET_REPO/scripts"
  cp -R "$BUNDLE_ROOT/scripts" "$TARGET_REPO/scripts"
fi

cd "$TARGET_REPO"
mkdir -p logs

echo '=== [2/5] Incremental lake build Main & verbatim VerifyMain.lean check ==='
lake build Main 2>&1 | tee logs/build_main.log
lake env lean VerifyMain.lean 2>&1 | tee logs/verify_main.log

echo '=== [3/5] Running v2 local-.olean lean_cone_extractor.lean ==='
t0=$(date +%s)
lake env lean --run scripts/stage3/lean_cone_extractor.lean Main Main,Statements,New,Lib rh_cone.json \
  | tee logs/cone_v2.log
t1=$(date +%s)
echo "lean_cone_extractor v2 wall-clock: $((t1 - t0))s"

echo '=== [4/5] Running dump_rich_telemetry.lean (MetaM delaboration + Mathlib & Axiom census) ==='
RICH_TELEMETRY_OUT="$TARGET_REPO/rh_rich_telemetry.json" lake env lean scripts/stage3/dump_rich_telemetry.lean \
  | tee logs/rich_telemetry.log

echo '=== [5/5] Building Scholarly Mathematical Atlas, Statements, Blueprint, Docs & Running Self-Check ==='
python3 -u scripts/stage3/build_proof_atlas.py \
  --repo "$TARGET_REPO" \
  --cone-json rh_cone.json \
  --rich-json "$TARGET_REPO/rh_rich_telemetry.json" \
  --title "rh-compact — Formalization of the Generalized Riemann Hypothesis"

python3 -u scripts/stage3/build_interactive_atlas.py --repo "$TARGET_REPO"

python3 -u scripts/stage3/generate_docs_and_audit.py \
  --repo "$TARGET_REPO" \
  --cone-json rh_cone.json \
  --build-log logs/build_main.log \
  --verify-log logs/verify_main.log

python3 -u scripts/stage3/adversarial_self_check.py --repo "$TARGET_REPO" --require-headers
rm -rf rh_cone.json rh_rich_telemetry.json logs

echo "=== SCHOLARLY ATLAS & TOOLING UPGRADE COMPLETE ==="

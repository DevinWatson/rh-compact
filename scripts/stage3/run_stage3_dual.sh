#!/usr/bin/env bash
set -euo pipefail

# Portable Stage 3 dual-mode compaction runner (no hardcoded host paths).
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

SEMANTIC_REPO="${SEMANTIC_REPO:-}"
READABLE_REPO="${READABLE_REPO:-$REPO_ROOT}"
CONE_JSON="${CONE_JSON:-$REPO_ROOT/rh_cone.json}"
WORKERS="${WORKERS:-20}"
FROZEN="${FROZEN:-src/Main.lean,src/Statements.lean,Challenge.lean,VerifyMain.lean}"

export LEAN_NUM_THREADS=1

if [[ -n "$SEMANTIC_REPO" && -d "$SEMANTIC_REPO" ]]; then
  echo "=== [1/4] Stage 3 Semantic Smallest ($SEMANTIC_REPO) ==="
  export LEAN_PATH="$(cd "$SEMANTIC_REPO" && lake env printenv LEAN_PATH)"
  python3 -u "$SCRIPT_DIR/lean_parallel_compress.py" \
    --repo "$SEMANTIC_REPO" --cone-json "$CONE_JSON" \
    --src-dir src --mode smallest --golf --workers "$WORKERS" --frozen "$FROZEN"

  echo "=== [2/4] Full Kernel Verification ($SEMANTIC_REPO) ==="
  (
    cd "$SEMANTIC_REPO"
    unset LEAN_PATH
    lake build Main
    lake env lean VerifyMain.lean
    echo "SEMANTIC_SMALLEST_LINES=$(find src -name '*.lean' -exec cat {} + | wc -l)"
  )
fi

echo "=== [3/4] Stage 3 Statements-Preserved Compact Edition ($READABLE_REPO) ==="
export LEAN_PATH="$(cd "$READABLE_REPO" && lake env printenv LEAN_PATH)"
python3 -u "$SCRIPT_DIR/lean_parallel_compress.py" \
  --repo "$READABLE_REPO" --cone-json "$CONE_JSON" \
  --src-dir src --mode readable --workers "$WORKERS" --frozen "$FROZEN"

echo "=== [4/4] Full Kernel Verification ($READABLE_REPO) ==="
(
  cd "$READABLE_REPO"
  unset LEAN_PATH
  lake build Main
  lake env lean VerifyMain.lean
  echo "COMPACT_EDITION_LINES=$(find src -name '*.lean' -exec cat {} + | wc -l)"
)
echo "RH_STAGE3_DUAL_COMPLETE_OK"

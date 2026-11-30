#!/usr/bin/env bash
set -euo pipefail
export PATH="/mnt/math/elan/bin:/home/devin/.elan/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
export LEAN_NUM_THREADS=1
FROZEN='src/Main.lean,src/VerifyMain.lean,src/RiemannHypothesis.lean,src/GRH.lean,src/Definitions.lean'

echo "=== [1/4] Stage 3 Genuine Semantic Smallest (rh-stage3-semantic) ==="
export LEAN_PATH="$(cd /mnt/math/work/rh-stage3-semantic && lake env printenv LEAN_PATH)"
python3 -u /mnt/math/work/lean_parallel_compress.py   --repo /mnt/math/work/rh-stage3-semantic   --cone-json /mnt/math/work/rh_cone.json   --src-dir src --mode smallest --golf --workers 20 --frozen "$FROZEN"

echo "=== [2/4] Full Kernel Verification: rh-stage3-semantic ==="
cd /mnt/math/work/rh-stage3-semantic
unset LEAN_PATH
lake build Main
lake env lean VerifyMain.lean
echo "SEMANTIC_SMALLEST_LINES=$(find src -name '*.lean' -exec cat {} + | wc -l)"

echo "=== [3/4] Stage 3 Human-Readable Edition (rh-readable-lean) ==="
export LEAN_PATH="$(cd /mnt/math/work/rh-readable-lean && lake env printenv LEAN_PATH)"
python3 -u /mnt/math/work/lean_parallel_compress.py   --repo /mnt/math/work/rh-readable-lean   --cone-json /mnt/math/work/rh_cone.json   --src-dir src --mode readable --workers 20 --frozen "$FROZEN"

echo "=== [4/4] Full Kernel Verification: rh-readable-lean ==="
cd /mnt/math/work/rh-readable-lean
unset LEAN_PATH
lake build Main
lake env lean VerifyMain.lean
echo "READABLE_EDITION_LINES=$(find src -name '*.lean' -exec cat {} + | wc -l)"
echo "RH_STAGE3_DUAL_COMPLETE_OK"

#!/bin/bash
# GRH compact 档复现构建：deps 解析 → 构建 → 公理核验
export PATH="$HOME/.elan/bin:$PATH"
export ELAN_NO_OVERRIDE_NOTICE=1
export ULIMIT_STACK_SIZE=67108864
cd "$(cd "$(dirname "$0")" && pwd)/grh-lean/grh-compact" || exit 1
ulimit -s unlimited
echo "=== [$(date -u +%FT%TZ)] lake update ==="
lake update 2>&1 || { echo LAKE_UPDATE_FAIL; exit 2; }
echo "=== [$(date -u +%FT%TZ)] deps fetched, lake build ==="
lake build -j 0 2>&1 || { echo LAKE_BUILD_FAIL; exit 3; }
echo "=== [$(date -u +%FT%TZ)] build OK, PrintAxioms ==="
lake env lean scripts/PrintAxioms.lean 2>&1 || { echo AXIOMS_FAIL; exit 4; }
echo "=== [$(date -u +%FT%TZ)] ALL_DONE ==="

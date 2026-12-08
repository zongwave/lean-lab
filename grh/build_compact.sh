#!/bin/bash
# 复现构建：grh-compact（Anthropic 精简版 76k 行档）
set -x
export PATH="$HOME/.elan/bin:$PATH"
export ULIMIT=unlimited
cd "$(cd "$(dirname "$0")" && pwd)/grh-lean/grh-compact" || exit 1
ulimit -s unlimited
echo "=== toolchain ==="; elan toolchain install leanprover/lean4:v4.35.0 || exit 2
echo "=== cache get ==="; lake exe cache get || exit 3
echo "=== build ==="; lake build || exit 4
echo "=== axioms ==="; lake env lean scripts/PrintAxioms.lean || exit 5
echo "=== ALL_DONE ==="

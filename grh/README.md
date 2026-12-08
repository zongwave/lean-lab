# GRH Lean 证明复现

复现对象：[lsernau/grh-lean](https://github.com/lsernau/grh-lean)（Anthropic PBC，Apache-2.0）`grh-compact/` 档，upstream commit `72fead102f663d5c7a407964a13dc0cf9d977207`（112,760 行 Lean / 796 文件）。

## 步骤

```bash
# 1. 上游 checkout 到本目录的 grh-lean/（不入库，.gitignore 已排除）
git clone https://github.com/lsernau/grh-lean.git
cd grh-lean && git checkout 72fead10 && cd ..

# 2. 一键构建（cache get → lake build → PrintAxioms）
./run_build.sh        # 或 build_compact.sh；需 ulimit -s unlimited（脚本已内置）
```

预期：`Build completed successfully (9843 jobs)`；`PrintAxioms` 对五个定理输出 `depends on axioms: [propext, Classical.choice, Quot.sound]`（参考件：`printaxioms_out.txt`）。

## 资源需求

- 磁盘：`.lake` ≈ 16 GB；mathlib olean 缓存 ≈ 500 MB（`~/.cache/mathlib`）
- 时间：mathlib 缓存命中时 ≈ 70 min（128 核）；无缓存另加 mathlib 源码编译 ≈ 1.5-2 h

## 本目录文件

| 文件 | 说明 |
|---|---|
| `REPRODUCE_REPORT.md` | 本机复现结果与锚点核验记录 |
| `run_build.sh` / `build_compact.sh` | 复现脚本（相对本目录定位） |
| `printaxioms_out.txt` | 公理核查实际输出 |
| `grh-lean/` `exports/` `*.log` `grh-lean.tar.gz` | 本地大件，不入库 |

## 状态声明（照录上游 README）

该证明仅通过机器检查（Lean 类型检查 + 公理核查），尚未经人工通读。

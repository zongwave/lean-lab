<p align="center"><img src="assets/logo_header.svg?v=1" width="240" alt="lean-lab logo"></p>

# lean-lab

Lean 4 学习与实验工程集合。每个子目录是独立的 lake 工程或复现套件；统一工具链 **Lean v4.35.0** + **Mathlib rev 56a00585**。

| 目录        | 内容                                                                                                        |
| ----------- | ----------------------------------------------------------------------------------------------------------- |
| `pythag/` | 勾股定理证明练习：`Challenge.lean`（空位）/ `Solution.lean`（参考解）/ `PrintAxioms.lean`（公理核查） |
| `grh/`    | 黎曼猜想（GRH）Lean 证明的复现脚本与结果记录（源码不入库，指向上游）                                        |
| `course/` | Lean 101 三课练习：计算即证明 / 命题构造 / 归纳，含参考解答与公理核查                                        |

## 环境

```bash
# elan 安装后，工具链由 lean-toolchain 自动解析
lake exe cache get   # 拉 mathlib 预编译 olean；缓存不可达时需源码编译（1.5h+）
lake build
```

## pythag：证明练习

1. `lake build`（首次会拉取并缓存 mathlib）；
2. 在 VSCode + Lean 扩展中打开 `Challenge.lean`，把每个 `sorry` 替换成真实证明（题面注释含 tactic 提示）；
3. `lake env lean PrintAxioms.lean` 核查：干净证明只应依赖 `[propext, Classical.choice, Quot.sound]`，出现 `sorryAx` 即仍有未证缺口。

## course：Lean 101

三课入门练习（`L01` 计算即证明、`L02` ∧∨¬∀∃、`L03` 归纳与自建函数），
课内留 `sorry` 练习、`Solutions.lean` 给参考解答；
`lake env lean Course101/PrintAxioms.lean` 显示参考解答中 8 个定理完全不依赖公理。
详见 `course/README.md`。

## grh：GRH 复现

复现步骤、上游锚点与本机结果见 `grh/README.md` 与 `grh/REPRODUCE_REPORT.md`。本仓库只保存脚本与记录：上游证明源码（lsernau/grh-lean，Apache-2.0）、`.lake` 构建产物（≈16 GB）、proof 导出（exports，≈9 GB）、构建日志均不入库。

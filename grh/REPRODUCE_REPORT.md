# GRH Lean 证明复现记录

日期：2026-12-07（UTC）。机器：aarch64，128 核 / 1TB RAM。

## 复现对象
- 仓库 lsernau/grh-lean（Anthropic PBC，Apache-2.0），upstream commit 72fead102f663d5c7a407964a13dc0cf9d977207。
- 构建目标 grh-compact/：112,760 行 Lean / 796 文件（官方口径 76k 有效行，"精简版十来万行"档）。
- 工具链锚点：Lean 4.35.0（aarch64 release，官方 tar 校验后 elan link）+ Mathlib rev 56a005855ea17e0b0958f73ec801ae140b0a1679（lake-manifest.json 实测）。

## 结果
1. `lake build`：**成功**，"Build completed successfully (9843 jobs)"，退出码 0，日志 error 计数 0。log：本目录 build_compact2.log（11:53→13:01:41 UTC，约 68 分钟，含 mathlib olean 缓存 9,031 文件解压后的重校验；mathlib 本体未源码编译）。
2. `lake env lean scripts/PrintAxioms.lean`（输出存 printaxioms_out.txt），五定理公理依赖全部为且仅为三公理：
   - riemannHypothesis / riemannZeta_eq_zero_re / LFunction_ne_zero_of_half_lt_re / LFunction_eq_zero_re / LFunction_eq_zero_re_of_isPrimitive
   - 各自 `depends on axioms: [propext, Classical.choice, Quot.sound]`。
3. 语句对账：
   - src/Statements.lean 仅 `import Mathlib`（另含 4 个自建等价 Prop）。
   - 核心定理 `theorem riemannHypothesis : RiemannHypothesis`（src/Main.lean:4），目标命题 `RiemannHypothesis` 为 Mathlib 原定义（Mathlib/NumberTheory/LSeries/RiemannZeta.lean:185：∀ s, riemannZeta s = 0 → 非平凡零点 → s.re = 1/2），项目内无重定义。
   - src/Main.lean 注释署明"证明系 Levent Alpöge 与 Claude 完成"。

## 环境事实
- github 直连不可达，git/lake 经 gh-proxy.com insteadOf 通道；mathlib olean 缓存经 cache get 自带解析通道全量命中（9,031 文件，~500MB）。
- 独立复核见下节。

## 独立复核（Comparator，2026-12-08）

- 导出件：grh-compact 全 development 的 export（`exports/Main.ndjson`，9.8 GB），导出符号含五定理（riemannHypothesis 等）、三公理（propext / Quot.sound / Classical.choice）与 Nat 核心运算。
- nanoda（Rust 独立实现的 Lean kernel）：接受该 solution。
- Lean 官方 default kernel：接受该 solution。
- 导出件中 `sorryAx` 出现 0 次。
- 日志：`exports/comparator_run.log`。

## 状态声明（照录上游 README）
该证明仅通过机器检查（Lean 类型检查 + 公理核查），尚未经人工通读。

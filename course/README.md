# course：Lean 101

三课练习，只需 Lean 核心与少量 Mathlib 策略（`norm_num`、`omega`、`simp`）。

| 文件 | 内容 |
| --- | --- |
| `Course101/L01_warmup.lean` | 计算即证明：`rfl` / `decide` / `norm_num` |
| `Course101/L02_logic.lean` | ∧ ∨ ¬ ∀ ∃ 的引入与消除 |
| `Course101/L03_induction.lean` | `induction`、递归定义与自建函数上的归纳证明 |
| `Course101/Solutions.lean` | 参考解答（做完再看） |
| `Course101/PrintAxioms.lean` | 对参考解答做公理核查 |

```bash
lake build          # 课内 sorry 会产生警告，属预期
lake env lean Course101/PrintAxioms.lean   # 参考解答应无 sorryAx
```

练法：在 VSCode + Lean 扩展中打开课内文件，把每个 `sorry` 换成真实证明；
`lake build` 不再出现 "declaration uses 'sorry'" 即全部完成。

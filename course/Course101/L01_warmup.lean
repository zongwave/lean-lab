/-
# 第 1 课：热身——计算即证明

Lean 的世界观：命题是类型，证明是项（Curry–Howard）。
而 Lean 的杀手锏是：很多命题的证明"就是计算本身"。
本课练三件自动化工具：`rfl`（定义性相等）、`decide`（可判定命题暴力判定）、
`norm_num`（数值化简）。

练法：在 VSCode + Lean 扩展中打开本文件，把 `sorry` 逐个替换。
`lake build` 无警告即过关。
-/
import Mathlib.Tactic

/-! ## 1.1 项与类型 -/

-- 光标停在 `#check` 行上，右侧 InfoView 显示该项的类型。
#check (2 + 3 : Nat)      -- Nat.add 按第二个参数递归定义
#check (Nat.succ 0 : Nat) -- 0 的后继，即 1
#check (true : Bool)

/-! ## 1.2 `rfl`：把两边算到同一个值，等式即成立 -/

example : 2 + 3 = 5 := rfl            -- 纯计算，没有"推理"
example : (17 : Nat) / 5 = 3 := rfl   -- Nat.div 同样可算
example : ([1, 2, 3] : List Nat).reverse = [3, 2, 1] := rfl

/-! ## 1.3 `decide`：可判定（Decidable）命题直接求值出证明 -/

example : 3 < 7 := by decide
example : Even 100 := by decide

/-! ## 1.4 `norm_num`：数值目标化简（比 decide 更会化简） -/

example : 12345 * 6789 = 83810205 := by norm_num
example : 2 ^ 10 = 1024 := by norm_num

/-! ## 练习（把 sorry 换掉） -/

/-- 练习 1.1：两边约简后是同一个数。 -/
example : 7 * 8 = 56 := by sorry

/-- 练习 1.2：商和余数各算各的。提示：`exact ⟨_, _⟩` 拆合取。 -/
example : (17 : Nat) / 5 = 3 ∧ 17 % 5 = 2 := by sorry

/-- 练习 1.3：布尔逻辑也是可判定命题。 -/
example : !(true && false) = true := by sorry

/-- 练习 1.4：2 的 16 次方。`rfl`/`decide`/`norm_num` 都该能收。 -/
example : 2 ^ 16 = 65536 := by sorry

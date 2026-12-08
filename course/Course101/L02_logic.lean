/-
# 第 2 课：命题的构造——∧ ∨ ¬ ∀ ∃

每条逻辑连接词有两条规则：
- **引入**（怎么证明它）：⟨⟩、Or.inl/inr、intro、提供 witnesses；
- **消除**（怎么使用它）：h.1/.2、cases、obtain。

这一课起，`sorry` 不能再靠计算蒙混——必须按结构搭证明。
-/
import Mathlib.Tactic

/-! ## 2.1 合取 ∧ -/

example (h : 1 < 2 ∧ 2 < 3) : 1 < 3 := lt_trans h.1 h.2
example (h₁ : 1 < 2) (h₂ : 2 < 3) : 1 < 2 ∧ 2 < 3 := ⟨h₁, h₂⟩

/-! ## 2.2 析取 ∨：引入要选边，使用要分情况 -/

example : 2 < 3 ∨ 3 < 2 := Or.inl (by decide)

example {a : Nat} (h : a = 0 ∨ a = 1) (ha : a ≠ 1) : a = 0 := by
  cases h with
  | inl h0 => exact h0
  | inr h1 => exact absurd h1 ha

/-! ## 2.3 否定：¬A 就是 A → False -/

example {P : Prop} (h : ¬P) (hp : P) : False := h hp
example : (0 < 0 → False) → ¬ (0 < 0) := fun h => h  -- ¬A 展开就是 A → False，函数原样通过

/-! ## 2.4 全称 ∀：intro 拿走任意元 -/

example : ∀ n : Nat, n + 0 = n := by
  intro n
  exact Nat.add_zero n

/-! ## 2.5 存在 ∃：给 witness 和验证 -/

example : ∃ n : Nat, n > 3 := ⟨4, by decide⟩

example {P : Nat → Prop} (h : ∃ n : Nat, P n ∧ P (n + 1)) : ∃ n : Nat, P n := by
  obtain ⟨n, hn, _⟩ := h
  exact ⟨n, hn⟩

/-! ## 练习 -/

/-- 练习 2.1：合取交换。 -/
example {a b : Prop} (h : a ∧ b) : b ∧ a := by sorry

/-- 练习 2.2：析取交换。 -/
example {a b : Prop} (h : a ∨ b) : b ∨ a := by sorry

/-- 练习 2.3：自然数没有比 0 小的。提示：intro 拿到 witness 后用 `Nat.not_lt_zero`。 -/
example : ¬ ∃ n : Nat, n < 0 := by sorry

/-- 练习 2.4：等于的对称性，∀ 加蕴含。 -/
example : ∀ n m : Nat, n = m → m = n := by sorry

/-- 练习 2.5：存在一个大于 10 的素数。提示：witness 给 11，`decide` 验证。 -/
example : ∃ p : Nat, Nat.Prime p ∧ p > 10 := by sorry

/-- 练习 2.6：偶数加一是奇数（`Odd n` 定义为 ∃ m, n = m + m + 1）。 -/
example (h : ∃ n : Nat, Even n ∧ n > 4) : ∃ n : Nat, Odd (n + 1) := by sorry

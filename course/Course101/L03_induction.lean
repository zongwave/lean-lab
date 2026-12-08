/-
# 第 3 课：归纳——对无穷多个自然数说话的唯一办法

`induction n with | zero => ... | succ k ih => ...`
自动生成两个目标：n = 0 时，以及假设 k 成立（ih）证 k+1。
递归定义（`def` 按结构递归）+ 归纳证明，是 Lean 里数据与定理的共用骨架。
-/
import Mathlib.Tactic

/-! ## 3.1 第一次归纳 -/

example : ∀ n : Nat, 0 + n = n := by
  intro n
  induction n with
  | zero => rfl                    -- 0 + 0 = 0
  | succ k ih =>                                    -- 0+(k+1) 化简为 (0+k)+1
      show Nat.succ (0 + k) = Nat.succ k
      exact congrArg Nat.succ ih

/-! ## 3.2 归纳定义的函数 + 归纳证明 -/

/-- 自己写的列表反转（不用库里的 `reverse`）。 -/
def mirror : List α → List α
  | [] => []
  | x :: xs => mirror xs ++ [x]

/-- 反转的辅助引理：先反转再拼接 = 反着拼。 -/
theorem mirror_append (xs ys : List α) :
    mirror (xs ++ ys) = mirror ys ++ mirror xs := by
  induction xs with
  | nil => simp [mirror]
  | cons x xs ih => simp [mirror, ih, List.append_assoc]

/-- 反转两次回到原样。 -/
theorem mirror_mirror (l : List α) : mirror (mirror l) = l := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
      show mirror (mirror xs ++ [x]) = x :: xs
      rw [mirror_append, ih]
      simp [mirror]

/-! ## 3.3 站在库上：先用别人的定理，再自己造 -/

example (a b : Nat) : a + b = b + a := Nat.add_comm a b
example (a b c : Nat) : a + b + c = c + b + a := by omega

/-! ## 练习 -/

/-- 练习 3.1：加法结合律。对 a 归纳，用 `Nat.succ_add`。 -/
example : ∀ a b c : Nat, a + (b + c) = (a + b) + c := by sorry

/-- 练习 3.2：自己证 `mirror_append`（正文那个），再证 `mirror_mirror`。
不允许 `simp` 一步到位时，可用 `show` + `rw` 手推。 -/
theorem my_mirror_append (xs ys : List Nat) :
    mirror (xs ++ ys) = mirror ys ++ mirror xs := by sorry

theorem my_mirror_mirror (l : List Nat) : mirror (mirror l) = l := by sorry

/-- 练习 3.3（挑战，与上面无关）：∀ n, n + n = 2 * n。
`2 * n` 展开是什么？归纳还是 `ring`，都欢迎。 -/
example : ∀ n : Nat, n + n = 2 * n := by sorry

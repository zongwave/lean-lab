/-
# 参考解答（Solutions）

先自己做完练习再看。本文件构建时不应出现任何 sorry 警告；
`PrintAxioms.lean` 核查这里每个定理的公理依赖。
-/
import Course101.L01_warmup
import Course101.L02_logic
import Course101.L03_induction

/-! ## 第 1 课 -/

theorem L01_ex1 : 7 * 8 = 56 := rfl

theorem L01_ex2 : (17 : Nat) / 5 = 3 ∧ 17 % 5 = 2 := ⟨rfl, rfl⟩

theorem L01_ex3 : !(true && false) = true := rfl

theorem L01_ex4 : 2 ^ 16 = 65536 := by norm_num

/-! ## 第 2 课 -/

theorem L02_ex1 {a b : Prop} (h : a ∧ b) : b ∧ a := ⟨h.2, h.1⟩

theorem L02_ex2 {a b : Prop} (h : a ∨ b) : b ∨ a := by
  cases h with
  | inl ha => exact Or.inr ha
  | inr hb => exact Or.inl hb

theorem L02_ex3 : ¬ ∃ n : Nat, n < 0 := by
  intro h
  obtain ⟨n, hn⟩ := h
  exact Nat.not_lt_zero n hn

theorem L02_ex4 : ∀ n m : Nat, n = m → m = n := by
  intro n m heq
  exact heq.symm

theorem L02_ex5 : ∃ p : Nat, Nat.Prime p ∧ p > 10 :=
  ⟨11, by decide, by decide⟩

theorem L02_ex6 (h : ∃ n : Nat, Even n ∧ n > 4) : ∃ n : Nat, Odd (n + 1) := by
  obtain ⟨n, hn, _⟩ := h
  obtain ⟨m, hm⟩ := hn
  refine ⟨n, m, ?_⟩
  omega

/-! ## 第 3 课 -/

theorem L03_ex1 : ∀ a b c : Nat, a + (b + c) = (a + b) + c := by
  intro a
  induction a with
  | zero => intro b c; simp
  | succ k ih => intro b c; simp [Nat.succ_add, ih]

theorem L03_my_mirror_append (xs ys : List Nat) :
    mirror (xs ++ ys) = mirror ys ++ mirror xs := by
  induction xs with
  | nil => simp [mirror]
  | cons x xs ih => simp [mirror, ih, List.append_assoc]

theorem L03_my_mirror_mirror (l : List Nat) : mirror (mirror l) = l := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
      show mirror (mirror xs ++ [x]) = x :: xs
      rw [mirror_append, ih]
      simp [mirror]

theorem L03_ex3 : ∀ n : Nat, n + n = 2 * n := by
  intro n
  omega

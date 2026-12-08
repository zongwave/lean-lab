import Mathlib

open scoped InnerProductSpace

theorem triple_3_4_5 : (3 : ℕ)^2 + 4^2 = 5^2 := by decide

theorem square_expand (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by ring

theorem pythagoras {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {x y : E} (h : ⟪x, y⟫_ℝ = 0) : ‖x + y‖^2 = ‖x‖^2 + ‖y‖^2 := by
  rw [norm_add_sq_real, h, mul_zero, add_zero]

def sqdist (v w : Fin 2 → ℝ) : ℝ := (v 0 - w 0)^2 + (v 1 - w 1)^2

/-- 坐标点 (x, y) 视为 Fin 2 → ℝ -/
def pt (x y : ℝ) : Fin 2 → ℝ := fun i => if i = 0 then x else y

theorem right_triangle (a b : ℝ) :
    sqdist (pt 0 0) (pt a b) = sqdist (pt 0 0) (pt a 0) + sqdist (pt a 0) (pt a b) := by
  unfold sqdist; simp [pt]

theorem triple_gen (m n : ℤ) : (m^2 - n^2)^2 + (2 * m * n)^2 = (m^2 + n^2)^2 := by ring

theorem sin_pythag (x : ℝ) : Real.sin x ^ 2 + Real.cos x ^ 2 = 1 := Real.sin_sq_add_cos_sq x

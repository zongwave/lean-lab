/-
# 勾股定理练习卷（Challenge）

每题只有语句，证明处是 `sorry`（"暂缺"占位符）。
Lean 会对 `sorry` 报警告——它不是证明的一部分，任何带 `sorry` 的定理
都会在公理核查里暴露出额外公理 `sorryAx`，这正是"作弊可检测"的机制。

在 VSCode + Lean 扩展里打开本文件、把光标停在 `sorry` 上按 `Ctrl+C`，
会把 goal（待证目标）复制到剪贴板，方便在 Lean Zen 查引理。
-/
import Mathlib

open scoped InnerProductSpace

/-- 第 0 关：3² + 4² = 5²。提示：`decide`（有限计算直接判定）。 -/
theorem triple_3_4_5 : (3 : ℕ)^2 + 4^2 = 5^2 := by sorry

/-- 第 1 关：完全平方公式。提示：`ring`（多项式恒等式判定）。 -/
theorem square_expand (a b : ℝ) : (a + b)^2 = a^2 + 2*a*b + b^2 := by sorry

/-- 第 2 关：勾股定理的线性代数形态——
两条边正交（内积为 0）时，"斜边平方 = 两直角边平方和"。
提示：Mathlib 已证 `norm_add_sq_real : ‖x + y‖² = ‖x‖² + ‖y‖² + 2·⟪x, y⟫`，
把正交假设代入即可。 -/
theorem pythagoras {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    {x y : E} (h : ⟪x, y⟫_ℝ = 0) : ‖x + y‖^2 = ‖x‖^2 + ‖y‖^2 := by sorry

/-- 第 3 关：坐标平面上的直角三角形 O=(0,0), A=(a,0), B=(a,b)：
"斜边平方 = 直角边平方和"，这里 ‖PQ‖² 用两点坐标的平方距离公式表达。
提示：先 `unfold sqdist` 展开定义，再 `simp` 化简坐标，最后 `ring`。 -/
def sqdist (v w : Fin 2 → ℝ) : ℝ := (v 0 - w 0)^2 + (v 1 - w 1)^2

/-- 坐标点 (x, y) 视为 Fin 2 → ℝ -/
def pt (x y : ℝ) : Fin 2 → ℝ := fun i => if i = 0 then x else y

/-- 第 3 关（续）：直角三角形 O=(0,0), A=(a,0), B=(a,b) 的勾股定理：
‖OB‖² = ‖OA‖² + ‖AB‖²（‖·‖² = sqdist 平方距离）。
提示：`unfold sqdist; simp [pt]`。 -/
theorem right_triangle (a b : ℝ) :
    sqdist (pt 0 0) (pt a b) = sqdist (pt 0 0) (pt a 0) + sqdist (pt a 0) (pt a b) := by sorry

/-- 第 4 关：毕达哥拉斯三元数生成公式（欧几里得公式）。提示：`ring`。 -/
theorem triple_gen (m n : ℤ) : (m^2 - n^2)^2 + (2 * m * n)^2 = (m^2 + n^2)^2 := by sorry

/-- 第 5 关：单位圆上的勾股恒等式。提示：Mathlib 里有名字含 sin 与 cos 平方和的引理。 -/
theorem sin_pythag (x : ℝ) : Real.sin x ^ 2 + Real.cos x ^ 2 = 1 := by sorry

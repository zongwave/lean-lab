/-
# 公理核查

对参考解答逐一打印公理依赖。干净结果：
- 三条标准公理 `[propext, Classical.choice, Quot.sound]`（Lean 默认接受）；
- 或 "does not depend on any axioms"（纯构造性）。
出现 `sorryAx` = 有空洞，构建日志里也会有对应警告。
-/
import Course101.Solutions

#print axioms L01_ex1
#print axioms L01_ex2
#print axioms L01_ex3
#print axioms L01_ex4
#print axioms L02_ex1
#print axioms L02_ex2
#print axioms L02_ex3
#print axioms L02_ex4
#print axioms L02_ex5
#print axioms L02_ex6
#print axioms L03_ex1
#print axioms L03_my_mirror_append
#print axioms L03_my_mirror_mirror
#print axioms L03_ex3
#print axioms mirror_append
#print axioms mirror_mirror

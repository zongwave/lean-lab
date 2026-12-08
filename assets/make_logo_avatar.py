#!/usr/bin/env python3
"""lean-lab 正方形头像 + README 紧凑头图。几何在 logo_core.py（与主字标共用）。
单个 L 承载全部字身：ƎAN 坐在 L 底脚上；ab 挂在脚下方——
a 竖笔可见咬入≈脚面上 EAN 同深，b 更深(28)成错落，ab 悬于脚下不落地。
产物：logo_avatar.png/svg（1024² 方版，仓库头像上传用，四周留白对称）；
      logo_header.png/svg（按内容裁切，dpi=400，README 头图用，无多余空白）。
用法：python3 make_logo_avatar.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import logo_core as C

matplotlib.rcParams["svg.fonttype"] = "none"
NAVY = os.environ.get("LOGO_L_COLOR", C.NAVY)   # 墨蓝；可用环境变量覆盖

X0, Y0 = 144.0, 190.0        # 脚底左端；内容 x 144..367，y 122..390

def draw(ax):
    lw = C.gold_lw(ax)
    C.lean_L(ax, X0, Y0, NAVY)
    C.words_EAN(ax, X0 + C.SW + C.LEAN + 10, Y0 + C.SW, lw)
    xa, cy = X0 + 26.0, Y0 - 38.0
    C.words_ab(ax, xa, cy, Y0 + C.PEN, Y0 + 28.0, lw)

def canvas(xlim, ylim, w_in, h_in, dpi):
    fig = plt.figure(figsize=(w_in, h_in), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off")
    fig.patch.set_facecolor("none"); ax.set_facecolor("none")
    draw(ax)
    return fig

# 方版头像：内容居中，四周留白对称
for ext in ("png", "svg"):
    canvas((0, 512), (0, 512), 5.12, 5.12, 200).savefig(f"logo_avatar.{ext}", transparent=True)
# README 头图：内容外接框 +14 单位裁切，100 单位/英寸，dpi=400
PX = PY = 14.0
x0, x1 = X0 - PX, X0 + C.SW + C.LEAN + 10 + C.WW + PX
y0, y1 = 122 - PY, 390 + PY
fig = canvas((x0, x1), (y0, y1), (x1 - x0) / 100, (y1 - y0) / 100, 400)
fig.savefig("logo_header.png", transparent=True); fig.savefig("logo_header.svg", transparent=True)
print("avatar + header written")

#!/usr/bin/env python3
"""lean-lab 正方形头像 + README 紧凑头图。
单个 L 承载全部字身：ƎAN 与主字标同法坐在 L 底脚上；ab 挂在脚下方，
a 竖笔可见咬入≈脚面上 EAN 同深（2~2.5 单位），b 更深(28)成错落，ab 悬于脚下不落地。
竖笔右倾（lean）。背景透明。
产物：logo_avatar.png/svg（1024² 方版，仓库头像上传用，四周留白对称）；
      logo_header.png/svg（按内容裁切、dpi=400，README 头图用，无多余空白）。
用法：python3 make_logo_avatar.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

matplotlib.rcParams["svg.fonttype"] = "none"

NAVY = os.environ.get("LOGO_L_COLOR", "#274690")   # 墨蓝；可用环境变量覆盖
GOLD = "#C09A3E"

H, SW = 200.0, 56.0
LEAN = 28.0
WH, WW = 100.0, 129.0
LWP = 9.0 * 72 / 200
PEN = 4.5

X0, Y0 = 144.0, 190.0        # 脚底左端；内容 x 144..367，y 122..390

def draw(ax):
    # L：竖笔右倾 + 底脚
    ax.add_patch(Polygon([(X0, Y0), (X0 + SW, Y0),
                          (X0 + SW + LEAN, Y0 + H), (X0 + LEAN, Y0 + H)],
                         fc=NAVY, ec="none"))
    ax.add_patch(Rectangle((X0, Y0), H, SW, fc=NAVY, ec="none"))
    # ƎAN：与主字标同构，坐在脚面上（含金色底横，A/N 底端侵入脚面）
    x, yb = X0 + SW + LEAN + 10, Y0 + SW
    yt = yb + WH
    kw = dict(color=GOLD, lw=LWP, solid_capstyle="butt")
    line = lambda pts: ax.plot(*zip(*pts), **kw)
    u = WW / 114.0
    line([(x, yt), (x + 38*u, yt)])
    line([(x + 38*u, yt), (x + 38*u, yb)])
    line([(x + 6*u, yb + WH/2), (x + 38*u, yb + WH/2)])
    line([(x, yb), (x + 38*u, yb)])
    line([(x + 38*u, yt), (x + 57*u, yb - PEN)])
    line([(x + 76*u, yt), (x + 57*u, yb - PEN)])
    line([(x + 46*u, yb + WH*.52), (x + 68*u, yb + WH*.52)])
    line([(x + 76*u, yt), (x + 76*u, yb - PEN)])
    line([(x + 76*u, yt), (x + 114*u, yb - PEN)])
    line([(x + 114*u, yb - PEN), (x + 114*u, yt)])
    # ab：紧贴脚下，a 扎 PEN 深、b 扎 28 深（错落），悬吊不落地
    xa = X0 + 26.0
    cy = Y0 - 38.0
    kw2 = dict(fill=False, ec=GOLD, lw=LWP)
    ax.add_patch(Circle((xa + 29, cy), 30, **kw2))
    ax.plot([xa + 59, xa + 59], [cy - 30, Y0], color=GOLD, lw=LWP)  # a 竖笔中心止于脚底面：可见咬入=半线宽≈脚面上 EAN 实测 2-2.5u
    ax.plot([xa + 87, xa + 87], [cy - 30, Y0 + 28], color=GOLD, lw=LWP)
    ax.add_patch(Circle((xa + 117, cy), 30, **kw2))

def canvas(xlim, ylim, w_in, h_in, dpi):
    fig = plt.figure(figsize=(w_in, h_in), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off")
    fig.patch.set_facecolor("none"); ax.set_facecolor("none")
    draw(ax)
    return fig

# 方版头像：内容居中，四周留白对称
canvas((0, 512), (0, 512), 5.12, 5.12, 200).savefig("logo_avatar.png", transparent=True)
canvas((0, 512), (0, 512), 5.12, 5.12, 200).savefig("logo_avatar.svg", transparent=True)
# README 头图：内容外接框 +14 单位裁切，100 单位/英寸，dpi=400
PX, PY = 14.0, 14.0
x0, x1, y0, y1 = X0 - PX, X0 + SW + LEAN + 10 + WW + PX, 122 - PY, 390 + PY
fig = canvas((x0, x1), (y0, y1), (x1-x0)/100, (y1-y0)/100, 400)
fig.savefig("logo_header.png", transparent=True); fig.savefig("logo_header.svg", transparent=True)
print("avatar + header written")

#!/usr/bin/env python3
"""lean-lab 正方形头像变体：单个 L 承载全部字身。
ƎAN 与主字标同法坐在 L 底脚上；ab 挂在底脚之下（b 升部竖笔触及脚底，如悬吊）。
竖笔右倾（lean）。背景透明。产物：logo_avatar.png（1024×1024）、logo_avatar.svg。
用法：python3 make_logo_avatar.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

matplotlib.rcParams["svg.fonttype"] = "none"

NAVY = os.environ.get("LOGO_L_COLOR", "#2563EB")   # 科技蓝；可用环境变量覆盖
GOLD = "#C09A3E"

fig = plt.figure(figsize=(5.12, 5.12), dpi=200)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 512); ax.set_ylim(0, 512); ax.axis("off")
fig.patch.set_facecolor("none"); ax.set_facecolor("none")

H, SW = 200.0, 56.0
LEAN = 28.0
WH, WW = 100.0, 129.0
LWP = 9.0 * 72 / 200
PEN = 4.5

X0, Y0 = 144.0, 190.0        # 脚底左端；内容 y 122..390（近方形构图）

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

# ab：紧贴脚下（碗顶距脚底 8 单位），a 竖笔扎入深度=EAN 的 PEN，b 更深(28)成错落，ab 悬于脚下不落地
xa = X0 + 26.0
cy = Y0 - 38.0
kw2 = dict(fill=False, ec=GOLD, lw=LWP)
ax.add_patch(Circle((xa + 29, cy), 30, **kw2))
ax.plot([xa + 59, xa + 59], [cy - 30, Y0 + PEN], color=GOLD, lw=LWP)  # a 竖笔扎入 PEN，与脚面上 EAN 同深
ax.plot([xa + 87, xa + 87], [cy - 30, Y0 + 28], color=GOLD, lw=LWP)
ax.add_patch(Circle((xa + 117, cy), 30, **kw2))

fig.savefig("logo_avatar.png", transparent=True)
fig.savefig("logo_avatar.svg", transparent=True)
print("logo_avatar.svg / logo_avatar.png written")

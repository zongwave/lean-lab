#!/usr/bin/env python3
"""lean-lab logo：LEAN / Lab 单行双单元字标。
行结构（取 lean-lang.org 官方 wordmark 连体骨架）：
  L 竖笔向右倾斜（lean 的字面义），底脚水平，竖笔高 = 底脚宽；
  Ǝ 有完整金色底横（坐在 L 脚面上）；Ǝ 右上角＝A 左腿上端共点；A 右腿上端＝N 左竖上端共点（A 两腿顶部无线相连）；
  A 为倒三角（双腿汇于下尖，带中横）。
  词身整条为连续单线。第二单元同款：l + ab。
配色语义：墨蓝=数学，青=计算机，金=词身。背景透明（深浅色页面通用）。
产物：assets/logo.png（1024×560）、assets/logo.svg。上一代设计保留于 make_logo_prev.py。
用法：python3 make_logo.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

matplotlib.rcParams["svg.fonttype"] = "none"

NAVY, TEAL, GOLD, BG = "#2563EB", "#2A9D8F", "#C09A3E", "#FAF9F6"   # NAVY=科技蓝

fig = plt.figure(figsize=(5.12, 2.80), dpi=200)   # 裁掉上下留白，仅保留内容 ±40 单位
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 512); ax.set_ylim(110, 390); ax.axis("off")
fig.patch.set_facecolor("none"); ax.set_facecolor("none")   # 背景透明

H, SW = 200.0, 56.0          # L：竖笔高 = 底脚宽；粗笔画宽
LEAN = 28.0                   # 竖笔顶部右移量（右倾 ≈8°）
WH, WW = 100.0, 129.0         # 连体词身：高 / 宽
LWP = 9.0 * 72 / 200         # 词身单线 9 数据单位 → pt（200dpi）

def lean_L(x0, y0, color):
    # 竖笔：底边在脚左端，顶边右移 LEAN（平行四边形，向右倾斜）
    ax.add_patch(Polygon([(x0, y0), (x0 + SW, y0),
                          (x0 + SW + LEAN, y0 + H), (x0 + LEAN, y0 + H)],
                         fc=color, ec="none"))
    ax.add_patch(Rectangle((x0, y0), H, SW, fc=color, ec="none"))  # 底脚

def words_EAN(x, yb):
    """连体 ƎAN：基准点 (x, yb)=Ǝ 左下角（坐在 L 脚面上）。"""
    yt = yb + WH
    kw = dict(color=GOLD, lw=LWP, solid_capstyle="butt")
    line = lambda pts: ax.plot(*zip(*pts), **kw)
    u = WW / 114.0                                     # 词身比例尺
    PEN = 4.5   # 金线底端侵入 L 底脚深度（=半个线宽，与 Ǝ 底横一致）
    line([(x, yt), (x + 38*u, yt)])                    # Ǝ 顶横（兼 A 顶轨起点）
    line([(x + 38*u, yt), (x + 38*u, yb)])             # Ǝ 竖（镜像：竖在右）
    line([(x + 6*u, yb + WH/2), (x + 38*u, yb + WH/2)])# Ǝ 中横
    line([(x, yb), (x + 38*u, yb)])                    # Ǝ 金色底横
    # A 顶轨删除：两腿上端不得有线相连。连接改在角点：
    # 左腿上端=Ǝ 右上角共点，右腿上端=N 左竖上端共点。
    line([(x + 38*u, yt), (x + 57*u, yb - PEN)])        # A 左腿 → 下尖（侵入脚面）
    line([(x + 76*u, yt), (x + 57*u, yb - PEN)])        # A 右腿（共尖侵入脚面）
    line([(x + 46*u, yb + WH*.52), (x + 68*u, yb + WH*.52)])  # A 中横
    line([(x + 76*u, yt), (x + 76*u, yb - PEN)])        # N 左竖（A 顶点共点，底端侵入脚面）
    line([(x + 76*u, yt), (x + 114*u, yb - PEN)])       # N 斜笔
    line([(x + 114*u, yb - PEN), (x + 114*u, yt)])      # N 右竖（底端同深）

def words_ab(x, yb):
    """连体 ab：a 圆碗+右竖，b 左竖+圆碗，碗与竖相切共线。"""
    kw = dict(fill=False, ec=GOLD, lw=LWP)
    ax.add_patch(Circle((x + 29, yb + 30), 30, **kw))              # a 碗
    ax.plot([x + 59, x + 59], [yb, yb + 60], color=GOLD, lw=LWP)   # a 竖
    ax.plot([x + 87, x + 87], [yb, yb + WH], color=GOLD, lw=LWP)   # b 竖（升部）
    ax.add_patch(Circle((x + 117, yb + 30), 30, **kw))             # b 碗

# 单行双单元：L+ƎAN（墨蓝） / l+ab（青）；词身整体右移避开右倾竖笔的扫描带
Y0 = 150.0          # 脚底
XN, XT = 20.0, 260.0
OFF = SW + LEAN + 10
lean_L(XN, Y0, NAVY)
words_EAN(XN + OFF, Y0 + SW)
lean_L(XT, Y0, TEAL)
words_ab(XT + OFF, Y0 + SW)

fig.savefig("logo.png", transparent=True); fig.savefig("logo.svg", transparent=True)
print("logo.svg / logo.png written")

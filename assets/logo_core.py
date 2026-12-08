#!/usr/bin/env python3
"""lean-lab 字标绘制核心。

make_logo.py（主字标）与 make_logo_avatar.py（头像/头图）共用本模块：
字标几何只在一处定义，改字形只改这里。

线宽口径：金线宽度以【数据单位】声明（GOLD_W），绘制时按画布的
units_per_inch 换算成 matplotlib 的 pt——与 dpi、figsize 均解耦，
任意分辨率画布上的相对粗细恒定。
"""
from matplotlib.patches import Rectangle, Circle, Polygon

NAVY, TEAL, GOLD = "#274690", "#2A9D8F", "#C09A3E"

H, SW = 200.0, 56.0      # L：竖笔高 = 底脚宽；粗笔画宽
LEAN = 28.0              # 竖笔顶部右移量（右倾，lean 的字面义）
WH, WW = 100.0, 129.0    # ƎAN 连体词身：高 / 宽
PEN = 4.5                # 金线底端侵入 L 底脚深度
GOLD_W = 4.5             # 金线名义线宽（数据单位）


def units_per_inch(ax):
    x0, x1 = ax.get_xlim()
    return (x1 - x0) / ax.figure.get_size_inches()[0]


def gold_lw(ax):
    """数据单位线宽 → matplotlib pt（1 pt = 1/72 英寸）。"""
    return GOLD_W * 72.0 / units_per_inch(ax)


def lean_L(ax, x0, y0, color):
    """方正 L：竖笔右倾的平行四边形 + 水平底脚。基准 = 脚底左端。"""
    ax.add_patch(Polygon([(x0, y0), (x0 + SW, y0),
                          (x0 + SW + LEAN, y0 + H), (x0 + LEAN, y0 + H)],
                         fc=color, ec="none"))
    ax.add_patch(Rectangle((x0, y0), H, SW, fc=color, ec="none"))


def words_EAN(ax, x, yb, lw):
    """连体 ƎAN：基准点 (x, yb)=Ǝ 左下角（坐在 L 脚面上）。
    Ǝ 左右镜像（竖在右），A 上下镜像（倒三角带中横），N 常规；
    笔画首尾共点相连：Ǝ 右上角=A 左腿上端，A 右腿上端=N 左竖上端；
    A 两腿顶部无连线。金线底端（Ǝ 底横/A 尖/N 竖）侵入脚面 PEN。
    """
    yt = yb + WH
    kw = dict(color=GOLD, lw=lw, solid_capstyle="butt")
    line = lambda pts: ax.plot(*zip(*pts), **kw)
    u = WW / 114.0
    line([(x, yt), (x + 38*u, yt)])                      # Ǝ 顶横
    line([(x + 38*u, yt), (x + 38*u, yb)])               # Ǝ 竖（镜像：竖在右）
    line([(x + 6*u, yb + WH/2), (x + 38*u, yb + WH/2)])  # Ǝ 中横
    line([(x, yb), (x + 38*u, yb)])                      # Ǝ 金色底横
    line([(x + 38*u, yt), (x + 57*u, yb - PEN)])         # A 左腿 → 下尖（侵入脚面）
    line([(x + 76*u, yt), (x + 57*u, yb - PEN)])         # A 右腿（共尖）
    line([(x + 46*u, yb + WH*.52), (x + 68*u, yb + WH*.52)])  # A 中横
    line([(x + 76*u, yt), (x + 76*u, yb - PEN)])         # N 左竖（底端侵入脚面）
    line([(x + 76*u, yt), (x + 114*u, yb - PEN)])        # N 斜笔
    line([(x + 114*u, yb - PEN), (x + 114*u, yt)])       # N 右竖


def words_ab(ax, xa, cy, a_top, b_top, lw):
    """连体 ab：a 圆碗+右竖，b 左竖（升部）+圆碗。
    基准：碗心高 cy，两竖上端 a_top/b_top 由调用方按布局给定。
    """
    kw = dict(fill=False, ec=GOLD, lw=lw)
    ax.add_patch(Circle((xa + 29, cy), 30, **kw))
    ax.plot([xa + 59, xa + 59], [cy - 30, a_top], color=GOLD, lw=lw)
    ax.plot([xa + 87, xa + 87], [cy - 30, b_top], color=GOLD, lw=lw)
    ax.add_patch(Circle((xa + 117, cy), 30, **kw))

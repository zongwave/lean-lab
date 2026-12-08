#!/usr/bin/env python3
"""lean-lab logo：LEAN / Lab 单行字标（参考 llb.jpg 结构：金色字块坐于加长的 L 底脚上）。
字距按 DejaVu Serif 实测字宽逐字排布；E 用镜像字符 U+018E。
配色语义：墨蓝=数学，青=计算机，金=词身。
产物：assets/logo.svg（矢量源）、assets/logo.png（1024px，GitHub 头像用）。
用法：python3 make_logo.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

matplotlib.rcParams["svg.fonttype"] = "none"

DARK, LIGHT, GOLD, BG = "#274690", "#2A9D8F", "#C09A3E", "#FAF9F6"
FONT = "DejaVu Serif"

fig = plt.figure(figsize=(5.12, 5.12), dpi=200)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 512); ax.set_ylim(0, 512); ax.axis("off")
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
PX = 0.5  # 画布 200dpi：显示像素 → 数据单位（512 单位 = 1024px）
REN = fig.canvas.get_renderer()

def italic_L(x0, color, w_stem=64.0, w_foot=195.0, y0=70.0, y1=440.0, h_foot=64.0, shear=50.0):
    """斜体 L：底脚加长作托架，金色字块落于脚面（脚上沿 = 基线）。"""
    local = [(0, y0), (w_foot, y0), (w_foot, y0 + h_foot),
             (w_stem, y0 + h_foot), (w_stem, y1), (0, y1)]
    pts = [(x0 + x + shear * (y - y0) / (y1 - y0), y) for x, y in local]
    ax.add_patch(Polygon(pts, closed=True, facecolor=color, edgecolor="none"))

def place(s, x, y, size, tracking):
    """从左侧 x 起逐字排布，字距 = tracking（数据单位）；返回结束 x。"""
    pen = x
    for ch in s:
        t = ax.text(pen, y, ch, fontsize=size, family=FONT, color=GOLD,
                    ha="left", va="baseline")
        w = t.get_window_extent(renderer=REN).width * PX
        pen += w + tracking
    return pen - tracking

BASE = y0_f = 134.0  # 基线 = 底脚上沿（y0 70 + h_foot 64）

# 行：L + ƎAN（墨蓝，数学）
italic_L(30, DARK, w_foot=245)
e = place("\u018E", 121, BASE, 46, 7)
place("AN", e + 7, BASE, 46, 7)

# 行：l + ab（青，计算机）
italic_L(284, LIGHT)
place("ab", 372, BASE, 48, 7)

fig.savefig("logo.png"); fig.savefig("logo.svg")
print("logo.svg / logo.png written")

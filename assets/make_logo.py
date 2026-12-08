#!/usr/bin/env python3
"""lean-lab logo：Ll Lab 双色字标（参考 llb.jpg 结构，配色语义化：墨蓝=数学，青=计算机，金=词身）。
两只斜体紫 L（大写+小写）作 LEAN / Lab 的首字母，金色字块补全词身，E 镜像。
产物：assets/logo.svg（矢量源）、assets/logo.png（1024px，GitHub 头像用）。
用法：python3 make_logo.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.transforms import Affine2D

matplotlib.rcParams["svg.fonttype"] = "none"

DARK, LIGHT, GOLD, BG = "#274690", "#2A9D8F", "#C09A3E", "#FAF9F6"
FONT = "DejaVu Serif"

fig = plt.figure(figsize=(5.12, 5.12), dpi=200)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 512); ax.set_ylim(0, 512); ax.axis("off")
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)

def italic_L(x0, color, w_stem=82.0, w_foot=205.0, y0=58.0, y1=452.0, h_foot=71.0, shear=58.0):
    """斜体 L：直立体剪切错切，顶部右倾。"""
    local = [(0, y0), (w_foot, y0), (w_foot, y0 + h_foot),
             (w_stem, y0 + h_foot), (w_stem, y1), (0, y1)]
    pts = [(x0 + x + shear * (y - y0) / (y1 - y0), y) for x, y in local]
    ax.add_patch(Polygon(pts, closed=True, facecolor=color, edgecolor="none"))

italic_L(20, DARK)                        # 大写 L —— LEAN 的 L
italic_L(296, LIGHT, w_foot=190)          # 小写 l —— Lab 的 l

def gold(cx, s, size):
    ax.text(cx, 129, s, fontsize=size, family=FONT, color=GOLD,
            ha="center", va="baseline")

# ƎAN（E 用原生镜像字符 U+018E）：坐在大 L 底脚上沿，紧贴竖笔右侧
gold(144, "\u018E", 60)
gold(204, "AN", 60)
# ab：坐在小 l 底脚上沿，紧贴竖笔右侧
gold(434, "ab", 64)

fig.savefig("logo.png"); fig.savefig("logo.svg")
print("logo.svg / logo.png written")

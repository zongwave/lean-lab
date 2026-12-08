#!/usr/bin/env python3
"""lean-lab 主字标：LEAN / Lab 单行双单元。
几何与绘制函数在 logo_core.py（与头像/头图共用），本文件只负责布局：
  LEAN = 墨蓝 L + 金 ƎAN（坐脚面）；Lab = 青 l + 金 ab（同款连体）。
  配色语义：墨蓝=数学，青=计算机，金=词身。背景透明。
产物：assets/logo.png（1024×560）、assets/logo.svg。上一代设计保留于 make_logo_prev.py。
用法：python3 make_logo.py
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import logo_core as C

matplotlib.rcParams["svg.fonttype"] = "none"
NAVY = os.environ.get("LOGO_L_COLOR", C.NAVY)   # 墨蓝；可用环境变量覆盖

fig = plt.figure(figsize=(5.12, 2.80), dpi=200)   # 裁掉上下留白，仅保留内容 ±40 单位
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 512); ax.set_ylim(110, 390); ax.axis("off")
fig.patch.set_facecolor("none"); ax.set_facecolor("none")
lw = C.gold_lw(ax)

Y0 = 150.0                              # 脚底
XN, XT = 20.0, 260.0                    # 两单元脚底左端
OFF = C.SW + C.LEAN + 10                # 词身避开右倾竖笔的扫描带
C.lean_L(ax, XN, Y0, NAVY)
C.words_EAN(ax, XN + OFF, Y0 + C.SW, lw)
C.lean_L(ax, XT, Y0, C.TEAL)
C.words_ab(ax, XT + OFF, Y0 + C.SW + 30, Y0 + C.SW + 60, Y0 + C.SW + C.WH, lw)

fig.savefig("logo.png", transparent=True); fig.savefig("logo.svg", transparent=True)
print("logo.svg / logo.png written")

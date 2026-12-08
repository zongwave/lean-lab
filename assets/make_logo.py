#!/usr/bin/env python3
"""lean-lab logo 生成器：倾斜 12° 的 λ（lean）+ QED 方块。
产物：assets/logo.svg（源）、assets/logo.png（1024px，供 GitHub About 头像上传）。
用法：python3 make_logo.py
"""
import os, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))

S = 512
BG, GRID, LEG, ARM, QED, STROKE = "#0D1117", "#161B22", "#58A6FF", "#A5D6FF", "#F78166", "#30363D"

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}">
  <rect x="0" y="0" width="{S}" height="{S}" rx="96" fill="{BG}"/>
  <rect x="4" y="4" width="{S-8}" height="{S-8}" rx="92" fill="none" stroke="{STROKE}" stroke-width="3"/>
  <!-- 暗格：方格纸意象 -->
  <g stroke="{GRID}" stroke-width="2">
    <line x1="64" y1="128" x2="448" y2="128"/><line x1="64" y1="256" x2="448" y2="256"/>
    <line x1="64" y1="384" x2="448" y2="384"/><line x1="128" y1="64" x2="128" y2="448"/>
    <line x1="256" y1="64" x2="256" y2="448"/><line x1="384" y1="64" x2="384" y2="448"/>
  </g>
  <!-- λ：顺时针倾 12°，即 lean -->
  <g transform="rotate(12 256 256)" stroke-linecap="round" fill="none">
    <line x1="295" y1="188" x2="152" y2="426" stroke="{ARM}" stroke-width="56"/>
    <line x1="258" y1="86" x2="382" y2="426" stroke="{LEG}" stroke-width="56"/>
  </g>
  <!-- QED -->
  <rect x="388" y="372" width="42" height="42" fill="{QED}"/>
</svg>
'''
open("logo.svg", "w").write(svg)

try:
    import cairosvg
    cairosvg.svg2png(url="logo.svg", write_to="logo.png", output_width=1024, output_height=1024)
except ImportError:
    subprocess.run(["rsvg-convert", "-w", "1024", "-o", "logo.png", "logo.svg"], check=True)
print("logo.svg / logo.png written")

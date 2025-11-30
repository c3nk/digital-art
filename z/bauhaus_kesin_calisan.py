# bauhaus_kesin_calisan.py
# NESNELER VAR • BLEED VAR • EKRANA TAM OTURUR • SAĞ BOŞLUK YOK

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime
import re

def create():
    fig = plt.figure(figsize=(10, 10), dpi=100)
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor("#f8f8f0")

    RED, BLUE, YELLOW, BLACK = "#c11b1f", "#0044aa", "#ffdd00", "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    colors = [primaries[0], primaries[1], BLACK]

    placed = []
    triangle_used = False
    bleed_count = 0

    # BLEED
    if random.random() < 0.83:
        bleed_count = 1
        size = random.uniform(3.3, 4.3)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4.3, 0.8), random.uniform(0, 10)
        if side == "right":  cx, cy = random.uniform(9.2, 14.3), random.uniform(0, 10)
        if side == "top":    cx, cy = random.uniform(0, 10), random.uniform(9.2, 14.3)
        if side == "bottom": cx, cy = random.uniform(0, 10), random.uniform(-4.3, 0.8)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.4))
        else:
            ang = 0 if random.random() < 0.72 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                          facecolor=color, edgecolor=BLACK, lw=4.4))

    # NORMAL ŞEKİLLER – GERÇEK KENARLARA KADAR
    for _ in range(random.randint(7, 9)):
        for _ in range(500):
            cx = random.uniform(0, 10)
            cy = random.uniform(0, 10)
            size = random.uniform(0.8, 3.2)

            if any(np.hypot(cx-x, cy-y) < (size + s)*0.9 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[42,38,20], k=1)[0]
            shape = random.choice(["circle", "square", "line"])

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.3))
            elif shape == "square":
                ang = 0 if random.random() < 0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                              facecolor=color, edgecolor=BLACK, lw=3.3))
            else:
                ang = random.choice([0,45,90,135])
                l = size * random.uniform(4, 7)
                ax.plot([cx, cx+l*np.cos(np.radians(ang))],
                        [cy, cy+l*np.sin(np.radians(ang))],
                        color=BLACK, lw=4.5)

            placed.append((cx, cy, size))
            break

    # KAYDET VE EKRANA TAM OTURT
    fn = f"BAUHAUS_{datetime.now():%Y%m%d_%H%M%S}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=0, transparent=False)
    plt.close(fig)

    # SVG'yi düzenle – viewBox 0 0 10 10, %100
    with open(fn, 'r', encoding='utf-8') as f:
        svg = f.read()

    svg = re.sub(r'<svg[^>]*>', 
                 '<svg width="100%" height="100%" viewBox="0 0 10 10" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">', 
                 svg, count=1)

    with open(fn, 'w', encoding='utf-8') as f:
        f.write(svg)

    print(f"bauhaus_kesin_calisan.py - KESİN ÇALIŞAN BAUHAUS → {fn}")

# 10 TANE ÜRET
for _ in range(10):
    create()
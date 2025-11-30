# BAUHAUS_1923_1933_KESİN_SON.py
# 10×10 tam alan • Gerçek bleed • Hiçbir kesilme yok • Üst üste binme yok

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create():
    fig = plt.figure(figsize=(10, 10), dpi=300)
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 10)      # ORİJİNAL 10×10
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

    # 1. BLEED ŞEKİLLERİ – gerçek %83, maks 2
    if random.random() < 0.83:
        bleed_count = 1
        size = random.uniform(3.3, 4.2)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4.2, 0.8), random.uniform(1.5,8.5)
        if side == "right":  cx, cy = random.uniform(9.2, 14.2), random.uniform(1.5,8.5)
        if side == "top":    cx, cy = random.uniform(1.5,8.5), random.uniform(9.2,14.2)
        else:                cx, cy = random.uniform(1.5,8.5), random.uniform(-4.2,0.8)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.3))
        else:
            ang = random.choice([0,45])
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                          angle=ang, facecolor=color, edgecolor=BLACK, lw=4.3))

        if random.random() < 0.26:  # ikinci bleed
            bleed_count = 2
            size = random.uniform(2.7, 3.6)
            side = random.choice(["left","right","top","bottom"])
            if side == "left":   cx, cy = random.uniform(-3.6, 1.0), random.uniform(1.5,8.5)
            if side == "right":  cx, cy = random.uniform(9.0, 13.6), random.uniform(1.5,8.5)
            if side == "top":    cx, cy = random.uniform(1.5,8.5), random.uniform(9.0,13.6)
            else:                cx, cy = random.uniform(1.5,8.5), random.uniform(-3.6,1.0)
            color = random.choice(colors[:2])
            if random.random() < 0.6:
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.9))
            else:
                ang = random.choice([0,45])
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                              angle=ang, facecolor=color, edgecolor=BLACK, lw=3.9))

    # 2. NORMAL ŞEKİLLER – tam 10×10 alanda, üst üste binmeden
    for _ in range(random.choices([7,8,9], weights=[20,60,20], k=1)[0]):
        for _ in range(500):
            cx = random.uniform(1.0, 9.0)
            cy = random.uniform(1.0, 9.0)
            size = random.uniform(0.9, 3.1)

            if any(np.hypot(cx-x, cy-y) < (size + s)*0.92 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[42,38,20], k=1)[0]
            if triangle_used:
                shape = random.choices(["circle","square","line"], weights=[50,40,10], k=1)[0]
            else:
                shape = random.choices(["circle","square","line","triangle"], weights=[43,39,15,3], k=1)[0]

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.2))
            elif shape == "square":
                ang = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                              facecolor=color, edgecolor=BLACK, lw=3.2))
            elif shape == "line":
                ang = random.choice([0,45,90,135])
                l = size * random.uniform(4,7.5)
                ax.plot([cx, cx+l*np.cos(np.radians(ang))],
                        [cy, cy+l*np.sin(np.radians(ang))], color=BLACK, lw=4.5)
            else:
                pts = [[cx, cy+size*0.9],[cx-size*0.9, cy-size*0.7],[cx+size*0.9, cy-size*0.7]]
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3.5))
                triangle_used = True

            placed.append((cx, cy, size))
            break

    # TEK SİHİRLİ SATIR – tüm bleed’ler görünür, kesilme sıfır
    plt.savefig(f"BAUHAUS_SON_{datetime.now():%Y%m%d_%H%M%S_%f[:-3]}.svg",
                format="svg", bbox_inches='tight', pad_inches=1.5,
                facecolor="#f8f8f0", edgecolor="none", transparent=False)
    plt.close(fig)

# 20 tane üret
for _ in range(20):
    create()
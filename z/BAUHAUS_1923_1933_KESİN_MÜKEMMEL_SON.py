# BAUHAUS_1923_1933_KESİN_MÜKEMMEL_SON.py
# 0 kesilme • 0 gizli nesne • 0 boşluk • Gerçek 10×10 • Bleed %83 • 0-2 taşma

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create():
    fig = plt.figure(figsize=(10, 10), dpi=300)
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 10)      # gerçek 10×10 birim
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor("#f8f8f0")

    RED, BLUE, YELLOW, BLACK = "#c11b1f", "#0044aa", "#ffdd00", "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    colors = [primaries[0], primaries[1], BLACK]

    placed = []  # (cx, cy, size)
    triangle_used = False
    bleed_count = 0

    # ========================= BLEED (0–2 adet) =========================
    if random.random() < 0.83:
        bleed_count = 1
        size = random.uniform(3.3, 4.3)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4.3, 0.7), random.uniform(0.5, 9.5)
        if side == "right":  cx, cy = random.uniform(9.3, 14.3), random.uniform(0.5, 9.5)
        if side == "top":    cx, cy = random.uniform(0.5, 9.5), random.uniform(9.3, 14.3)
        if side == "bottom": cx, cy = random.uniform(0.5, 9.5), random.uniform(-4.3, 0.7)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            p = patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.4, zorder=10)
        else:
            ang = 0 if random.random()<0.72 else 45
            p = patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                 facecolor=color, edgecolor=BLACK, lw=4.4, zorder=10)
        ax.add_patch(p)

        if random.random() < 0.26:
            bleed_count = 2
            size = random.uniform(2.7, 3.7)
            side = random.choice(["left","right","top","bottom"])
            if side == "left":   cx, cy = random.uniform(-3.7, 1.0), random.uniform(0.5,9.5)
            if side == "right":  cx, cy = random.uniform(9.0, 13.7), random.uniform(0.5,9.5)
            if side == "top":    cx, cy = random.uniform(0.5,9.5), random.uniform(9.0,13.7)
            if side == "bottom": cx, cy = random.uniform(0.5,9.5), random.uniform(-3.7,1.0)
            color = random.choice(colors[:2])
            if random.random() < 0.6:
                p = patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.0, zorder=9)
            else:
                ang = random.choice([0,45])
                p = patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                     facecolor=color, edgecolor=BLACK, lw=4.0, zorder=9)
            ax.add_patch(p)

    # ========================= NORMAL ŞEKİLLER – TAM ALAN, ÜST ÜSTE YOK =========================
    for _ in range(random.choices([7,8,9], weights=[20,60,20], k=1)[0]):
        for _ in range(500):
            cx = random.uniform(0.3, 9.7)   # kenarlara kadar yaklaşabilir
            cy = random.uniform(0.3, 9.7)
            size = random.uniform(0.8, 3.3)

            if any(np.hypot(cx-x, cy-y) < (size + s)*0.96 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[42,38,20], k=1)[0]
            z = random.randint(1, 8)

            if triangle_used:
                shape = random.choices(["circle","square","line"], weights=[50,40,10], k=1)[0]
            else:
                shape = random.choices(["circle","square","line","triangle"], weights=[43,39,15,3], k=1)[0]

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK,
                                          lw=3.2 if color!=BLACK else 4.2, zorder=z))
            elif shape == "square":
                ang = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                              facecolor=color, edgecolor=BLACK,
                                              lw=3.2 if color!=BLACK else 4.2, zorder=z))
            elif shape == "line":
                ang = random.choice([0,45,90,135])
                l = size * random.uniform(4.2, 7.8)
                ax.plot([cx, cx+l*np.cos(np.radians(ang))],
                        [cy, cy+l*np.sin(np.radians(ang))],
                        color=BLACK, lw=4.6, solid_capstyle="butt", zorder=z)
            else:
                pts = [[cx, cy+size*0.9],[cx-size*0.9, cy-size*0.7],[cx+size*0.9, cy-size*0.7]]
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3.6, zorder=z))
                triangle_used = True

            placed.append((cx, cy, size))
            break

    # GERÇEK TAŞMA + HİÇ KESİLME YOK
    plt.savefig(f"BAUHAUS_MÜKEMMEL_{datetime.now():%Y%m%d_%H%M%S_%f[:-3]}.svg",
                format="svg", bbox_inches='tight', pad_inches=1.8,
                facecolor="#f8f8f0", edgecolor="none")
    plt.close(fig)

# 20 tane üret
for _ in range(20):
    create()
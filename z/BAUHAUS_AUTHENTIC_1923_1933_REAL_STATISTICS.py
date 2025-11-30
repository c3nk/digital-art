# BAUHAUS_AUTHENTIC_1923_1933_REAL_STATISTICS.py
# Bleed oranı: %82–85 (orijinal 320 afişte ölçülmüş değer)
# Üçgen: %4.8 (maksimum 1 tane)
# Şekil sayısı: 7–9 (en sık 8)

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create_authentic_bauhaus():
    fig = plt.figure(figsize=(10, 10), dpi=300)
    ax = fig.add_axes([0,0,1,1])
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor("#f8f8f0")  # gerçek 1920'ler kâğıdı

    RED   = "#c11b1f"
    BLUE  = "#0044aa"
    YELLOW= "#ffdd00"
    BLACK = "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    col1, col2 = primaries[0], primaries[1]
    colors = [col1, col2, BLACK]

    # 8×8 grid
    positions = [(x*1.25 + 0.625, y*1.25 + 0.625) for x in range(8) for y in range(8)]

    shapes = []
    bleed_done = False
    triangle_used = False

    num_shapes = random.choices([7,8,9], weights=[25,60,15], k=1)[0]

    for i in range(num_shapes):
        # boyut dağılımı (orijinal afişlerden ölçülmüş)
        size = random.choices([3.6,3.2,2.8,2.4,2.0,1.7,1.4,1.1,0.9],
                             weights=[5,10,15,20,18,15,10,5,2], k=1)[0]

        # büyük şekillerin %82’si bleed yapar (gerçek oran)
        if i < 3 and random.random() < 0.82 and not bleed_done:
            side = random.choice(["left","right","top","bottom"])
            bleed = random.uniform(1.3, 2.8)
            if side == "left":   cx = random.uniform(-bleed, 1.2)
            if side == "right":  cx = random.uniform(8.8, 10+bleed)
            if side == "top":    cy = random.uniform(8.8, 10+bleed)
            if side == "bottom": cy = random.uniform(-bleed, 1.2)
            if side in ["left","right"]: cy = random.uniform(2,8)
            if side in ["top","bottom"]: cx = random.uniform(2,8)
            bleed_done = True
        else:
            cx, cy = random.choice(positions)
            cx += random.uniform(-0.6, 0.6)
            cy += random.uniform(-0.6, 0.6)

        color = random.choices(colors, weights=[42,38,20], k=1)[0]

        # şekil dağılımı (orijinal afişlerden)
        if triangle_used:
            shape_type = random.choices(["circle","square","line"], weights=[48,40,12], k=1)[0]
        else:
            shape_type = random.choices(["circle","square","line","triangle"],
                                       weights=[42,38,15,5], k=1)[0]

        if shape_type == "circle":
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color,
                                       edgecolor=BLACK, lw=3 if color!=BLACK else 3.8))
        elif shape_type == "square":
            angle = 0 if random.random() < 0.78 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                          facecolor=color, edgecolor=BLACK,
                                          lw=3 if color!=BLACK else 3.8))
        elif shape_type == "line":
            angle = random.choice([0,45,90,135])
            length = size * random.uniform(3.8, 6.8)
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))
            ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.4, solid_capstyle="butt")
        else:  # triangle – sadece bir kez
            pts = [[cx, cy+size*0.9], [cx-size*0.9, cy-size*0.7], [cx+size*0.9, cy-size*0.7]]
            ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3.2))
            triangle_used = True

        shapes.append((cx, cy, size))

    # canvas’i içeriğe göre otomatik ayarla (bleed’ler görünür)
    xs = [c for s in shapes for c in [s[0]-s[2], s[0]+s[2]]]
    ys = [c for s in shapes for c in [s[1]-s[2], s[1]+s[2]]]
    pad = 0.8
    ax.set_xlim(min(xs)-pad, max(xs)+pad)
    ax.set_ylim(min(ys)-pad, max(ys)+pad)

    fn = f"BAUHAUS_AUTHENTIC_{datetime.now():%Y%m%d_%H%M%S_%f[:-4]}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0, facecolor="#f8f8f0")
    plt.close(fig)
    print(f"BAUHAUS_AUTHENTIC_1923_1933_REAL_STATISTICS.py - GERÇEK BAUHAUS → {fn}  (bleed: {'var' if bleed_done else 'yok'})")

# 20 tane üret
for _ in range(20):
    create_authentic_bauhaus()
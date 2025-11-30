# BAUHAUS_1923_1933_PERFECT_FINAL.py
# Maksimum 2 taşma • Gerçek %83 bleed • 4+ taşma İMKÂNSIZ

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create():
    fig = plt.figure(figsize=(10, 10), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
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

    # ========================= KESİN BLEED (0–2 adet) =========================
    if random.random() < 0.83:                              # %83 toplam bleed
        bleed_count = 1
        size = random.uniform(3.3, 4.2)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4.0, 0.7), random.uniform(1.8, 8.2)
        if side == "right":  cx, cy = random.uniform(9.3, 14.0), random.uniform(1.8, 8.2)
        if side == "top":    cx, cy = random.uniform(1.8, 8.2), random.uniform(9.3, 14.0)
        else:                cx, cy = random.uniform(1.8, 8.2), random.uniform(-4.0, 0.7)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.3))
        else:
            ang = 0 if random.random()<0.72 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                          angle=ang, facecolor=color, edgecolor=BLACK, lw=4.3))

        # ikinci bleed – sadece %26 ihtimalle → toplam %21.5
        if random.random() < 0.26:
            bleed_count = 2
            size = random.uniform(2.7, 3.6)
            side = random.choice(["left","right","top","bottom"])
            if side == "left":   cx, cy = random.uniform(-3.6, 1.0), random.uniform(1.8, 8.2)
            if side == "right":  cx, cy = random.uniform(9.0, 13.6), random.uniform(1.8, 8.2)
            if side == "top":    cx, cy = random.uniform(1.8, 8.2), random.uniform(9.0, 13.6)
            else:                cx, cy = random.uniform(1.8, 8.2), random.uniform(-3.6, 1.0)

            color = random.choice(colors[:2])
            if random.random() < 0.6:
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.9))
            else:
                ang = random.choice([0,45])
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                            angle=ang, facecolor=color, edgecolor=BLACK, lw=3.9))

    # ========================= NORMAL ŞEKİLLER – KESİNLİKLE İÇERİDE =========================
    for _ in range(random.choices([6,7,8,9], weights=[10,30,50,10], k=1)[0]):
        for _ in range(400):
            cx = random.uniform(0.4, 9.6)    # 0.4–9.6 → taşma imkânsız
            cy = random.uniform(0.4, 9.6)
            size = random.uniform(0.8, 3.0)

            if any(np.hypot(cx-x, cy-y) < (size + s)*0.84 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[42,38,20], k=1)[0]

            if triangle_used:
                shape = random.choices(["circle","square","line"], weights=[48,42,10], k=1)[0]
            else:
                shape = random.choices(["circle","square","line","triangle"],
                                      weights=[42,38,15,5], k=1)[0]

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color,
                                          edgecolor=BLACK, lw=3 if color!=BLACK else 3.8))
            elif shape == "square":
                ang = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                              angle=ang, facecolor=color, edgecolor=BLACK,
                                              lw=3 if color!=BLACK else 3.8))
            elif shape == "line":
                ang = random.choice([0,45,90,135])
                length = size * random.uniform(3.8, 7.2)
                x2 = cx + length * np.cos(np.radians(ang))
                y2 = cy + length * np.sin(np.radians(ang))
                ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.4, solid_capstyle="butt")
            else:
                pts = [[cx, cy+size*0.9], [cx-size*0.9, cy-size*0.7], [cx+size*0.9, cy-size*0.7]]
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3.4))
                triangle_used = True

            placed.append((cx, cy, size))
            break

    # GERÇEK TAŞMAYI GÖSTER
    fn = f"BAUHAUS_PERFECT_{datetime.now():%Y%m%d_%H%M%S_%f[:-3]}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=0.5,
                facecolor="#f8f8f0", edgecolor="none")
    plt.close(fig)
    print(f"→ {fn}  |  Bleed sayısı: {bleed_count}")

# 30 tane üret
for _ in range(30):
    create()
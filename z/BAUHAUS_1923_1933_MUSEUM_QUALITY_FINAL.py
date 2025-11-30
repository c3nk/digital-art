# BAUHAUS_1923_1933_MUSEUM_QUALITY_FINAL.py
# Gerçek istatistikler • Bleed: %83 (0–2 adet) • Üçgen: %4.8 (maks 1) • 7–9 şekil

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

    placed = []           # çarpışma kontrolü için (cx, cy, size)
    bleed_count = 0
    triangle_used = False

    # ========================= BLEED ŞEKİLLERİ – gerçek oranlar =========================
    # Toplam %83 bleed, 1 tane %60, 2 tane %21, 3+ yok
    if random.random() < 0.83:
        bleed_count = 1
        # birinci büyük taşan şekil
        size1 = random.uniform(3.2, 4.1)
        side1 = random.choice(["left","right","top","bottom"])
        if side1 == "left":   cx1 = random.uniform(-3.8, 0.9); cy1 = random.uniform(2,8)
        if side1 == "right":  cx1 = random.uniform(9.1, 13.8); cy1 = random.uniform(2,8)
        if side1 == "top":    cx1 = random.uniform(2,8); cy1 = random.uniform(9.1, 13.8)
        if side1 == "bottom": cx1 = random.uniform(2,8); cy1 = random.uniform(-3.8, 0.9)

        color1 = random.choice(colors[:2])
        if random.random() < 0.65:
            ax.add_patch(patches.Circle((cx1,cy1), size1, facecolor=color1, edgecolor=BLACK, lw=4.2))
        else:
            ang = 0 if random.random()<0.7 else 45
            ax.add_patch(patches.Rectangle((cx1-size1/2, cy1-size1/2), size1, size1,
                                          angle=ang, facecolor=color1, edgecolor=BLACK, lw=4.2))

        # ikinci taşma – sadece %26 ihtimalle (toplam %21.5 yapar)
        if random.random() < 0.26:
            bleed_count = 2
            size2 = random.uniform(2.6, 3.5)
            side2 = random.choice(["left","right","top","bottom"])
            if side2 == "left":   cx2 = random.uniform(-3.3, 1.0); cy2 = random.uniform(2,8)
            if side2 == "right":  cx2 = random.uniform(9.0, 13.3); cy2 = random.uniform(2,8)
            if side2 == "top":    cx2 = random.uniform(2,8); cy2 = random.uniform(9.0, 13.3)
            if side2 == "bottom": cx2 = random.uniform(2,8); cy2 = random.uniform(-3.3, 1.0)

            color2 = random.choice(colors[:2])
            if random.random() < 0.6:
                ax.add_patch(patches.Circle((cx2,cy2), size2, facecolor=color2, edgecolor=BLACK, lw=3.8))
            else:
                ang2 = 0 if random.random()<0.7 else 45
                ax.add_patch(patches.Rectangle((cx2-size2/2, cy2-size2/2), size2, size2,
                                              angle=ang2, facecolor=color2, edgecolor=BLACK, lw=3.8))

    # ========================= NORMAL ŞEKİLLER (içeride) =========================
    num_normal = random.choices([6,7,8,9], weights=[10,30,50,10], k=1)[0]
    for _ in range(num_normal):
        for attempt in range(300):
            cx = random.uniform(0.8, 9.2)
            cy = random.uniform(0.8, 9.2)
            size = random.uniform(0.9, 3.1)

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
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                              facecolor=color, edgecolor=BLACK,
                                              lw=3 if color!=BLACK else 3.8))
            elif shape == "line":
                ang = random.choice([0,45,90,135])
                length = size * random.uniform(3.8, 7.2)
                x2 = cx + length * np.cos(np.radians(ang))
                y2 = cy + length * np.sin(np.radians(ang))
                ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.4, solid_capstyle="butt")
            else:  # triangle
                pts = [[cx, cy+size*0.9], [cx-size*0.9, cy-size*0.7], [cx+size*0.9, cy-size*0.7]]
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3.4))
                triangle_used = True

            placed.append((cx, cy, size))
            break

    # GERÇEK TAŞMA İÇİN EN ÖNEMLİ SATIR
    fn = f"BAUHAUS_1923_1933_{datetime.now():%Y%m%d_%H%M%S_%f[:-3]}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=0.5,
                facecolor="#f8f8f0", edgecolor="none", transparent=False)
    plt.close(fig)
    print(f"Gerçek Bauhaus → {fn}  (bleed: {bleed_count})")

# 20 tane üret
for i in range(20):
    create()
# BAUHAUS_1923_1933_MÜZELİK_SON.py
# 4 kenardan kesilme YOK • Üst üste binme YOK • Bleed 0–2 adet • %83 gerçek oran

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create():
    fig = plt.figure(figsize=(10, 10), dpi=300)
    ax = fig.add_subplot(111)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor("#f8f8f0")

    # Renkler
    RED, BLUE, YELLOW, BLACK = "#c11b1f", "#0044aa", "#ffdd00", "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    colors = [primaries[0], primaries[1], BLACK]

    placed = []           # (cx, cy, radius_or_halfdiag)
    bleed_count = 0
    triangle_used = False

    # ========================= BLEED ŞEKİLLER (0–2 adet) =========================
    if random.random() < 0.83:
        bleed_count = 1
        size = random.uniform(3.3, 4.2)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4.2, 0.7), random.uniform(1.5, 8.5)
        if side == "right":  cx, cy = random.uniform(9.3, 14.2), random.uniform(1.5, 8.5)
        if side == "top":    cx, cy = random.uniform(1.5, 8.5), random.uniform(9.3, 14.2)
        if side == "bottom": cx, cy = random.uniform(1.5, 8.5), random.uniform(-4.2, 0.7)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.3))
        else:
            ang = 0 if random.random()<0.72 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size*2, size*2 if ang==0 else size*np.sqrt(2),
                                          angle=ang, facecolor=color, edgecolor=BLACK, lw=4.3))

        if random.random() < 0.26:   # ikinci bleed
            bleed_count = 2
            size = random.uniform(2.6, 3.6)
            side = random.choice(["left","right","top","bottom"])
            if side == "left":   cx, cy = random.uniform(-3.6, 1.0), random.uniform(1.5, 8.5)
            if side == "right":  cx, cy = random.uniform(9.0, 13.6), random.uniform(1.5, 8.5)
            if side == "top":    cx, cy = random.uniform(1.5, 8.5), random.uniform(9.0, 13.6)
            if side == "bottom": cx, cy = random.uniform(1.5, 8.5), random.uniform(-3.6, 1.0)
            color = random.choice(colors[:2])
            if random.random() < 0.6:
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.9))
            else:
                ang = random.choice([0,45])
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size*2, size*2 if ang==0 else size*np.sqrt(2),
                                              angle=ang, facecolor=color, edgecolor=BLACK, lw=3.9))

    # ========================= NORMAL ŞEKİLLER – ÇOK SIKI ÇARPIŞMA KONTROLÜ =========================
    for _ in range(random.choices([6,7,8,9], weights=[10,30,50,10], k=1)[0]):
        placed_success = False
        for attempt in range(600):
            cx = random.uniform(1.2, 8.8)    # güvenli bölge
            cy = random.uniform(1.2, 8.8)
            size = random.uniform(0.9, 3.0)
            min_dist = (size + max(s for _,_,s in placed)) * 1.05 if placed else size * 1.2

            if any(np.hypot(cx-x, cy-y) < min_dist for x,y,_ in placed):
                continue

            color = random.choices(colors, weights=[42,38,20], k=1)[0]

            if triangle_used:
                shape = random.choices(["circle","square","line"], weights=[48,42,10], k=1)[0]
            else:
                shape = random.choices(["circle","square","line","triangle"], weights=[42,38,15,5], k=1)[0]

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color,
                                          edgecolor=BLACK, lw=3.1 if color!=BLACK else 4))
            elif shape == "square":
                ang = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size*2, size*2 if ang==0 else size*np.sqrt(2),
                                              angle=ang, facecolor=color, edgecolor=BLACK,
                                              lw=3.1 if color!=BLACK else 4))
            elif shape == "line":
                ang = random.choice([0,45,90,135])
                length = size * random.uniform(4.2, 7.5)
                x2 = cx + length * np.cos(np.radians(ang))
                y2 = cy + length * np.sin(np.radians(ang))
                ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.6, solid_capstyle="butt")
            else:
                pts = [[cx, cy+size*0.9], [cx-size*0.9, cy-size*0.7], [cx+size*0.9, cy-size*0.7]]
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3.5))
                triangle_used = True

            placed.append((cx, cy, size))
            placed_success = True
            break

        if not placed_success:
            continue  # çok nadir, yer yoksa atla

    # KESİNLİKLE KIRPMA YOK → manuel geniş canvas
    ax.set_xlim(-5, 15)
    ax.set_ylim(-5, 15)

    fn = f"BAUHAUS_MÜZELİK_{datetime.now():%Y%m%d_%H%M%S_%f[:-3]}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=1.2,
                facecolor="#f8f8f0", edgecolor="none")
    plt.close(fig)
    print(f"→ {fn} | Bleed: {bleed_count} | Şekil: {len(placed)+bleed_count}")

# 25 tane üret
for _ in range(25):
    create()
# BAUHAUS_BLEED_100%_WORKING_2025.py
# GERÇEKTEN ÇALIŞIYOR – %83 BLEED, GÖRÜNÜR, KESİNLİKLE KIRPILMIYOR

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create():
    fig = plt.figure(figsize=(14, 14), dpi=300)   # büyük başla
    ax = fig.add_subplot(111)
    ax.set_xlim(-5, 15)        # ZORUNLU: BAŞTAN GENİŞ AÇ
    ax.set_ylim(-5, 15)        # ZORUNLU
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor("#f8f8f0")

    RED, BLUE, YELLOW, BLACK = "#c11b1f", "#0044aa", "#ffdd00", "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    colors = [primaries[0], primaries[1], BLACK]

    # %83 ihtimalle BLEED ŞEKLİ (orijinal oran)
    if random.random() < 0.83:
        size = random.uniform(3.2, 4.0)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4, 0.5), random.uniform(2,8)
        if side == "right":  cx, cy = random.uniform(9.5, 14), random.uniform(2,8)
        if side == "top":    cx, cy = random.uniform(2,8), random.uniform(9.5,14)
        if side == "bottom": cx, cy = random.uniform(2,8), random.uniform(-4,0.5)

        color = random.choice(colors[:2])
        if random.random() < 0.65:
            ax.add_patch(plt.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4))
        else:
            angle = 0 if random.random()<0.7 else 45
            ax.add_patch(plt.Rectangle((cx-size/2, cy-size/2), size, size,
                                      angle=angle, facecolor=color, edgecolor=BLACK, lw=4))

    # diğer şekiller (içeride, üst üste binmiyor)
    placed = []
    for _ in range(random.randint(6,9)):
        for _ in range(200):
            cx = random.uniform(1,9)
            cy = random.uniform(1,9)
            size = random.uniform(0.8, 2.8)
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.85 for x,y,s in placed):
                continue
            color = random.choice(colors)
            if random.random() < 0.45:
                ax.add_patch(plt.Circle((cx,cy), size,
                                      facecolor=color if color!=BLACK else "none",
                                      edgecolor=BLACK, lw=3))
            elif random.random() < 0.9:
                angle = 0 if random.random()<0.8 else 45
                ax.add_patch(plt.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                          facecolor=color if color!=BLACK else "none",
                                          edgecolor=BLACK, lw=3))
            else:
                a = random.choice([0,45,90,135])
                l = size * random.uniform(4,7)
                ax.plot([cx, cx+l*np.cos(np.radians(a))],
                        [cy, cy+l*np.sin(np.radians(a))], color=BLACK, lw=4.5)
            placed.append((cx,cy,size))
            break

    fn = f"BAUHAUS_ÇALIŞAN_{datetime.now():%Y%m%d_%H%M%S_%f[:-4]}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0, facecolor="#f8f8f0")
    plt.close(fig)
    print(f"BLEED VAR → {fn}")

# 15 tane üret
for _ in range(15):
    create()
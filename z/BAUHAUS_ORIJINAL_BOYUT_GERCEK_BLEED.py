# BAUHAUS_ORIJINAL_BOYUT_GERCEK_BLEED.py
# 10×10 birim, %83 gerçek taşma, kırpılma YOK

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create():
    fig = plt.figure(figsize=(10, 10), dpi=300)
    ax = fig.add_axes([0,0,1,1])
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
    all_patches = []

    # %83 oranında GERÇEK BLEED (orijinal Bauhaus)
    if random.random() < 0.83:
        size = random.uniform(3.3, 4.1)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx = random.uniform(-1.8, 1.2); cy = random.uniform(2,8)
        if side == "right":  cx = random.uniform(8.8, 11.8); cy = random.uniform(2,8)
        if side == "top":    cx = random.uniform(2,8); cy = random.uniform(8.8, 11.8)
        if side == "bottom": cx = random.uniform(2,8); cy = random.uniform(-1.8, 1.2)

        color = random.choice(colors[:2])
        if random.random() < 0.65:
            patch = patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.1)
        else:
            angle = 0 if random.random()<0.7 else 45
            patch = patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                     angle=angle, facecolor=color, edgecolor=BLACK, lw=4.1)
        ax.add_patch(patch)
        all_patches.append(patch)

    # diğer şekiller (içeride)
    for _ in range(random.randint(6,9)):
        size = random.uniform(0.9, 2.9)
        for _ in range(200):
            cx = random.uniform(1,9)
            cy = random.uniform(1,9)
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.85 for x,y,s in placed):
                continue
            break

        color = random.choice(colors)
        if random.random() < 0.45:
            p = patches.Circle((cx,cy), size, facecolor=color if color!=BLACK else "none",
                              edgecolor=BLACK, lw=3.1)
        elif random.random() < 0.88:
            angle = 0 if random.random()<0.8 else 45
            p = patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                 facecolor=color if color!=BLACK else "none",
                                 edgecolor=BLACK, lw=3.1)
        else:
            a = random.choice([0,45,90,135])
            l = size * random.uniform(4,7)
            ax.plot([cx, cx+l*np.cos(np.radians(a))],
                    [cy, cy+l*np.sin(np.radians(a))], color=BLACK, lw=4.4)
            placed.append((cx,cy,size))
            continue

        ax.add_patch(p)
        all_patches.append(p)
        placed.append((cx,cy,size))

    # EN ÖNEMLİ SATIR:
    fn = f"BAUHAUS_TAM_{datetime.now():%Y%m%d_%H%M%S_%f[:-4]}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=0.3,
                facecolor="#f8f8f0", edgecolor="none")
    plt.close(fig)
    print(f"GERÇEK TAŞMA → {fn}")

# 15 tane üret
for _ in range(15):
    create()
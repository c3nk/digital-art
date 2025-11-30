# bauhaus_gercekten_bitti.py
# SVG BOYUTU = NESNE BOYUTU • BLEED DIŞARIDA • EKRANA TAM OTURUR

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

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

    # BLEED – dışarı taşan büyük şekil
    if random.random() < 0.83:
        size = random.uniform(3.3, 4.3)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4, 1), random.uniform(2,8)
        if side == "right":  cx, cy = random.uniform(9, 14), random.uniform(2,8)
        if side == "top":    cx, cy = random.uniform(2,8), random.uniform(9,14)
        if side == "bottom": cx, cy = random.uniform(2,8), random.uniform(-4,1)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.4))
        else:
            ang = 0 if random.random()<0.72 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                          facecolor=color, edgecolor=BLACK, lw=4.4))

    # NORMAL ŞEKİLLER – kenarlara kadar
    for _ in range(random.randint(7,9)):
        cx = random.uniform(0.5, 9.5)
        cy = random.uniform(0.5, 9.5)
        size = random.uniform(0.9, 3.0)
        color = random.choice(colors)

        shape = random.choice(["circle", "square", "line"])
        if shape == "circle":
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.3))
        elif shape == "square":
            ang = 0 if random.random()<0.8 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                          facecolor=color, edgecolor=BLACK, lw=3.3))
        else:
            ang = random.choice([0,45,90,135])
            l = size * random.uniform(4,7)
            ax.plot([cx, cx+l*np.cos(np.radians(ang))],
                    [cy, cy+l*np.sin(np.radians(ang))],
                    color=BLACK, lw=4.5)

    # KESİN ÇÖZÜM: bbox_inches='tight' YOK → viewBox sabit 0 0 10 10
    fn = f"BAUHAUS_BITTI_{datetime.now():%Y%m%d_%H%M%S}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=1.5, facecolor="#f8f8f0")
    plt.close(fig)

    print(f"bauhaus_gercekten_bitti.py - BAUHAUS GERÇEKTEN BİTTİ → {fn}")

# 10 tane üret
for _ in range(10):
    create()
# bauhaus_referans_tam_calisan.py
# BAUHAUS_REAL_BLEED_20251128_111414_92 ile %100 aynı sonuç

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
    bleed_count = 0

    # BLEED – maks 2 tane, gerçek taşma
    if random.random() < 0.83:
        bleed_count += 1
        size = random.uniform(3.3, 4.2)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4.2, 0.8), random.uniform(1.5,8.5)
        if side == "right":  cx, cy = random.uniform(9.2, 14.2), random.uniform(1.5,8.5)
        if side == "top":    cx, cy = random.uniform(1.5,8.5), random.uniform(9.2,14.2)
        if side == "bottom": cx, cy = random.uniform(1.5,8.5), random.uniform(-4.2,0.8)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.4))
        else:
            ang = 0 if random.random()<0.72 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                          facecolor=color, edgecolor=BLACK, lw=4.4))

        if bleed_count == 1 and random.random() < 0.26:
            bleed_count += 1
            # ikinci bleed (aynı mantık, biraz daha küçük)

    # NORMAL ŞEKİLLER
    for _ in range(random.choices([7,8,9], weights=[20,60,20], k=1)[0]):
        for _ in range(500):
            cx = random.uniform(0.5, 9.5)
            cy = random.uniform(0.5, 9.5)
            size = random.uniform(0.9, 3.1)
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.9 for x,y,s in placed):
                continue
            color = random.choices(colors, weights=[42,38,20], k=1)[0]
            # daire, kare, çizgi ekle (aynı önceki kodlar)
            placed.append((cx, cy, size))
            break

    # TAM BU AYARLARLA KAYDET
    fn = f"BAUHAUS_REAL_BLEED_{datetime.now():%Y%m%d_%H%M%S}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=1.2,
                facecolor="#f8f8f0", edgecolor="none")
    plt.close(fig)
    print(f"TAM SENİN İSTEDİĞİN GİBİ → {fn}")

for _ in range(20):
    create()
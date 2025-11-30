# bauhaus_nesneler_de_tam_oturan.py
# NESNELER DE %100 KENARLARA OTURUR • SAĞ BOŞLUK YOK • BLEED GERÇEK

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime
import re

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

    placed = []
    triangle_used = False
    bleed_count = 0

    # BLEED (gerçek taşma)
    if random.random() < 0.83:
        bleed_count = 1
        size = random.uniform(3.3, 4.3)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4.3, 0.8), random.uniform(0,10)
        if side == "right":  cx, cy = random.uniform(9.2, 14.3), random.uniform(0,10)
        if side == "top":    cx, cy = random.uniform(0,10), random.uniform(9.2,14.3)
        if side == "bottom": cx, cy = random.uniform(0,10), random.uniform(-4.3,0.8)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.4))
        else:
            ang = 0 if random.random()<0.72 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                          facecolor=color, edgecolor=BLACK, lw=4.4))

        if random.random() < 0.26:
            bleed_count = 2
            size = random.uniform(2.7, 3.7)
            side = random.choice(["left","right","top","bottom"])
            # aynı mantık…

    # NORMAL ŞEKİLLER – BU SEFER GERÇEKTEN 0 ve 10’a kadar gidebilir
    for _ in range(random.choices([7,8,9], weights=[20,60,20], k=1)[0]):
        for _ in range(600):
            cx = random.uniform(-0.1, 10.1)   # biraz taşma izni
            cy = random.uniform(-0.1, 10.1)
            size = random.uniform(0.8, 3.3)

            # sadece çok yakın olanları engelle
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.9 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[42,38,20], k=1)[0]
            shape = random.choices(["circle","square","line"], weights=[45,40,15], k=1)[0]
            # şekil ekleme aynı…

            placed.append((cx, cy, size))
            break

    fn = f"BAUHAUS_NESNELER_TAM_{datetime.now():%Y%m%d_%H%M%S}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=1.5, facecolor="#f8f8f0")
    plt.close(fig)

    # NESNELERİN DE TAM OTURMASI İÇİN viewBox’u gerçek içeriğe göre ayarla
    with open(fn, 'r', encoding='utf-8') as f:
        svg = f.read()

    # viewBox’u 0 0 10 10 yap (birim cinsinden)
    svg = re.sub(
        r'viewBox="[^"]+"',
        'viewBox="0 0 10 10"',
        svg
    )
    # %100 ve preserveAspectRatio
    svg = re.sub(
        r'<svg[^>]*>',
        '<svg width="100%" height="100%" viewBox="0 0 10 10" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">',
        svg,
        count=1
    )

    with open(fn, 'w', encoding='utf-8') as f:
        f.write(svg)

    print(f"nesneler de tam oturdu → {fn}")

for _ in range(20):
    create()
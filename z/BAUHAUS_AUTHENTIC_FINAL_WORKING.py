# BAUHAUS_AUTHENTIC_FINAL_WORKING.py
# GERÇEK 1923-1933 BAUHAUS – %83 BLEED, ÜST ÜSTE BİNME YOK

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create():
    fig = plt.figure(figsize=(11, 11), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor("#f8f8f0")

    RED, BLUE, YELLOW, BLACK = "#c11b1f", "#0044aa", "#ffdd00", "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    col1, col2 = primaries[0], primaries[1]
    colors = [col1, col2, BLACK]

    positions = [(x*1.25+0.625, y*1.25+0.625) for x in range(8) for y in range(8)]
    placed = []           # sadece normal şekiller
    all_x, all_y = [], []
    triangle_used = False

    num_shapes = random.choices([7,8,9], weights=[20,65,15], k=1)[0]

    # ##################################################################################
    # 1. BLEED ŞEKİLLERİ – ÇARPIŞMA KONTROLÜNDEN MUAF, %83 ORANINDA ÇIKAR
    ##################################################################################
    if random.random() < 0.83:  # gerçek Bauhaus oranı
        size = random.uniform(2.9, 3.8)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx = random.uniform(-size+0.5, 1.2); cy = random.uniform(2,8)
        if side == "right":  cx = random.uniform(8.8, 10+size-0.5); cy = random.uniform(2,8)
        if side == "top":    cy = random.uniform(8.8, 10+size-0.5); cx = random.uniform(2,8)
        if side == "bottom": cy = random.uniform(-size+0.5, 1.2); cx = random.uniform(2,8)

        color = random.choice([col1, col2])
        if random.random() < 0.62:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.6))
        else:
            angle = 0 if random.random()<0.75 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                          facecolor=color, edgecolor=BLACK, lw=3.6))
        # koordinatları kaydet (canvas ayarı için)
        all_x.extend([cx-size, cx+size])
        all_y.extend([cy-size, cy+size])

    ##################################################################################
    # 2. KALAN ŞEKİLLER – ÇARPIŞMA KONTROLÜ VAR, İÇERİDE
    ##################################################################################
    for _ in range(num_shapes):
        for attempt in range(300):
            cx, cy = random.choice(positions)
            cx += random.uniform(-0.7, 0.7)
            cy += random.uniform(-0.7, 0.7)
            size = random.choices([3.2,2.8,2.4,2.0,1.7,1.4,1.1,0.9],
                                 weights=[8,12,18,20,18,12,8,4], k=1)[0]

            # üst üste binme kontrolü
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.82 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[42,38,20], k=1)[0]

            if triangle_used:
                shape = random.choices(["circle","square","line"], weights=[48,40,12], k=1)[0]
            else:
                shape = random.choices(["circle","square","line","triangle"], weights=[42,38,15,5], k=1)[0]

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color,
                                           edgecolor=BLACK, lw=2.9 if color!=BLACK else 3.7))
                all_x.extend([cx-size, cx+size]); all_y.extend([cy-size, cy+size])
            elif shape == "square":
                angle = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                              facecolor=color, edgecolor=BLACK,
                                              lw=2.9 if color!=BLACK else 3.7))
            elif shape == "line":
                angle = random.choice([0,45,90,135])
                length = size * random.uniform(3.8, 6.9)
                x2 = cx + length * np.cos(np.radians(angle))
                y2 = cy + length * np.sin(np.radians(angle))
                ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.4)
                all_x.extend([cx,x2]); all_y.extend([cy,y2])
            else:
                pts = [[cx, cy+size*0.9], [cx-size*0.9, cy-size*0.7], [cx+size*0.9, cy-size*0.7]]
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3.2))
                triangle_used = True

            placed.append((cx, cy, size))
            all_x.extend([cx-size, cx+size]); all_y.extend([cy-size, cy+size])
            break

    # canvas’i tüm içeriğe göre ayarla
    pad = 1.0
    ax.set_xlim(min(all_x)-pad, max(all_x)+pad)
    ax.set_ylim(min(all_y)-pad, max(all_y)+pad)

    fn = f"BAUHAUS_FINAL_{datetime.now():%Y%m%d_%H%M%S_%f[:-3]}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0, facecolor="#f8f8f0")
    plt.close(fig)
    print(f"Kaydedildi → {fn}")

# 20 tane üret
for _ in range(20):
    create()
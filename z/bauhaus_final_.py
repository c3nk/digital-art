# bauhaus_final.py
# EKRANA %100 OTURUR • SVG %100 GEÇERLİ • 20 DOSYA OLUŞUR • BLEED GERÇEK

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

    placed = []
    triangle_used = False
    bleed_count = 0

    # BLEED
    if random.random() < 0.83:
        bleed_count = 1
        size = random.uniform(3.3, 4.3)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4.3, 0.8), random.uniform(0.3,9.7)
        if side == "right":  cx, cy = random.uniform(9.2, 14.3), random.uniform(0.3,9.7)
        if side == "top":    cx, cy = random.uniform(0.3,9.7), random.uniform(9.2,14.3)
        if side == "bottom": cx, cy = random.uniform(0.3,9.7), random.uniform(-4.3,0.8)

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
            if side == "left":   cx, cy = random.uniform(-3.7, 1.0), random.uniform(0.3,9.7)
            if side == "right":  cx, cy = random.uniform(9.0, 13.7), random.uniform(0.3,9.7)
            if side == "top":    cx, cy = random.uniform(0.3,9.7), random.uniform(9.0,13.7)
            if side == "bottom": cx, cy = random.uniform(0.3,9.7), random.uniform(-3.7,1.0)
            color = random.choice(colors[:2])
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.0))

    # NORMAL ŞEKİLLER
    for _ in range(random.choices([7,8,9], weights=[20,60,20], k=1)[0]):
        for _ in range(600):
            cx = random.uniform(0.2, 9.8)
            cy = random.uniform(0.2, 9.8)
            size = random.uniform(0.8, 3.3)
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.94 for x,y,s in placed):
                continue
            color = random.choices(colors, weights=[42,38,20], k=1)[0]
            shape = random.choices(["circle","square","line","triangle"], weights=[45,40,14,1] if not triangle_used else [46,41,13,0], k=1)[0]
            
            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.3))
            elif shape == "square":
                ang = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                              facecolor=color, edgecolor=BLACK, lw=3.3))
            elif shape == "line":
                ang = random.choice([0,45,90,135])
                l = size * random.uniform(4.2, 7.8)
                ax.plot([cx, cx+l*np.cos(np.radians(ang))], [cy, cy+l*np.sin(np.radians(ang))],
                        color=BLACK, lw=4.6)
            else:
                pts = [[cx, cy+size*0.9],[cx-size*0.9, cy-size*0.7],[cx+size*0.9, cy-size*0.7]]
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3.6))
                triangle_used = True
            placed.append((cx, cy, size))
            break

    # KAYDET
    fn = f"BAUHAUS_{datetime.now():%Y%m%d_%H%M%S}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=1.8, facecolor="#f8f8f0")
    plt.close(fig)

    # SVG'Yİ DÜZENLE — BU SEFER %100 DOĞRU
    with open(fn, 'r', encoding='utf-8') as f:
        content = f.read()

    # <svg ...> satırını bul ve değiştir
    import re
    content = re.sub(
        r'<svg[^>]*>',
        '<svg width="100%" height="100%" viewBox="0 0 1000 1000" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">',
        content,
        count=1
    )

    with open(fn, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"bauhaus_final_.py - EKRNA TAM OTURAN BAUHAUS HAZIR → {fn} (bleed: {bleed_count})")

# 20 TANE ÜRET
for _ in range(20):
    create()
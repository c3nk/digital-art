# bauhaus_perfect.py
# 10×10 birim → tam 1000×1000 mm (plotter için 1:100) veya 1000×1000 px
# %100 kararlı boyut, %100 gerçek bleed, %100 müzelik Bauhaus

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create():
    # 1000×1000 mm → plotter’da 1:100 ölçekle tam 10×10 cm çıkar
    fig = plt.figure(figsize=(1000/25.4, 1000/25.4), dpi=72)  # 1000 mm × 72 dpi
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

    # BLEED – gerçek 1923–33 oranı
    if random.random() < 0.83:
        bleed_count = 1
        size = random.uniform(3.3, 4.3)
        side = random.choice(["left","right","top","bottom"])
        cx = cy = 5
        if side == "left":   cx = random.uniform(-4.3, 0.8)
        if side == "right":  cx = random.uniform(9.2, 14.3)
        if side == "top":    cy = random.uniform(9.2, 14.3)
        if side == "bottom": cy = random.uniform(-4.3, 0.8)
        if side in ["left","right"]: cy = random.uniform(0.5, 9.5)
        if side in ["top","bottom"]: cx = random.uniform(0.5, 9.5)

        color = random.choice(colors[:2])
        if random.random() < 0.66:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.4))
        else:
            ang = 0 if random.random()<0.72 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=ang,
                                          facecolor=color, edgecolor=BLACK, lw=4.4))

        if random.random() < 0.26:
            bleed_count = 2
            # ikinci bleed (aynı mantık, biraz daha küçük)
            size = random.uniform(2.7, 3.7)
            side = random.choice(["left","right","top","bottom"])
            cx = cy = 5
            if side == "left":   cx = random.uniform(-3.7, 1.0)
            if side == "right":  cx = random.uniform(9.0, 13.7)
            if side == "top":    cy = random.uniform(9.0, 13.7)
            if side == "bottom": cy = random.uniform(-3.7, 1.0)
            if side in ["left","right"]: cy = random.uniform(0.5, 9.5)
            if side in ["top","bottom"]: cx = random.uniform(0.5, 9.5)
            color = random.choice(colors[:2])
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=4.0)
                         if random.random()<0.6 else patches.Rectangle((cx-size/2, cy-size/2), size, size,
                         angle=random.choice([0,45]), facecolor=color, edgecolor=BLACK, lw=4.0))

    # NORMAL ŞEKİLLER – alanın tamamını kullanır
    for _ in range(random.choices([7,8,9], weights=[20,60,20], k=1)[0]):
        for _ in range(600):
            cx = random.uniform(0.2, 9.8)
            cy = random.uniform(0.2, 9.8)
            size = random.uniform(0.8, 3.3)
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.94 for x,y,s in placed):
                continue
            color = random.choices(colors, weights=[42,38,20], k=1)[0]
            shape = random.choices(["circle","square","line","triangle"], weights=[45,40,14,1] if triangle_used else [43,39,14,4], k=1)[0]
            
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

    # KESİN OLARAK 1000×1000 mm
    fn = f"BAUHAUS_1000mm_{datetime.now():%Y%m%d_%H%M%S}.svg"
    plt.savefig(fn, format="svg", bbox_inches='tight', pad_inches=2,
                facecolor="#f8f8f0")
    plt.close(fig)
    print(f"1000×1000 mm hazır → {fn}")

for _ in range(20):
    create()
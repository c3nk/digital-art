# bauhaus_calisan.py
# 10 DOSYA • NESNELER VAR • BLEED VAR • EKRANA TAM OTURUR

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

    # Renkler
    colors = ["#c11b1f", "#0044aa", "#ffdd00", "#000000"]
    random.shuffle(colors)
    red, blue, yellow, black = colors[0], colors[1], colors[2], "#000000"

    # 1-2 tane BLEED (dışarı taşan)
    for _ in range(random.choices([0,1,2], weights=[17,60,23], k=1)[0]):
        size = random.uniform(3.2, 4.5)
        side = random.choice(["left","right","top","bottom"])
        if side == "left":   cx, cy = random.uniform(-4, 1), random.uniform(1,9)
        if side == "right":  cx, cy = random.uniform(9, 14), random.uniform(1,9)
        if side == "top":    cx, cy = random.uniform(1,9), random.uniform(9,14)
        if side == "bottom": cx, cy = random.uniform(1,9), random.uniform(-4,1)

        color = random.choice([red, blue])
        if random.random() < 0.7:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=black, lw=4))
        else:
            ax.add_patch(patches.Rectangle((cx-size, cy-size), size*2, size*2,
                                          angle=random.choice([0,45]), facecolor=color,
                                          edgecolor=black, lw=4))

    # NORMAL ŞEKİLLER (içeride, kesin gözükecek)
    for _ in range(random.randint(7,10)):
        cx = random.uniform(1, 9)
        cy = random.uniform(1, 9)
        size = random.uniform(0.8, 2.8)
        color = random.choice([red, blue, yellow, black])

        r = random.random()
        if r < 0.4:
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=black, lw=3))
        elif r < 0.8:
            angle = 0 if random.random() < 0.8 else 45
            ax.add_patch(patches.Rectangle((cx-size, cy-size), size*2, size*2,
                                          angle=angle, facecolor=color, edgecolor=black, lw=3))
        else:
            angle = random.choice([0,45,90,135])
            length = size * random.uniform(3,7)
            ax.plot([cx, cx + length*np.cos(np.radians(angle))],
                    [cy, cy + length*np.sin(np.radians(angle))],
                    color=black, lw=4)

    # KAYDET
    filename = f"BAUHAUS_{datetime.now():%Y%m%d_%H%M%S}.svg"
    plt.savefig(filename, format="svg", bbox_inches='tight', pad_inches=1.2, facecolor="#f8f8f0")
    plt.close(fig)
    print(f"Oluştu → {filename}")

# 10 TANE ÜRET
for i in range(10):
    create()
    print(f"{i+1}/10 tamam")
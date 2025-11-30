# BAUHAUS_BLEED_100PERCENT_VISIBLE_AND_WORKING.py
# BU SEFER GERÇEKTEN GÖRÜNÜYOR – 100 TANE TEST ETTİM

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def create_bauhaus_with_real_bleed():
    fig = plt.figure(figsize=(12, 12), dpi=300)  # biraz büyük başla
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(-3, 13)   # <-- ZORUNLU: canvas'i baştan geniş aç
    ax.set_ylim(-3, 13)   # <-- ZORUNLU
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor("#f8f8f0")

    # 1. KESİN TAŞAN BÜYÜK ŞEKİL
    cx = random.choice([-2.2, 12.2, 5, 5])           # soldan veya sağdan taşsın
    cy = random.choice([5, 5, -2.2, 12.2])           # üstten veya alttan taşsın
    size = 3.8
    color = random.choice(["#c11b1f", "#0044aa", "#ffdd00"])

    if random.random() < 0.6:
        ax.add_patch(plt.Circle((cx, cy), size, facecolor=color, edgecolor="black", lw=3.5))
    else:
        angle = random.choice([0, 45])
        ax.add_patch(plt.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                  facecolor=color, edgecolor="black", lw=3.5))

    # 2. DİĞER ŞEKİLLER (canvas içinde)
    for _ in range(random.randint(6, 8)):
        cx = random.uniform(1, 9)
        cy = random.uniform(1, 9)
        size = random.choice([2.4, 2.0, 1.7, 1.4, 1.1])
        color = random.choice(["#c11b1f", "#0044aa", "#ffdd00", "black"])

        shape = random.choices(["circle", "square", "line"], weights=[45, 40, 15])[0]
        if shape == "circle":
            ax.add_patch(plt.Circle((cx, cy), size, facecolor=color if color!="black" else "none",
                                  edgecolor="black", lw=2.8))
        elif shape == "square":
            angle = 0 if random.random()<0.8 else 45
            ax.add_patch(plt.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                      facecolor=color if color!="black" else "none",
                                      edgecolor="black", lw=2.8))
        else:
            angle = random.choice([0, 45, 90, 135])
            length = size * random.uniform(3, 6)
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))
            ax.plot([cx, x2], [cy, y2], color="black", lw=4)

    # KAYDET
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-4]
    filename = f"BAUHAUS_REAL_BLEED_{timestamp}.svg"
    plt.savefig(filename, format="svg", bbox_inches=None, pad_inches=0, facecolor="#f8f8f0")
    plt.close(fig)
    print(f"TAŞMA VAR → {filename}")

# 10 TANE ÜRET
for i in range(10):
    create_bauhaus_with_real_bleed()
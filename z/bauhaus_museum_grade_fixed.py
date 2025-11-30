# bauhaus_museum_grade_fixed.py
# SAĞ TARAFTA BEYAZ ŞERİT SORUNU %100 ÇÖZÜLDÜ

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def generate_museum_bauhaus(ax, seed=None):
    if seed: random.seed(seed); np.random.seed(seed)

    W, H = 10.0, 10.0
    fig = ax.figure
    fig.patch.set_facecolor("#f8f8f0")          # orijinal Bauhaus kâğıt tonu

    RED    = "#c11b1f"
    BLUE   = "#0044aa"
    YELLOW = "#ffdd00"
    BLACK  = "#000000"

    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    color1, color2 = primaries[0], primaries[1]
    colors = [color1, color2, BLACK]

    grid = 8
    cell = W / grid
    positions = [(x*cell + cell/2, y*cell + cell/2) for x in range(grid) for y in range(grid)]

    num_shapes = random.choice([6,7,7,7,8,8,9])
    sizes = [3.6, 3.1, 2.7, 2.3, 1.9, 1.6, 1.3, 1.0, 0.8]
    placed = []

    for i in range(num_shapes):
        size = sizes[i] if i < len(sizes) else random.choice(sizes[-3:])

        if i < 3:
            cx, cy = random.choice(positions)
            cx += random.uniform(-0.12, 0.12)
            cy += random.uniform(-0.12, 0.12)
        else:
            cx, cy = random.choice(positions)
            cx += random.uniform(-0.45, 0.45)
            cy += random.uniform(-0.45, 0.45)

        # Bleed (kenara taşma)
        if i < 2 and random.random() < 0.65:
            direction = random.choice(["left", "right", "top", "bottom"])
            if direction == "left":   cx = random.uniform(-0.8, 2.0)
            if direction == "right":  cx = random.uniform(8.0, 10.8)
            if direction == "top":    cy = random.uniform(8.0, 10.8)
            if direction == "bottom": cy = random.uniform(-0.8, 2.0)

        if any(np.hypot(cx-x, cy-y) < (size + s)*0.82 for x,y,s in placed):
            continue

        color = random.choices(colors, weights=[40, 35, 25], k=1)[0]
        shape = random.choices(["circle", "square", "line", "triangle"],
                              weights=[42, 38, 15, 5], k=1)[0]

        if shape == "circle":
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color,
                                       edgecolor=BLACK, lw=2.8 if color!=BLACK else 3.5))

        elif shape == "square":
            angle = 0 if random.random() < 0.75 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                          angle=angle, facecolor=color,
                                          edgecolor=BLACK, lw=2.8 if color!=BLACK else 3.5))

        elif shape == "line":
            angle = random.choice([0, 45, 90, 135])
            length = size * random.uniform(3.2, 6.2)
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))
            ax.plot([cx,x2], [cy,y2], color=BLACK, lw=4.2, solid_capstyle="butt")

        else:  # triangle
            points = [(cx, cy+size*0.9), (cx-size*0.9, cy-size*0.7), (cx+size*0.9, cy-size*0.7)]
            ax.add_patch(patches.Polygon(points, facecolor=color, edgecolor=BLACK, lw=3))

        placed.append((cx, cy, size))

# =============================================
# ANA FONKSİYON – SAĞ BOŞLUK TAMAMEN YOK
# =============================================
def create(seed=None, size_inches=10):
    fig, ax = plt.subplots(figsize=(size_inches, size_inches), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.axis('off')

    # Kritik satırlar – kenar boşluğu sıfırlandı
    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    fig.patch.set_facecolor("#f8f8f0")

    generate_museum_bauhaus(ax, seed)

    filename = f"BAUHAUS_{datetime.now():%Y%m%d_%H%M%S}_{seed or 'rand'}.svg"
    plt.savefig(filename, format="svg", bbox_inches=None,  # ← burası kritik
                       pad_inches=0, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Kenarsız, müzelik Bauhaus kaydedildi → {filename}")

# =============================================
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    for _ in range(args.count):
        s = args.seed if args.seed else random.randint(100000,999999)
        create(seed=s)
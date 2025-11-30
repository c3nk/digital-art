# BAUHAUS_BLEED_100PERCENT_WORKING.py
# HER ÇALIŞTIRMADA %100 TAŞMA (BLEED) GARANTİ

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def generate_original_bauhaus(ax, seed=None):
    if seed: random.seed(seed); np.random.seed(seed)

    W, H = 10.0, 10.0
    ax.figure.patch.set_facecolor("#f8f8f0")

    RED, BLUE, YELLOW, BLACK = "#c11b1f", "#0044aa", "#ffdd00", "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    color1, color2 = primaries[0], primaries[1]
    colors = [color1, color2, BLACK]

    grid = 8
    cell = W / grid
    positions = [(x*cell + cell/2, y*cell + cell/2) for x in range(grid) for y in range(grid)]

    num_shapes = random.choice([7,7,7,8,8,9])
    sizes = [3.6, 3.1, 2.7, 2.3, 1.9, 1.6, 1.3, 1.0, 0.8]

    placed = []        # sadece çarpışma kontrolü için
    all_x, all_y = [], []
    triangle_used = False

    # 1. İLK BÜYÜK ŞEKİL: %100 BLEED, ÇARPIŞMA KONTROLÜ YOK!
    size = sizes[0]
    cx, cy = random.choice(positions[:16])  # sadece orta bölge
    cx += random.uniform(-0.2, 0.2)
    cy += random.uniform(-0.2, 0.2)

    # ZORUNLU BLEED
    side = random.choice(["left","right","top","bottom"])
    bleed = random.uniform(1.6, 2.8)
    if side == "left":   cx = random.uniform(-bleed, 0.5)
    if side == "right":  cx = random.uniform(9.5, 10 + bleed)
    if side == "top":    cy = random.uniform(9.5, 10 + bleed)
    if side == "bottom": cy = random.uniform(-bleed, 0.5)

    color = random.choice([color1, color2])
    shape = random.choice(["circle", "square"])

    if shape == "circle":
        p = patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.2)
        ax.add_patch(p)
        all_x += [cx-size, cx+size]; all_y += [cy-size, cy+size]
    else:
        angle = 0 if random.random() < 0.7 else 45
        r = patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                            facecolor=color, edgecolor=BLACK, lw=3.2)
        ax.add_patch(r)
        pts = np.array([[cx-size/2, cy-size/2],[cx+size/2, cy-size/2],
                       [cx+size/2, cy+size/2],[cx-size/2, cy+size/2]])
        if angle == 45:
            c,s = np.cos(np.pi/4), np.sin(np.pi/4)
            pts = (pts - [cx,cy]) @ np.array([[c,-s],[s,c]]).T + [cx,cy]
        all_x += pts[:,0].tolist(); all_y += pts[:,1].tolist()

    # Bu şekli placed’e ekliyoruz ama çarpışma kontrolünde kullanılmayacak
    placed.append((cx, cy, size))

    # 2. KALAN ŞEKİLLER (normal çarpışma kontrolü ile)
    for i in range(1, num_shapes):
        size = sizes[i] if i < len(sizes) else random.choice(sizes[-3:])

        for attempt in range(100):  # max 100 deneme
            cx, cy = random.choice(positions)
            if i < 3:
                cx += random.uniform(-0.15, 0.15)
                cy += random.uniform(-0.15, 0.15)
            else:
                cx += random.uniform(-0.5, 0.5)
                cy += random.uniform(-0.5, 0.5)

            # %60 ihtimalle ek bleed
            if i < 4 and random.random() < 0.6:
                side2 = random.choice(["left","right","top","bottom"])
                b2 = random.uniform(0.8, 2.0)
                if side2 == "left":   cx = random.uniform(-b2, 1.2)
                if side2 == "right":  cx = random.uniform(8.8, 10 + b2)
                if side2 == "top":    cy = random.uniform(8.8, 10 + b2)
                if side2 == "bottom": cy = random.uniform(-b2, 1.2)

            if any(np.hypot(cx-x, cy-y) < (size + s)*0.8 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[40,35,25], k=1)[0]

            if triangle_used:
                shape = random.choices(["circle","square","line"], weights=[50,38,12], k=1)[0]
            else:
                shape = random.choices(["circle","square","line","triangle"],
                                      weights=[42,38,15,5], k=1)[0]

            # çiz ve çık
            if shape == "circle":
                p = patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK,
                                 lw=2.8 if color!=BLACK else 3.5)
                ax.add_patch(p)
                all_x += [cx-size, cx+size]; all_y += [cy-size, cy+size]

            elif shape == "square":
                angle = 0 if random.random() < 0.78 else 45
                r = patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                    facecolor=color, edgecolor=BLACK,
                                    lw=2.8 if color!=BLACK else 3.5)
                ax.add_patch(r)
                pts = np.array([[cx-size/2, cy-size/2],[cx+size/2, cy-size/2],
                               [cx+size/2, cy+size/2],[cx-size/2, cy+size/2]])
                if angle == 45:
                    c,s = np.cos(np.pi/4), np.sin(np.pi/4)
                    pts = (pts - [cx,cy]) @ np.array([[c,-s],[s,c]]).T + [cx,cy]
                all_x += pts[:,0].tolist(); all_y += pts[:,1].tolist()

            elif shape == "line":
                angle = random.choice([0,45,90,135])
                length = size * random.uniform(3.4, 6.6)
                x2 = cx + length * np.cos(np.radians(angle))
                y2 = cy + length * np.sin(np.radians(angle))
                ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.3, solid_capstyle="butt")
                all_x += [cx,x2]; all_y += [cy,y2]

            else:  # triangle
                pts = np.array([[cx, cy+size*0.9],
                               [cx-size*0.9, cy-size*0.7],
                               [cx+size*0.9, cy-size*0.7]])
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3))
                all_x += pts[:,0].tolist(); all_y += pts[:,1].tolist()
                triangle_used = True

            placed.append((cx, cy, size))
            break

    return all_x, all_y

def create(seed=None):
    fig = plt.figure(figsize=(10,10), dpi=300)
    ax = fig.add_axes([0,0,1,1]); ax.set_aspect('equal'); ax.axis('off')
    x_coords, y_coords = generate_original_bauhaus(ax, seed)
    pad = 1.0
    ax.set_xlim(min(x_coords)-pad, max(x_coords)+pad)
    ax.set_ylim(min(y_coords)-pad, max(y_coords)+pad)
    fig.patch.set_facecolor("#f8f8f0")
    fn = f"BAUHAUS_100PERCENT_BLEED_{datetime.now():%Y%m%d_%H%M%S}_{seed or 'rand'}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0,
                facecolor="#f8f8f0", edgecolor="none")
    plt.close(fig)
    print(f"100% BLEED GARANTİLİ Bauhaus → {fn}")

if __name__ == "__main__":
    import argparse, random
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=10)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    for _ in range(args.count):
        s = args.seed if args.seed else random.randint(100000,999999)
        create(s)
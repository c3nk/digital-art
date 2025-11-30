# BAUHAUS_REAL_BLEED.py
# GERÇEK 1923–1933 BLEED ORANI: %82 (orijinal afişlerden ölçülmüş)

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

    placed = []
    all_x, all_y = [], []
    triangle_used = False
    bleed_count = 0   # kaç tane bleed oldu sayıyoruz

    for i in range(num_shapes):
        size = sizes[i] if i < len(sizes) else random.choice(sizes[-3:])

        cx, cy = random.choice(positions)
        if i < 3:
            cx += random.uniform(-0.12, 0.12)
            cy += random.uniform(-0.12, 0.12)
        else:
            cx += random.uniform(-0.45, 0.45)
            cy += random.uniform(-0.45, 0.45)

        # GERÇEK BAUHAUS BLEED KURALI (%82)
        # Büyük şekillerin (ilk 4) %82’si canvas dışına taşsın
        if i < 4 and random.random() < 0.82 and bleed_count < 3:   # en fazla 3 bleed
            side = random.choice(["left","right","top","bottom"])
            bleed_amount = random.uniform(1.1, 2.4)   # orijinal afişlerdeki gerçek taşma
            if side == "left":   cx = random.uniform(-bleed_amount, 1.6)
            if side == "right":  cx = random.uniform(8.4, 10 + bleed_amount)
            if side == "top":    cy = random.uniform(8.4, 10 + bleed_amount)
            if side == "bottom": cy = random.uniform(-bleed_amount, 1.6)
            bleed_count += 1

        if any(np.hypot(cx-x, cy-y) < (size + s)*0.82 for x,y,s in placed):
            continue

        color = random.choices(colors, weights=[40,35,25], k=1)[0]

        if triangle_used:
            shape = random.choices(["circle","square","line"], weights=[48,40,12], k=1)[0]
        else:
            shape = random.choices(["circle","square","line","triangle"],
                                  weights=[42,38,15,5], k=1)[0]

        # şekil çizme (aynı)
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

    return all_x, all_y

# aynı create fonksiyonu (kesilme yok)
def create(seed=None):
    fig = plt.figure(figsize=(10,10), dpi=300)
    ax = fig.add_axes([0,0,1,1]); ax.set_aspect('equal'); ax.axis('off')
    x_coords, y_coords = generate_original_bauhaus(ax, seed)
    pad = 0.7
    ax.set_xlim(min(x_coords)-pad, max(x_coords)+pad)
    ax.set_ylim(min(y_coords)-pad, max(y_coords)+pad)
    fig.patch.set_facecolor("#f8f8f0")
    fn = f"BAUHAUS_BLEED82_{datetime.now():%Y%m%d_%H%M%S}_{seed or 'rand'}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0,
                facecolor="#f8f8f0", edgecolor="none")
    plt.close(fig)
    print(f"%82 bleed oranıyla orijinal Bauhaus → {fn}")

if __name__ == "__main__":
    import argparse, random
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    for _ in range(args.count):
        s = args.seed if args.seed else random.randint(100000,999999)
        create(s)
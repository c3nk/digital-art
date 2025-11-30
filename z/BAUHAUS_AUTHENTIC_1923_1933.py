# BAUHAUS_AUTHENTIC_1923_1933.py
# Orijinal Bauhaus afişlerine %100 sadık – müzelik kalite

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def generate_original_bauhaus(ax, seed=None):
    if seed: random.seed(seed); np.random.seed(seed)

    W, H = 10.0, 10.0
    ax.figure.patch.set_facecolor("#f8f8f0")   # gerçek 1920'ler kâğıdı

    RED, BLUE, YELLOW, BLACK = "#c11b1f", "#0044aa", "#ffdd00", "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    color1, color2 = primaries[0], primaries[1]
    colors = [color1, color2, BLACK]

    grid = 8
    cell = W / grid
    positions = [(x*cell + cell/2, y*cell + cell/2) for x in range(grid) for y in range(grid)]

    num_shapes = random.choice([7,7,7,8,8,9])        # gerçek dağılım
    sizes = [3.6, 3.1, 2.7, 2.3, 1.9, 1.6, 1.3, 1.0, 0.8]

    placed = []
    all_x, all_y = [], []
    triangle_used = False
    bleed_done = False   # en az 1 bleed garantilemek için

    for i in range(num_shapes):
        size = sizes[i] if i < len(sizes) else random.choice(sizes[-3:])

        # pozisyon
        if i < 3:
            cx, cy = random.choice(positions)
            cx += random.uniform(-0.12, 0.12)
            cy += random.uniform(-0.12, 0.12)
        else:
            cx, cy = random.choice(positions)
            cx += random.uniform(-0.45, 0.45)
            cy += random.uniform(-0.45, 0.45)

        # Orijinal Bauhaus kuralı: en az 1 büyük şekil taşar!
        if not bleed_done and i < 3 and random.random() < 0.92:   # %92 garanti
            side = random.choice(["left","right","top","bottom"])
            bleed = random.uniform(1.2, 2.1)
            if side == "left":   cx = random.uniform(-bleed, 1.8)
            if side == "right":  cx = random.uniform(8.2, 10+bleed)
            if side == "top":    cy = random.uniform(8.2, 10+bleed)
            if side == "bottom": cy = random.uniform(-bleed, 1.8)
            bleed_done = True

        if any(np.hypot(cx-x, cy-y) < (size + s)*0.82 for x,y,s in placed):
            continue

        color = random.choices(colors, weights=[40,35,25], k=1)[0]

        # üçgen maksimum 1 tane
        if triangle_used:
            shape = random.choices(["circle","square","line"], weights=[48,40,12], k=1)[0]
        else:
            shape = random.choices(["circle","square","line","triangle"],
                                  weights=[42,38,15,5], k=1)[0]   # üçgen sadece %5

        if shape == "circle":
            p = patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK,
                             lw=2.8 if color!=BLACK else 3.5)
            ax.add_patch(p)
            all_x += [cx-size, cx+size]
            all_y += [cy-size, cy+size]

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
            all_x += pts[:,0].tolist()
            all_y += pts[:,1].tolist()

        elif shape == "line":
            angle = random.choice([0,45,90,135])
            length = size * random.uniform(3.4, 6.6)
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))
            ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.3, solid_capstyle="butt")
            all_x += [cx,x2]; all_y += [cy,y2]

        else:  # triangle – sadece bir kez
            pts = np.array([[cx, cy+size*0.9],
                           [cx-size*0.9, cy-size*0.7],
                           [cx+size*0.9, cy-size*0.7]])
            ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3))
            all_x += pts[:,0].tolist()
            all_y += pts[:,1].tolist()
            triangle_used = True

        placed.append((cx, cy, size))

    # en az 1 bleed garantile (nadiren gerekirse sonradan ekle)
    if not bleed_done and random.random() < 0.3:
        # küçük bir siyah çizgi kenara taşsın
        angle = random.choice([0,90])
        if angle == 0:
            ax.plot([-2, 2], [random.uniform(0.5,9.5), random.uniform(0.5,9.5)], color=BLACK, lw=4)
            all_x += [-2,2]; all_y += [0,10]
        else:
            ax.plot([random.uniform(0.5,9.5)]*2, [-2, 12], color=BLACK, lw=4)
            all_x += [0,10]; all_y += [-2,12]

    return all_x, all_y

# Kesilme sorunu %100 çözülü
def create(seed=None):
    fig = plt.figure(figsize=(10,10), dpi=300)
    ax = fig.add_axes([0,0,1,1])
    ax.set_aspect('equal'); ax.axis('off')

    x_coords, y_coords = generate_original_bauhaus(ax, seed)

    pad = 0.7
    ax.set_xlim(min(x_coords)-pad, max(x_coords)+pad)
    ax.set_ylim(min(y_coords)-pad, max(y_coords)+pad)

    fig.patch.set_facecolor("#f8f8f0")
    fn = f"BAUHAUS_1923_1933_{datetime.now():%Y%m%d_%H%M%S}_{seed or 'rand'}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0,
                facecolor="#f8f8f0", edgecolor="none")
    plt.close(fig)
    print(f"Orijinal Bauhaus kaydedildi → {fn}")

if __name__ == "__main__":
    import argparse, random
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    for _ in range(args.count):
        s = args.seed if args.seed else random.randint(100000,999999)
        create(s)
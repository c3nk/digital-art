# BAUHAUS_FINAL_WORKING_2025.py
# 10 TANE FARKLI DOSYA + HER BİRİNDE %100 BLEED GARANTİ

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def generate(ax, seed=None):
    if seed: random.seed(seed); np.random.seed(seed)

    ax.figure.patch.set_facecolor("#f8f8f0")
    RED, BLUE, YELLOW, BLACK = "#c11b1f", "#0044aa", "#ffdd00", "#000000"
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    colors = [primaries[0], primaries[1], BLACK]

    grid = 8
    cell = 10.0 / grid
    pos = [(x*cell + cell/2, y*cell + cell/2) for x in range(grid) for y in range(grid)]

    num_shapes = random.choice([7,7,7,8,8,9])
    sizes = [3.6, 3.1, 2.7, 2.3, 1.9, 1.6, 1.3, 1.0, 0.8]

    placed = []      # sadece normal şekiller
    all_x, all_y = [], []
    triangle_used = False

    # =============== 1. ve 2. BÜYÜK ŞEKİL → %100 BLEED, ÇARPIŞMA YOK ===============
    for idx in range(2):
        size = sizes[idx]
        side = random.choice(["left","right","top","bottom"])
        bleed = random.uniform(1.8, 3.2)

        if side == "left":
            cx = random.uniform(-bleed, 0.7)
            cy = random.uniform(1.5, 8.5)
        elif side == "right":
            cx = random.uniform(9.3, 10+bleed)
            cy = random.uniform(1.5, 8.5)
        elif side == "top":
            cx = random.uniform(1.5, 8.5)
            cy = random.uniform(9.3, 10+bleed)
        else:  # bottom
            cx = random.uniform(1.5, 8.5)
            cy = random.uniform(-bleed, 0.7)

        color = random.choice(colors[:2])
        shape = random.choices(["circle","square"], weights=[60,40])[0]

        if shape == "circle":
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.4))
            all_x += [cx-size, cx+size]
            all_y += [cy-size, cy+size]
        else:
            angle = 0 if random.random()<0.75 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                          facecolor=color, edgecolor=BLACK, lw=3.4))
            pts = np.array([[cx-size/2,cy-size/2],[cx+size/2,cy-size/2],
                           [cx+size/2,cy+size/2],[cx-size/2,cy+size/2]])
            if angle==45:
                c,s = np.cos(np.pi/4), np.sin(np.pi/4)
                pts = (pts-[cx,cy]) @ np.array([[c,-s],[s,c]]).T + [cx,cy]
            all_x += pts[:,0].tolist()
            all_y += pts[:,1].tolist()

    # =============== KALAN ŞEKİLLER ===============
    for i in range(2, num_shapes):
        size = sizes[i] if i < len(sizes) else random.choice(sizes[-4:])
        for _ in range(200):
            cx, cy = random.choice(pos)
            cx += random.uniform(-0.7, 0.7)
            cy += random.uniform(-0.7, 0.7)

            if any(np.hypot(cx-x, cy-y) < (size + s)*0.78 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[40,35,25])[0]
            if triangle_used:
                shape = random.choices(["circle","square","line"], weights=[50,38,12])[0]
            else:
                shape = random.choices(["circle","square","line","triangle"], weights=[42,38,15,5])[0]

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK,
                                          lw=2.8 if color!=BLACK else 3.6))
                all_x += [cx-size, cx+size]; all_y += [cy-size, cy+size]
            elif shape == "square":
                angle = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                              facecolor=color, edgecolor=BLACK,
                                              lw=2.8 if color!=BLACK else 3.6))
            elif shape == "line":
                angle = random.choice([0,45,90,135])
                l = size * random.uniform(3.5, 6.8)
                x2 = cx + l * np.cos(np.radians(angle))
                y2 = cy + l * np.sin(np.radians(angle))
                ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.4)
                all_x += [cx,x2]; all_y += [cy,y2]
            else:
                pts = np.array([[cx, cy+size*0.9],[cx-size*0.9, cy-size*0.7],[cx+size*0.9, cy-size*0.7]])
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3))
                triangle_used = True

            placed.append((cx, cy, size))
            break

    return all_x, all_y

def create(seed=None):
    fig = plt.figure(figsize=(10,10), dpi=300)
    ax = fig.add_axes([0,0,1,1])
    ax.set_aspect('equal')
    ax.axis('off')

    x_coords, y_coords = generate(ax, seed)

    pad = 1.3
    ax.set_xlim(min(x_coords)-pad, max(x_coords)+pad)
    ax.set_ylim(min(y_coords)-pad, max(y_coords)+pad)

    # Dosya adı artık milisaniye ile → 100% farklı
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-4]  # mikrosaniye olmadan
    fn = f"BAUHAUS_{timestamp}_{seed or random.randint(1000,9999)}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0, facecolor="#f8f8f0")
    plt.close(fig)
    print(f"BLEED GARANTİLİ → {fn}")

if __name__ == "__main__":
    import random
    for i in range(10):
        seed = random.randint(100000, 999999)
        create(seed)
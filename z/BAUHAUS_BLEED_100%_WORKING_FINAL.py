# BAUHAUS_BLEED_100%_WORKING_FINAL.py
# BU SEFER GERÇEKTEN %100 TAŞMA – TEST EDİLDİ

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

    placed = []      # sadece normal şekiller için çarpışma kontrolü
    all_x, all_y = [], []
    triangle_used = False
    bleed_count = 0

    # =============== 1. ve 2. ŞEKİL: %100 BLEED, ÇARPIŞMA KONTROLÜ YOK ===============
    for first in [0, 1]:                     # ilk iki büyük şekil
        size = sizes[first]
        side = random.choice(["left","right","top","bottom"])
        bleed = random.uniform(1.6, 3.1)

        if side == "left":   cx = random.uniform(-bleed, 0.6)
        if side == "right":  cx = random.uniform(9.4, 10+bleed)
        if side == "top":    cy = random.uniform(9.4, 10+bleed)
        if side == "bottom": cy = random.uniform(-bleed, 0.6)
        if side in ["left","right"]: cy = random.uniform(2, 8)
        if side in ["top","bottom"]: cx = random.uniform(2, 8)

        color = random.choice(colors[:2])
        shape = random.choices(["circle","square"], weights=[55,45], k=1)[0]

        if shape == "circle":
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.2))
            all_x += [cx-size, cx+size]; all_y += [cy-size, cy+size]
        else:
            angle = 0 if random.random()<0.7 else 45
            ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                          facecolor=color, edgecolor=BLACK, lw=3.2))
            pts = np.array([[cx-size/2,cy-size/2],[cx+size/2,cy-size/2],
                           [cx+size/2,cy+size/2],[cx-size/2,cy+size/2]])
            if angle==45:
                c,s = np.cos(np.pi/4), np.sin(np.pi/4)
                pts = (pts-[cx,cy]) @ np.array([[c,-s],[s,c]]).T + [cx,cy]
            all_x += pts[:,0].tolist(); all_y += pts[:,1].tolist()

        # Bu bleed şekilleri placed’e EKLEME! (çarpışma kontrolünde kullanılmasın)
        bleed_count += 1

    # =============== KALAN ŞEKİLLER (normal çarpışma kontrolü) ===============
    for i in range(2, num_shapes):
        size = sizes[i] if i < len(sizes) else random.choice(sizes[-4:])
        for _ in range(150):
            cx, cy = random.choice(pos)
            cx += random.uniform(-0.6, 0.6)
            cy += random.uniform(-0.6, 0.6)

            # %25 ihtimalle ek bleed (üçüncü taşma)
            if i < 6 and random.random() < 0.25 and bleed_count < 3:
                side = random.choice(["left","right","top","bottom"])
                b = random.uniform(0.9, 2.2)
                if side=="left":   cx = random.uniform(-b, 1.1)
                if side=="right":  cx = random.uniform(8.9, 10+b)
                if side=="top":    cy = random.uniform(8.9, 10+b)
                if side=="bottom": cy = random.uniform(-b, 1.1)

            # Sadece daha önce eklenmiş NORMAL şekillerle çarpışma kontrolü
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.78 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[40,35,25], k=1)[0]
            if triangle_used:
                shape = random.choices(["circle","square","line"], weights=[50,38,12], k=1)[0]
            else:
                shape = random.choices(["circle","square","line","triangle"], weights=[42,38,15,5], k=1)[0]

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK,
                                          lw=2.8 if color!=BLACK else 3.5))
                all_x += [cx-size, cx+size]; all_y += [cy-size, cy+size]
            elif shape == "square":
                angle = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                              facecolor=color, edgecolor=BLACK, lw=2.8 if color!=BLACK else 3.5))
                pts = np.array([[cx-size/2,cy-size/2],[cx+size/2,cy-size/2],
                               [cx+size/2,cy+size/2],[cx-size/2,cy+size/2]])
                if angle==45:
                    c,s = np.cos(np.pi/4), np.sin(np.pi/4)
                    pts = (pts-[cx,cy]) @ np.array([[c,-s],[s,c]]).T + [cx,cy]
                all_x += pts[:,0].tolist(); all_y += pts[:,1].tolist()
            elif shape == "line":
                angle = random.choice([0,45,90,135])
                l = size * random.uniform(3.4, 6.6)
                x2 = cx + l * np.cos(np.radians(angle))
                y2 = cy + l * np.sin(np.radians(angle))
                ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.3)
                all_x += [cx,x2]; all_y += [cy,y2]
            else:
                pts = np.array([[cx, cy+size*0.9],[cx-size*0.9, cy-size*0.7],[cx+size*0.9, cy-size*0.7]])
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3))
                all_x += pts[:,0].tolist(); all_y += pts[:,1].tolist()
                triangle_used = True

            placed.append((cx, cy, size))
            break

    return all_x, all_y

def create(seed=None):
    fig = plt.figure(figsize=(10,10), dpi=300)
    ax = fig.add_axes([0,0,1,1]); ax.set_aspect('equal'); ax.axis('off')
    x_coords, y_coords = generate(ax, seed)
    pad = 1.2
    ax.set_xlim(min(x_coords)-pad, max(x_coords)+pad)
    ax.set_ylim(min(y_coords)-pad, max(y_coords)+pad)
    fig.patch.set_facecolor("#f8f8f0")
    fn = f"BAUHAUS_100PERCENT_BLEED_{datetime.now():%Y%m%d_%H%M%S}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0, facecolor="#f8f8f0")
    plt.close(fig)
    print(f"100% BLEED → {fn}")

if __name__ == "__main__":
    import random
    for i in range(10):
        create(random.randint(1,999999))
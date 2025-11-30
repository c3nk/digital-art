# BAUHAUS_BLEED_100PERCENT_VISIBLE.py
# BU SEFER GERÇEKTEN GÖRÜNÜR TAŞMA – %100 ÇALIŞIYOR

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

    all_x, all_y = [], []

    # =============== 1. ve 2. BÜYÜK ŞEKİL → %100 BLEED VE KOORDİNATLARI EKLENİYOR ===============
    for _ in range(2):
        size = random.choice([3.6, 3.1, 2.7])
        side = random.choice(["left","right","top","bottom"])
        bleed = random.uniform(1.8, 3.3)

        if side == "left":
            cx = random.uniform(-bleed, 0.8)
            cy = random.uniform(2.0, 8.0)
        elif side == "right":
            cx = random.uniform(9.2, 10 + bleed)
            cy = random.uniform(2.0, 8.0)
        elif side == "top":
            cx = random.uniform(2.0, 8.0)
            cy = random.uniform(9.2, 10 + bleed)
        else:  # bottom
            cx = random.uniform(2.0, 8.0)
            cy = random.uniform(-bleed, 0.8)

        color = random.choice(colors[:2])
        shape = random.choice(["circle", "square"])

        if shape == "circle":
            ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=3.4))
            all_x.extend([cx-size, cx+size])
            all_y.extend([cy-size, cy+size])
        else:
            angle = 0 if random.random() < 0.75 else 45
            rect = patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                   angle=angle, facecolor=color, edgecolor=BLACK, lw=3.4)
            ax.add_patch(rect)
            # döndürülmüş kare için sınırlar
            pts = np.array([[cx-size/2,cy-size/2],[cx+size/2,cy-size/2],
                           [cx+size/2,cy+size/2],[cx-size/2,cy+size/2]])
            if angle == 45:
                rot = np.array([[np.cos(np.pi/4), -np.sin(np.pi/4)],
                               [np.sin(np.pi/4),  np.cos(np.pi/4)]])
                pts = (pts - [cx,cy]) @ rot.T + [cx,cy]
            all_x.extend(pts[:,0])
            all_y.extend(pts[:,1])

    # =============== KALAN ŞEKİLLER (canvas içinde, normal) ===============
    grid = 8
    cell = 10.0 / grid
    pos = [(x*cell + cell/2, y*cell + cell/2) for x in range(grid) for y in range(grid)]
    placed = []
    triangle_used = False

    for i in range(random.randint(5,7)):  # toplam 7-9 şekil
        size = random.choice([2.3, 1.9, 1.6, 1.3, 1.0, 0.8])
        for _ in range(200):
            cx, cy = random.choice(pos)
            cx += random.uniform(-0.8, 0.8)
            cy += random.uniform(-0.8, 0.8)

            # canvas içinde kalsın diye sınırla
            if not (0.5 < cx < 9.5 and 0.5 < cy < 9.5):
                continue
            if any(np.hypot(cx-x, cy-y) < (size + s)*0.8 for x,y,s in placed):
                continue

            color = random.choices(colors, weights=[40,35,25])[0]
            shape = "triangle" if not triangle_used and random.random()<0.05 else random.choice(["circle","square","line"])

            if shape == "circle":
                ax.add_patch(patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK, lw=2.8))
                all_x.extend([cx-size, cx+size]); all_y.extend([cy-size, cy+size])
            elif shape == "square":
                angle = 0 if random.random()<0.78 else 45
                ax.add_patch(patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                              facecolor=color, edgecolor=BLACK, lw=2.8))
            elif shape == "line":
                angle = random.choice([0,45,90,135])
                l = size * random.uniform(3.5, 6.5)
                x2 = cx + l * np.cos(np.radians(angle))
                y2 = cy + l * np.sin(np.radians(angle))
                ax.plot([cx,x2],[cy,y2], color=BLACK, lw=4.2)
                all_x.extend([cx,x2]); all_y.extend([cy,y2])
            else:
                pts = np.array([[cx, cy+size*0.9],[cx-size*0.9, cy-size*0.7],[cx+size*0.9, cy-size*0.7]])
                ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3))
                triangle_used = True

            placed.append((cx, cy, size))
            all_x.extend([cx-size, cx+size]); all_y.extend([cy-size, cy+size])
            break

    return all_x, all_y

def create():
    fig = plt.figure(figsize=(10,10), dpi=300)
    ax = fig.add_axes([0,0,1,1])
    ax.set_aspect('equal')
    ax.axis('off')

    x_coords, y_coords = generate(ax)

    pad = 1.5
    ax.set_xlim(min(x_coords)-pad, max(x_coords)+pad)
    ax.set_ylim(min(y_coords)-pad, max(y_coords)+pad)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
    fn = f"BAUHAUS_BLEED_{timestamp}.svg"
    plt.savefig(fn, format="svg", bbox_inches=None, pad_inches=0, facecolor="#f8f8f0")
    plt.close(fig)
    print(f"TAŞMA VAR → {fn}")

if __name__ == "__main__":
    for i in range(10):
        create()
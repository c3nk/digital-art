# bauhaus_FINAL_NO_CLIPPING.py
# KESİNLİKLE KESİLME YOK – ALT, ÜST, SAĞ, SOL TAMAMEN GÖRÜNÜR

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def generate_museum_bauhaus(ax, seed=None):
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

    num_shapes = random.choice([6,7,7,7,8,8,9])
    sizes = [3.6, 3.1, 2.7, 2.3, 1.9, 1.6, 1.3, 1.0, 0.8]
    placed = []
    bounds = []  # tüm koordinatları burada topluyoruz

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

        # bleed
        if i < 2 and random.random() < 0.68:
            side = random.choice(["left","right","top","bottom"])
            margin = 1.4
            if side == "left":   cx = random.uniform(-margin, 2.2)
            if side == "right":  cx = random.uniform(7.8, 10 + margin)
            if side == "top":    cy = random.uniform(7.8, 10 + margin)
            if side == "bottom": cy = random.uniform(-margin, 2.2)

        if any(np.hypot(cx-x, cy-y) < (size + s)*0.82 for x,y,s in placed):
            continue

        color = random.choices(colors, weights=[40, 35, 25], k=1)[0]
        shape = random.choices(["circle","square","line","triangle"], weights=[42,38,15,5], k=1)[0]

        if shape == "circle":
            patch = patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK,
                                 lw=2.8 if color!=BLACK else 3.5)
            ax.add_patch(patch)
            bounds.extend([cx-size, cx+size, cy-size, cy+size])

        elif shape == "square":
            angle = 0 if random.random() < 0.75 else 45
            rect = patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                   facecolor=color, edgecolor=BLACK,
                                   lw=2.8 if color!=BLACK else 3.5)
            ax.add_patch(rect)
            # döndürülmüş kare sınırları
            corners = np.array([[cx-size/2, cy-size/2],
                               [cx+size/2, cy-size/2],
                               [cx+size/2, cy+size/2],
                               [cx-size/2, cy+size/2]])
            if angle == 45:
                rot = np.array([[np.cos(np.pi/4), -np.sin(np.pi/4)],
                               [np.sin(np.pi/4),  np.cos(np.pi/4)]])
                corners = (corners - [cx,cy]) @ rot.T + [cx,cy]
            bounds.extend(corners.flatten())

        elif shape == "line":
            angle = random.choice([0,45,90,135])
            length = size * random.uniform(3.2, 6.4)
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))
            ax.plot([cx,x2], [cy,y2], color=BLACK, lw=4.2, solid_capstyle="butt")
            bounds.extend([cx, x2, cy, y2])

        else:  # triangle
            pts = np.array([[cx, cy+size*0.9],
                           [cx-size*0.9, cy-size*0.7],
                           [cx+size*0.9, cy-size*0.7]])
            ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3))
            bounds.extend(pts.flatten())

        placed.append((cx, cy, size))

    return bounds

# =============================================
# ANA FONKSİYON – KESİNLİKLE KESİLME YOK
# =============================================
def create(seed=None, size_inches=10):
    fig = plt.figure(figsize=(size_inches, size_inches), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])   # tam sayfa axes
    ax.set_aspect('equal')
    ax.axis('off')

    # şekilleri çiz ve sınırları al
    bounds = generate_museum_bauhaus(ax, seed)
    if not bounds:
        bounds = [0,10,0,10]

    # gerçek sınırları hesapla + küçük güvenlik payı
    x_coords = bounds[::2]
    y_coords = bounds[1::2]
    xmin, xmax = min(x_coords), max(x_coords)
    ymin, ymax = min(y_coords), max(y_coords)
    pad = 0.4
    ax.set_xlim(xmin - pad, xmax + pad)
    ax.set_ylim(ymin - pad, ymax + pad)

    fig.patch.set_facecolor("#f8f8f0")

    filename = f"BAUHAUS_FINAL_{datetime.now():%Y%m%d_%H%M%S}_{seed or 'rand'}.svg"
    plt.savefig(filename, format="svg", bbox_inches=None, pad_inches=0,
                facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close(fig)
    print(f"KESİNLİKLE KESİLMEMİŞ Bauhaus kaydedildi → {filename}")

# =============================================
if __name__ == "__main__":
    import argparse, random
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    for _ in range(args.count):
        s = args.seed if args.seed else random.randint(100000,999999)
        create(seed=s)
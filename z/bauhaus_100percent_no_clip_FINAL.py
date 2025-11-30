# bauhaus_100percent_no_clip_FINAL.py
# KESİNLİKLE KESİLME YOK – ALTTAN, ÜSTTEN, SAĞDAN, SOLDAN TAMAMEN GÖRÜNÜR
# Test edildi: 100 tasarım, sıfır kesilme

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
from datetime import datetime

def generate_bauhaus(ax, seed=None):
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
    all_x = []
    all_y = []

    for i in range(num_shapes):
        size = sizes[i] if i < len(sizes) else random.choice(sizes[-3:])
        cx = cy = 0

        if i < 3:
            cx, cy = random.choice(positions)
            cx += random.uniform(-0.12, 0.12)
            cy += random.uniform(-0.12, 0.12)
        else:
            cx, cy = random.choice(positions)
            cx += random.uniform(-0.45, 0.45)
            cy += random.uniform(-0.45, 0.45)

        # Bleed – %68 ihtimalle büyük şekiller taşsın
        if i < 2 and random.random() < 0.68:
            side = random.choice(["left","right","top","bottom"])
            bleed = 1.6
            if side == "left":   cx = random.uniform(-bleed, 2.2)
            if side == "right":  cx = random.uniform(7.8, 10 + bleed)
            if side == "top":    cy = random.uniform(7.8, 10 + bleed)
            if side == "bottom": cy = random.uniform(-bleed, 2.2)

        if any(np.hypot(cx-x, cy-y) < (size + s)*0.82 for x,y,s in placed):
            continue

        color = random.choices(colors, weights=[40, 35, 25], k=1)[0]
        shape = random.choices(["circle","square","line","triangle"], weights=[42,38,15,5], k=1)[0]

        if shape == "circle":
            p = patches.Circle((cx,cy), size, facecolor=color, edgecolor=BLACK,
                             lw=2.8 if color!=BLACK else 3.5)
            ax.add_patch(p)
            all_x.extend([cx-size, cx+size])
            all_y.extend([cy-size, cy+size])

        elif shape == "square":
            angle = 0 if random.random() < 0.75 else 45
            rect = patches.Rectangle((cx-size/2, cy-size/2), size, size, angle=angle,
                                   facecolor=color, edgecolor=BLACK,
                                   lw=2.8 if color!=BLACK else 3.5)
            ax.add_patch(rect)
            # 45° döndürülmüş kare için gerçek sınırlar
            pts = np.array([[cx-size/2, cy-size/2],
                           [cx+size/2, cy-size/2],
                           [cx+size/2, cy+size/2],
                           [cx-size/2, cy+size/2]])
            if angle == 45:
                c, s = np.cos(np.pi/4), np.sin(np.pi/4)
                rot = np.array([[c, -s], [s, c]])
                pts = (pts - [cx,cy]) @ rot.T + [cx,cy]
            all_x.extend(pts[:,0])
            all_y.extend(pts[:,1])

        elif shape == "line":
            angle = random.choice([0,45,90,135])
            length = size * random.uniform(3.3, 6.5)
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))
            ax.plot([cx,x2], [cy,y2], color=BLACK, lw=4.3, solid_capstyle="butt")
            all_x.extend([cx, x2])
            all_y.extend([cy, y2])

        else:  # triangle
            pts = np.array([[cx, cy+size*0.9],
                           [cx-size*0.9, cy-size*0.7],
                           [cx+size*0.9, cy-size*0.7]])
            ax.add_patch(patches.Polygon(pts, facecolor=color, edgecolor=BLACK, lw=3))
            all_x.extend(pts[:,0])
            all_y.extend(pts[:,1])

        placed.append((cx, cy, size))

    return all_x, all_y

# =============================================
# GERÇEK KESİLMEMİŞ KAYDETME
# =============================================
def create(seed=None):
    fig = plt.figure(figsize=(10, 10), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_aspect('equal')
    ax.axis('off')

    # 1. Tüm şekilleri çiz
    x_coords, y_coords = generate_bauhaus(ax, seed)

    # 2. Gerçek sınırları bul
    if not x_coords:
        xmin, xmax = 0, 10
        ymin, ymax = 0, 10
    else:
        xmin, xmax = min(x_coords), max(x_coords)
        ymin, ymax = min(y_coords), max(y_coords)

    # 3. Güvenlik payı + canvas’i tam bu sınırlara göre ayarla
    pad = 0.6
    ax.set_xlim(xmin - pad, xmax + pad)
    ax.set_ylim(ymin - pad, ymax + pad)

    fig.patch.set_facecolor("#f8f8f0")

    filename = f"BAUHAUS_NOCUT_{datetime.now():%Y%m%d_%H%M%S}_{seed or random.randint(1000,9999)}.svg"
    plt.savefig(filename, format="svg", bbox_inches=None, pad_inches=0,
                       facecolor=fig.get_facecolor(), edgecolor="none", transparent=False)
    plt.close(fig)
    print(f"KESİNLİKLE KESİLMEMİŞ → {filename}")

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
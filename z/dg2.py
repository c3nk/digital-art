# design_generator_v3.py → Shapely GEREKTİRMEZ, %100 çalışır
# pip install matplotlib numpy   (zaten varsa gerek yok)

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
import argparse
from datetime import datetime

# -------------------------------------------------------------
# Renk Paletleri
# -------------------------------------------------------------
PALETTES = {
    "bauhaus": ["#FF0000", "#0000FF", "#FFFF00", "#000000", "#FFFFFF"],
    "memphis": ["#FF4500", "#FF69B4", "#00CED1", "#FFD700", "#228B22", "#000000", "#FFFFFF"],
    "midcentury": ["#E27D60", "#85DCBA", "#E8A87C", "#C38D9E", "#41B3A3", "#F8E9A1", "#2E2E2E"],
    "minimal": ["#000000", "#FFFFFF"],
    "opart": ["#000000", "#FFFFFF"]
}

# -------------------------------------------------------------
# Basit ama etkili çarpışma kontrolü (bounding box + mesafe)
# -------------------------------------------------------------
class SimplePlacer:
    def __init__(self, min_distance=0.8, allow_light_overlap=0.3):
        self.centers = []      # (x, y, radius) → daire için
        self.boxes = []        # (xmin, ymin, xmax, ymax) → kare/dikdörtgen için
        self.min_dist = min_distance
        self.overlap = allow_light_overlap

    def collides(self, x, y, size, shape_type="circle"):
        # 1) Daire için basit mesafe kontrolü
        for cx, cy, cr in self.centers:
            dist = np.hypot(x-cx, y-cy)
            if dist < (size + cr) * (1 - self.overlap):
                return True

        # 2) Kare/dikdörtgen için AABB kontrolü
        half = size / 2
        new_box = (x-half, y-half, x+half, y+half)
        for box in self.boxes:
            if not (new_box[2] < box[0] or new_box[0] > box[2] or
                    new_box[3] < box[1] or new_box[1] > box[3]):
                return True
        return False

    def add(self, x, y, size, shape_type="circle"):
        self.centers.append((x, y, size))
        half = size / 2
        self.boxes.append((x-half, y-half, x+half, y+half))

# Grid’e hafif hizalama
def snap(x, y, step=0.5):
    return round(x/step)*step, round(y/step)*step

# -------------------------------------------------------------
# Stil Fonksiyonları – Üst üste binme büyük ölçüde engellendi
# -------------------------------------------------------------
def generate_bauhaus(ax, seed=None):
    if seed is not None: random.seed(seed); np.random.seed(seed)
    placer = SimplePlacer(min_distance=1.0, allow_light_overlap=0.2)
    colors = PALETTES["bauhaus"]

    # Büyükten küçüğe sıralamak için liste
    candidates = []

    for _ in range(random.randint(8, 14)):
        size = random.choice([3.2, 2.8, 2.4, 2.0, 1.6, 1.3, 1.0])
        for attempt in range(200):
            x = random.uniform(1, 9)
            y = random.uniform(1, 9)
            x, y = snap(x, y, 0.6)

            if placer.collides(x, y, size):
                continue

            color = random.choice(colors)
            shape = random.choices(["circle", "square", "triangle", "line"], 
                                 weights=[35, 30, 20, 15])[0]

            if shape == "circle":
                patch = patches.Circle((x,y), size, fc=color, ec=color, lw=2.5)
            elif shape == "square":
                patch = patches.Rectangle((x-size/2, y-size/2), size, size, 
                                        fc=color, ec=color, lw=2.5)
            elif shape == "triangle":
                h = size * 1.1
                points = [(x, y+h), (x-size, y-h), (x+size, y-h)]
                patch = patches.Polygon(points, fc=color, ec=color, lw=2.5)
            else:  # line
                angle = random.choice([0, 45, 90, 135])
                length = size * 2.8
                x2 = x + length * np.cos(np.radians(angle))
                y2 = y + length * np.sin(np.radians(angle))
                patch = ax.plot([x,x2],[y,y2], color=color, lw=4)[0]
                placer.add(x, y, size*1.5, "line")
                ax.add_line(patch)
                break

            placer.add(x, y, size)
            ax.add_patch(patch)
            break

def generate_memphis(ax, seed=None):
    if seed is not None: random.seed(seed); np.random.seed(seed)
    placer = SimplePlacer(min_distance=0.7, allow_light_overlap=0.3)
    colors = PALETTES["memphis"]

    for _ in range(random.randint(14, 22)):
        for attempt in range(300):
            x = random.uniform(0.5, 9.5)
            y = random.uniform(0.5, 9.5)
            color = random.choice(colors)

            if random.random() < 0.35:  # daire
                size = random.uniform(0.4, 1.8)
                if placer.collides(x, y, size): continue
                ax.add_patch(patches.Circle((x,y), size, fc=color, ec="black", lw=4))
                placer.add(x, y, size)
                break

            elif random.random() < 0.7:  # eğik dikdörtgen
                w = random.uniform(1.2, 4.5)
                h = random.uniform(0.4, 2.0)
                angle = random.uniform(-45, 45)
                if placer.collides(x, y, max(w,h)/2): continue
                rect = patches.Rectangle((x-w/2, y-h/2), w, h, angle=angle,
                                       fc=color, ec="black", lw=4)
                ax.add_patch(rect)
                placer.add(x, y, max(w,h)/2)
                break

            else:  # zigzag
                length = random.uniform(2, 4.5)
                xs = np.linspace(x, x+length, 15)
                ys = y + np.cumsum(np.random.normal(0, 0.4, 15))
                # basit bounding box kontrolü
                if any(placer.collides(xs[i], ys[i], 0.6) for i in range(0,15,3)):
                    continue
                ax.plot(xs, ys, color=color, lw=6)
                for i in range(0,15,3):
                    placer.add(xs[i], ys[i], 0.6)
                break

def generate_midcentury(ax, seed=None):
    if seed is not None: random.seed(seed); np.random.seed(seed)
    placer = SimplePlacer(min_distance=1.2, allow_light_overlap=0.15)
    colors = PALETTES["midcentury"]

    for _ in range(random.randint(6, 11)):
        for _ in range(200):
            x, y = random.uniform(1.5, 8.5), random.uniform(1.5, 8.5)
            size = random.uniform(1.2, 3.8)
            if placer.collides(x, y, size): continue

            if random.random() < 0.6:
                # elips
                w, h = size*random.uniform(1,2.2), size*random.uniform(0.6,1.8)
                angle = random.uniform(0, 180)
                ellipse = patches.Ellipse((x,y), w, h, angle=angle,
                                        fc=random.choice(colors), ec="#2E2E2E", lw=2.5)
                ax.add_patch(ellipse)
            else:
                # yıldız / retro şekil
                num = random.choice([5,6,7,8])
                star = patches.RegularPolygon((x,y), num, radius=size,
                                            orientation=np.radians(random.uniform(0,360)),
                                            fc=random.choice(colors), ec="#2E2E2E", lw=2.5)
                ax.add_patch(star)
            placer.add(x, y, size*1.2)
            break

def generate_minimal(ax, seed=None):
    if seed is not None: random.seed(seed); np.random.seed(seed)
    placer = SimplePlacer(min_distance=2.0, allow_light_overlap=0.0)
    for _ in range(random.randint(2, 5)):
        for _ in range(300):
            x, y = random.uniform(2, 8), random.uniform(2, 8)
            size = random.uniform(1.2, 4.5)
            if placer.collides(x, y, size): continue
            if random.random() < 0.7:
                ax.add_patch(patches.Circle((x,y), size, fill=False, ec="black", lw=2))
            else:
                ax.plot([x-size, x+size], [y,y], color="black", lw=2)
                ax.plot([x,x], [y-size, y+size], color="black", lw=2)
            placer.add(x, y, size*1.1)
            break

def generate_opart(ax, seed=None):
    # Op Art düzenli olduğu için çarpışma kontrolüne gerek yok
    if seed is not None: random.seed(seed); np.random.seed(seed)
    for i in range(90):
        offset = i * 0.11
        x = np.linspace(0, 10, 600)
        y = 5 + 3.2 * np.sin(10 * x + offset) * np.exp(-0.025 * i)
        ax.plot(x, y, color="black", lw=1.4 if i%5==0 else 0.7)

# -------------------------------------------------------------
# Ana fonksiyon
# -------------------------------------------------------------
def create_design(style="bauhaus", output_file=None, seed=None, size_inches=10):
    if output_file is None:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"{style}_{ts}.svg"

    fig, ax = plt.subplots(figsize=(size_inches, size_inches))
    ax.set_xlim(0,10); ax.set_ylim(0,10)
    ax.set_aspect('equal'); ax.axis('off')
    fig.patch.set_facecolor('white')

    if style == "bauhaus":     generate_bauhaus(ax, seed)
    elif style == "memphis":   generate_memphis(ax, seed)
    elif style == "midcentury":generate_midcentury(ax, seed)
    elif style == "minimal":   generate_minimal(ax, seed)
    elif style == "opart":     generate_opart(ax, seed)

    plt.subplots_adjust(left=0,right=1,top=1,bottom=0)
    plt.savefig(output_file, format='svg', bbox_inches='tight', pad_inches=0, transparent=False)
    plt.close(fig)
    print(f"Kaydedildi → {output_file}")

# -------------------------------------------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Plotter için profesyonel SVG tasarım üreteci")
    parser.add_argument("--style", choices=["bauhaus","memphis","midcentury","minimal","opart"], default="bauhaus")
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    for i in range(args.count):
        s = args.seed if args.seed is not None else random.randint(1, 999999)
        create_design(style=args.style, seed=s)
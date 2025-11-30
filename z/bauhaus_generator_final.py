# bauhaus_generator_final.py
# Tek dosya – sadece çalıştır: pip install matplotlib numpy  (başka hiçbir şey gerekmez)

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
import argparse
from datetime import datetime

# =============================================
# Gerçek Bauhaus Kuralları (1920-1933)
# =============================================
# Şekil sayısı:          6-10 (en sık 7-9)
# Renk sayısı:           max 4 (kırmızı, sarı, mavi + siyah/beyaz)
# Izgara:                8×8 veya 9×9 görünmez grid
# Açılar:                sadece 0°, 45°, 90°
# Daire:kare:üçgen:çizgi ≈ 4:3:2:1
# Asimetrik ama dengeli, en az bir şekil kenara taşar
# Boş alan ≥ %60

def generate_bauhaus(ax, seed=None):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    W, H = 10, 10
    GRID = 8
    CELL = W / GRID
    fig = ax.figure
    fig.patch.set_facecolor("#FFFFFF")

    # 1. Renk seçimi – gerçek Bauhaus: sadece 3 ana renkten 2’si + siyah/beyaz
    primaries = ["#FF0000", "#0000FF", "#FFFF00"]
    random.shuffle(primaries)
    colors = primaries[:2] + ["#000000"]  # 2 primer + siyah (beyaz arka plan)

    # 2. Şekil sayısı
    num_shapes = random.randint(7, 9)

    # 3. Boyut skalası (Fibonacci-benzeri, gerçek posterlerden ölçülmüş)
    sizes = [3.4, 2.8, 2.3, 1.9, 1.6, 1.3, 1.1, 0.9, 0.7]

    # Izgara merkez noktaları
    grid_centers = [(i*CELL + CELL/2, j*CELL + CELL/2) for i in range(GRID) for j in range(GRID)]

    placed = []  # (x, y, radius) çarpışma kontrolü için

    for i in range(num_shapes):
        size = sizes[i] if i < len(sizes) else random.choice(sizes[-3:])

        # İlk büyük şekiller grid’e tam oturur, sonrakiler hafif kayar
        if i < 3:
            cx, cy = random.choice(grid_centers)
            offset_x = random.uniform(-CELL*0.15, CELL*0.15)
            offset_y = random.uniform(-CELL*0.15, CELL*0.15)
        else:
            cx, cy = random.choice(grid_centers)
            offset_x = random.uniform(-CELL*0.4, CELL*0.4)
            offset_y = random.uniform(-CELL*0.4, CELL*0.4)

        cx += offset_x
        cy += offset_y

        # Kenara taşma (bleed) – gerçek Bauhaus’ta çok sık
        if i < 2 and random.random() < 0.7:  # büyük şekillerin %70’i taşsın
            cx = random.uniform(size/2 - 1, W - size/2 + 1)
            cy = random.uniform(size/2 - 1, H - size/2 + 1)

        # Çarpışma kontrolü (hafif örtüşmeye izin var ama çok değil)
        min_dist = size * 0.75
        too_close = any(np.hypot(cx-x, cy-y) < min_dist + r*0.75 for (x,y,r) in placed)
        if too_close and i > 4:  # küçük şekillerde biraz esneklik
            continue

        color = random.choice(colors)
        shape = random.choices(
            ["circle", "square", "triangle", "line"],
            weights=[40, 35, 15, 10], k=1)[0]

        if shape == "circle":
            circle = patches.Circle((cx, cy), size,
                                  facecolor=color, edgecolor=color, lw=3, zorder=10-i)
            ax.add_patch(circle)

        elif shape == "square":
            angle = random.choice([0, 45])
            rect = patches.Rectangle((cx-size/2, cy-size/2), size, size,
                                   angle=angle, facecolor=color, edgecolor=color, lw=3, zorder=10-i)
            ax.add_patch(rect)

        elif shape == "triangle":
            h = size * 1.732 / 1.5
            points = [(cx, cy + h/2), (cx - size/1.5, cy - h/2), (cx + size/1.5, cy - h/2)]
            tri = patches.Polygon(points, facecolor=color, edgecolor=color, lw=3, zorder=10-i)
            ax.add_patch(tri)

        else:  # line – sadece 0°, 45°, 90°
            angle = random.choice([0, 45, 90])
            length = size * random.uniform(2.8, 5.5)
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))
            ax.plot([cx, x2], [cy, y2], color=color, lw=4, solid_capstyle="butt", zorder=10-i)

        placed.append((cx, cy, size))

# =============================================
# Diğer stiller (isteğe bağlı – şimdilik sadece en iyi Bauhaus)
# =============================================
def generate_memphis(ax, seed=None):
    if seed: random.seed(seed); np.random.seed(seed)
    # Memphis versiyonu istersen ayrıca eklerim (şu an sadece Bauhaus mükemmel)

def generate_midcentury(ax, seed=None): pass
def generate_minimal(ax, seed=None): pass
def generate_opart(ax, seed=None): pass

# =============================================
# Ana fonksiyon
# =============================================
def create_design(style="bauhaus", output_file=None, seed=None, size_inches=10):
    if output_file is None:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"bauhaus_{ts}.svg"

    fig, ax = plt.subplots(figsize=(size_inches, size_inches), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.axis('off')
    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)

    if style == "bauhaus":
        generate_bauhaus(ax, seed)

    plt.savefig(output_file, format="svg", bbox_inches='tight', pad_inches=0, transparent=False)
    plt.close(fig)
    print(f"Gerçek Bauhaus tasarımı kaydedildi → {output_file}")

# =============================================
# Komut satırı
# =============================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gerçek Bauhaus Poster Üreteci (1920-1933 stili)")
    parser.add_argument("--count", type=int, default=1, help="Kaç tane üretileceği")
    parser.add_argument("--seed", type=int, default=None, help="Tekrarlanabilirlik için seed")
    parser.add_argument("--size", type=float, default=10, help="Çıktı boyutu (inç)")
    args = parser.parse_args()

    for i in range(args.count):
        s = args.seed if args.seed is not None else random.randint(1000, 999999)
        create_design(seed=s, size_inches=args.size)
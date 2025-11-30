# design_generator.py
# Python 3.8+ | matplotlib + numpy gerektirir
# pip install matplotlib numpy

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
import argparse
from datetime import datetime

# -------------------------------------------------------------
# Renk Paletleri (gerçek tasarım hareketlerinden esinlenildi)
# -------------------------------------------------------------
PALETTES = {
    "bauhaus": ["#FF0000", "#0000FF", "#FFFF00", "#000000", "#FFFFFF"],
    "memphis": ["#FF4500", "#FF69B4", "#00CED1", "#FFD700", "#000000", "#FFFFFF"],
    "midcentury": ["#E27D60", "#85DCBA", "#E8A87C", "#C38D9E", "#41B3A3", "#F8E9A1", "#2E2E2E"],
    "minimal": ["#000000", "#FFFFFF"],
    "opart": ["#000000", "#FFFFFF"]
}

# -------------------------------------------------------------
# Stil Fonksiyonları
# -------------------------------------------------------------
def generate_bauhaus(ax, seed=None):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)
    
    colors = PALETTES["bauhaus"]
    for _ in range(random.randint(6, 14)):
        x = random.uniform(0.5, 9.5)
        y = random.uniform(0.5, 9.5)
        size = random.uniform(0.6, 3.2)
        color = random.choice(colors)
        shape = random.choice(["circle", "square", "triangle", "line"])

        if shape == "circle":
            circle = patches.Circle((x, y), size, facecolor=color, edgecolor=color, lw=2, alpha=0.9)
            ax.add_patch(circle)
        elif shape == "square":
            rect = patches.Rectangle((x-size/2, y-size/2), size, size,
                                   facecolor=color, edgecolor=color, lw=2)
            ax.add_patch(rect)
        elif shape == "triangle":
            points = np.array([[x, y+size], [x-size, y-size], [x+size, y-size]])
            tri = patches.Polygon(points, facecolor=color, edgecolor=color, lw=2)
            ax.add_patch(tri)
        elif shape == "line":
            angle = random.uniform(0, 360)
            length = random.uniform(1, 6)
            dx = length * np.cos(np.radians(angle))
            dy = length * np.sin(np.radians(angle))
            ax.plot([x, x+dx], [y, y+dy], color=color, lw=3)

def generate_memphis(ax, seed=None):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)
    
    colors = PALETTES["memphis"]
    for _ in range(random.randint(12, 22)):
        x = random.uniform(0, 10)
        y = random.uniform(0, 10)
        color = random.choice(colors)
        choice = random.random()

        if choice < 0.3:  # daire
            ax.add_patch(patches.Circle((x, y), random.uniform(0.3, 1.8), 
                                       facecolor=color, edgecolor="#000000", lw=3))
        elif choice < 0.5:  # eğik dikdörtgen
            w = random.uniform(0.8, 4)
            h = random.uniform(0.3, 2)
            angle = random.uniform(0, 90)
            rect = patches.Rectangle((x, y), w, h, angle=angle,
                                   facecolor=color, edgecolor="#000000", lw=4)
            ax.add_patch(rect)
        elif choice < 0.7:  # zigzag
            xs = np.linspace(x, x + random.uniform(1, 3), 15)
            ys = y + np.random.normal(0, 0.3, 15).cumsum()
            ax.plot(xs, ys, color=color, lw=5)
        else:  # noktalı desen
            for _ in range(random.randint(10, 30)):
                dx = random.gauss(0, 1.5)
                dy = random.gauss(0, 1.5)
                ax.plot(x+dx, y+dy, 'o', color=color, markersize=random.uniform(4, 12))

def generate_midcentury(ax, seed=None):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)
    
    colors = PALETTES["midcentury"]
    for _ in range(random.randint(5, 10)):
        x = random.uniform(1, 9)
        y = random.uniform(1, 9)
        color = random.choice(colors)

        if random.random() < 0.4:
            # organik yumuşak şekil (elips + dönüş)
            w = random.uniform(1, 4)
            h = random.uniform(0.8, 3.5)
            angle = random.uniform(0, 180)
            ellipse = patches.Ellipse((x, y), w, h, angle=angle,
                                    facecolor=color, edgecolor="#2E2E2E", lw=2, alpha=0.9)
            ax.add_patch(ellipse)
        else:
            # yıldız / retro patlama şekli
            points = 5 + random.randint(0, 3) * 2
            star = patches.RegularPolygon((x, y), points, radius=random.uniform(0.8, 2.5),
                                        orientation=np.radians(random.uniform(0, 360)),
                                        facecolor=color, edgecolor="#2E2E2E", lw=2)
            ax.add_patch(star)

def generate_minimal(ax, seed=None):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)
    
    # Çok az eleman, büyük boşluk
    for _ in range(random.randint(1, 4)):
        x = random.uniform(2, 8)
        y = random.uniform(2, 8)
        size = random.uniform(0.5, 4)
        if random.random() < 0.6:
            ax.add_patch(patches.Circle((x, y), size, fill=False, edgecolor="#000000", lw=2))
        else:
            ax.plot([x-size, x+size], [y, y], color="#000000", lw=2)
            ax.plot([x, x], [y-size, y+size], color="#000000", lw=2)

def generate_opart(ax, seed=None):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)
    
    # Klasik Op Art: dalgalı siyah-beyaz çizgiler
    for i in range(80):
        offset = i * 0.12
        phase = random.uniform(0, np.pi) if i % 10 == 0 else 0
        x = np.linspace(0, 10, 400)
        y = 0.5 + 0.4 * np.sin(12 * x + offset + phase) + (i % 2) * 0.3
        ax.plot(x, y, color="#000000", lw=1.5 if i % 3 == 0 else 0.8)

    # Ekstra illüzyon: merkezde dairesel dalga
    center_x, center_y = 5, 5
    for r in np.linspace(0.2, 4.8, 25):
        circle = patches.Circle((center_x, center_y), r, fill=False,
                               edgecolor="#000000", lw=2 if int(r*10) % 5 == 0 else 0.7)
        ax.add_patch(circle)

# -------------------------------------------------------------
# Ana Üretim Fonksiyonu
# -------------------------------------------------------------
def create_design(style="bauhaus", 
                  output_file=None, 
                  seed=None, 
                  size_inches=10,
                  dpi=300):
    
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"{style}_{timestamp}.svg"
    
    fig, ax = plt.subplots(figsize=(size_inches, size_inches), dpi=dpi)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor('white')

    # Stil yönlendirme
    if style == "bauhaus":
        generate_bauhaus(ax, seed)
    elif style == "memphis":
        generate_memphis(ax, seed)
    elif style == "midcentury":
        generate_midcentury(ax, seed)
    elif style == "minimal":
        generate_minimal(ax, seed)
    elif style == "opart":
        generate_opart(ax, seed)
    else:
        raise ValueError(f"Bilinmeyen stil: {style}")

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    plt.savefig(output_file, format='svg', bbox_inches='tight', pad_inches=0, transparent=False)
    plt.close(fig)
    print(f"Başarıyla kaydedildi: {output_file}")

# -------------------------------------------------------------
# Komut Satırı Kullanımı
# -------------------------------------------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Plotter için Bauhaus ve diğer stillerde SVG tasarım üreteci")
    parser.add_argument("--style", choices=["bauhaus","memphis","midcentury","minimal","opart"],
                        default="bauhaus", help="Tasarım stili")
    parser.add_argument("--count", type=int, default=1, help="Kaç tane tasarım üretileceği")
    parser.add_argument("--seed", type=int, default=None, help="Tekrarlanabilirlik için seed")
    parser.add_argument("--size", type=float, default=10, help="Çıktı boyutu (inç)")

    args = parser.parse_args()

    for i in range(args.count):
        current_seed = args.seed if args.seed is not None else random.randint(1, 999999)
        output_name = f"{args.style}_{i+1:03d}.svg" if args.count > 1 else f"{args.style}.svg"
        create_design(style=args.style,
                      output_file=output_name,
                      seed=current_seed,
                      size_inches=args.size)
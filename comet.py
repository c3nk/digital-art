import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
import argparse
import math
from datetime import datetime

# ============================================================
# BAUHAUS KURALLARI (REFERANS)
# ============================================================

# Renk paleti
RED   = "#c11b1f"   # Bauhaus kırmızısı
BLUE  = "#0044aa"   # Bauhaus mavisi
YELLOW = "#ffdd00"  # Bauhaus sarısı
BLACK  = "#1a1a1a"  # Koyu gri
WHITE  = "#f8f8f0"  # Krem arka plan

# Şekil sayısı ve oranları
NUM_SHAPES_RANGE = [10, 10, 11, 11, 12, 12, 12]  # 10–12
SHAPE_WEIGHTS    = [42, 38, 15, 5]               # circle, square, line, triangle

# Grid
GRID_SIZE = 8
CELL_SIZE = 10.0 / GRID_SIZE

# Boyut skalası (büyükten küçüğe, büyütülmüş)
SIZE_SCALE = [3.0, 2.7, 2.4, 2.1, 1.8, 1.5, 1.2, 1.0, 0.8]
MIN_SIZE   = 0.8  # çok küçükleri at

# Bleed kuralları
BLEED_PROBABILITY   = 0.82
MAX_BLEED_COUNT     = 3
BLEED_AMOUNT_RANGE  = (1.0, 2.0)

# Çakışma ve denge
COLLISION_THRESHOLD       = 0.5
BAUHAUS_BALANCE_TOLERANCE = 1.0  # ±1 birim

# Doluluk hedefi (canvas 10x10 kabul)
TARGET_FILL_MIN = 0.25   # %25
TARGET_FILL_MAX = 0.55   # %55

# A4 oranı (inch)
A4_WIDTH_INCH  = 8.27
A4_HEIGHT_INCH = 11.69
A4_DPI         = 150

# ============================================================
# DENGE HESAPLARI
# ============================================================

def calculate_visual_center(shapes):
    if not shapes:
        return 5.0, 5.0
    total_weight = 0.0
    wx = 0.0
    wy = 0.0
    for cx, cy, size in shapes:
        w = size * size
        total_weight += w
        wx += cx * w
        wy += cy * w
    return wx / total_weight, wy / total_weight


def calculate_balance_distance(visual_center, canvas_center=(5.0, 5.0)):
    cx, cy = visual_center
    x0, y0 = canvas_center
    return math.sqrt((cx - x0)**2 + (cy - y0)**2)


def check_asymmetric_balance(shapes):
    vc = calculate_visual_center(shapes)
    dist = calculate_balance_distance(vc)
    return dist <= BAUHAUS_BALANCE_TOLERANCE, dist, vc

# ============================================================
# KOMPOZİSYON ÜRETİCİ
# ============================================================

def generate_bauhaus(ax, seed=None):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    # Renk seti: 3 ana renkten 2'si + siyah
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    color1, color2 = primaries[0], primaries[1]
    palette = [color1, color2, BLACK]

    # Grid pozisyonları
    grid_positions = [
        (x * CELL_SIZE + CELL_SIZE / 2.0,
         y * CELL_SIZE + CELL_SIZE / 2.0)
        for x in range(GRID_SIZE)
        for y in range(GRID_SIZE)
    ]
    available_positions = grid_positions.copy()

    # Şekil sayısı
    num_shapes = random.choice(NUM_SHAPES_RANGE)

    placed_shapes = []   # denge için
    all_x, all_y = [], []
    bleed_count = 0
    triangle_used = False
    drawn_count = 0

    total_area = 0.0  # doluluk için

    for i in range(num_shapes):
        # Boyut
        if i < len(SIZE_SCALE):
            size = SIZE_SCALE[i]
        else:
            size = random.choice(SIZE_SCALE[-3:])

        # Pozisyon
        if not available_positions:
            break
        cx, cy = random.choice(available_positions)
        available_positions.remove((cx, cy))

        if i < 3:
            cx += random.uniform(-0.12, 0.12)
            cy += random.uniform(-0.12, 0.12)
        else:
            cx += random.uniform(-0.45, 0.45)
            cy += random.uniform(-0.45, 0.45)

        # Bleed
        is_bleed = False
        if (
            i < 4 and
            random.random() < BLEED_PROBABILITY and
            bleed_count < MAX_BLEED_COUNT
        ):
            side = random.choice(["left", "right", "top", "bottom"])
            bleed_amount = random.uniform(*BLEED_AMOUNT_RANGE)
            if side == "left":
                cx = random.uniform(-bleed_amount, 0.8)
            elif side == "right":
                cx = random.uniform(9.2, 10.0 + bleed_amount)
            elif side == "top":
                cy = random.uniform(9.2, 10.0 + bleed_amount)
            else:
                cy = random.uniform(-bleed_amount, 0.8)
            size = min(size, 2.0)
            bleed_count += 1
            is_bleed = True

        # Çakışma kontrolü
        collision = False
        for px, py, psize in placed_shapes:
            d = np.hypot(cx - px, cy - py)
            min_d = (size + psize) * COLLISION_THRESHOLD
            if d < min_d:
                collision = True
                break
        if collision:
            continue

        # Şekil tipi
        if triangle_used:
            shape_type = random.choices(
                ["circle", "square", "line"],
                weights=[48, 40, 12]
            )[0]
        else:
            shape_type = random.choices(
                ["circle", "square", "line", "triangle"],
                weights=SHAPE_WEIGHTS
            )[0]

        # Renk
        if is_bleed:
            color = BLACK
        else:
            color = random.choices(palette, weights=[35, 35, 30])[0]

        alpha = 1.0
        stroke_color = BLACK
        line_width = 2.8 if color != BLACK else 3.5

        # Küçük şekilleri atla
        if size < MIN_SIZE:
            continue

        # Çizim + alan hesabı
        if shape_type == "circle":
            patch = patches.Circle(
                (cx, cy),
                size,
                facecolor=color,
                edgecolor=stroke_color,
                lw=line_width,
                alpha=alpha
            )
            ax.add_patch(patch)
            all_x.extend([cx - size, cx + size])
            all_y.extend([cy - size, cy + size])
            total_area += math.pi * (size ** 2)

        elif shape_type == "square":
            angle = 0 if random.random() < 0.75 else 45
            patch = patches.Rectangle(
                (cx - size / 2.0, cy - size / 2.0),
                size,
                size,
                angle=angle,
                facecolor=color,
                edgecolor=stroke_color,
                lw=line_width,
                alpha=alpha
            )
            ax.add_patch(patch)

            corners = np.array([
                [cx - size / 2.0, cy - size / 2.0],
                [cx + size / 2.0, cy - size / 2.0],
                [cx + size / 2.0, cy + size / 2.0],
                [cx - size / 2.0, cy + size / 2.0],
            ])
            if angle == 45:
                R = np.array([
                    [np.cos(np.pi / 4.0), -np.sin(np.pi / 4.0)],
                    [np.sin(np.pi / 4.0),  np.cos(np.pi / 4.0)]
                ])
                corners = (corners - [cx, cy]) @ R.T + [cx, cy]
            all_x.extend(corners[:, 0])
            all_y.extend(corners[:, 1])
            total_area += size * size

        elif shape_type == "line":
            angle = random.choice([0, 45, 90, 135])
            length = size * random.uniform(1.5, 2.8)
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))
            ax.plot(
                [cx, x2],
                [cy, y2],
                color=BLACK,
                lw=4.2,
                solid_capstyle="butt"
            )
            all_x.extend([cx, x2])
            all_y.extend([cy, y2])
            # kabaca: uzunluk * "kalınlık"
            total_area += length * 0.3

        else:  # triangle
            points = np.array([
                [cx,              cy + size * 0.9],
                [cx - size * 0.9, cy - size * 0.7],
                [cx + size * 0.9, cy - size * 0.7],
            ])
            patch = patches.Polygon(
                points,
                facecolor=color,
                edgecolor=stroke_color,
                lw=line_width,
                alpha=alpha
            )
            ax.add_patch(patch)
            all_x.extend(points[:, 0])
            all_y.extend(points[:, 1])
            # yaklaşık üçgen alanı
            base = 2 * 0.9 * size
            height = 1.6 * size
            total_area += 0.5 * base * height
            triangle_used = True

        placed_shapes.append((cx, cy, size))
        drawn_count += 1

    canvas_area = 10.0 * 10.0
    fill_ratio = total_area / canvas_area if canvas_area > 0 else 0.0

    is_balanced, balance_distance, _ = check_asymmetric_balance(placed_shapes)

    return {
        "all_x": all_x,
        "all_y": all_y,
        "placed_shapes": placed_shapes,
        "drawn_count": drawn_count,
        "num_shapes_planned": num_shapes,
        "bleed_count": bleed_count,
        "is_balanced": is_balanced,
        "balance_distance": balance_distance,
        "fill_ratio": fill_ratio,
    }

# ============================================================
# ANA FONKSİYON
# ============================================================

def create(seed=None, max_retries=5):
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    attempt = 0
    last_result = None
    last_fig = None
    last_ax = None

    while attempt < max_retries:
        if last_fig is not None:
            plt.close(last_fig)

        fig = plt.figure(figsize=(A4_WIDTH_INCH, A4_HEIGHT_INCH), dpi=A4_DPI)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_aspect("equal")
        ax.axis("off")
        fig.patch.set_facecolor(WHITE)

        result = generate_bauhaus(ax, seed)

        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)

        fill_ratio = result["fill_ratio"]
        if TARGET_FILL_MIN <= fill_ratio <= TARGET_FILL_MAX:
            last_result = result
            last_fig = fig
            last_ax = ax
            break

        last_result = result
        last_fig = fig
        last_ax = ax

        attempt += 1
        seed = random.randint(100000, 999999)

    # Artık last_fig / last_result üzerinden devam ediyoruz
    result = last_result
    fig = last_fig
    ax = last_ax

    all_x = result["all_x"]
    all_y = result["all_y"]
    drawn_count = result["drawn_count"]
    bleed_count = result["bleed_count"]
    is_balanced = result["is_balanced"]
    balance_distance = result["balance_distance"]
    num_shapes_planned = result["num_shapes_planned"]
    fill_ratio = result["fill_ratio"]
    fill_percent = int(fill_ratio * 100)

    # Legend pozisyonu
    legend_x = max(all_x) - 2.5 if all_x else 7.5
    legend_y = min(all_y) + 0.5 if all_y else 0.5

    legend_bg = patches.Rectangle(
        (legend_x - 0.2, legend_y - 0.2),
        3.0,
        4.4,
        facecolor="white",
        alpha=0.8,
        edgecolor="lightgray",
        linewidth=1,
    )
    ax.add_patch(legend_bg)

    y_off = 4.0
    ax.text(legend_x, legend_y + y_off,
            "BAUHAUS KURALLARI",
            fontsize=8, fontweight="bold",
            ha="left", va="top")
    y_off -= 0.35
    ax.text(legend_x, legend_y + y_off,
            "✓ Renk Paleti (3+1)",
            fontsize=6, color="green",
            ha="left", va="top")
    y_off -= 0.25

    count_color = "green" if 6 <= drawn_count <= 10 else "red"
    ax.text(legend_x, legend_y + y_off,
            f"Şekil Sayısı: {drawn_count}",
            fontsize=6, color=count_color,
            ha="left", va="top")
    y_off -= 0.25

    ax.text(legend_x, legend_y + y_off,
            "✓ Oranlar (42:38:15:5)",
            fontsize=6, color="green",
            ha="left", va="top")
    y_off -= 0.25
    ax.text(legend_x, legend_y + y_off,
            "✓ 8×8 Grid",
            fontsize=6, color="green",
            ha="left", va="top")
    y_off -= 0.25
    ax.text(legend_x, legend_y + y_off,
            "✓ Çakışma Kontrolü",
            fontsize=6, color="green",
            ha="left", va="top")
    y_off -= 0.25
    ax.text(legend_x, legend_y + y_off,
            f"Bleed Efekti: {bleed_count}/3",
            fontsize=6, color="green",
            ha="left", va="top")
    y_off -= 0.25

    fill_color = "green" if TARGET_FILL_MIN <= fill_ratio <= TARGET_FILL_MAX else "red"
    ax.text(legend_x, legend_y + y_off,
            f"Doluluk: %{fill_percent}",
            fontsize=6, color=fill_color,
            ha="left", va="top")
    y_off -= 0.3

    bal_text = f"Asimetrik Denge: {balance_distance:.2f}"
    bal_color = "green" if is_balanced else "red"
    ax.text(legend_x, legend_y + y_off,
            bal_text,
            fontsize=6, color=bal_color,
            ha="left", va="top")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    seed_info = f"_{seed}" if seed is not None else "_rand"
    filename = f"BAUHAUS_A4_{timestamp}{seed_info}.svg"
    plt.savefig(
        filename,
        format="svg",
        bbox_inches="tight",
        pad_inches=0,
        facecolor=WHITE,
        edgecolor="none",
    )
    plt.close(fig)

    print(
        f"Bauhaus A4 → {filename} "
        f"(planlanan: {num_shapes_planned}, çizilen: {drawn_count}, "
        f"bleed: {bleed_count}, doluluk: %{fill_percent})"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Bauhaus stilinde A4 grafik üretici"
    )
    parser.add_argument("--count", type=int, default=1,
                        help="Kaç adet üretileceği")
    parser.add_argument("--seed", type=int, default=None,
                        help="Tekrarlanabilirlik için seed")
    args = parser.parse_args()

    for _ in range(args.count):
        s = args.seed if args.seed is not None else random.randint(100000, 999999)
        create(s)

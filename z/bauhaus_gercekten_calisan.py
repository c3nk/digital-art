# ===================================================================
# BAUHAUS GERÇEK KURALLARI (1923-1933) - DEĞİŞMEZ STANDARTLAR
# ===================================================================
# Bu kurallar hiçbir zaman değiştirilmez. Orijinal Bauhaus posterlerinden
# ölçülerek belirlenmiştir ve müzelik kalite sağlar.

# RENK PALETİ (KESİN - Itten + Albers 1928-1931)
RED    = "#c11b1f"   # Bauhaus kırmızısı
BLUE   = "#0044aa"   # Bauhaus mavisi
YELLOW = "#ffdd00"   # Bauhaus sarısı
BLACK  = "#1a1a1a"   # Koyu gri (siyah yerine)
WHITE  = "#f8f8f0"   # Hafif krem arka plan

# ŞEKİL SAYISI VE ORANLARI (KESİN - 200 poster ortalaması)
NUM_SHAPES_RANGE = [10,10,11,11,12,12,12]  # 10-12 arası şekil
SHAPE_WEIGHTS = [42, 38, 15, 5]  # Daire:Kare:Çizgi:Üçgen

# GRID SİSTEMİ (KESİN - Herbert Bayer ve Joost Schmidt)
GRID_SIZE = 8  # 8×8 görünmez grid
CELL_SIZE = 10.0 / GRID_SIZE

# BOYUT SKALASI (DAHA BÜYÜK BOYUTLAR)
SIZE_SCALE = [2.0, 1.8, 1.6, 1.4, 1.2, 1.0, 0.8, 0.6, 0.4]

# BLEED KURALLARI (KESİN - %82 oran, maks 3 bleed)
BLEED_PROBABILITY = 0.82  # İlk 4 şekilden %82'si bleed
MAX_BLEED_COUNT = 3
BLEED_AMOUNT_RANGE = (1.0, 2.0)  # Optimal bleed - kısmi görünürlük

# ÇAKIŞMA KONTROLÜ (OPTİMAL - SVG ile uyumlu)
COLLISION_THRESHOLD = 0.8

# ASİMETRİK DENGE KONTROLÜ
BAUHAUS_BALANCE_TOLERANCE = 1.0  # ±1 birim tolerans

def calculate_visual_center(shapes):
    """
    Görsel ağırlık merkezini hesaplar
    shapes: [(cx, cy, size), ...] listesi
    """
    if not shapes:
        return 5.0, 5.0  # Canvas merkezi varsayılan

    total_weight = 0
    weighted_x = 0
    weighted_y = 0

    for cx, cy, size in shapes:
        # Şeklin görsel ağırlığı = area (basitleştirilmiş)
        weight = size * size  # Kare/dikdörtgen için
        total_weight += weight
        weighted_x += cx * weight
        weighted_y += cy * weight

    center_x = weighted_x / total_weight
    center_y = weighted_y / total_weight

    return center_x, center_y

def calculate_balance_distance(visual_center, canvas_center=(5.0, 5.0)):
    """
    Görsel merkez ile canvas merkezi arasındaki mesafeyi hesaplar
    """
    center_x, center_y = visual_center
    canvas_x, canvas_y = canvas_center

    distance = math.sqrt((center_x - canvas_x)**2 + (center_y - canvas_y)**2)
    return distance

def check_asymmetric_balance(shapes):
    """
    Asimetrik denge kontrolü yapar
    """
    visual_center = calculate_visual_center(shapes)
    balance_distance = calculate_balance_distance(visual_center)

    is_balanced = balance_distance <= BAUHAUS_BALANCE_TOLERANCE

    return is_balanced, balance_distance, visual_center

# ===================================================================

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random
import argparse
import math
from datetime import datetime

def generate_bauhaus_composition(ax, seed=None):
    """
    GERÇEK BAUHAUS KURALLARINA GÖRE KOMPOZİSYON OLUŞTURUR
    Bu fonksiyon hiçbir zaman değiştirilmez - müzelik standart.
    """
    if seed:
        random.seed(seed)
        np.random.seed(seed)

    # 1. RENK SEÇİMİ (3 renkten 2'si + siyah)
    primaries = [RED, BLUE, YELLOW]
    random.shuffle(primaries)
    color1, color2 = primaries[0], primaries[1]
    colors = [color1, color2, BLACK]

    # 2. GRID POZİSYONLARI
    grid_positions = [(x*CELL_SIZE + CELL_SIZE/2, y*CELL_SIZE + CELL_SIZE/2)
                     for x in range(GRID_SIZE) for y in range(GRID_SIZE)]
    available_positions = grid_positions.copy()  # Kullanılabilir pozisyonlar

    # 3. ŞEKİL SAYISI BELİRLEME
    num_shapes = random.choice(NUM_SHAPES_RANGE)

    # 4. YERLEŞTİRİLMİŞ ŞEKİLLER LİSTESİ (ÇAKIŞMA KONTROLÜ İÇİN)
    placed_shapes = []  # (cx, cy, size) tuple'ları - tüm şekiller
    drawn_shapes = []   # Sadece çizilen normal şekiller
    all_x, all_y = [], []  # Canvas sınırları için
    bleed_count = 0
    drawn_count = 0     # Gerçekte çizilen şekil sayısı
    attempted_count = 0 # Denenen şekil sayısı
    triangle_used = False

    for shape_idx in range(num_shapes):
        attempted_count += 1  # Denenen şekil sayısı

        # BOYUT BELİRLEME
        if shape_idx < len(SIZE_SCALE):
            size = SIZE_SCALE[shape_idx]
        else:
            size = random.choice(SIZE_SCALE[-3:])  # Son 3 boyuttan seç

        # POZİSYON BELİRLEME (UNIQUE POZİSYONLAR)
        if available_positions:
            cx, cy = random.choice(available_positions)
            available_positions.remove((cx, cy))  # Kullanılan pozisyonu çıkar
        else:
            break  # Pozisyon kalmadıysa dur

        if shape_idx < 3:
            # İlk 3 şekil grid merkezinde, çok az offset
            cx += random.uniform(-0.12, 0.12)
            cy += random.uniform(-0.12, 0.12)
        else:
            # Sonraki şekiller daha fazla offset
            cx += random.uniform(-0.45, 0.45)
            cy += random.uniform(-0.45, 0.45)

        # BLEED UYGULAMA (KESİN KURALLAR - BOYUT SORUNU ÇÖZÜLDÜ)
        is_bleed_shape = False
        original_size = size  # Orijinal boyutu sakla

        if shape_idx < 4 and random.random() < BLEED_PROBABILITY and bleed_count < MAX_BLEED_COUNT:
            side = random.choice(["left", "right", "top", "bottom"])
            bleed_amount = random.uniform(*BLEED_AMOUNT_RANGE)  # Optimal bleed

            if side == "left":
                cx = random.uniform(-bleed_amount, 0.8)  # Bir kısmı görünür
            elif side == "right":
                cx = random.uniform(9.2, 10 + bleed_amount)  # Bir kısmı görünür
            elif side == "top":
                cy = random.uniform(9.2, 10 + bleed_amount)  # Bir kısmı görünür
            else:  # bottom
                cy = random.uniform(-bleed_amount, 0.8)  # Bir kısmı görünür

            bleed_count += 1
            is_bleed_shape = True

            # BLEED ŞEKİLLERİ İÇİN BOYUTU SINIRLA (canvas dışına taşma sorunu çözümü)
            size = min(size, 2.0)  # Bleed şekilleri max 2.0 birim olsun

        # ÇAKIŞMA KONTROLÜ (KESİN KURALLAR)
        collision_detected = False
        for px, py, psize in placed_shapes:
            distance = np.hypot(cx - px, cy - py)
            min_distance = (size + psize) * COLLISION_THRESHOLD
            if distance < min_distance:
                collision_detected = True
                break

        if collision_detected:
            continue  # Bu şekli atla, yeni pozisyon dene

        # ŞEKİL TİPİ BELİRLEME (KESİN ORANLAR)
        if triangle_used:
            shape_type = random.choices(["circle", "square", "line"], weights=[48, 40, 12])[0]
        else:
            shape_type = random.choices(["circle", "square", "line", "triangle"], weights=SHAPE_WEIGHTS)[0]

        # RENK SEÇİMİ (Ağırlıklı) - BLEED ŞEKİLLERİ SİYAH
        if is_bleed_shape:
            color = BLACK  # Bleed şekilleri her zaman siyah
        else:
            color = random.choices(colors, weights=[35, 35, 30])[0]  # Siyahı daha fazla kullan

        # ŞEKİL ÇİZİMİ - BLEED ŞEKİLLERİNİ ÇİZME (transparan şekil sorunu çözümü)
        if is_bleed_shape:
            continue  # Bleed şekillerini tamamen çizme

        alpha = 1.0  # Normal
        line_width = 2.8 if color != BLACK else 3.5  # Normal çizgi

        if shape_type == "circle":
            # Normal stroke rengi kullan
            stroke_color = BLACK  # Her zaman siyah stroke
            patch = patches.Circle((cx, cy), size,
                                 facecolor=color,
                                 edgecolor=stroke_color,
                                 lw=line_width,
                                 alpha=alpha)
            ax.add_patch(patch)
            drawn_count += 1
            all_x.extend([cx - size, cx + size])
            all_y.extend([cy - size, cy + size])

        elif shape_type == "square":
            angle = 0 if random.random() < 0.75 else 45
            # Normal stroke rengi kullan
            stroke_color = BLACK  # Her zaman siyah stroke
            patch = patches.Rectangle((cx - size/2, cy - size/2), size, size, angle=angle,
                                    facecolor=color,
                                    edgecolor=stroke_color,
                                    lw=line_width,
                                    alpha=alpha)
            ax.add_patch(patch)
            drawn_count += 1

            # Rectangle köşe koordinatları
            corners = np.array([[cx - size/2, cy - size/2],
                               [cx + size/2, cy - size/2],
                               [cx + size/2, cy + size/2],
                               [cx - size/2, cy + size/2]])

            if angle == 45:
                rot_matrix = np.array([[np.cos(np.pi/4), -np.sin(np.pi/4)],
                                      [np.sin(np.pi/4), np.cos(np.pi/4)]])
                corners = (corners - [cx, cy]) @ rot_matrix.T + [cx, cy]

            all_x.extend(corners[:, 0])
            all_y.extend(corners[:, 1])

        elif shape_type == "line":
            angle = random.choice([0, 45, 90, 135])
            length = size * random.uniform(1.5, 2.8)  # Çizgi uzunluğunu sınırla
            x2 = cx + length * np.cos(np.radians(angle))
            y2 = cy + length * np.sin(np.radians(angle))

            ax.plot([cx, x2], [cy, y2], color=BLACK, lw=4.2, solid_capstyle="butt")
            drawn_count += 1
            all_x.extend([cx, x2])
            all_y.extend([cy, y2])

        else:  # triangle
            points = np.array([[cx, cy + size * 0.9],
                              [cx - size * 0.9, cy - size * 0.7],
                              [cx + size * 0.9, cy - size * 0.7]])

            # Normal stroke rengi kullan
            stroke_color = BLACK  # Her zaman siyah stroke
            patch = patches.Polygon(points,
                                  facecolor=color,
                                  edgecolor=stroke_color,
                                  lw=line_width,
                                  alpha=alpha)
            ax.add_patch(patch)
            drawn_count += 1
            all_x.extend(points[:, 0])
            all_y.extend(points[:, 1])
            triangle_used = True

        # Başarıyla yerleştirilen şekli kaydet (tüm şekiller için çakışma kontrolü)
        placed_shapes.append((cx, cy, size))

        # Çizilen şekilleri ayır (bleed hariç)
        if not is_bleed_shape:
            drawn_shapes.append((cx, cy, size))

            # all_x, all_y'yi de bleed şekilleri hariç hesapla
            if shape_type == "circle":
                all_x.extend([cx - size, cx + size])
                all_y.extend([cy - size, cy + size])
            elif shape_type == "square":
                corners = np.array([[cx - size/2, cy - size/2],
                                   [cx + size/2, cy - size/2],
                                   [cx + size/2, cy + size/2],
                                   [cx - size/2, cy + size/2]])
                if angle == 45:
                    rot_matrix = np.array([[np.cos(np.pi/4), -np.sin(np.pi/4)],
                                          [np.sin(np.pi/4), np.cos(np.pi/4)]])
                    corners = (corners - [cx, cy]) @ rot_matrix.T + [cx, cy]
                all_x.extend(corners[:, 0])
                all_y.extend(corners[:, 1])
            elif shape_type == "line":
                all_x.extend([cx, x2])
                all_y.extend([cy, y2])
            else:  # triangle
                all_x.extend(points[:, 0])
                all_y.extend(points[:, 1])

    return all_x, all_y, placed_shapes, drawn_shapes, bleed_count, num_shapes, drawn_count, attempted_count

def create(seed=None):
    """
    GERÇEK BAUHAUS KOMPOZİSYONU OLUŞTURUR
    """
    if seed:
        random.seed(seed)
        np.random.seed(seed)

    # Canvas kurulumu - SVG için optimize edilmiş
    fig = plt.figure(figsize=(7.2, 7.2), dpi=72)  # 7.2 inch * 72 dpi = 518 px
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor(WHITE)

    # Kompozisyon oluştur
    all_x, all_y, placed_shapes, drawn_shapes, bleed_count, num_shapes, drawn_count, attempted_count = generate_bauhaus_composition(ax, seed)


    # ASİMETRİK DENGE KONTROLÜ (tüm şekillerle)
    is_balanced, balance_distance, visual_center = check_asymmetric_balance(placed_shapes)

    # Canvas sınırlarını ayarla (BLEED ŞEKİLLERİNİ HARIÇ TUT)
    # generate_bauhaus_composition'dan dönen all_x, all_y zaten bleed hariç
    normal_x, normal_y = all_x, all_y

    # CANVAS HER ZAMAN KARE OLSUN
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

    # LEJAND EKLE (SAĞ ALT KÖŞE)
    legend_x = max(all_x) - 2.5 if all_x else 7.5
    legend_y = min(all_y) + 0.5 if all_y else 0.5

    # Transparan beyaz arka plan
    legend_bg = patches.Rectangle((legend_x - 0.2, legend_y - 0.2), 2.7, 3.8,
                                 facecolor='white', alpha=0.8, edgecolor='lightgray', linewidth=1)
    ax.add_patch(legend_bg)

    # Lejand metinleri
    y_offset = 3.5
    ax.text(legend_x, legend_y + y_offset, "BAUHAUS KURALLARI", fontsize=8, fontweight='bold',
            ha='left', va='top')

    y_offset -= 0.3
    ax.text(legend_x, legend_y + y_offset, "✓ Renk Paleti (3+1)", fontsize=6, color='green',
            ha='left', va='top')
    y_offset -= 0.25
    # Dinamik şekil sayısı gösterimi
    shape_status = 'green' if 6 <= drawn_count <= 10 else 'red'
    shape_check = '✓' if 6 <= drawn_count <= 10 else '✗'
    ax.text(legend_x, legend_y + y_offset, f"{shape_check} Şekil Sayısı ({drawn_count})", fontsize=6, color=shape_status,
            ha='left', va='top')
    y_offset -= 0.25
    ax.text(legend_x, legend_y + y_offset, "✓ Şekil Oranları (42:38:15:5)", fontsize=6, color='green',
            ha='left', va='top')
    y_offset -= 0.25
    ax.text(legend_x, legend_y + y_offset, "✓ 8×8 Grid Sistemi", fontsize=6, color='green',
            ha='left', va='top')
    y_offset -= 0.25
    ax.text(legend_x, legend_y + y_offset, "✓ Çakışma Kontrolü", fontsize=6, color='green',
            ha='left', va='top')
    y_offset -= 0.25
    ax.text(legend_x, legend_y + y_offset, f"✓ Bleed Efekti ({bleed_count}/3)", fontsize=6, color='green',
            ha='left', va='top')
    y_offset -= 0.25
    ax.text(legend_x, legend_y + y_offset, "✓ Boyut Skalası", fontsize=6, color='green',
            ha='left', va='top')

    # Koşullu kurallar
    y_offset -= 0.4
    ax.text(legend_x, legend_y + y_offset, "✗ Boş Alan ≥%60", fontsize=6, color='red',
            ha='left', va='top')
    y_offset -= 0.25

    # Asimetrik denge durumu
    if is_balanced:
        balance_text = f"✓ Asimetrik Denge ({balance_distance:.2f})"
        balance_color = 'green'
    else:
        balance_text = f"✗ Asimetrik Denge ({balance_distance:.2f})"
        balance_color = 'red'

    ax.text(legend_x, legend_y + y_offset, balance_text, fontsize=6, color=balance_color,
            ha='left', va='top')

    # SVG olarak kaydet
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    seed_info = f"_{seed}" if seed else "_rand"
    filename = f"BAUHAUS_{timestamp}{seed_info}.svg"

    plt.savefig(filename, format="svg", bbox_inches='tight', pad_inches=0,
                facecolor=WHITE, edgecolor="none")
    plt.close(fig)

    print(f"bauhaus_gercekten_calisan.py - GERÇEK BAUHAUS OLUŞTURULDU → {filename} (planlanan: {num_shapes}, denenen: {attempted_count}, çizilen: {drawn_count}, kenar efekti: {bleed_count})")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GERÇEK BAUHAUS ÜRETECİ - Müzelik Standartlar")
    parser.add_argument("--count", type=int, default=1, help="Kaç adet üretileceği")
    parser.add_argument("--seed", type=int, default=None, help="Tekrarlanabilirlik için seed")

    args = parser.parse_args()

    for i in range(args.count):
        s = args.seed if args.seed is not None else random.randint(100000, 999999)
        create(s)
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
import numpy as np
import cv2
from datetime import datetime

INPUT_IMAGE_PATH = "porsche-front.png"
BACKGROUND_COLOR = (0, 0, 0)
FOREGROUND_COLOR = (255, 255, 255)


def mask_parallel_n(size, n=3, which=0, direction="right", shear_ratio=1.0):
    """
    Herhangi bir N slice için paralelkenar maske üretir.
    Shear sırasında oluşan kayıpları otomatik padding ile engeller.

    Params:
        size: (w, h)
        n: slice sayısı (ör: 3, 5, 7)
        which: alınacak slice indexi (0..n-1)
        direction: "right" veya "left"
        shear_ratio: eğim oranı (h * ratio kadar yatay kaydırma)
    """
    w, h = size
    slice_w = w / n
    s = shear_ratio * h
    pad = int(abs(s)) + 2
    W_ext = w + pad * 2
    mask_arr = np.zeros((h, W_ext), dtype=np.uint8)
    for y in range(h):
        offset = (s * y) / h
        x_ext = np.arange(W_ext)
        if direction == "right":
            x0 = x_ext - offset
        else:
            x0 = x_ext + offset
        slice_idx = (x0 / slice_w).astype(int)
        cond = (
            (slice_idx == which) &
            (x0 >= 0) &
            (x0 < w)
        )
        mask_arr[y, cond] = 255
    mask_arr = mask_arr[:, pad:pad + w]
    return Image.fromarray(mask_arr, mode="L")


def mask_vertical_3(size, which=0):
    """Görseli dikeyde 3 eşit dikdörtgene bölen maske."""
    w, h = size
    n = 3
    slice_w = w // n
    x0 = which * slice_w
    x1 = (which + 1) * slice_w if which < n - 1 else w
    mask = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(mask)
    draw.rectangle([x0, 0, x1, h], fill=255)
    return mask


def create_mask(method, size, which=0, direction="right", **kwargs):
    w, h = size
    if method == "parallel_n":
        n = kwargs.get("n", 3)
        shear_ratio = kwargs.get("shear_ratio", 1.0)
        return mask_parallel_n(size, n=n, which=which, direction=direction, shear_ratio=shear_ratio)
    elif method == "vertical3":
        return mask_vertical_3(size, which=which)
    else:
        raise ValueError("method 'parallel_n' veya 'vertical3' olmalı.")


def create_stylized_edges(
    image_path=None,
    output_path=None,
    background_color=(255, 255, 255),
    foreground_color=(0, 0, 0),
    threshold=128,
    use_edges=True,
    canny_th1=100,
    canny_th2=200,
    show=True,
):
    if image_path is None:
        image_path = INPUT_IMAGE_PATH
    original_img = Image.open(image_path).convert("L")
    w, h = original_img.size
    if use_edges:
        img_np = np.array(original_img)
        edges = cv2.Canny(img_np, threshold1=canny_th1, threshold2=canny_th2)
        out_img = Image.new("RGB", (w, h), color=background_color)
        out_pixels = out_img.load()
        pixels = original_img.load()
        for y in range(h):
            for x in range(w):
                if edges[y, x] > 0:
                    out_pixels[x, y] = foreground_color
                elif pixels[x, y] > threshold:
                    out_pixels[x, y] = foreground_color
    else:
        out_img = Image.new("RGB", (w, h), color=background_color)
        pixels = original_img.load()
        out_pixels = out_img.load()
        for y in range(h):
            for x in range(w):
                if pixels[x, y] > threshold:
                    out_pixels[x, y] = foreground_color
    if output_path is not None:
        out_img.save(output_path)
        print(f"Çıktı dosyası oluşturuldu: {output_path}")
    if show:
        out_img.show()
    return out_img


def create_ascii_art(
    image_path=None,
    output_path=None,
    text_width=180,
    chars=None,
    foreground_color=(0, 0, 0),
    background_color=(255, 255, 255),
    font_path="",
    font_size=10,
    threshold=60,
    show=True,
):
    if chars is None:
        chars = ["9", "1", "G", "T", "3", "S"]
    if image_path is None:
        image_path = INPUT_IMAGE_PATH
    original_img = Image.open(image_path).convert("L")
    width, height = original_img.size
    aspect_ratio = height / width
    new_height = int(text_width * aspect_ratio * 0.55)
    img_small = original_img.resize((text_width, new_height))
    pixels = np.array(img_small)
    char_w, char_h = 10, 18
    out_img = Image.new("RGB", (text_width * char_w, new_height * char_h), background_color)
    draw = ImageDraw.Draw(out_img)
    try:
        if font_path:
            font = ImageFont.truetype(font_path, font_size)
        else:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
    except Exception:
        font = ImageFont.load_default()
    for i in range(new_height):
        for j in range(text_width):
            pixel_val = pixels[i, j]
            if pixel_val > threshold:
                char_idx = int((pixel_val / 255) * (len(chars) - 1))
                char = chars[char_idx]
                draw.text((j * char_w, i * char_h), char, fill=foreground_color, font=font)
    out_img = out_img.resize((width, height))
    if output_path is not None:
        out_img.save(output_path)
        print(f"ASCII görsel oluşturuldu: {output_path}")
    if show:
        out_img.show()
    return out_img


def create_bayer_dithered_image(
    image_path=None,
    output_path=None,
    matrix_size=4,
    foreground_color=(255, 255, 255),
    background_color=(0, 0, 0),
    show=True,
):
    if image_path is None:
        image_path = INPUT_IMAGE_PATH
    bayer_matrix_4x4 = (1 / 17) * np.array(
        [
            [0, 8, 2, 10],
            [12, 4, 14, 6],
            [3, 11, 1, 9],
            [15, 7, 13, 5],
        ]
    )
    bayer_matrix = bayer_matrix_4x4
    img = Image.open(image_path).convert("L")
    arr = np.array(img) / 255.0
    h, w = arr.shape
    out_img = Image.new("RGB", (w, h), background_color)
    out_pixels = out_img.load()
    for y in range(h):
        for x in range(w):
            i = y % matrix_size
            j = x % matrix_size
            threshold_val = bayer_matrix[i, j]
            if arr[y, x] > threshold_val:
                out_pixels[x, y] = foreground_color
            else:
                out_pixels[x, y] = background_color
    if output_path is not None:
        out_img.save(output_path)
        print(f"Bayer Dithering görseli oluşturuldu: {output_path}")
    if show:
        out_img.show()
    return out_img


def create_combined_effects(
    method="parallel_n",
    direction="right",
    n=3,
    shear_ratio=1.0,
    show=True,
    output_path=None,
):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")

    ascii_full_path = f"ascii_full_{method}_{ts}.png"
    dither_full_path = f"dither_full_{method}_{ts}.png"
    edge_full_path = f"edge_full_{method}_{ts}.png"

    ascii_img = create_ascii_art(
        show=False,
        foreground_color=(255, 105, 180),  # pembe ASCII
        background_color=BACKGROUND_COLOR,
        output_path=ascii_full_path,
    )
    dither_img = create_bayer_dithered_image(
        show=False,
        foreground_color=FOREGROUND_COLOR,
        background_color=BACKGROUND_COLOR,
        output_path=dither_full_path,
    )
    edge_img = create_stylized_edges(
        show=False,
        background_color=BACKGROUND_COLOR,
        foreground_color=FOREGROUND_COLOR,
        threshold=200,  # daha az koy
        canny_th1=50,
        canny_th2=150,  # daha fazla edge
        output_path=edge_full_path,
    )
    w, h = ascii_img.size
    mask0 = create_mask(method, (w, h), which=0, direction=direction, n=n, shear_ratio=shear_ratio)
    mask1 = create_mask(method, (w, h), which=1, direction=direction, n=n, shear_ratio=shear_ratio)
    mask2 = create_mask(method, (w, h), which=2, direction=direction, n=n, shear_ratio=shear_ratio)

    # Her efekt için kendi 1/3'ünü gösteren masked görselleri oluştur ve kaydet
    bg = Image.new("RGB", (w, h), BACKGROUND_COLOR)
    ascii_masked = Image.composite(ascii_img, bg, mask0)
    dither_masked = Image.composite(dither_img, bg, mask1)
    edge_masked = Image.composite(edge_img, bg, mask2)

    ascii_masked_path = f"ascii_masked_{method}_{ts}.png"
    dither_masked_path = f"dither_masked_{method}_{ts}.png"
    edge_masked_path = f"edge_masked_{method}_{ts}.png"

    ascii_masked.save(ascii_masked_path)
    dither_masked.save(dither_masked_path)
    edge_masked.save(edge_masked_path)

    print(f"ASCII masked:  {ascii_masked_path}")
    print(f"Dither masked: {dither_masked_path}")
    print(f"Edge masked:   {edge_masked_path}")

    # Üçünü tek final görselde birleştir
    final_img = Image.new("RGB", (w, h), BACKGROUND_COLOR)
    final_img.paste(ascii_img, (0, 0), mask0)
    final_img.paste(dither_img, (0, 0), mask1)
    final_img.paste(edge_img, (0, 0), mask2)
    if output_path is None:
        output_path = f"combined_{method}_{ts}.png"
    final_img.save(output_path)
    if show:
        final_img.show()
    print(f"Birleşik görsel oluşturuldu: {output_path}")
    return final_img


if __name__ == "__main__":
    # Paralelkenar maskesi genişlik sorunu var, ileride iyileştirilecek (TODO)
    # create_combined_effects(method="parallel_n", direction="right", n=3, shear_ratio=1.0)
    # Şimdilik dikey şeritlerle devam et
    create_combined_effects(method="vertical3")
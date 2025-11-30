from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

# 1) Giriş görselini hazırla
img = Image.open("image.png").convert("L")  # gri ton
# img = img.resize((800, 800))               # isteğe bağlı yeniden boyut

# ---------------------------------------------------------
# 2) ASCII (0'lardan oluşan) versiyon
# ---------------------------------------------------------
chars = "0"  # istersen "0 " vb. kullanabilirsin
scale = 8    # karakter bloğu boyutu (px)

w, h = img.size
cols, rows = w // scale, h // scale
small = img.resize((cols, rows))

ascii_img = Image.new("L", (w, h), 255)
draw = ImageDraw.Draw(ascii_img)
font = ImageFont.load_default()

for y in range(rows):
    for x in range(cols):
        lum = small.getpixel((x, y))
        ch = chars[0]
        draw.text((x * scale, y * scale), ch, fill=lum, font=font)

# ---------------------------------------------------------
# 3) Kare/piksel versiyon (blok blok)
# ---------------------------------------------------------
block = 8  # piksel blok boyutu

pixel_img = img.copy().convert("L")
pixels = pixel_img.load()

for y in range(0, h, block):
    for x in range(0, w, block):
        # blok ortalama parlaklık
        box = pixel_img.crop((x, y, x + block, y + block))
        mean = int(np.array(box).mean())
        # bloğu tek tonda doldur
        for yy in range(y, min(y + block, h)):
            for xx in range(x, min(x + block, w)):
                pixels[xx, yy] = mean

# ---------------------------------------------------------
# 4) Noise üretme
# ---------------------------------------------------------
def add_noise(im, sigma=30):
    arr = np.array(im).astype(np.int16)
    noise = np.random.normal(0, sigma, arr.shape)
    arr = arr + noise
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)

img_noisy       = add_noise(img)
ascii_noisy     = add_noise(ascii_img)
pixel_noisy     = add_noise(pixel_img)

# ---------------------------------------------------------
# 5) Versiyonları maskelerle tek görsele karıştırma
#    (örnek: sol yarı orijinal, üst sağ ASCII, alt sağ piksel)
# ---------------------------------------------------------
final_img = Image.new("L", (w, h), 255)

# Maske oluştur
mask_original = Image.new("L", (w, h), 0)
draw_m = ImageDraw.Draw(mask_original)
draw_m.pieslice((0, 0, w*2, h*2), 180, 300, fill=255)  # dairesel bir parça

mask_ascii = Image.new("L", (w, h), 0)
draw_a = ImageDraw.Draw(mask_ascii)
draw_a.pieslice((0, 0, w*2, h*2), 300, 360, fill=255)

mask_pixel = Image.new("L", (w, h), 0)
draw_p = ImageDraw.Draw(mask_pixel)
draw_p.pieslice((0, 0, w*2, h*2), 360, 540, fill=255)

# Karıştır
final_img = Image.composite(img_noisy, final_img, mask_original)
final_img = Image.composite(ascii_noisy, final_img, mask_ascii)
final_img = Image.composite(pixel_noisy, final_img, mask_pixel)

# Hafif grain/noise dokusu eklemek için tekrar blur + noise
texture = Image.effect_noise((w, h), 25)  # Pillow built‑in noise [web:10][web:22]
texture = texture.filter(ImageFilter.GaussianBlur(1))
final_arr = np.array(final_img).astype(np.int16) + (np.array(texture) - 128) * 0.3
final_arr = np.clip(final_arr, 0, 255).astype(np.uint8)
final_img = Image.fromarray(final_arr)

final_img.save("output_poster.png")

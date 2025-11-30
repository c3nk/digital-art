from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
import numpy as np
import cv2  # Kenar bulma için OpenCV

# BACKGROUND_COLOR = (255, 255, 255)      # Arka plan rengi (örn. siyah)
# FOREGROUND_COLOR = (0, 0, 0)  # Ön plan rengi (örn. beyaz)

BACKGROUND_COLOR = (0, 0, 0)      # Arka plan rengi (örn. beyaz)
FOREGROUND_COLOR = (255, 255, 255)  # Ön plan rengi (örn. siyah)


from datetime import datetime

def create_stylized_edges(
    image_path, 
    output_path=None, 
    background_color=(255,255,255),
    foreground_color=(0,0,0),
    threshold=128, 
    use_edges=True, 
    canny_th1=100, 
    canny_th2=200, 
    show=True
):
    # Pillow ile yükle ve gri'ye çevir
    original_img = Image.open(image_path).convert('L')
    w, h = original_img.size

    # Kenar bulma (OpenCV)
    if use_edges:
        img_np = np.array(original_img)
        edges = cv2.Canny(img_np, threshold1=canny_th1, threshold2=canny_th2)
        out_img = Image.new('RGB', (w, h), color=background_color)
        out_pixels = out_img.load()
        pixels = original_img.load()
        for y in range(h):
            for x in range(w):
                if edges[y, x] > 0:
                    out_pixels[x, y] = foreground_color
                elif pixels[x, y] > threshold:
                    out_pixels[x, y] = foreground_color
    else:
        out_img = Image.new('RGB', (w, h), color=background_color)
        pixels = original_img.load()
        out_pixels = out_img.load()
        for y in range(h):
            for x in range(w):
                if pixels[x, y] > threshold:
                    out_pixels[x, y] = foreground_color
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"output_{timestamp}.png"
    out_img.save(output_path)
    if show:
        out_img.show()
    print(f"Çıktı dosyası oluşturuldu: {output_path}")
    return out_img
    
    # Arka planı kabaca siyah yapalım (Odak araba olsun)
    # Parlaklığı azaltıp kontrastı artırarak daha dramatik bir görünüm elde ediyoruz
    enhancer = ImageEnhance.Contrast(original_img.convert('L'))
    img_gray = enhancer.enhance(2.0) # Kontrastı 2 katına çıkar
    
    # Görüntüyü biraz karart
    enhancer_bright = ImageEnhance.Brightness(img_gray)
    img_dark = enhancer_bright.enhance(0.6)
    
    width, height = img_dark.size

    # --- 2. Sol Taraf: Dithering (Noktalı Görünüm) Efekti ---
    # O büyük kareli "8-bit" havasını vermek için önce resmi çok küçültüyoruz
    small_size = (width // 8, height // 8)
    img_small = img_dark.resize(small_size, Image.NEAREST)
    
    # Sonra orijinal boyutuna "Nearest Neighbor" ile geri büyütüyoruz.
    # Bu işlem pikselleri bulanıklaştırmadan kare kare büyütür.
    img_pixelated = img_small.resize((width, height), Image.NEAREST)
    
    # 1-bit (Siyah/Beyaz) Dithering uygula
    left_part = img_pixelated.convert('1')

    # --- 3. Sağ Taraf: ASCII Typo Efekti ("R3" yerine "911" kullanalım) ---
    chars = ["9", "1", "G", "T", "3", "S"] # Porsche temalı karakterler
    aspect_ratio = height / width
    new_height = int(text_width * aspect_ratio * 0.55)
    img_small_for_text = img_dark.resize((text_width, new_height))
    pixels = np.array(img_small_for_text)

    char_w, char_h = 10, 18
    # Sağ taraf için koyu lacivert/siyah arka planlı boş bir resim oluştur
    right_part = Image.new('RGB', (text_width * char_w, new_height * char_h), color=(5, 5, 20))
    draw = ImageDraw.Draw(right_part)

    try:
        font = ImageFont.truetype("arial.ttf", 15)
    except:
        font = ImageFont.load_default()

    for i in range(new_height):
        for j in range(text_width):
            pixel_val = pixels[i, j]
            # Sadece yeterince parlak olan yerlere harf yaz
            if pixel_val > 40: 
                # Parlaklığa göre karakter seçimi (daha parlak = listenin sonundaki harf)
                char_idx = int((pixel_val / 255) * (len(chars) - 1))
                char = chars[char_idx]
                draw.text((j * char_w, i * char_h), char, fill=(230, 230, 255), font=font)
    
    # Sağ tarafı orijinal resim boyutuna getir
    right_part = right_part.resize((width, height))

    # --- 4. Birleştirme ve Maskeleme ---
    final_img = Image.new('RGB', (width, height))
    
    # Maske oluştur: Sol üstten sağ alta çapraz bir geçiş
    mask = Image.new('L', (width, height), 0)
    mask_draw = ImageDraw.Draw(mask)
    # Çapraz bir poligon çizerek beyazla doldur (Beyaz alan sağ tarafı gösterir)
    mask_draw.polygon([(width/3, 0), (width, 0), (width, height), (0, height)], fill=255)

    # İki görseli maske kullanarak birleştir
    # maskenin siyah olduğu yerde left_part, beyaz olduğu yerde right_part görünür
    final_img = Image.composite(right_part, left_part.convert('RGB'), mask)

    # --- Son Dokunuş: Renk Paletini Uygula ---
    # Siyah-Beyaz görüntüyü koyu lacivert-beyaz paletine boyayalım
    palette_img = Image.new('P', (1, 1))
    # Renk Paleti: [R,G,B, R,G,B ...] İlk 3 koyu renk, son 3 açık renk
    palette = [5, 5, 30,  240, 240, 255] + [0]*(768-6) # Koyu Lacivert ve Kırık Beyaz
    palette_img.putpalette(palette)
    
    # RGB'yi paletli görüntüye çevir (bu işlem renkleri atar)
    final_img_indexed = final_img.quantize(palette=palette_img)
    
    final_img_indexed.save(output_path)
    final_img_indexed.show()
    print(f"Görsel başarıyla oluşturuldu: {output_path}")

def create_ascii_art(
    image_path,
    output_path=None,
    text_width=200, # satır ve sütun sayısını arttırmak için
    chars=["9", "1", "G", "T", "3", "S"],
    foreground_color=(0, 0, 0),
    background_color=(255, 255, 255),
    font_path="arial.ttf",
    font_size=15,
    threshold=40,
    show=True
):
    original_img = Image.open(image_path).convert("L")
    width, height = original_img.size
    aspect_ratio = height / width
    new_height = int(text_width * aspect_ratio * 0.55)
    img_small = original_img.resize((text_width, new_height))
    pixels = np.array(img_small)
    char_w, char_h = 10, 18
    out_img = Image.new('RGB', (text_width * char_w, new_height * char_h), background_color)
    draw = ImageDraw.Draw(out_img)
    try:
        font = ImageFont.truetype(font_path, font_size)
    except:
        font = ImageFont.load_default()
    for i in range(new_height):
        for j in range(text_width):
            pixel_val = pixels[i, j]
            if pixel_val > threshold:
                char_idx = int((pixel_val / 255) * (len(chars) - 1))
                char = chars[char_idx]
                draw.text((j * char_w, i * char_h), char, fill=foreground_color, font=font)
    out_img = out_img.resize((width, height))
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"ascii_{timestamp}.png"
    out_img.save(output_path)
    if show:
        out_img.show()
    print(f"ASCII görsel oluşturuldu: {output_path}")
    return out_img

# Kodu çalıştırmak için:
# create_stylized_edges("porsche-front.png")
create_ascii_art(
    "porsche-front.png",
    text_width=200,
    foreground_color=FOREGROUND_COLOR,
    background_color=BACKGROUND_COLOR
)

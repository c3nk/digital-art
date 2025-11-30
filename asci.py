from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
import numpy as np

BACKGROUND_COLOR = (255, 255, 255)      # Arka plan rengi (örn. siyah)
FOREGROUND_COLOR = (0, 0, 0)  # Ön plan rengi (örn. beyaz)
from datetime import datetime

def create_glitch_art(image_path, output_path=None, threshold=128):
    original_img = Image.open(image_path).convert('L')  # Gri tonlara çevir
    w, h = original_img.size
    out_img = Image.new('RGB', (w, h), color=BACKGROUND_COLOR)
    pixels = original_img.load()
    out_pixels = out_img.load()
    for y in range(h):
        for x in range(w):
            if pixels[x, y] > threshold:
                out_pixels[x, y] = FOREGROUND_COLOR
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"output_{timestamp}.png"
    out_img.save(output_path)
    out_img.show()
    print(f"Çıktı dosyası oluşturuldu: {output_path}")
    return
    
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

# Kodu çalıştırmak için:
create_glitch_art("porsche-front.png") # Senin yüklediğin dosya adı
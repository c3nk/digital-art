#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BAUHAUS SCRIPT RUNNER
Tüm Python dosyalarını tespit eder ve çalıştırır
"""

import os
import glob
import subprocess
import sys

def run_python_file(filepath):
    """Tek bir Python dosyasını çalıştırır"""
    print(f"\n{'='*80}")
    print(f"ÇALIŞTIRILIYOR: {filepath}")
    print(f"{'='*80}")

    try:
        # Python dosyasını çalıştır
        result = subprocess.run([sys.executable, filepath],
                              capture_output=True,
                              text=True,
                              timeout=300)  # 5 dakika timeout

        # Output'u yazdır
        if result.stdout:
            print("STDOUT:")
            print(result.stdout)

        if result.stderr:
            print("STDERR:")
            print(result.stderr)

        if result.returncode == 0:
            print(f"✅ BAŞARILI: {filepath}")
        else:
            print(f"❌ HATA ({result.returncode}): {filepath}")

    except subprocess.TimeoutExpired:
        print(f"⏰ TIMEOUT: {filepath} (5 dakika içinde tamamlanmadı)")
    except Exception as e:
        print(f"💥 İSTİSNA: {filepath} - {str(e)}")

def main():
    """Ana fonksiyon"""
    print("🎨 BAUHAUS SCRIPT RUNNER")
    print("Tüm Python dosyalarını tespit edip çalıştıracak...")

    # Mevcut dizindeki tüm .py dosyalarını bul
    current_dir = os.path.dirname(os.path.abspath(__file__))
    python_files = glob.glob(os.path.join(current_dir, "*.py"))

    # Bu script'i hariç tut
    python_files = [f for f in python_files if not f.endswith("run_all_bauhaus.py")]

    print(f"\n📁 Bulunan Python dosyaları ({len(python_files)} adet):")
    for i, filepath in enumerate(python_files, 1):
        filename = os.path.basename(filepath)
        print(f"  {i:2d}. {filename}")

    print(f"\n🚀 Çalıştırma başlıyor...\n")

    successful = 0
    failed = 0

    # Her dosyayı çalıştır
    for filepath in python_files:
        run_python_file(filepath)

        # Sonuçları say
        # Bu basit yaklaşımda başarılı/başarısız sayısını tam olarak bilemeyiz
        # çünkü her script farklı output verebilir

    print(f"\n{'='*80}")
    print("🎯 TÜM İŞLEMLER TAMAMLANDI")
    print(f"Toplam dosya sayısı: {len(python_files)}")
    print(f"{'='*80}")

if __name__ == "__main__":
    main()

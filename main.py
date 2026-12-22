# main.py

import os
from src.file_reader import read_dna_file
from src.validator import validate_dna
from src.analyzer import analyze_dna
from src.ai_agent import generate_genetic_report

def run_pipeline(file_path):
    print("\n=== BioGen-TR Analiz Başlatılıyor ===")
    print(f"Hedef Dosya: {file_path}\n")

    # 1. Aşama: Dosya Okuma
    print("[1/4] Dosya okunuyor...")
    sequence = read_dna_file(file_path)
    if sequence.startswith("HATA"):
        print(sequence)
        return
    print("✓ Dosya başarıyla belleğe alındı.\n")

    # 2. Aşama: Veri Doğrulama
    print("[2/4] Veri doğrulanıyor...")
    try:
        validate_dna(sequence)
        print("✓ DNA dizilimi geçerli.\n")
    except ValueError as e:
        print(f"✗ DOĞRULAMA HATASI: {e}")
        return 

    # 3. Aşama: Analiz
    print("[3/4] İstatistikler hesaplanıyor...")
    results = analyze_dna(sequence)
    print("✓ Hesaplama tamamlandı.\n")
    
    # 4. Aşama: Yapay Zekâ Literatür Özeti
    print("[4/4] Yapay Zekâ literatür analizi yapıyor (Lütfen bekleyin)...")
    ai_report = generate_genetic_report(sequence, results)
    print("✓ Yapay Zekâ analizi tamamlandı.\n")
    
    # Çıktıları Birleştirme
    final_report = (
        "=== BioGen-TR Analiz Raporu ===\n"
        f"Hedef Dosya: {file_path}\n\n"
        "--- YEREL İSTATİSTİKLER ---\n"
        f"Toplam Uzunluk   : {results['uzunluk']} baz\n"
        f"Adenin (A) Oranı : % {results['A']}\n"
        f"Timin (T) Oranı  : % {results['T']}\n"
        f"Guanin (G) Oranı : % {results['G']}\n"
        f"Sitozin (C) Oranı: % {results['C']}\n\n"
        "--- YAPAY ZEKÂ LİTERATÜR ÖZETİ ---\n"
        f"{ai_report}\n"
        "===============================\n"
    )
    
    # Ekrana Yazdırma
    print(final_report)
    
    # FR-05 Gereksinimi: Dosyaya Kaydetme
    rapor_yolu = "rapor.txt"
    try:
        with open(rapor_yolu, "w", encoding="utf-8") as f:
            f.write(final_report)
        print(f"[BAŞARILI] Rapor '{rapor_yolu}' adlı belgeye kaydedildi!")
    except Exception as e:
        print(f"[UYARI] Rapor dosyaya kaydedilemedi: {e}")

if __name__ == "__main__":
    # Test için data klasöründeki dosyamızı kullanıyoruz
    test_dosyasi = "data/ornek.txt"
    run_pipeline(test_dosyasi)
# tests/test_biogen.py

import pytest
from src.validator import validate_dna
from src.analyzer import analyze_dna

# --- TC-02: Geçerli DNA Doğrulama Testi ---
def test_gecerli_dna_dogrulama():
    # Beklenti: Sadece A,T,G,C içeren dizi hata fırlatmamalıdır
    saglam_dna = "ATGCGTAC"
    assert validate_dna(saglam_dna) == True

# --- TC-03: Hata Yakalama (Olumsuz Veri) Testi ---
def test_hatali_dna_yakalama():
    # Beklenti: İçinde Z ve rakam olan dizi ValueError fırlatmalıdır
    hatali_dna = "ATGCZ123"
    with pytest.raises(ValueError) as hata_bilgisi:
        validate_dna(hatali_dna)
    
    # Hata mesajının içinde gerçekten 'Geçersiz nükleotit' yazıyor mu kontrol edelim
    assert "Geçersiz nükleotit" in str(hata_bilgisi.value)

# --- TC-04: Matematiksel Hesaplama Testi ---
def test_istatistik_hesaplama():
    # Veri: 2 tane A, 2 tane T, 0 G, 0 C (Toplam 4)
    test_dizisi = "AATT"
    sonuclar = analyze_dna(test_dizisi)
    
    # Beklentiler
    assert sonuclar['uzunluk'] == 4
    assert sonuclar['A'] == 50.0
    assert sonuclar['T'] == 50.0
    assert sonuclar['G'] == 0.0
    assert sonuclar['C'] == 0.0

# --- TC-05: Sınır Değer (Boş Veri) Testi ---
def test_bos_dna_hesaplama():
    # Beklenti: Boş veri gelirse program çökmeyip sıfırları dönmelidir
    sonuclar = analyze_dna("")
    
    assert sonuclar['uzunluk'] == 0
    assert sonuclar['A'] == 0.0
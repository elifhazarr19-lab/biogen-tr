# src/validator.py

def validate_dna(sequence):
    """
    DNA diziliminde geçersiz karakter olup olmadığını kontrol eder.
    Sadece A, T, G, C harflerine izin verilir.
    """
    if not sequence:
        raise ValueError("DNA dizilimi boş olamaz!")

    # İzin verilen geçerli harfler kümesi
    valid_chars = set("ATGC")
    
    # Bize gelen dizilimdeki benzersiz harfleri bulalım
    sequence_chars = set(sequence)
    
    # Bize gelen harflerden, geçerli harfleri çıkaralım
    # Geriye bir harf kalırsa, o harf geçersiz demektir!
    invalid_chars = sequence_chars - valid_chars
    
    if invalid_chars:
        # Geçersiz harfleri virgülle yan yana yazdıralım
        bad_chars_str = ", ".join(invalid_chars)
        raise ValueError(f"Geçersiz nükleotit tespit edildi: {bad_chars_str}")
    
    return True

# Sadece bu dosyayı test etmek için basit bir blok:
if __name__ == "__main__":
    saglam_dna = "ATGCGTAC"
    hatali_dna = "ATGCXZTAC1"  # İçinde X, Z ve 1 var
    
    print("1. Sağlam DNA Testi Başlıyor...")
    try:
        validate_dna(saglam_dna)
        print("Sonuç: DNA dizilimi geçerli, sorun yok! ✓\n")
    except ValueError as e:
        print(f"HATA: {e}\n")
        
    print("2. Hatalı DNA Testi Başlıyor...")
    try:
        validate_dna(hatali_dna)
        print("Sonuç: DNA dizilimi geçerli, sorun yok! ✓\n")
    except ValueError as e:
        print(f"YAKALANAN HATA: {e} ✗ (Program çökmedi, hatayı kontrol altına aldık!)")
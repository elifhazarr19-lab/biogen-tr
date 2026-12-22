# src/analyzer.py

def analyze_dna(sequence):
    """
    Geçerli bir DNA diziliminin uzunluğunu ve 
    A, T, G, C nükleotitlerinin yüzdelik oranlarını hesaplar.
    """
    total_length = len(sequence)
    
    # Boş bir veri gelirse hataya (sıfıra bölünme hatası) düşmemek için kontrol
    if total_length == 0:
        return {"uzunluk": 0, "A": 0.0, "T": 0.0, "G": 0.0, "C": 0.0}
        
    # Python'un count() metodu ile her harften kaç tane olduğunu sayıyoruz
    count_A = sequence.count('A')
    count_T = sequence.count('T')
    count_G = sequence.count('G')
    count_C = sequence.count('C')
    
    # Yüzdelik oranları hesaplıyoruz ve virgülden sonra 2 basamağa yuvarlıyoruz (round)
    percent_A = round((count_A / total_length) * 100, 2)
    percent_T = round((count_T / total_length) * 100, 2)
    percent_G = round((count_G / total_length) * 100, 2)
    percent_C = round((count_C / total_length) * 100, 2)
    
    # Sonuçları diğer modüllerde kolay kullanabilmek için bir sözlük (dictionary) olarak döndürüyoruz
    return {
        "uzunluk": total_length,
        "A": percent_A,
        "T": percent_T,
        "G": percent_G,
        "C": percent_C
    }

# Sadece bu dosyayı test etmek için basit bir blok:
if __name__ == "__main__":
    # Test için 10 harfli bir DNA kullanıyoruz: 3 tane A, 3 tane T, 2 tane G, 2 tane C
    ornek_dna = "ATGCATGCAT" 
    
    print(f"İncelenen DNA: {ornek_dna}")
    sonuclar = analyze_dna(ornek_dna)
    
    print("\n--- ANALİZ SONUÇLARI ---")
    print(f"Toplam Uzunluk   : {sonuclar['uzunluk']} baz")
    print(f"Adenin (A) Oranı : % {sonuclar['A']}")
    print(f"Timin (T) Oranı  : % {sonuclar['T']}")
    print(f"Guanin (G) Oranı : % {sonuclar['G']}")
    print(f"Sitozin (C) Oranı: % {sonuclar['C']}")
# src/file_reader.py

def read_dna_file(file_path):
    """
    Verilen dosya yolundaki DNA metnini okur.
    Satır atlamalarını temizleyerek tek bir string olarak döndürür.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            # Tüm satırları oku, sağındaki/solundaki boşlukları (ve \n) temizle
            lines = file.readlines()
            
            # Satırları birleştirip tek bir DNA zinciri yapalım
            # Upper ile hepsini büyük harfe çevirelim ki veri standart olsun
            dna_sequence = "".join([line.strip().upper() for line in lines])
            
            return dna_sequence
            
    except FileNotFoundError:
        return "HATA: Dosya bulunamadı. Lütfen dosya yolunu kontrol edin."
    except Exception as e:
        return f"HATA: Beklenmeyen bir hata oluştu: {str(e)}"

# Sadece bu dosyayı test etmek için basit bir blok:
if __name__ == "__main__":
    # Örnek dosyayı okumayı deneyelim (data klasörünün içindeki ornek.txt)
    sonuc = read_dna_file("../data/ornek.txt")
    print("Okunan DNA Dizilimi:")
    print(sonuc)
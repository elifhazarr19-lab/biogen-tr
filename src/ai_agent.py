# src/ai_agent.py

import os
from google import genai
from dotenv import load_dotenv

# .env dosyasındaki gizli şifreleri belleğe yükler
load_dotenv()

# API anahtarını güvenli bir şekilde alıyoruz
API_KEY = os.getenv("GEMINI_API_KEY")

def generate_genetic_report(sequence, stats):
    """
    DNA istatistiklerini ve dizilimi Gemini API'ye gönderir.
    Akademik ve Türkçe bir özet raporu alır.
    """
    if not API_KEY or API_KEY == "senin_gemini_api_anahtarin_buraya_gelecek":
        return "UYARI: Geçerli bir API Anahtarı (GEMINI_API_KEY) bulunamadı. Yapay Zekâ analizi atlandı."

    try:
        # Yeni nesil Google GenAI istemcisini başlatıyoruz
        client = genai.Client(api_key=API_KEY)
        
        # Yapay Zekâya vereceğimiz komut (System Prompt)
        prompt = f"""
        Sen uzman bir biyoinformatik asistanısın. Bana verilen şu DNA istatistiklerini incele:
        - Toplam Uzunluk: {stats['uzunluk']} baz
        - A (Adenin): %{stats['A']}
        - T (Timin): %{stats['T']}
        - G (Guanin): %{stats['G']}
        - C (Sitozin): %{stats['C']}
        
        DNA diziliminin başlangıcı: {sequence[:50]}...
        
        Lütfen 3 paragrafı geçmeyecek şekilde, akademik bir Türkçe ile şu soruları cevapla:
        1. Bu GC oranı (%{stats['G'] + stats['C']}) biyolojik olarak ne anlama gelir? (Örn: Isıya dayanıklılık).
        2. Bu kadar kısa bir DNA dizilimi gerçek dünyada ne için kullanılıyor olabilir? (Örn: Primer tasarımı, sentetik biyoloji).
        """
        
        # Google'ın en güncel modeline (Gemini 2.0) isteği gönderiyoruz
       # Google'ın en güncel modeline (Gemini 2.0) isteği gönderiyoruz
        # Google'ın en güncel modeline (Gemini 3.8) isteği gönderiyoruz
        response = client.models.generate_content(
            model='gemini-3.8-flash',
            contents=prompt
        )
        
        return response.text
        
    except Exception as e:
        # Eğer internet koparsa veya API çökerse programımız çökmesin (Hata Yönetimi)
        return f"HATA: Yapay Zekâ servisine ulaşılamadı. Detay: {str(e)}"

# Sadece bu dosyayı test etmek için
if __name__ == "__main__":
    ornek_stats = {"uzunluk": 27, "A": 22.2, "T": 29.6, "G": 25.9, "C": 22.2}
    ornek_dna = "ATGCGTACGTACGTAGCTGCTAGCTAG"
    
    print("Yapay Zekâya bağlanılıyor (Yeni GenAI Kütüphanesi ile), lütfen bekleyin...")
    rapor = generate_genetic_report(ornek_dna, ornek_stats)
    print("\n--- YZ RAPORU ---")
    print(rapor)
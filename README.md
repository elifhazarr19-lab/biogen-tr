# 🧬 BioGen-TR: Yapay Zekâ Destekli Genetik Veri Asistanı

BioGen-TR, biyoinformatik araştırmacıları ve öğrencileri için tasarlanmış, yerel DNA dizilim analizini **Gemini 3.8 Flash** yapay zekâ modeliyle birleştiren uçtan uca test edilmiş bir CLI (Komut Satırı) aracıdır.

## 🚀 Teknolojik Deprem (Y Combinator & RFS Uyumu)
Bu proje, Y Combinator'ın **"Tech in Bio"** ve **"Healthcare"** RFS (Requests for Startups) çağrılarına yanıt olarak, 2026 sonrası yapay zekâ entegre laboratuvar araçları vizyonuyla geliştirilmiştir. 

## ✨ Yenilikçi Özellikler (Clone vs. İnovasyon)
- **Clone Özellikler:** DNA okuma, uzunluk ve Nükleotit (A, T, G, C) % analizi.
- **Yenilikçi Özellik 1 (Hata Direnci):** Bozuk DNA dosyalarında çökmeyi (crash) engelleyen Akıllı Veri Doğrulama (Validator) modülü.
- **Yenilikçi Özellik 2 (YZ Asistanı):** İstatistikleri kullanarak literatür taraması yapan ve Türkçe akademik özet sunan AI Agent.

## ⚙️ Kurulum ve Çalıştırma
1. Depoyu klonlayın ve klasöre girin: `cd biogen-tr`
2. Gereksinimleri yükleyin: `pip install -r requirements.txt`
3. Kök dizinde bir `.env` dosyası oluşturun ve içine `GEMINI_API_KEY=sizin_anahtariniz` yazın.
4. Programı çalıştırın: `python main.py`

## 🧪 Yazılım Testleri
Proje `pytest` ile birim (unit) testlerine tabi tutulmuştur. Testleri çalıştırmak için:
```bash
python -m pytest -v
```

4 test vardır: geçerli DNA, hatalı DNA, istatistik hesabı ve boş veri.

![Test sonuçları](docs/testler.png)

## 📄 Örnek Çıktı
Program raporu ekrana yazar ve `rapor.txt` dosyasına kaydeder. Örnek girdi `data/ornek.txt`, örnek çıktı [`rapor.txt`](rapor.txt) dosyasındadır.

![Örnek çalışma](docs/calisma.png)

## 📁 Proje Yapısı
- `main.py`: Okuma, doğrulama, analiz ve raporlama akışı
- `src/file_reader.py`: DNA dosyasını okur
- `src/validator.py`: Geçersiz karakterleri yakalar
- `src/analyzer.py`: Uzunluk ve A, T, G, C yüzdelerini hesaplar
- `src/ai_agent.py`: Gemini ile Türkçe özet üretir
- `tests/test_biogen.py`: Birim testleri

API anahtarı repoda yoktur. `.env` dosyası `.gitignore` içindedir, şablonu `.env.example` dosyasındadır.

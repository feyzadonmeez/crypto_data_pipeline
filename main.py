import logging
import sys
from scripts.extract_data import fetch_crypto_data
from scripts.load_data import load_data_to_postgres
from scripts.transform_data import transform_and_load_analytics

# Log ayarları (Üretim ortamı standartlarına uygun izleme)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)

def run_pipeline():
    """
    Kripto Veri Boru Hattını Uçtan Uca Tetikler:
    1. Extract & Load: API'den veriyi çeker ve Staging tablosuna basar.
    2. Transform: Staging verilerini işler ve Analitik tabloya aktarır.
    """
    logging.info("🚀 Kripto Veri Pipeline'ı Başlatılıyor...")
    
    try:
        # Adım 1: Extract & Load (Ham Veri)
        logging.info("--- [1/2] Staging Katmanı: Veri Çekiliyor ve Yükleniyor ---")
        load_data_to_postgres()
        
        # Adım 2: Transform & Analytics (İşlenmiş Veri)
        logging.info("--- [2/2] Analitik Katmanı: Veriler Dönüştürülüyor ---")
        transform_and_load_analytics()
        
        logging.info("🎉 Boru Hattı İşlemi Başarıyla Tamamlandı!")

    except Exception as e:
        logging.error(f"❌ Boru Hattı Çalışırken Kritik Hata Oluştu: {e}")

if __name__ == "__main__":
    run_pipeline()
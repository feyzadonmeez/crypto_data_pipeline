import psycopg2
from psycopg2.extras import execute_values
from scripts.extract_data import fetch_crypto_data

# PostgreSQL Bağlantı Bilgileri (docker-compose.yml ile birebir aynı)
DB_CONFIG = {
    "dbname": "crypto_db",
    "user": "crypto_user",
    "password": "crypto_password",
    "host": "localhost",
    "port": "5433"  # 👈 Güncellediğimiz port!
}

def load_data_to_postgres():
    """
    API'den çekilen verileri PostgreSQL Staging tablosuna yükler.
    """
    # 1. Veriyi çek
    crypto_records = fetch_crypto_data()
    
    if not crypto_records:
        print("⚠️ Yüklenecek veri bulunamadı!")
        return

    # 2. Veritabanına bağlan ve ekle
    insert_query = """
        INSERT INTO staging_crypto (
            id, symbol, name, current_price_usd, market_cap_usd, 
            volume_24h_usd, price_change_24h_pct, extracted_at
        ) VALUES %s;
    """
    
    # Veriyi tuple yapısına getiriyoruz
    records_to_insert = [
        (
            coin['id'],
            coin['symbol'],
            coin['name'],
            coin['current_price_usd'],
            coin['market_cap_usd'],
            coin['volume_24h_usd'],
            coin['price_change_24h_pct'],
            coin['extracted_at']
        )
        for coin in crypto_records
    ]

    try:
        print("🔌 PostgreSQL veritabanına bağlanılıyor...")
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()

        # Toplu ekleme (Batch Insert) yaparak performansı optimize ediyoruz
        execute_values(cursor, insert_query, records_to_insert)
        
        conn.commit()
        print(f"✅ Başarıyla {len(records_to_insert)} adet kayıt 'staging_crypto' tablosuna aktarıldı!")

        cursor.close()
        conn.close()

    except Exception as e:
        print(f"❌ Veritabanına Yükleme Hatası: {e}")

if __name__ == "__main__":
    load_data_to_postgres()
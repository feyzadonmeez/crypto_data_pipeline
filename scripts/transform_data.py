import psycopg2
import pandas as pd
from psycopg2.extras import execute_values

# Veritabanı Bağlantı Bilgileri
DB_CONFIG = {
    "dbname": "crypto_db",
    "user": "crypto_user",
    "password": "crypto_password",
    "host": "localhost",
    "port": "5433"
}

def transform_and_load_analytics():
    """
    Staging tablosundaki ham verileri çeker, türetilmiş metrikler (Pazar Payı,
    Likidite Oranı, Duyarlılık Etiketi) hesaplar ve crypto_analytics tablosuna yazar.
    """
    try:
        print("🔌 PostgreSQL veritabanına bağlanılıyor...")
        conn = psycopg2.connect(**DB_CONFIG)

        # 1. Staging tablosundaki ham verileri Pandas DataFrame'e oku
        query = "SELECT * FROM staging_crypto;"
        df = pd.read_sql(query, conn)

        if df.empty:
            print("⚠️ Staging tablosunda işlenecek veri bulunamadı!")
            return

        print("⚡ Veri dönüştürme (Transformation) işlemleri başlatılıyor...")

        # 2. İş Metriklerinin Hesaplanması (Feature Engineering)
        
        # A) Pazar Payı (%): Coin Piyasa Değeri / Toplam Çekilen Piyasa Değeri
        total_market_cap = df['market_cap_usd'].sum()
        df['market_cap_share_pct'] = (df['market_cap_usd'] / total_market_cap) * 100

        # B) Likidite Oranı: 24s Hacim / Piyasa Değeri
        df['volume_to_market_cap_ratio'] = df['volume_24h_usd'] / df['market_cap_usd']

        # C) Piyasa Duyarlılığı (Market Sentiment)
        df['market_sentiment'] = df['price_change_24h_pct'].apply(
            lambda x: 'BULLISH' if x >= 0 else 'BEARISH'
        )

        # Analitik tablo için gerekli sütunları seçelim
        analytics_df = df[[
            'id', 'symbol', 'name', 'current_price_usd',
            'market_cap_share_pct', 'volume_to_market_cap_ratio',
            'market_sentiment', 'extracted_at'
        ]].copy()

        cursor = conn.cursor()

        # 3. Analitik Tabloyu Otomatik Oluştur (Data Mart / Target Table)
        create_table_query = """
        CREATE TABLE IF NOT EXISTS crypto_analytics (
            id VARCHAR(50),
            symbol VARCHAR(10),
            name VARCHAR(100),
            current_price_usd NUMERIC(18, 4),
            market_cap_share_pct NUMERIC(6, 2),
            volume_to_market_cap_ratio NUMERIC(10, 6),
            market_sentiment VARCHAR(10),
            extracted_at TIMESTAMP WITH TIME ZONE,
            transformed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
        );
        """
        cursor.execute(create_table_query)

        # 4. İşlenmiş Veriyi Analitik Tabloya Yaz
        records = [tuple(x) for x in analytics_df.to_numpy()]
        insert_query = """
        INSERT INTO crypto_analytics (
            id, symbol, name, current_price_usd,
            market_cap_share_pct, volume_to_market_cap_ratio,
            market_sentiment, extracted_at
        ) VALUES %s;
        """
        execute_values(cursor, insert_query, records)
        conn.commit()

        print(f"✅ {len(records)} adet analitik veri 'crypto_analytics' tablosuna başarıyla kaydedildi!")

        cursor.close()
        conn.close()

    except Exception as e:
        print(f"❌ Transformation Hatası: {e}")

if __name__ == "__main__":
    transform_and_load_analytics()

# Crypto Data Pipeline (ELT)

CoinGecko API üzerinden çekilen kripto para verilerini PostgreSQL veritabanına aktaran ve Pandas ile analitik metrikler türeten bir veri boru hattı (data pipeline) projesidir.

## Teknolojiler

* Python 3.13
* PostgreSQL 15
* Docker / Docker Compose
* Pandas
* psycopg2

## Sistem Mimarisi

```text
[ CoinGecko API ]
       |
       v (Extract)
[ Python Script ]
       |
       v (Load - Batch Insert)
[ PostgreSQL (Docker) ] -> staging_crypto tablosu
       |
       v (Transform - Feature Engineering)
[ Pandas ]
       |
       v (Load - Final Analytics)
[ PostgreSQL (Docker) ] -> crypto_analytics tablosu

```

## Veri Modeli ve Dönüşüm Adımları

Projede iki katmanlı bir veri mimarisi kullanılmıştır:

1. Staging Katmanı (staging_crypto):
API'den çekilen ham verileri (coin adı, sembol, anlık fiyat, piyasa değeri, 24 saatlik hacim) olduğu gibi saklar.
2. Analitik Katmanı (crypto_analytics):
Pandas ile işlenerek türetilen metrikleri barındırır:
* market_cap_share_pct: Coinin çekilen toplam piyasa değeri içindeki yüzde payı.
* volume_to_market_cap_ratio: Likidite oranı (24 saatlik hacim / piyasa değeri).
* market_sentiment: Son 24 saatlik fiyat değişimine göre atanan duyarlılık etiketi (BULLISH / BEARISH).



## Kurulum ve Çalıştırma

1. Repoyu klonlayın ve proje dizinine geçin:

```bash
git clone [https://github.com/KULLANICI_ADIN/crypto_data_pipeline.git](https://github.com/KULLANICI_ADIN/crypto_data_pipeline.git)
cd crypto_data_pipeline

```

2. Sanal ortamı oluşturun ve bağımlılıkları yükleyin:

```bash
python -m venv .venv

# Windows (PowerShell):
.\.venv\Scripts\Activate

# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt

```

3. Veritabanını Docker ile başlatın:

```bash
docker compose up -d

```

4. Boru hattını çalıştırın:

```bash
python main.py

```

5. Veritabanı sorgusu ile sonuçları doğrulayın:

```bash
docker exec -it crypto_postgres psql -U crypto_user -d crypto_db -c "SELECT symbol, current_price_usd, market_cap_share_pct, market_sentiment FROM crypto_analytics LIMIT 5;"

```

## Klasör Yapısı

```text
crypto_data_pipeline/
├── sql/
│   └── init.sql             # Staging tablosu kurulum SQL scripti
├── scripts/
│   ├── extract_data.py      # API veri çekme işlemleri
│   ├── load_data.py         # Staging tablosuna veri aktarımı
│   └── transform_data.py    # Pandas ile veri dönüşümü ve analitik tabloya yazma
├── docker-compose.yml       # PostgreSQL konteyner yapılandırması
├── main.py                  # Pipeline ana çalıştırıcı
├── requirements.txt         # Proje bağımlılıkları
└── README.md                # Proje dokümantasyonu

```

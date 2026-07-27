# End-to-End Crypto Data Pipeline (ELT)

Uçtan uca tasarlanmış, **CoinGecko API**'sinden canlı kripto para verilerini çeken, **Docker** konteynerinde çalışan **PostgreSQL** veritabanına aktaran ve **Pandas** ile iş zekası metrikleri türeten modüler bir Veri Boru Hattı (Data Pipeline) projesidir.

---

##  Kullanılan Teknolojiler

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Container-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Git](https://img.shields.io/badge/Git-Version%20Control-F05032?style=for-the-badge&logo=git&logoColor=white)

---

## Sistem Mimarisi

```text
[ Live CoinGecko API ]
          │
          ▼ (Extract)
  [ Python Script ]
          │
          ▼ (Load - Batch Insert)
[ Docker Container: PostgreSQL ] ➔ (staging_crypto Table)
          │
          ▼ (Transform - Feature Engineering)
    [ Pandas Data ]
          │
          ▼ (Load - Final Analytics)
[ Docker Container: PostgreSQL ] ➔ (crypto_analytics Table)

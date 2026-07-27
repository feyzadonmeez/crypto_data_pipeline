import requests
import json
from datetime import datetime

# CoinGecko ücretsiz API uç noktası (Endpoint)
COINGECKO_URL = "https://api.coingecko.com/api/v3/coins/markets"

def fetch_crypto_data():
    """
    CoinGecko API'sinden belirli kripto paraların canlı verilerini çeker.
    """
    # Takip etmek istediğimiz kripto paralar ve parametreler
    params = {
        'vs_currency': 'usd',
        'ids': 'bitcoin,ethereum,solana,cardano,ripple',
        'order': 'market_cap_desc',
        'per_page': 10,
        'page': 1,
        'sparkline': False
    }

    try:
        print("🌐 API'ye istek gönderiliyor...")
        response = requests.get(COINGECKO_URL, params=params, timeout=10)
        
        # İstek başarılı mı kontrol et (HTTP status 200)
        response.raise_for_status()
        
        data = response.json()
        print(f"✅ Başarılı! {len(data)} adet kripto para verisi çekildi.")
        
        # Çekilen veriyi ekran çıktısında daha net görmek için düzenleyelim
        parsed_data = []
        for coin in data:
            parsed_data.append({
                'id': coin['id'],
                'symbol': coin['symbol'].upper(),
                'name': coin['name'],
                'current_price_usd': coin['current_price'],
                'market_cap_usd': coin['market_cap'],
                'volume_24h_usd': coin['total_volume'],
                'price_change_24h_pct': coin['price_change_percentage_24h'],
                'extracted_at': datetime.utcnow().isoformat()  # Verinin çekildiği zaman damgası
            })
            
        return parsed_data

    except requests.exceptions.RequestException as e:
        print(f"❌ API İstek Hatası: {e}")
        return None

if __name__ == "__main__":
    # Script doğrudan çalıştırıldığında test et
    crypto_records = fetch_crypto_data()
    if crypto_records:
        print("\n--- Çekilen Örnek Veri (İlk Eleman) ---")
        print(json.dumps(crypto_records[0], indent=4))
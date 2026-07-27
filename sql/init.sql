-- Ham verilerin tutulacağı Staging tablosu
CREATE TABLE IF NOT EXISTS staging_crypto (
    id VARCHAR(50),
    symbol VARCHAR(10),
    name VARCHAR(100),
    current_price_usd NUMERIC(18, 4),
    market_cap_usd NUMERIC(20, 2),
    volume_24h_usd NUMERIC(20, 2),
    price_change_24h_pct NUMERIC(8, 4),
    extracted_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
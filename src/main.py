from pathlib import Path

import yfinance as yf
import pandas as pd


# Figyelt szimbólumok (részvények és kripto)
symbols = ["NVDA", "AAPL", "TSLA", "BTC-USD"]

# Kimeneti mappa: projektgyökér/data/
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
OUTPUT_FILE = DATA_DIR / "market_data.csv"


def get_stock_data(symbol):
    """Lekéri egy szimbólum cégnevét és aktuális árát."""
    ticker = yf.Ticker(symbol)

    data = ticker.info

    # Yahoo Finance különböző mezőket ad vissza — először currentPrice, majd regularMarketPrice
    current_price = (
        data.get("currentPrice")
        or data.get("regularMarketPrice")
    )

    company_name = data.get("shortName")

    stock_info = {
        "symbol": symbol,
        "company": company_name,
        "price": current_price
    }

    return stock_info


market_data = []

for symbol in symbols:
    stock_data = get_stock_data(symbol)

    market_data.append(stock_data)


for stock in market_data:
    print(f"{stock['symbol']} | {stock['company']} | ${stock['price']}")


df = pd.DataFrame(market_data)

DATA_DIR.mkdir(exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)

print(f"\nPiaci adatok elmentve: {OUTPUT_FILE}")

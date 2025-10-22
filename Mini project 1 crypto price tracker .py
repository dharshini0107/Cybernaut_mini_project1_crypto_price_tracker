from pycoingecko import CoinGeckoAPI # pyright: ignore[reportMissingImports]
import pandas as pd
import matplotlib.pyplot as plt
import time

# Initialize CoinGecko API client
cg = CoinGeckoAPI()

def fetch_prices():
    print("🔄 Fetching live prices...")
    coins = cg.get_coins_markets(vs_currency='usd', per_page=100, page=1)
    data = []

    for coin in coins:
        name = coin['name']
        price = coin['current_price']
        change_24h = coin['price_change_percentage_24h']
        market_cap = coin['market_cap']
        print(f"✅ {name}: ${price}")
        data.append([name, price, change_24h, market_cap])

    return pd.DataFrame(data, columns=["Name", "Price", "24h Change (%)", "Market Cap"])

def save_to_csv(df):
    df.to_csv("live_crypto_prices.csv", index=False)
    print("📁 Data saved to live_crypto_prices.csv")

def visualize_top10(df):
    top10 = df.sort_values(by="Price", ascending=False).head(10)
    plt.bar(top10["Name"], top10["Price"])
    plt.xticks(rotation=45)
    plt.title("Top 10 Cryptocurrency Prices")
    plt.ylabel("Price (USD)")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    while True:
        df = fetch_prices()
        save_to_csv(df)
        visualize_top10(df)
        print("⏳ Waiting 60 seconds before next update...\n")
        time.sleep(60)
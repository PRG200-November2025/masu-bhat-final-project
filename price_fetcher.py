import requests

URL = "https://www.nepalipaisa.com/api/GetStockLive?stockSymbol=&_=1765636859255"

def get_live_prices():
    prices = {}
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        data = response.json()

        stocks = data.get("result", {}).get("stocks", [])
        if not stocks:
            print("No stock data found")
            return prices

        for stock in stocks:
            symbol = stock.get("stockSymbol")
            price = stock.get("closingPrice")
            if symbol and price is not None:
                prices[symbol] = float(price)

    except requests.exceptions.RequestException as e:
        print("Network error:", e)
    except Exception as e:
        print("Error parsing data:", e)

    return prices

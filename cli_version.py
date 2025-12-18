from final_project.price_fetcher import get_live_prices

symbol = input("Enter stock symbol: ").upper()
target = float(input("Enter target price: "))

prices = get_live_prices()
current = prices.get(symbol)

if current:
    print(f"Current price of {symbol}: {current}")
    if current >= target:
        print("Target reached!")
    else:
        print("Target not reached")
else:
    print("Stock not found")

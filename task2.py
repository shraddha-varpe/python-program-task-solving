stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 300
}

total_investment = 0

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stock_prices:
        value = stock_prices[name] * quantity
        total_investment += value
        print(name, "Investment Value:", value)
    else:
        print("Stock not available")

print("Total Investment Value:", total_investment)
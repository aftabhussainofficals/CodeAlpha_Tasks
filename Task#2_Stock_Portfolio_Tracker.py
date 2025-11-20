stock_prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 340, "AMZN": 150}

portfolio = {}
print("Enter your stock portfolio:")
for stock in stock_prices:
    while True:
        try:
            quantity = int(input(f"Enter quantity for {stock}: "))
            portfolio[stock] = quantity
            break
        except:
            print("Please enter a valid number.")

total_value = 0
print("\nPortfolio Summary:")
print("Stock | Quantity | Price | Value")
print("-" * 35)
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = quantity * price
    total_value += value
    print(f"{stock:5} | {quantity:8} | ${price:5} | ${value:6}")

print(f"\nTotal Portfolio Value: ${total_value}")

with open("portfolio.txt", "w") as f:
    f.write("Stock Portfolio Summary\n")
    f.write("=" * 25 + "\n")
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = quantity * price
        f.write(f"{stock}: {quantity} shares @ ${price} = ${value}\n")
    f.write(f"\nTotal Value: ${total_value}")

print("Portfolio saved to portfolio.txt")
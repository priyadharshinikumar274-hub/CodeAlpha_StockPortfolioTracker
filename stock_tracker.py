# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 190,
    "MSFT": 420
}

portfolio = {}

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    stock = input("\nEnter stock name (or done to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Enter a valid quantity!")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

# Calculate total investment
total = 0

print("\n===== YOUR PORTFOLIO =====")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    print(stock, "Quantity:", quantity,
          "Investment:", investment)

    total += investment

print("\nTotal Investment:", total)

# Save portfolio into a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Report\n")
    file.write("----------------------\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = {investment}\n")

    file.write(f"\nTotal Investment: {total}")

print("\nPortfolio saved successfully!")

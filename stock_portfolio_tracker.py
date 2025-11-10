# Stock Portfolio Tracker

# Step 1: Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 360
}

portfolio = {}

print("📈 Welcome to the Stock Portfolio Tracker!")
print("Enter your stock symbols and quantities below.")
print("Type 'done' when finished.\n")

# Step 2: Take user input
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("❌ Stock not found in price list. Try again.")
        continue
    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
        portfolio[stock] = portfolio.get(stock, 0) + quantity
    except ValueError:
        print("❌ Please enter a valid number.")

# Step 3: Calculate total investment
total_investment = 0
print("\n📊 Your Portfolio Summary:")
print("-----------------------------")
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    total_investment += value
    print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}")

print("-----------------------------")
print(f"💰 Total Investment Value: ${total_investment}")

# Step 4: Save to file
save = input("\nDo you want to save this summary to a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio_summary.txt", "w") as file:
        file.write("Stock,Quantity,Price,Value\n")
        for stock, qty in portfolio.items():
            value = qty * stock_prices[stock]
            file.write(f"{stock},{qty},{stock_prices[stock]},{value}\n")
        file.write(f"\nTotal Investment: ${total_investment}")
    print("✅ Portfolio summary saved as 'portfolio_summary.txt'")

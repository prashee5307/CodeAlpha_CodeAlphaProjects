# Dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

total_investment = 0

print("📈 Stock Portfolio Tracker")

while True:
    stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("⚠ Stock not found.")
        continue

    quantity = int(input("Enter quantity: "))

    investment = stock_prices[stock_name] * quantity
    total_investment += investment

    print(f"✅ Added {stock_name}")
    print(f"Investment for {stock_name}: ${investment}")

print("\n💰 Total Investment Value: $", total_investment)

# Optional: Save result to a text file
save = input("Do you want to save the result to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_result.txt", "w") as file:
        file.write(f"Total Investment Value: ${total_investment}")

    print("✅ Result saved to portfolio_result.txt")
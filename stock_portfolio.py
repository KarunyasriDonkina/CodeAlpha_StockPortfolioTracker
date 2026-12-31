
# CodeAlpha Internship - Task 2
# Stock Portfolio Tracker

# Manually defined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}

print("=" * 40)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 40)

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Get stock details from the user
while True:
    stock_name = input("\nEnter stock name (or DONE to finish): ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Please choose an available stock.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    print(f"{quantity} shares of {stock_name} added successfully!")

# Calculate and display portfolio value
print("\n" + "=" * 40)
print("         PORTFOLIO SUMMARY")
print("=" * 40)

total_investment = 0

summary = []

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    result = f"{stock}: {quantity} x ${price} = ${investment}"
    summary.append(result)
    print(result)

print("-" * 40)
print(f"Total Investment: ${total_investment}")
print("=" * 40)

# Save portfolio details to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("=" * 30 + "\n")

    for result in summary:
        file.write(result + "\n")

    file.write("-" * 30 + "\n")
    file.write(f"Total Investment: ${total_investment}\n")

print("\nPortfolio details saved to portfolio.txt")
print("Thank you for using Stock Portfolio Tracker!")

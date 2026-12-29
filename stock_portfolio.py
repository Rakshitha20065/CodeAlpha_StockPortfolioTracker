
# ==================================
# STOCK PORTFOLIO TRACKER
# CodeAlpha Python Internship
# ==================================

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 170
}

# Empty portfolio
portfolio = {}

total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

# Display available stocks
print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, ": $", price)

# Get user input
while True:

    stock_name = input(
        "\nEnter stock name (or DONE to finish): "
    ).upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Try again!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

        portfolio[stock_name] = (
            portfolio.get(stock_name, 0) + quantity
        )

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid whole number.")

# Display portfolio
print("\n========== PORTFOLIO ==========")

if not portfolio:
    print("No stocks added to portfolio.")

else:
    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        total_investment += investment

        print(
            stock,
            "| Quantity:", quantity,
            "| Price: $", price,
            "| Value: $", investment
        )

    print("\nTotal Investment: $", total_investment)

print("\nPortfolio displayed successfully!")
print("Thank you for using Stock Portfolio Tracker!")

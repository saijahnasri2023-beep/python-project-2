
# CodeAlpha Internship - Project 2
# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

# Store portfolio details
portfolio = {}

print("=" * 40)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 40)

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Get number of different stocks
n = int(input("\nHow many stocks do you want to buy? "))

# Get stock details
for i in range(n):
    stock = input("\nEnter stock name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            portfolio[stock] = portfolio.get(stock, 0) + quantity
            print("Stock added successfully!")
        else:
            print("Quantity must be greater than zero.")

    else:
        print("Stock not available!")

# Calculate total investment
total_investment = 0

print("\n" + "=" * 40)
print("          YOUR STOCK PORTFOLIO")
print("=" * 40)

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print("\nStock Name:", stock)
    print("Price: $", price)
    print("Quantity:", quantity)
    print("Investment: $", investment)

print("\n" + "=" * 40)
print("Total Investment: $", total_investment)
print("=" * 40)

# Save portfolio to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("-----------------------\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(
            f"{stock} - Quantity: {quantity}, "
            f"Investment: ${investment}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}\n")

print("\nPortfolio saved successfully in portfolio.txt")
print("Thank you for using Stock Portfolio Tracker!")


stock_prices = {
    "AAPL": 180.50,   
    "TSLA": 250.75, 
    "GOOGL": 140.25, 
    "MSFT": 378.90,   
    "AMZN": 178.35,  
    "META": 485.60,   
    "NFLX": 625.80,   
    "NVDA": 875.25   
}

print("\n")
print("     STOCK PORTFOLIO TRACKER")
print("\n")

portfolio = {}

number = int(input("How many different stocks do you want to add? "))

for i in range(number):

    print("\nStock", i + 1)

    stock_name = input("Enter stock name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))
        portfolio[stock_name] = quantity

    else:
        print("Stock not found! Try again.")

print("\n      YOUR PORTFOLIO      ")

total = 0

for stock in portfolio:

    price = stock_prices[stock]
    quantity = portfolio[stock]

    investment = price * quantity
    total = total + investment

    print(stock)
    print("Price: $", price)
    print("Quantity:", quantity)
    print("Investment: $", investment)
    print()

print("-----------------------\n")
print("Total Investment = $", total)

file = open("portfolio_report.txt", "w")

file.write("STOCK PORTFOLIO REPORT\n")
file.write("\n\n")

for stock in portfolio:

    price = stock_prices[stock]
    quantity = portfolio[stock]
    investment = price * quantity

    file.write(stock + "\n")
    file.write("Price: $" + str(price) + "\n")
    file.write("Quantity: " + str(quantity) + "\n")
    file.write("Investment: $" + str(investment) + "\n\n")

file.write("-----------------------\n")
file.write("Total Investment = $" + str(total))
file.close()

print("\nPortfolio report saved as 'portfolio_report.txt'")
import yfinance as yf 

portfolio = {}

print("📊 Advanced Stock Portfolio Tracker")
print("Type 'done' to finish entering stocks.\n")

# Input loop
while True:

    stock = input("Enter stock ticker (example: RELIANCE.NS, TCS.NS): ").upper()

    if stock == "DONE":
        break

    quantity = int(input("Enter quantity: "))
    buy_price = float(input("Enter purchase price per share (₹): "))

    portfolio[stock] = {
        "quantity": quantity,
        "buy_price": buy_price
    }

print("\n📈 Portfolio Summary")
print("------------------------------------")

total_value = 0
total_investment = 0

# Loop through portfolio
for stock, data in portfolio.items():

    ticker = yf.Ticker(stock)
    current_price = ticker.info["regularMarketPrice"]

    quantity = data["quantity"]
    buy_price = data["buy_price"]

    investment = quantity * buy_price
    current_value = quantity * current_price
    profit_loss = current_value - investment

    total_value += current_value
    total_investment += investment

    print(f"\nStock: {stock}")
    print(f"Shares: {quantity}")
    print(f"Buy Price: ₹{buy_price}")
    print(f"Current Price: ₹{current_price}")
    print(f"Investment: ₹{investment}")
    print(f"Current Value: ₹{current_value}")
    print(f"Profit/Loss: ₹{profit_loss}")

print("\n------------------------------------")

total_profit = total_value - total_investment

print(f"💰 Total Investment: ₹{total_investment}")
print(f"📊 Current Portfolio Value: ₹{total_value}")
print(f"📈 Total Profit/Loss: ₹{total_profit}")     
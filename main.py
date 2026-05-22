# ==============================
# SMART STOCK PORTFOLIO TRACKER
# ==============================

# Dictionary of top company stocks and prices
stocks = {
    "AAPL": 180,
    "MSFT": 330,
    "GOOGL": 140,
    "AMZN": 145,
    "META": 300,
    "TSLA": 250,
    "NVDA": 900,
    "NFLX": 390,
    "AMD": 170,
    "INTC": 35,
    "IBM": 190,
    "ORCL": 125,
    "ADBE": 500,
    "CRM": 280,
    "UBER": 75,
    "SHOP": 80,
    "PYPL": 65,
    "SONY": 95,
    "BABA": 85,
    "DISNEY": 110,
    "NIKE": 98,
    "PEPSI": 175,
    "MCDONALDS": 290,
    "STARBUCKS": 88,
    "WALMART": 68,
    "SAMSUNG": 1500,
    "TCS": 4200,
    "INFY": 1500,
    "RELIANCE": 2900,
    "HDFCBANK": 1650,
    "ITC": 430,
    "SBIN": 820,
    "WIPRO": 520,
    "LT": 3600,
    "ASIANPAINT": 3100,
    "MARUTI": 12500,
    "TATAMOTORS": 980,
    "BAJFINANCE": 7200,
    "SUNPHARMA": 1700,
    "CISCO": 52,
    "SAP": 180,
    "QUALCOMM": 210,
    "BOEING": 185,
    "FORD": 12,
    "GM": 45,
    "JPMORGAN": 205,
    "VISA": 275,
    "MASTERCARD": 460,
    "COCACOLA": 62,
    "TOYOTA": 240
}

# Store portfolio details
portfolio = []

# Store total investment
total_investment = 0


# Function to display available stocks
def show_stocks():
    print("\n========== AVAILABLE STOCKS ==========\n")

    count = 0

    for stock, price in stocks.items():
        print(f"{stock:15} : ${price}")

        count += 1

    print("\n======================================")


# Function to buy stock
def buy_stock():
    global total_investment

    while True:

        stock_name = input(
            "\nEnter stock symbol (or type 'done'): "
        ).upper()

        # Exit condition
        if stock_name == "DONE":
            break

        # Check valid stock
        if stock_name not in stocks:
            print("❌ Stock not found! Please enter valid symbol.")
            continue

        # Quantity input with exception handling
        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("❌ Quantity must be greater than 0.")
                continue

        except ValueError:
            print("❌ Invalid quantity! Enter numbers only.")
            continue

        # Calculation
        price = stocks[stock_name]
        investment = price * quantity

        # Add to total
        total_investment += investment

        # Save data
        portfolio.append({
            "stock": stock_name,
            "quantity": quantity,
            "investment": investment
        })

        print(f"✅ Added {quantity} shares of {stock_name}")
        print(f"💰 Investment: ${investment}")


# Function to show portfolio summary
def show_summary():

    print("\n========== PORTFOLIO SUMMARY ==========\n")

    if len(portfolio) == 0:
        print("No stocks purchased.")
        return

    highest_stock = ""
    highest_value = 0

    total_quantity = 0

    for item in portfolio:

        stock = item["stock"]
        quantity = item["quantity"]
        investment = item["investment"]

        total_quantity += quantity

        print(f"{stock:15} | Shares: {quantity:<5} | Investment: ${investment}")

        # Find highest investment
        if investment > highest_value:
            highest_value = investment
            highest_stock = stock

    average_investment = total_investment / len(portfolio)

    print("\n======================================")
    print(f"📊 Total Stocks Purchased : {total_quantity}")
    print(f"💵 Total Investment Value : ${total_investment}")
    print(f"📈 Average Investment     : ${average_investment:.2f}")
    print(f"🏆 Highest Investment     : {highest_stock} (${highest_value})")


# Function to save portfolio to file
def save_to_file():

    file = open("portfolio_summary.txt", "w")

    file.write("===== PORTFOLIO SUMMARY =====\n\n")

    for item in portfolio:

        file.write(
            f"{item['stock']} | "
            f"Shares: {item['quantity']} | "
            f"Investment: ${item['investment']}\n"
        )

    file.write("\n================================\n")
    file.write(f"Total Investment: ${total_investment}\n")

    file.close()

    print("\n📁 Portfolio saved to 'portfolio_summary.txt'")


# Main Program
print("\n======================================")
print("📈 SMART STOCK PORTFOLIO TRACKER 📈")
print("======================================")

show_stocks()

buy_stock()

show_summary()

save_to_file()

print("\nThank you for using the Smart Stock Portfolio Tracker! Happy Investing! 🚀")
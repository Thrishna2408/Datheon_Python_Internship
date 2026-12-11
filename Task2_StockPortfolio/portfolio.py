import csv
INPUT_FILE = "constituents.csv"
OUTPUT_FILE = "portfolio_summary.csv"
# Sample stock prices for demonstration
stock_prices = {
    "AAPL": 195.00,
    "MSFT": 420.00,
    "NVDA": 140.00,
    "AMZN": 210.00,
    "GOOGL": 175.00
}
def load_tickers():
    tickers = set()
    try:
        with open(INPUT_FILE, "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            for row in reader:
                ticker = row.get("Symbol")
                if ticker:
                    tickers.add(ticker.strip().upper())
    except FileNotFoundError:
        print("Error: constituents.csv not found!")
        return tickers
def play_tracker():
    valid_tickers = set(stock_prices.keys())
    portfolio = []
    print("\n===== STOCK PORTFOLIO PERFORMANCE TRACKER =====")
    print("\nAvailable sample stock prices:")
    print(stock_prices)
    while True:
        ticker = input("\nEnter stock ticker (or 'done' to finish): ").strip().upper()
        if ticker == "DONE":
            break
        if ticker not in valid_tickers:
            print("Invalid ticker! Enter a valid S&P 500 ticker.")
            continue
        if ticker not in stock_prices:
            print("Sample price unavailable for this stock.")
            continue
        try:
            buy_price = float(input("Enter buy price: "))
            quantity = int(input("Enter number of shares: "))
            if buy_price <= 0 or quantity <= 0:
                print("Enter positive values only!")
                continue
        except ValueError:
            print("Please enter valid numbers.")
            continue
        current_price = stock_prices[ticker]
        invested = buy_price * quantity
        current_value = current_price * quantity
        profit_loss = current_value - invested
        percentage = (profit_loss / invested) * 100
        portfolio.append({
            "Ticker": ticker,
            "Buy Price": buy_price,
            "Quantity": quantity,
            "Current Price": current_price,
            "Invested Amount": invested,
            "Current Value": current_value,
            "Profit/Loss": profit_loss,
            "Gain/Loss Percentage": percentage
        })
        print("Stock added successfully!")
    if not portfolio:
        print("\nNo stocks added to portfolio.")
        return
    print("\n========== PORTFOLIO SUMMARY ==========")
    total_invested = 0
    total_value = 0
    for stock in portfolio:
        print("\nStock:", stock["Ticker"])
        print("Buy Price: $", round(stock["Buy Price"], 2))
        print("Current Price: $", round(stock["Current Price"], 2))
        print("Quantity:", stock["Quantity"])
        print("Invested: $", round(stock["Invested Amount"], 2))
        print("Current Value: $", round(stock["Current Value"], 2))
        print("Profit/Loss: $", round(stock["Profit/Loss"], 2))
        print("Gain/Loss: ", round(stock["Gain/Loss Percentage"], 2), "%")
        total_invested += stock["Invested Amount"]
        total_value += stock["Current Value"]
    total_profit = total_value - total_invested
    total_percentage = (total_profit / total_invested) * 100
    print("\n========== TOTAL PORTFOLIO ==========")
    print("Total Invested: $", round(total_invested, 2))
    print("Total Current Value: $", round(total_value, 2))
    print("Total Profit/Loss: $", round(total_profit, 2))
    print("Overall Gain/Loss: ", round(total_percentage, 2), "%")
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        fieldnames = portfolio[0].keys()
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(portfolio)
    print("\nPortfolio saved successfully to", OUTPUT_FILE)
if __name__ == "__main__":
    play_tracker()

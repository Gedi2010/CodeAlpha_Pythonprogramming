def stock_tracker():
    stock_prices = {"AAPL": 180.0, "TSLA": 250.0, "GOOGL": 140.0, "AMZN": 175.0, "MSFT": 400.0}
    portfolio = {}
    print("--- Stock Portfolio Tracker ---")
    print("Available stocks:", stock_prices)

    while True:
        symbol = input("\nEnter stock symbol (or 'done' to finish): ").upper().strip()
        if symbol == 'DONE':
            break
        if symbol not in stock_prices:
            print("Stock not found. Options: AAPL, TSLA, GOOGL, AMZN, MSFT.")
            continue
        try:
            quantity = int(input(f"Enter quantity for {symbol}: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue
            portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        except ValueError:
            print("Please enter a valid integer number.")

    total_value = 0.0
    summary_lines = ["--- Portfolio Summary ---\n"]
    for symbol, qty in portfolio.items():
        price = stock_prices[symbol]
        subtotal = price * qty
        total_value += subtotal
        summary_lines.append(f"{symbol}: {qty} shares @ ${price:.2f} = ${subtotal:.2f}")

    summary_lines.append(f"\nTotal Portfolio Value: ${total_value:.2f}")
    summary_text = "\n".join(summary_lines)
    print("\n" + summary_text)

    save = input("\nSave summary to file? (y/n): ").lower().strip()
    if save == 'y':
        with open("portfolio_summary.txt", "w") as file:
            file.write(summary_text)
        print("Saved to 'portfolio_summary.txt'!")

if __name__ == "__main__":
    stock_tracker()
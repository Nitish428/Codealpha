def stock_tracker():
    prices = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "AMZN": 130}
    total = 0

    print("📊 Simple Stock Portfolio Tracker")
    print("Available stocks:", prices)

    while True:
        stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()
        if stock == "DONE":
            break
        if stock not in prices:
            print("Invalid stock! Try again.")
            continue
        
        qty = int(input("Enter quantity: "))
        total += prices[stock] * qty

    print("\nTotal Investment Value: $", total)

    save = input("Save result to file? (yes/no): ").lower()
    if save == "yes":
        with open("portfolio.txt", "w") as file:
            file.write(f"Total Investment: ${total}")
        print("Saved to portfolio.txt")

stock_tracker()

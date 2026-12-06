import csv
print("PROGRAM STARTED")
def main():
    portfolio = []

    print("=" * 55)
    print("       STOCK PORTFOLIO PERFORMANCE TRACKER")
    print("=" * 55)

    while True:
        ticker = input("\nEnter stock ticker (e.g. AAPL): ").strip().upper()

        if not ticker:
            print("Ticker cannot be empty.")
            continue

        try:
            buy_price = float(input("Enter buying price: "))
            quantity = int(input("Enter number of shares: "))
            current_price = float(input("Enter current market price: "))

            if buy_price <= 0 or current_price < 0 or quantity <= 0:
                print("Please enter valid positive values.")
                continue

        except ValueError:
            print("Invalid input! Please enter numbers correctly.")
            continue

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
            "Gain/Loss (%)": percentage
        })

        choice = input("\nAdd another stock? (yes/no): ").strip().lower()

        if choice != "yes":
            break

    if not portfolio:
        print("No stocks were added.")
        return

    total_invested = sum(item["Invested Amount"] for item in portfolio)
    total_value = sum(item["Current Value"] for item in portfolio)
    total_profit = total_value - total_invested
    total_percentage = (total_profit / total_invested) * 100

    print("\n" + "=" * 75)
    print("                  PORTFOLIO SUMMARY")
    print("=" * 75)

    print(f"{'Ticker':<10}{'Invested':>14}{'Current Value':>18}"
          f"{'Profit/Loss':>16}{'Gain/Loss %':>15}")

    for item in portfolio:
        print(
            f"{item['Ticker']:<10}"
            f"{item['Invested Amount']:>14.2f}"
            f"{item['Current Value']:>18.2f}"
            f"{item['Profit/Loss']:>16.2f}"
            f"{item['Gain/Loss (%)']:>14.2f}%"
        )

    print("-" * 75)
    print(f"Total Invested:       Rs. {total_invested:.2f}")
    print(f"Total Current Value:  Rs. {total_value:.2f}")
    print(f"Total Profit/Loss:    Rs. {total_profit:.2f}")
    print(f"Overall Gain/Loss:    {total_percentage:.2f}%")

    # Save portfolio results to CSV
    filename = "portfolio_summary.csv"

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=portfolio[0].keys()
        )

        writer.writeheader()
        writer.writerows(portfolio)

    print(f"\nPortfolio successfully saved to {filename}!")

if __name__ == "__main__":
    main()
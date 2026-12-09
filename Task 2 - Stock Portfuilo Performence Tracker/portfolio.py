import csv
import os
from datetime import datetime


# Load stock prices from CSV
def load_stock_prices():

    prices = {}

    with open("stock_prices.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:
            ticker = row["ticker"].upper()
            prices[ticker] = float(row["current_price"])

    return prices


# Main portfolio program
def main():

    stock_prices = load_stock_prices()

    portfolio = []

    print("\n===================================")
    print("   STOCK PORTFOLIO TRACKER")
    print("===================================")

    print("\nAvailable stocks:")

    for ticker, price in stock_prices.items():
        print(ticker, ":", price)

    # User input
    while True:

        ticker = (
            input("\nEnter stock ticker (or done to finish): ")
            .upper()
            .strip()
        )

        if ticker == "DONE":
            break

        if ticker not in stock_prices:
            print("Stock not found in CSV!")
            continue

        try:
            buy_price = float(input("Enter buy price: "))
            shares = int(input("Enter number of shares: "))

            if buy_price <= 0 or shares <= 0:
                print("Price and shares must be positive!")
                continue

        except ValueError:
            print("Please enter valid numbers!")
            continue

        current_price = stock_prices[ticker]

        invested = buy_price * shares

        market_value = current_price * shares

        gain_loss = market_value - invested

        percentage = (gain_loss / invested) * 100

        portfolio.append(
            {
                "ticker": ticker,
                "buy_price": buy_price,
                "shares": shares,
                "current_price": current_price,
                "invested": invested,
                "market_value": market_value,
                "gain_loss": gain_loss,
                "percentage": percentage,
            }
        )

        print("Stock added successfully!")

    if not portfolio:
        print("\nNo stocks entered.")
        return

    # Calculate total portfolio
    total_invested = sum(item["invested"] for item in portfolio)

    total_value = sum(item["market_value"] for item in portfolio)

    total_gain_loss = total_value - total_invested

    total_percentage = (total_gain_loss / total_invested) * 100

    # Display results
    print("\n===================================")
    print("       PORTFOLIO SUMMARY")
    print("===================================")

    for item in portfolio:

        print("\nStock:", item["ticker"])
        print("Invested:", round(item["invested"], 2))
        print("Current Value:", round(item["market_value"], 2))
        print("Gain/Loss:", round(item["gain_loss"], 2))
        print("Percentage:", round(item["percentage"], 2), "%")

    print("\n-----------------------------------")
    print("Total Investment:", round(total_invested, 2))
    print("Total Market Value:", round(total_value, 2))
    print("Total Gain/Loss:", round(total_gain_loss, 2))
    print("Total Percentage:", round(total_percentage, 2), "%")

    # Save results to CSV
    file_exists = os.path.isfile("portfolio_summary.csv")

    with open("portfolio_summary.csv", "a", newline="") as file:

        fieldnames = [
            "date",
            "ticker",
            "buy_price",
            "shares",
            "current_price",
            "invested",
            "market_value",
            "gain_loss",
            "percentage",
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        for item in portfolio:

            row = item.copy()
            row["date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            writer.writerow(row)

    print("\nPortfolio saved to portfolio_summary.csv")


if __name__ == "__main__":
    main()

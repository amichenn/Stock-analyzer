import yfinance as yf
import matplotlib.pyplot as plt

def stock_analysis():

    print("Downloading Microsoft stock data...")

    stock = yf.Ticker("MSFT").history(period="10y")
    exchange = yf.Ticker("CAD=X").history(period="10y")

    if stock.empty or exchange.empty:
        exit()

    prices = stock["Close"]
    rate = exchange["Close"]

    rate = rate.reindex(prices.index, method="ffill")
    prices = prices * rate

    average = prices.mean()
    highest = prices.max()
    lowest = prices.min()
    latest = prices.iloc[-1]

    print("\nMicrosoft Stock Information (CAD)")
    print("Average price: $", round(average, 2))
    print("Highest price: $", round(highest, 2))
    print("Lowest price: $", round(lowest, 2))
    print("Latest price: $", round(latest, 2))

    changes = prices.pct_change() * 100
    print("Average daily change:", round(changes.mean(), 2), "%")

    plt.plot(prices.index, prices)
    plt.title("Microsoft Stock Prices (10 Years)")
    plt.xlabel("Year")
    plt.ylabel("Price (CAD)")
    plt.show()


def main():

    while True:

        print("\n1. Analyze Microsoft Stock")
        print("2. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            stock_analysis()

        elif choice == "2":
            print("Program ended.")
            break

        else:
            print("Please choose 1 or 2")


main()
# CodeAlpha Python Programming Internship
# Task 2: Stock Portfolio Tracker
# Author: Ahmed Nadeem

import os

USD_TO_PKR = 280.00
stocks = {
    "AAPL": {"company": "Apple Inc.", "market": "USA", "currency": "USD", "current_price": 200.00},
    "TSLA": {"company": "Tesla Inc.", "market": "USA", "currency": "USD", "current_price": 250.00},
    "AMZN": {"company": "Amazon.com Inc.", "market": "USA", "currency": "USD", "current_price": 180.00},
    "MSFT": {"company": "Microsoft Corporation", "market": "USA", "currency": "USD", "current_price": 400.00},
    "FCCL": {"company": "Fauji Cement Company", "market": "Pakistan", "currency": "PKR", "current_price": 80.00},
    "SYS": {"company": "Systems Limited", "market": "Pakistan", "currency": "PKR", "current_price": 150.00},
    "HBL": {"company": "Habib Bank Limited", "market": "Pakistan", "currency": "PKR", "current_price": 300.00},
    "NATF": {"company": "National Foods Limited", "market": "Pakistan", "currency": "PKR", "current_price": 350.00}
}

portfolio = {}
def heading(title):
    print("\n" + "=" * 74)
    print(title.center(74))
    print("=" * 74)

def money(amount, currency):
    return f"{currency} {amount:,.2f}"

def to_pkr(amount, currency):
    return amount * USD_TO_PKR if currency == "USD" else amount

def to_usd(amount, currency):
    return amount if currency == "USD" else amount / USD_TO_PKR

def performance_label(value):
    if value > 0:
        return "📈 PROFIT"

    if value < 0:
        return "📉 LOSS"

    return "P/L"

def find_symbol(value):
    value = " ".join(value.upper().strip().split())

    if value in stocks:
        return value

    for symbol, details in stocks.items():
        if value == details["company"].upper():
            return symbol

    return None

def positive_integer(prompt):
    while True:
        value = input(prompt).strip()

        if value.isdigit() and int(value) > 0:
            return int(value)

        print("❌ Enter a whole number greater than zero.")

def positive_price(prompt, allow_blank=False):
    while True:
        value = input(prompt).strip()

        if allow_blank and value == "":
            return None

        try:
            price = float(value)

            if price > 0:
                return price

        except ValueError:
            pass

        print("❌ Enter a valid price greater than zero.")

def calculate(symbol):
    holding = portfolio[symbol]
    stock = stocks[symbol]

    invested = (
        holding["quantity"]
        * holding["average_buy_price"]
    )

    current_value = (
        holding["quantity"]
        * stock["current_price"]
    )

    profit_loss = current_value - invested

    return_percentage = (
        profit_loss / invested
    ) * 100 if invested else 0

    return (
        invested,
        current_value,
        profit_loss,
        return_percentage
    )

def show_stocks():
    heading("AVAILABLE STOCKS")

    print(
        f"{'Symbol':<8}"
        f"{'Company':<29}"
        f"{'Market':<12}"
        f"{'Currency':<10}"
        f"{'Price':>12}"
    )

    print("-" * 74)

    for symbol, stock in stocks.items():
        print(
            f"{symbol:<8}"
            f"{stock['company'][:27]:<29}"
            f"{stock['market']:<12}"
            f"{stock['currency']:<10}"
            f"{stock['current_price']:>12,.2f}"
        )

    print("-" * 74)

    print(
        f"Assumed Exchange Rate | "
        f"1 USD = PKR {USD_TO_PKR:,.2f}"
    )

def add_stock():
    heading("ADD STOCK")

    symbol = find_symbol(
        input(
            "Enter stock symbol or "
            "full company name: "
        )
    )

    if symbol is None:
        print(
            "❌ Stock not found. "
            "View the available-stocks list first."
        )

        return

    stock = stocks[symbol]

    print(
        f"Selected: {symbol} - "
        f"{stock['company']}"
    )

    print(
        f"Current price: "
        f"{money(
            stock['current_price'],
            stock['currency']
        )}"
    )

    quantity = positive_integer(
        "Enter number of shares: "
    )

    buy_price = positive_price(
        f"Enter buying price in "
        f"{stock['currency']} "
        f"(Enter = current price): ",
        allow_blank=True
    )

    if buy_price is None:
        buy_price = stock["current_price"]

    if symbol in portfolio:
        old_quantity = portfolio[symbol]["quantity"]

        old_average = portfolio[symbol][
            "average_buy_price"
        ]

        new_quantity = old_quantity + quantity

        new_average = (
            (old_quantity * old_average)
            + (quantity * buy_price)
        ) / new_quantity

        portfolio[symbol] = {
            "quantity": new_quantity,
            "average_buy_price": new_average
        }

    else:
        portfolio[symbol] = {
            "quantity": quantity,
            "average_buy_price": buy_price
        }

    (
        invested,
        current_value,
        profit_loss,
        return_percentage
    ) = calculate(symbol)

    print(
        f"\n✅ {quantity} share(s) of "
        f"{symbol} added successfully."
    )

    print(
        f"Total shares owned: "
        f"{portfolio[symbol]['quantity']}"
    )

    print(
        f"Average buying price: "
        f"{money(
            portfolio[symbol]['average_buy_price'],
            stock['currency']
        )}"
    )

    print(
        f"Total invested: "
        f"{money(
            invested,
            stock['currency']
        )}"
    )

    print(
        f"Current value: "
        f"{money(
            current_value,
            stock['currency']
        )}"
    )

    print(
        f"{performance_label(profit_loss)}: "
        f"{money(
            abs(profit_loss),
            stock['currency']
        )} "
        f"({return_percentage:+.2f}%)"
    )

def view_portfolio():
    heading("MY PORTFOLIO")

    if not portfolio:
        print("Your portfolio is empty.")
        return

    for number, (
        symbol,
        holding
    ) in enumerate(
        portfolio.items(),
        start=1
    ):
        stock = stocks[symbol]

        (
            invested,
            current_value,
            profit_loss,
            return_percentage
        ) = calculate(symbol)

        print(
            f"{number}. {symbol} - "
            f"{stock['company']} "
            f"({stock['market']})"
        )

        print(
            f"   Shares: "
            f"{holding['quantity']} "
            f"| Currency: "
            f"{stock['currency']}"
        )

        print(
            f"   Average buy: "
            f"{money(
                holding['average_buy_price'],
                stock['currency']
            )} "
            f"| Current price: "
            f"{money(
                stock['current_price'],
                stock['currency']
            )}"
        )

        print(
            f"   Invested: "
            f"{money(
                invested,
                stock['currency']
            )} "
            f"| Current value: "
            f"{money(
                current_value,
                stock['currency']
            )}"
        )

        print(
            f"   {performance_label(profit_loss)}: "
            f"{money(
                abs(profit_loss),
                stock['currency']
            )} "
            f"| Return: "
            f"{return_percentage:+.2f}%"
        )

        print("-" * 74)

def update_price():
    heading("UPDATE CURRENT PRICE")

    symbol = find_symbol(
        input(
            "Enter stock symbol or "
            "full company name: "
        )
    )

    if symbol is None:
        print("❌ Stock not found.")
        return

    stock = stocks[symbol]
    old_price = stock["current_price"]

    new_price = positive_price(
        f"Enter new price in "
        f"{stock['currency']}: "
    )

    stock["current_price"] = new_price

    print(
        f"\n✅ {symbol} price "
        f"updated successfully."
    )

    print(
        f"Old price: "
        f"{money(
            old_price,
            stock['currency']
        )}"
    )

    print(
        f"New price: "
        f"{money(
            new_price,
            stock['currency']
        )}"
    )

    if symbol in portfolio:
        (
            invested,
            current_value,
            profit_loss,
            return_percentage
        ) = calculate(symbol)

        print(
            f"Updated holding value: "
            f"{money(
                current_value,
                stock['currency']
            )}"
        )

        print(
            f"{performance_label(profit_loss)}: "
            f"{money(
                abs(profit_loss),
                stock['currency']
            )} "
            f"({return_percentage:+.2f}%)"
        )

def sell_stock():
    heading("SELL SHARES")

    if not portfolio:
        print("Your portfolio is empty.")
        return

    for symbol, holding in portfolio.items():
        print(
            f"- {symbol}: "
            f"{holding['quantity']} share(s)"
        )

    symbol = find_symbol(
        input(
            "\nEnter stock symbol or "
            "full company name: "
        )
    )

    if symbol not in portfolio:
        print(
            "❌ This stock is not "
            "in your portfolio."
        )

        return
    owned_quantity = portfolio[symbol]["quantity"]

    quantity = positive_integer(
        "Enter number of shares to sell: "
    )

    if quantity > owned_quantity:
        print(
            f"❌ You only own "
            f"{owned_quantity} share(s) "
            f"of {symbol}."
        )

        return
    stock = stocks[symbol]

    average_buy = portfolio[symbol][
        "average_buy_price"
    ]

    sale_value = (
        quantity
        * stock["current_price"]
    )

    original_cost = (
        quantity
        * average_buy
    )

    realized_profit_loss = (
        sale_value - original_cost
    )

    realized_percentage = (
        realized_profit_loss
        / original_cost
    ) * 100 if original_cost else 0

    if quantity == owned_quantity:
        del portfolio[symbol]
        remaining_shares = 0

    else:
        portfolio[symbol]["quantity"] -= quantity

        remaining_shares = portfolio[symbol][
            "quantity"
        ]

    print(
        f"\n✅ {quantity} share(s) of "
        f"{symbol} sold successfully."
    )

    print(
        f"Sale value: "
        f"{money(
            sale_value,
            stock['currency']
        )}"
    )
    print(
        f"{performance_label(realized_profit_loss)} "
        f"ON SALE: "
        f"{money(
            abs(realized_profit_loss),
            stock['currency']
        )} "
        f"({realized_percentage:+.2f}%)"
    )
    print(
        f"Remaining shares: "
        f"{remaining_shares}"
    )

def portfolio_summary(final_report=False):
    heading(
        "FINAL PORTFOLIO REPORT"
        if final_report
        else "PORTFOLIO SUMMARY"
    )

    if not portfolio:
        print(
            "No stocks are currently "
            "in the portfolio."
        )

        return

    invested_pkr = 0
    current_pkr = 0
    invested_usd = 0
    current_usd = 0

    best_symbol = ""
    best_return = None

    for symbol in portfolio:
        stock = stocks[symbol]

        (
            invested,
            current_value,
            profit_loss,
            return_percentage
        ) = calculate(symbol)

        invested_pkr += to_pkr(
            invested,
            stock["currency"]
        )

        current_pkr += to_pkr(
            current_value,
            stock["currency"]
        )

        invested_usd += to_usd(
            invested,
            stock["currency"]
        )

        current_usd += to_usd(
            current_value,
            stock["currency"]
        )

        if (
            best_return is None
            or return_percentage > best_return
        ):
            best_symbol = symbol
            best_return = return_percentage

    profit_loss_pkr = (
        current_pkr - invested_pkr
    )

    profit_loss_usd = (
        current_usd - invested_usd
    )

    overall_return = (
        profit_loss_pkr
        / invested_pkr
    ) * 100 if invested_pkr else 0

    print(
        f"Stocks owned: "
        f"{len(portfolio)}"
    )

    print(
        f"Total invested: "
        f"PKR {invested_pkr:,.2f} "
        f"| USD {invested_usd:,.2f}"
    )

    print(
        f"Current value: "
        f"PKR {current_pkr:,.2f} "
        f"| USD {current_usd:,.2f}"
    )

    print(
        f"{performance_label(profit_loss_pkr)}: "
        f"PKR {abs(profit_loss_pkr):,.2f} "
        f"| USD {abs(profit_loss_usd):,.2f}"
    )

    print(
        f"Overall return: "
        f"{overall_return:+.2f}%"
    )

    print(
        f"Best performer: "
        f"{best_symbol} "
        f"({best_return:+.2f}%)"
    )

def show_menu():
    print("=====================================================================")

    print(
        "GLOBAL STOCK PORTFOLIO TRACKER".center(74)
    )
    print("=====================================================================")
    print("1. View available stocks")
    print("2. Add stock")
    print("3. View my portfolio")
    print("4. Update current price")
    print("5. Sell shares")
    print("6. View portfolio summary")
    print("7. Exit")
    print("-" * 74)

def main():
    os.system("cls" if os.name == "nt" else "clear")


    print("                                         =====================================================================")
    
    print(
        "                                                       WELCOME TO GLOBAL STOCK PORTFOLIO TRACKER"
    )
    print(
        "                                                       AHMED NADEEM - CODEALPHA PYTHON INTERNSHIP"
    )
    print("                                         =====================================================================")

    print(
        "Track American and Pakistani "
        "stocks in one portfolio."
    )

    print(
        "View investment value, profit/loss "
        "and percentage return."
    )

    print(
        "All prices are manually defined "
        "for this internship project."
    )

    while True:
        show_menu()

        choice = input(
            "Choose an option (1-7): "
        ).strip()

        if choice == "1":
            show_stocks()

        elif choice == "2":
            add_stock()

        elif choice == "3":
            view_portfolio()
        elif choice == "4":
            update_price()
        elif choice == "5":
            sell_stock()
        elif choice == "6":
            portfolio_summary()
        elif choice == "7":
            portfolio_summary(
                final_report=True
            )
            print(
                "\n✅ Portfolio session "
                "completed successfully."
            )
            print(
                "Thank you for using the "
                "Global Stock Portfolio Tracker!"
            )
            print("=" * 74)
            break
        else:
            print(
                "❌ Invalid option. "
                "Choose a number from 1 to 7."
            )
if __name__ == "__main__":
    main()
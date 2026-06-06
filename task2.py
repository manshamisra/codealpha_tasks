stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150
}

total_amount = 0

while True:

    company = input("Enter Stock Name (or exit): ")

    if company == "exit":
        break

    quantity = int(input("Enter Quantity : "))

    if company in stocks:

        value = stocks[company] * quantity

        total_amount = total_amount + value

        print("Added Value =", value)

    else:

        print("Stock not available")

print()
print("Total Investment =", total_amount)
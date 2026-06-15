stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 150
}

total = 0

while True:
    stock = input("Enter Stock Name (or DONE to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:
        quantity = int(input("Enter Quantity: "))
        total += stocks[stock] * quantity
    else:
        print("Stock not found!")

print("\nTotal Investment Value =", total)

with open("investment.txt", "w") as file:
    file.write(f"Total Investment Value = {total}")

print("Result saved in investment.txt")
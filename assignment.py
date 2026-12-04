stock = {"filter": 3, "bulb": 3, "wiper": 2, "mirror": 2}

def read_amount(text):
    text_stripped = text.strip()
    if not text_stripped.isdigit():
        raise ValueError("amount must be a whole number")

    amount = int(text_stripped)
    if amount < 1 or amount > 4:
        raise ValueError("amount must be from 1 to 4")

    return amount

def sell(stock, part, amount):
    pieces_left = stock[part]
    if amount > pieces_left:
        raise ValueError(f"only {pieces_left} left")
    stock[part] = pieces_left - amount

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'part: amount'")

    part_part, amount_part = line.split(":")
    part_name = part_part.strip().lower()
    amount = read_amount(amount_part)

    sell(stock, part_name, amount)

    sale_record = (part_name, amount)
    return sale_record


# --- ASOSIY DASTUR QISMI ---

sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, line)
        part, amount = sale_record

        sold[part] = sold.get(part, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")

    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown part {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for part, amount in sold.items():
        print(f"  {part}: {amount}")

    best_part = None
    max_amount = 0
    for part, amount in sold.items():
        if amount > max_amount:
            max_amount = amount
            best_part = part
    print(f"Best seller: {best_part} ({max_amount} pieces)")

out_of_stock = []
for part, pieces in stock.items():
    if pieces == 0:
        out_of_stock.append(part)

if len(out_of_stock) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")
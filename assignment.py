stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}


def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")
    return amount


def sell(stock, title, amount):
    left = stock[title]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[title] = left - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'title: amount'")
    title_part, amount_part = line.split(":")
    title = title_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, title, amount)
    sale_record = (title, amount)
    return sale_record


sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        title, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown book {error}")
    else:
        sold[title] = sold.get(title, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for title, copies in sold.items():
        print(f"  {title}: {copies}")

    best_title = None
    best_copies = 0
    for title, copies in sold.items():
        if copies > best_copies:
            best_title = title
            best_copies = copies
    print(f"Best seller: {best_title} ({best_copies} copies)")

out_of_stock = [title for title, copies in stock.items() if copies == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")
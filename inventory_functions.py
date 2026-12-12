# noinspection SpellCheckingInspection
"""
inventory_functions.py
Custom module for the Mini Inventory System (CC 101 Final Project).

This file contains all the inventory operations and helper functions.
main.py imports this module and calls these functions.

Data structure used:
    inventory = a LIST that contains DICTIONARIES.
    Each dictionary is one product:
        {"id": "P001", "name": "Ballpen", "category": "Writing Materials",
         "price": 10.0, "quantity": 50,
         "date_added": "2026-12-12 02:53 PM"}
"""  # type: ignore[SpellCheckingInspection]

from datetime import datetime  # built-in module for the date and time

# Width of the product table (number of dashes in the lines)
TABLE_WIDTH = 90


# ---------------------------------------------------------------
# AUTOMATIC DATE/TIME AND ID FUNCTIONS
# ---------------------------------------------------------------
def get_current_datetime():
    """Return the current date and time as text, for example: 2026-12-12 02:53 PM.
    It uses the date and time of the computer that runs the program."""
    now = datetime.now()                      # get the current date and time
    return now.strftime("%Y-%m-%d %I:%M %p")  # change it into readable text


def generate_product_id(inventory):
    """Create the next Product ID automatically: P001, P002, P003, ...
    Parameter: inventory (the list of products)
    Returns: the new ID as text. It is never a duplicate."""
    highest_number = 0
    for product in inventory:
        number_part = product["id"][1:]   # remove the letter "P" -> "010"
        if number_part.isdigit():         # make sure only digits are left
            number = int(number_part)     # "010" becomes 10
            if number > highest_number:
                highest_number = number
    new_number = highest_number + 1
    return f"P{new_number:03d}"           # :03d fills with zeros -> 011


# ---------------------------------------------------------------
# SAMPLE DATA
# ---------------------------------------------------------------
def load_sample_products():
    """Return a starting list of school supply products for the demo."""
    # noinspection SpellCheckingInspection
    products = [
        {"id": "P001", "name": "Ballpen", "category": "Writing Materials", "price": 10.00, "quantity": 50},  # type: ignore[SpellCheckingInspection]
        {"id": "P002", "name": "Notebook", "category": "School Supplies", "price": 35.00, "quantity": 30},
        {"id": "P003", "name": "Yellow Pad", "category": "Paper Products", "price": 40.00, "quantity": 25},
        {"id": "P004", "name": "Pencil", "category": "Writing Materials", "price": 8.00, "quantity": 70},
        {"id": "P005", "name": "Eraser", "category": "School Supplies", "price": 5.00, "quantity": 60},
        {"id": "P006", "name": "Ruler", "category": "School Supplies", "price": 15.00, "quantity": 40},
        {"id": "P007", "name": "Bond Paper", "category": "Paper Products", "price": 250.00, "quantity": 20},
        {"id": "P008", "name": "Highlighter", "category": "Writing Materials", "price": 20.00, "quantity": 35},
        {"id": "P009", "name": "Stapler", "category": "Office Supplies", "price": 50.00, "quantity": 15},
        {"id": "P010", "name": "Pancher", "category": "Office Supplies", "price": 80.00, "quantity": 10},  # type: ignore[SpellCheckingInspection]
    ]

    # Give every sample product a date and time (the moment the program starts)
    now = get_current_datetime()
    for product in products:
        product["date_added"] = now

    return products


# ---------------------------------------------------------------
# INPUT HELPER FUNCTIONS (they keep asking until the input is valid)
# ---------------------------------------------------------------
def get_text(prompt):
    """Ask for text. Repeat while the user enters nothing (empty)."""
    while True:
        text = input(prompt).strip()  # strip() removes extra spaces
        if text == "":
            print("ERROR: This field cannot be empty. Please try again.")
        else:
            return text


def get_whole_number(prompt, minimum):
    """Ask for a whole number that is at least `minimum`.
    Example: minimum=1 means the number must be 1 or higher."""
    while True:
        try:
            number = int(input(prompt))
            if number < minimum:
                print(f"ERROR: Please enter a number that is {minimum} or higher.")
            else:
                return number
        except ValueError:
            # int() fails when the user types letters or decimals
            print("ERROR: Invalid input. Please enter a whole number.")


def get_price(prompt):
    """Ask for a price. It must be a number greater than 0."""
    while True:
        try:
            price = float(input(prompt))
            if price <= 0:
                print("ERROR: Price must be greater than 0.")
            else:
                return price
        except ValueError:
            print("ERROR: Invalid input. Please enter a valid number for the price.")


# ---------------------------------------------------------------
# SEARCH FUNCTION (accepts a parameter AND returns a value)
# ---------------------------------------------------------------
def search_product(inventory, product_id):
    """Look for a product by its ID.
    Parameters: inventory (the list), product_id (text to look for)
    Returns: the product dictionary if found, otherwise None."""
    product_id = product_id.strip().upper()  # P001 and p001 are treated the same
    for product in inventory:
        if product["id"] == product_id:
            return product
    return None


def calculate_inventory_value(inventory):
    """Return the total value of the inventory (price x quantity of every product)."""
    total = 0
    for product in inventory:
        total = total + (product["price"] * product["quantity"])
    return total


# ---------------------------------------------------------------
# DISPLAY HELPERS
# ---------------------------------------------------------------
def print_table_header():
    """Print the column titles of the product table."""
    print("-" * TABLE_WIDTH)
    print(f"{'ID':<8}{'Name':<20}{'Category':<22}{'Price':>10}{'Qty':>8}   {'Date Added'}")
    print("-" * TABLE_WIDTH)


def print_product_row(product):
    """Print one product as one row of the table."""
    print(f"{product['id']:<8}{product['name']:<20}{product['category']:<22}"
          f"{product['price']:>10.2f}{product['quantity']:>8}   {product['date_added']}")


# ---------------------------------------------------------------
# MENU OPTION FUNCTIONS
# ---------------------------------------------------------------
def add_product(inventory):
    """Menu option 1: Register a new product."""
    print("\n--- ADD NEW PRODUCT ---")
    # The ID is created automatically, so the user does not type it.
    # Because each new ID is the highest number + 1, duplicates cannot happen.
    product_id = generate_product_id(inventory)
    print(f"Auto-generated Product ID: {product_id}")

    name = get_text("Enter Product Name: ")
    category = get_text("Enter Category: ")
    price = get_price("Enter Price (PHP): ")
    quantity = get_whole_number("Enter Starting Quantity (0 or higher): ", 0)

    new_product = {
        "id": product_id,
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity,
        "date_added": get_current_datetime(),  # date and time when it was stored
    }
    inventory.append(new_product)
    print(f"SUCCESS: '{name}' was added to the inventory.")
    print(f"Product ID   : {product_id}")
    print(f"Date and time: {new_product['date_added']}")


def view_products(inventory):
    """Menu option 2: Show all products in a table."""
    print("\n--- ALL PRODUCTS ---")
    if len(inventory) == 0:
        print("The inventory is empty.")
        return
    print_table_header()
    for product in inventory:
        print_product_row(product)
    print("-" * TABLE_WIDTH)


def stock_in(inventory):
    """Menu option 3: Add quantity to an existing product."""
    print("\n--- STOCK IN ---")
    product_id = get_text("Enter Product ID: ")
    product = search_product(inventory, product_id)

    if product is None:
        print("ERROR: Product not found.")
        return

    print(f"Product: {product['name']} | Current stock: {product['quantity']}")
    amount = get_whole_number("Enter quantity to add: ", 1)
    product["quantity"] = product["quantity"] + amount
    print(f"SUCCESS: Stock updated. New quantity: {product['quantity']}")


def stock_out(inventory):
    """Menu option 4: Remove quantity (for example, when items are sold)."""
    print("\n--- STOCK OUT ---")
    product_id = get_text("Enter Product ID: ")
    product = search_product(inventory, product_id)

    if product is None:
        print("ERROR: Product not found.")
        return

    print(f"Product: {product['name']} | Current stock: {product['quantity']}")
    amount = get_whole_number("Enter quantity to remove: ", 1)

    if amount > product["quantity"]:
        # Not enough stock, so we do NOT subtract (prevents negative stock)
        print("ERROR: Insufficient stock!")
        print(f"Available stock: {product['quantity']}")
    else:
        product["quantity"] = product["quantity"] - amount
        print(f"SUCCESS: Stock updated. Remaining quantity: {product['quantity']}")


def search_and_display(inventory):
    """Menu option 5: Ask for an ID, search, and show the result."""
    print("\n--- SEARCH PRODUCT ---")
    product_id = get_text("Enter Product ID to search: ")
    product = search_product(inventory, product_id)  # uses the returned value

    if product is None:
        print("Product not found.")
    else:
        print_table_header()
        print_product_row(product)
        print("-" * TABLE_WIDTH)


def display_summary(inventory):
    """Menu option 6: Show totals for the whole inventory."""
    print("\n--- INVENTORY SUMMARY ---")
    total_products = len(inventory)

    total_units = 0
    for product in inventory:
        total_units = total_units + product["quantity"]

    total_value = calculate_inventory_value(inventory)

    print(f"Total registered products : {total_products}")
    print(f"Total units in stock      : {total_units}")
    print(f"Total inventory value     : PHP {total_value:,.2f}")
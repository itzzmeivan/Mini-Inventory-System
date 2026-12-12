# Mini Inventory System – Pseudocode

## 1. System Architecture
- `main.py` shows the menu and runs the main `while` loop. It calls functions from the module.
- `inventory_functions.py` (custom module) holds all the logic: input helpers, search, add, view, stock in/out, summary.
- Data: `inventory` is a **list**. Each item in the list is a **dictionary** for one product.

```
inventory = [
  {"id": "P001", "name": "Ballpen", "category": "Writing Materials", "price": 10.0, "quantity": 50, "date_added": "2026-12-12 02:53 PM"},
  {"id": "P002", "name": "Notebook", ...},
]
```
Why this structure? The list holds many products, and each dictionary keeps one product's details with labels (keys), so `product["quantity"]` is easy to read and change.

## 2. Pseudocode

### Main program
```
START
  inventory = load_sample_products()
  running = True
  WHILE running is True
      display menu
      INPUT choice
      IF choice == 1: add_product
      ELIF choice == 2: view_products
      ELIF choice == 3: stock_in
      ELIF choice == 4: stock_out
      ELIF choice == 5: search_and_display
      ELIF choice == 6: display_summary
      ELIF choice == 7: print goodbye; running = False
      ELSE: print "invalid choice"
  END WHILE
END
```

### search_product(inventory, product_id)  (returns a value)
```
product_id = uppercase of product_id without spaces
FOR each product in inventory
    IF product's id == product_id
        RETURN product
RETURN None   (not found)
```

### Add Product
```
product_id = generate_product_id(inventory)    (automatic, never a duplicate)
PRINT the generated product_id
INPUT name (not empty), category (not empty)
INPUT price (number > 0)
INPUT quantity (whole number >= 0)
date_added = get_current_datetime()            (automatic)
CREATE dictionary with the six details (id, name, category, price, quantity, date_added)
APPEND it to inventory
PRINT success, the product ID, and the date and time stored
```

### View Products
```
IF inventory is empty: print message; STOP
PRINT table header
FOR each product: PRINT one row
```

### Stock In
```
INPUT product_id
product = search_product(...)
IF product is None: print error; STOP
INPUT amount (whole number >= 1)
product quantity = product quantity + amount
PRINT new quantity
```

### Stock Out
```
INPUT product_id
product = search_product(...)
IF product is None: print error; STOP
INPUT amount (whole number >= 1)
IF amount > product quantity
    PRINT "Insufficient stock" and available stock
ELSE
    product quantity = product quantity - amount
    PRINT remaining quantity
```

### Search Product
```
INPUT product_id
product = search_product(...)
IF product is None: PRINT "Product not found"
ELSE: PRINT its row
```

### Inventory Summary
```
total_products = number of items in inventory
total_units = 0
FOR each product: total_units = total_units + quantity
total_value = calculate_inventory_value(inventory)
   (total = 0; FOR each product: total = total + price * quantity; RETURN total)
PRINT the three results
```

### generate_product_id(inventory)  (returns a value)
```
highest_number = 0
FOR each product in inventory
    number_part = product's id without the first letter "P"
    IF number_part is all digits
        number = convert number_part to an integer
        IF number > highest_number: highest_number = number
new_number = highest_number + 1
RETURN "P" + new_number filled with zeros to 3 digits   (example: P011)
```

### get_current_datetime()  (returns a value)
```
now = current date and time of the computer
RETURN now as text in the format "YYYY-MM-DD hh:mm AM/PM"   (example: 2026-12-12 02:53 PM)
```

### Input helper loops
```
get_text:         WHILE True: INPUT text; IF empty print error ELSE RETURN text
get_whole_number: WHILE True: TRY convert to int; IF below minimum print error ELSE RETURN
                  EXCEPT ValueError: print error
get_price:        same as above but uses float and must be > 0
```
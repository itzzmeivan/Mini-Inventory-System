# Mini Inventory System

Course:CC 101 – Final Semestral Project

School: Batangas State University The National Engineering - Lipa Campus 
        CICS Department

Group members: Macabagdal, David Ian P.
               Genese, Charles Ivan M.
               Nery, Albert Jr. C.

Section / Instructor: BSIT - 1107 / Angelo Lapak

## Description
A console-based inventory program for a small school supplies store. It lets the user add products, view all products, add stock, remove stock, search for a product, and see an inventory summary.

## How to Run
1. Install Python 3 (3.8 or newer).
2. Put `main.py` and `inventory_functions.py` in the same folder.
3. Open a terminal in that folder and type:
   ```
   python main.py
   ```
   (On some computers or laptop use `python3 main.py`.)

## Files
| File | Purpose |
|------|---------|
| `main.py` | Main program: shows the menu and runs the while loop |
| `inventory_functions.py` | Custom module: all inventory functions |
| `README.md` | This documentation |
| `PSEUDOCODE.md` | Pseudocode of the whole program |
| `flowchart.png` | (Add your drawn flowchart here, optional if pseudocode is submitted) |
| `screenshots/` | (Add 3 screenshots of the program running) |

## Features (Menu)
1. **Add New Product** – asks for name, category, price, quantity. The **Product ID** (P001, P002, ...) and the **date and time stored** are generated automatically. Rejects empty names and invalid price/quantity.
2. **View All Products** – shows a table of every product, including the date and time it was added.
3. **Stock In** – adds a quantity to an existing product.
4. **Stock Out** – removes a quantity; refuses if there is not enough stock.
5. **Search Product** – finds a product by ID.
6. **Inventory Summary** – total products, total units, total inventory value.
7. **Exit** – ends the program.

## Programming Concepts Used
- Variables and data types: `str`, `int`, `float`, `bool`, `list`, `dict`
- Operators: arithmetic (`+`, `-`, `*`), comparison (`<`, `>`, `==`, `!=`), logical (`is not`)
- Conditions: `if`, `elif`, `else`
- Loops: `while` (menu and input validation), `for` (searching and totals)
- Data structure: a **list of dictionaries** (each dictionary is one product)
- Functions: more than 3 student-defined functions
- Function with parameters and a return value: `search_product(inventory, product_id)` and `calculate_inventory_value(inventory)`
- Custom module: `inventory_functions.py`, imported in `main.py`
- Error handling: `try` / `except ValueError` and input validation loops
- Built-in `datetime` module: `datetime.now()` and `strftime()` to get the date and time automatically
- Automatic ID: `generate_product_id(inventory)` finds the highest ID number and adds 1 (formatted as P001, P002, ...)

## Input Validation
- Invalid menu choice → error message, menu shows again
- Empty text → asks again
- Letters or decimals for quantity → asks again
- Price or quantity below the allowed value → asks again
- Duplicate Product ID → not possible, because IDs are generated automatically
- Product ID not found → error message
- Stock out greater than available stock → transaction rejected

## Sample Products
Ballpen, Notebook, Yellow Pad, Pencil, Eraser, Ruler, Bond Paper, Highlighter, Stapler, Pancher (loaded at the start of the program, with the start-up date and time). New products continue from P011. Data is kept in memory only, so changes reset when the program closes.

## AI Assistance Disclosure
As required in Section 7 of the project instructions, our group used an AI assistant (Claude by Anthropic) to help generate the starting code, pseudocode, and documentation for this project, and to help test it with valid and invalid inputs.

Our group reviewed the program, ran it ourselves, and studied each function so we can explain, trace, debug, and modify the code during the defense.

The AI help our group to create this project, we used chat gpt for brainstorming and Claude AI for creating this whole project. Also we study the Claude AI give to us and be prepared for defense day.<<<<<<< HEAD
# MINIINVENTORYSYSTEM
=======
# Mini Inventory System

Course:CC 101 – Final Semestral Project

School: Batangas State University The National Engineering - Lipa Campus 
        CICS Department

Group members: Macabagdal, David Ian P.
               Genese, Charles Ivan M.
               Nery, Albert Jr. C.

Section / Instructor: BSIT - 1107 / Angelo Lapak

## Description
A console-based inventory program for a small school supplies store. It lets the user add products, view all products, add stock, remove stock, search for a product, and see an inventory summary.

## How to Run
1. Install Python 3 (3.2.15 or newer).
2. Put `main.py` and `inventory_functions.py` in the same folder.
3. Open a terminal in that folder and type:
   ```
   python main.py
   ```
   (On some computers or laptop use `python3 main.py`.)

## Files
| File | Purpose |
|------|---------|
| `main.py` | Main program: shows the menu and runs the while loop |
| `inventory_functions.py` | Custom module: all inventory functions |
| `README.md` | This documentation |
| `PSEUDOCODE_AND_DEFENSE.md` | Pseudocode, flowchart, and defense review notes |
| `flowchart.png` | (Add your drawn flowchart here, optional if pseudocode is submitted) |
| `screenshots/` | (Add 3 screenshots of the program running) |

## Features (Menu)
1. **Add New Product** – asks for ID, name, category, price, quantity. Rejects duplicate IDs, empty names, invalid price/quantity.
2. **View All Products** – shows a table of every product.
3. **Stock In** – adds a quantity to an existing product.
4. **Stock Out** – removes a quantity; refuses if there is not enough stock.
5. **Search Product** – finds a product by ID.
6. **Inventory Summary** – total products, total units, total inventory value.+
7. ++
8. +
- Variables and data types: `str`, `int`, `float`, `bool`, `list`, `dict`
- Operators: arithmetic (`+`, `-`, `*`), comparison (`<`, `>`, `==`, `!=`), logical (`is not`)
- Conditions: `if`, `elif`, `else`
- Loops: `while` (menu and input validation), `for` (searching and totals)
- Data structure: a **list of dictionaries** (each dictionary is one product)
- Functions: more than 3 student-defined functions
- Function with parameters and a return value: `search_product(inventory, product_id)` and `calculate_inventory_value(inventory)`
- Custom module: `inventory_functions.py`, imported in `main.py`
- Error handling: `try` / `except ValueError` and input validation loops

## Input Validation
- Invalid menu choice → error message, menu shows again
- Empty text → asks again
- Letters or decimals for quantity → asks again
- Price or quantity below the allowed value → asks again
- Duplicate Product ID → product is not added
- Product ID not found → error message
- Stock out greater than available stock → transaction rejected

## Sample Products
Ballpen, Notebook, Yellow Pad, Pencil, Eraser, Ruler, Bond Paper (loaded at the start of the program). Data is kept in memory only, so changes reset when the program closes.

## AI Assistance Disclosure
As required in Section 7 of the project instructions, our group used an AI assistant (Claude by Anthropic) to help generate the starting code, pseudocode, and documentation for this project, and to help test it with valid and invalid inputs.

Our group reviewed the program, ran it ourselves, and studied each function so we can explain, trace, debug, and modify the code during the defense.

The AI help our group to create this project, we used chat gpt for brainstorming and Claude AI for creating this whole project. Also we study the Claude AI give to us and be prepared for defense day.
>>>>>>> c3745fd (ADD ALL FILES, PYCACHE, FLOWCHART AND PSEUDOCODE OF THE SYSTEM)

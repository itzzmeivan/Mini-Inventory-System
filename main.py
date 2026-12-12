"""
main.py
Mini Inventory System - CC 101 Final Project
Batangas State University - The National Engineering University

This is the MAIN program. It shows the menu and calls the
functions that are written in our custom module: inventory_functions.py
"""

title = "MINI INVENTORY SYSTEM"
import os

import os  # built-in module, used to run a system command


def clear_screen():
    """Clear the terminal screen."""
    # os.name is "nt" on Windows. Windows uses "cls", others use "clear".
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def pause():
    """Wait for the user to press Enter before continuing."""
    input("\nPress Enter to return to the menu...")

import inventory_functions as inv  # our custom module


def show_menu():
    """Print the main menu."""
    print("\n" + "=" * 40)
    print("        MINI INVENTORY SYSTEM")
    print("   School Supplies Store Management")
    print("=" * 40)
    print("1. Add New Product")
    print("2. View All Products")
    print("3. Stock In (Add Quantity)")
    print("4. Stock Out (Remove Quantity)")
    print("5. Search Product")
    print("6. Inventory Summary")
    print("7. Exit")
    print("=" * 40)


def main():
    """Run the program. The while loop keeps showing the menu until Exit."""
    inventory = inv.load_sample_products()  # list of dictionaries

    running = True
    while running:
        show_menu()
        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            inv.add_product(inventory)
        elif choice == "2":
            inv.view_products(inventory)
        elif choice == "3":
            inv.stock_in(inventory)
        elif choice == "4":
            inv.stock_out(inventory)
        elif choice == "5":
            inv.search_and_display(inventory)
        elif choice == "6":
            inv.display_summary(inventory)
        elif choice == "7":
            print("\nThank you for using the Mini Inventory System. Goodbye!")
            running = False  # ends the loop
        else:
            print("ERROR: Invalid choice. Please enter a number from 1 to 7.")


# This makes sure main() runs only when we run this file directly
if __name__ == "__main__":
    main()

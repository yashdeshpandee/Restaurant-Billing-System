# main.py - run this file to start the program: python main.py

# Our own MODULES: each .py file is a module we can import
from bill import print_bill
from cart import add_item, get_subtotal, remove_item, show_cart
from discount import get_best_discount
from helpers import (create_order_id, get_customer_name, get_phone,
                     is_valid_quantity, to_whole_number)
from menu import MENU, show_menu


def order_item(cart):
    """Ask for an item code and quantity, then add it to the cart."""
    code = input("Item code: ").strip().upper()  # "s1" becomes "S1"
    if code not in MENU:
        print("Invalid item code.")
        return

    quantity = to_whole_number(input("Quantity: "))  # input() gives a string
    if not is_valid_quantity(quantity):
        print("Quantity must be a whole number from 1 to 50.")
        return

    add_item(cart, code, quantity)


def checkout(cart, name, phone):
    """Apply the discount and print the bill."""
    coupon = input("Coupon code (press Enter to skip): ").strip().upper()
    discount_percent = get_best_discount(get_subtotal(cart), coupon)
    order_id = create_order_id(name, phone)
    print_bill(order_id, name, phone, cart, discount_percent)


def main():
    print("Welcome to Python Restaurant!")
    name = get_customer_name()
    phone = get_phone()
    cart = {}  # empty dictionary

    while True:
        print("\n1. Show menu  2. Add item  3. Remove item")
        print("4. View cart  5. Checkout  6. Exit")
        choice = input("Choose (1-6): ").strip()

        if choice == "1":
            show_menu()
        elif choice == "2":
            order_item(cart)
        elif choice == "3":
            remove_item(cart, input("Item code to remove: ").strip().upper())
        elif choice == "4":
            show_cart(cart)
        elif choice == "5":
            if len(cart) == 0:
                print("Your cart is empty. Add an item first.")
            else:
                checkout(cart, name, phone)
                break
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 6.")


# Start only when this file is run directly, not when it is imported
if __name__ == "__main__":
    main()
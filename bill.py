# bill.py - calculates and prints the final bill

from tabulate import tabulate

from cart import get_subtotal
from menu import MENU

GST_PERCENT = 5  # example rate; capital letters mean "do not change this"


def calculate_bill(cart, discount_percent):
    """Return a TUPLE: (subtotal, discount, gst, total)."""
    subtotal = get_subtotal(cart)
    discount = round(subtotal * discount_percent / 100, 2)
    after_discount = subtotal - discount
    gst = round(after_discount * GST_PERCENT / 100, 2)
    total = round(after_discount + gst, 2)
    return subtotal, discount, gst, total


def print_bill(order_id, name, phone, cart, discount_percent):
    """Print the final bill."""
    subtotal, discount, gst, total = calculate_bill(cart, discount_percent)

    rows = []
    for code, quantity in cart.items():
        item_name, category, price = MENU[code]
        rows.append([item_name, quantity, f"{price:.2f}",
                     f"{price * quantity:.2f}"])

    print("\n" + "=" * 50)
    print("PYTHON RESTAURANT".center(50))
    print("=" * 50)
    print("Order ID :", order_id)
    print("Customer :", name)
    print("Phone    :", "******" + phone[-4:])  # slicing hides 6 digits
    print(tabulate(rows, headers=["Item", "Qty", "Price", "Amount"],
                   tablefmt="grid", disable_numparse=True))
    print(f"Subtotal        : Rs {subtotal:.2f}")
    print(f"Discount ({discount_percent}%)  : Rs {discount:.2f}")
    print(f"GST ({GST_PERCENT}%)        : Rs {gst:.2f}")
    print(f"TOTAL           : Rs {total:.2f}")
    print("=" * 50)
    print("Thank you! Visit again.".center(50))
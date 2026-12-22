# cart.py - add, remove and view items in the cart
# The cart is a DICTIONARY: item code -> quantity, for example {"S1": 2, "B1": 4}

from menu import MENU


def add_item(cart, code, quantity):
    """Add an item. If it is already in the cart, increase its quantity."""
    # get(code, 0) gives the current quantity, or 0 if the item is new
    cart[code] = cart.get(code, 0) + quantity
    print(f"Added {quantity} x {MENU[code][0]}")


def remove_item(cart, code):
    """Remove an item completely."""
    if code in cart:
        del cart[code]
        print(f"Removed {MENU[code][0]}")
    else:
        print("That item is not in your cart.")


def get_subtotal(cart):
    """Add up price x quantity for every item."""
    subtotal = 0.0
    for code, quantity in cart.items():
        price = MENU[code][2]  # index 2 of the tuple is the price
        subtotal += price * quantity
    return subtotal


def show_cart(cart):
    """Print the cart."""
    if len(cart) == 0:
        print("Your cart is empty.")
        return

    print("\nYOUR CART")
    for code, quantity in cart.items():
        name = MENU[code][0]
        price = MENU[code][2]
        print(f"{code}  {name} x {quantity} = Rs {price * quantity:.2f}")
    print(f"Subtotal: Rs {get_subtotal(cart):.2f}")
# helpers.py - small functions for checking input and making the order ID

import random                  # built-in module: random numbers
from datetime import datetime  # built-in module: date and time


def to_whole_number(text):
    """Convert text to int. Return None if it is not a whole number."""
    try:
        return int(text)  # TYPECASTING: str -> int
    except ValueError:    # runs when the text is something like "abc"
        return None


def is_valid_quantity(quantity):
    """Quantity must be an int from 1 to 50."""
    # type() tells us the data type of a value
    return type(quantity) == int and quantity >= 1 and quantity <= 50


def get_customer_name():
    """Ask until the user types a name."""
    while True:
        # STRING FUNCTIONS: strip() removes outer spaces, title() -> "Ravi Kumar"
        name = input("Customer name: ").strip().title()
        if name != "":
            return name
        print("Name cannot be empty.")


def get_phone():
    """Ask until the user types a 10-digit phone number."""
    while True:
        # Phone stays a string: we never do maths on it
        phone = input("Phone (10 digits): ").strip()
        if phone.isdigit() and len(phone) == 10:
            return phone
        print("Please enter exactly 10 digits.")


def create_order_id(name, phone):
    """Build an ID such as ORD-R3210-221226-4821."""
    first_letter = name[0]     # STRING INDEXING: first character
    last_four = phone[-4:]     # STRING SLICING: last 4 characters
    today = datetime.now().strftime("%d%m%y")
    number = random.randint(1000, 9999)
    # str() is TYPECASTING: int -> str, so it can be joined with text
    return "ORD-" + first_letter + last_four + "-" + today + "-" + str(number)
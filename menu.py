# menu.py - stores the food menu and shows it on screen

from tabulate import tabulate  # external package, installed using pip

# DICTIONARY: item code -> details
# TUPLE: (name, category, price) - a tuple because these should not change
MENU = {
    "S1": ("Paneer Tikka", "Starter", 220.0),
    "S2": ("Veg Spring Roll", "Starter", 150.0),
    "M1": ("Butter Chicken", "Main Course", 340.0),
    "M2": ("Dal Makhani", "Main Course", 240.0),
    "M3": ("Veg Biryani", "Main Course", 260.0),
    "B1": ("Butter Naan", "Bread", 45.0),
    "D1": ("Gulab Jamun", "Dessert", 90.0),
    "R1": ("Masala Chai", "Drinks", 40.0),
}


def get_categories():
    """Return every category once. A SET removes duplicates."""
    categories = set()
    for item in MENU.values():
        categories.add(item[1])  # index 1 of the tuple is the category
    return categories


def show_menu():
    """Print the menu as a table."""
    rows = []  # LIST: we keep adding one row per item
    for code, item in MENU.items():
        name, category, price = item  # tuple unpacking
        rows.append([code, name, category, f"{price:.2f}"])

    print("\n" + "FOOD MENU".center(50))
    print(tabulate(rows, headers=["Code", "Item", "Category", "Price (Rs)"],
                   tablefmt="grid", disable_numparse=True))
    print("Categories:", ", ".join(sorted(get_categories())))
# Restaurant Billing System

A beginner-friendly command-line program written in Python. A customer can view the food menu, add items to a cart, apply a discount and get a final bill.

## Features

- Shows the food menu as a table
- Adds and removes items with quantities
- Shows the cart and subtotal
- Applies an order-value discount or a coupon, whichever is higher
- Adds 5% GST (example rate)
- Creates an order ID
- Prints the final bill
- Shows a message for wrong input, such as an invalid item code or quantity

## Project files

| File | Purpose |
|---|---|
| `main.py` | Starts the program and shows the options |
| `menu.py` | Stores and displays the food menu |
| `helpers.py` | Checks input and creates the order ID |
| `cart.py` | Adds, removes and totals items |
| `discount.py` | Chooses the better discount |
| `bill.py` | Calculates and prints the final bill |
| `requirements.txt` | Lists the package to install |

## How to run

You need Python 3 installed.

1. Open a terminal in the project folder.
2. Install the required package:

   ```
   python -m pip install -r requirements.txt
   ```

3. Start the program:

   ```
   python main.py
   ```

## Discounts

| Order subtotal | Discount |
|---|---|
| Below Rs 500 | 0% |
| Rs 500 or more | 5% |
| Rs 1000 or more | 10% |
| Rs 2000 or more | 15% |

| Coupon | Discount |
|---|---|
| `WELCOME10` | 10% |
| `FEAST20` | 20% |

Only one discount is applied to each order.

## Example bill

```
==================================================
                PYTHON RESTAURANT
==================================================
Order ID : ORD-R3210-221226-4687
Customer : Ravi Kumar
Phone    : ******3210
+--------------+-------+---------+----------+
| Item         | Qty   | Price   | Amount   |
+==============+=======+=========+==========+
| Paneer Tikka | 3     | 220.00  | 660.00   |
+--------------+-------+---------+----------+
| Butter Naan  | 4     | 45.00   | 180.00   |
+--------------+-------+---------+----------+
Subtotal        : Rs 840.00
Discount (10%)  : Rs 84.00
GST (5%)        : Rs 37.80
TOTAL           : Rs 793.80
==================================================
             Thank you! Visit again.
```

## Python topics used

- Modules, pip and comments
- Variables, data types and operators
- `type()` and typecasting
- Strings: indexing, slicing and functions
- Lists, tuples, dictionaries and sets
- Functions, conditions, loops, `try` / `except` and f-strings

## Limitations

- Orders are not saved after the program closes.
- The order ID uses a random number, so it could rarely repeat.

## Future improvements

- Save orders in a file or database
- Use `Decimal` for exact money calculations
- Add automated tests
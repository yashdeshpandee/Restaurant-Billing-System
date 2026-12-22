# discount.py - decides which discount the customer gets

# DICTIONARY: coupon code -> discount percent
COUPONS = {"WELCOME10": 10, "FEAST20": 20}


def get_bill_discount(subtotal):
    """Bigger orders get a bigger discount percent."""
    if subtotal >= 2000:
        return 15
    elif subtotal >= 1000:
        return 10
    elif subtotal >= 500:
        return 5
    else:
        return 0


def get_best_discount(subtotal, coupon):
    """Compare both discounts and return the higher percent."""
    bill_percent = get_bill_discount(subtotal)
    coupon_percent = COUPONS.get(coupon, 0)  # 0 if the coupon is not valid

    if coupon != "" and coupon not in COUPONS:
        print("Invalid coupon. Checking the order-value discount instead.")

    # Only one discount applies: whichever is better for the customer
    return max(bill_percent, coupon_percent)
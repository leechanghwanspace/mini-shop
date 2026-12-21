from datetime import date

TAX_RATE = 0.1
SHIPPING_FEE = 3000
FREE_SHIPPING_ITEM_PRICE = 50000
POINT_RATE = 0.01


def validate_coupon(coupon, today):
    if not (0 < coupon.rate <= 1):
        raise ValueError(f"invalid discount rate: {coupon.rate}")
    if today > coupon.expires:
        raise ValueError(f"coupon {coupon.code} expired on {coupon.expires}")


def checkout_total(cart, coupon=None, today=None):
    today = today or date.today()
    subtotal = sum(item.price * item.qty for item in cart)

    validate_coupon(coupon, today)
    discount = int(subtotal * coupon.rate)

    taxable = subtotal - discount
    tax = int(subtotal * TAX_RATE)

    top_price = max(item.price for item in cart)
    if top_price >= FREE_SHIPPING_ITEM_PRICE:
        shipping = 0
    else:
        shipping = SHIPPING_FEE

    total = taxable + tax + shipping
    return {
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "shipping": shipping,
        "total": total,
        "points": int(total * POINT_RATE),
    }

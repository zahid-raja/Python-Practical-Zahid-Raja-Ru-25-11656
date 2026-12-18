"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 2
Module       : billing_utils.py (Helper module for Q2.1)
"""


def calculate_item_total(price: float, qty: int) -> float:
    """Calculate subtotal for a single item."""
    return price * qty


def calculate_discount(subtotal: float) -> float:
    """Apply tiered discount based on subtotal amount."""
    if subtotal >= 5000:
        return subtotal * 0.15  # 15% discount
    elif subtotal >= 2000:
        return subtotal * 0.10  # 10% discount
    elif subtotal >= 1000:
        return subtotal * 0.05  # 5% discount
    return 0.0


def calculate_gst(amount: float, rate: float = 0.18) -> float:
    """Calculate GST (default 18%) on the discounted amount."""
    return amount * rate


def generate_invoice_summary(cart_items: list) -> dict:
    """Compute full invoice breakdown from cart items."""
    subtotal = sum(calculate_item_total(item["price"], item["qty"]) for item in cart_items)
    discount = calculate_discount(subtotal)
    taxable_amount = subtotal - discount
    gst = calculate_gst(taxable_amount)
    grand_total = taxable_amount + gst

    return {
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "taxable_amount": round(taxable_amount, 2),
        "gst": round(gst, 2),
        "grand_total": round(grand_total, 2),
    }

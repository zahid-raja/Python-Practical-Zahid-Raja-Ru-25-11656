"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 2
Question     : Q2.1 – Modular Retail Inventory & Billing System
"""

import billing_utils


def display_inventory(inventory: dict) -> None:
    """Display available retail inventory."""
    print("\n=== RETAIL INVENTORY ===")
    print(f"{'Code':<8} {'Item Name':<20} {'Price (Rs.)':<12} {'Stock'}")
    print("-" * 50)
    for code, details in inventory.items():
        print(f"{code:<8} {details['name']:<20} {details['price']:<12.2f} {details['stock']}")


def process_order(inventory: dict, orders: list) -> None:
    """Validate stock, update inventory, and print invoice."""
    cart = []
    for code, qty in orders:
        if code not in inventory:
            print(f"[ERROR] Item code '{code}' not found.")
            continue
        if inventory[code]["stock"] < qty:
            print(f"[ERROR] Insufficient stock for {inventory[code]['name']}.")
            continue

        # Deduct from inventory and add to cart
        inventory[code]["stock"] -= qty
        cart.append({
            "code": code,
            "name": inventory[code]["name"],
            "price": inventory[code]["price"],
            "qty": qty,
        })

    if not cart:
        print("No valid items in cart.")
        return

    summary = billing_utils.generate_invoice_summary(cart)
    print("\n=== CUSTOMER INVOICE ===")
    print(f"{'Item':<20} {'Qty':<6} {'Price':<10} {'Total'}")
    print("-" * 48)
    for item in cart:
        line_total = billing_utils.calculate_item_total(item["price"], item["qty"])
        print(f"{item['name']:<20} {item['qty']:<6} {item['price']:<10.2f} {line_total:.2f}")
    print("-" * 48)
    print(f"{'Subtotal:':<36} Rs. {summary['subtotal']:.2f}")
    print(f"{'Discount:':<36} Rs. -{summary['discount']:.2f}")
    print(f"{'Taxable Amount:':<36} Rs. {summary['taxable_amount']:.2f}")
    print(f"{'GST (18%):':<36} Rs. {summary['gst']:.2f}")
    print(f"{'GRAND TOTAL:':<36} Rs. {summary['grand_total']:.2f}")


if __name__ == "__main__":
    store_inventory = {
        "P101": {"name": "Wireless Mouse", "price": 799.0, "stock": 15},
        "P102": {"name": "Mechanical Keyboard", "price": 2499.0, "stock": 8},
        "P103": {"name": "USB-C Hub", "price": 1299.0, "stock": 12},
        "P104": {"name": "Laptop Stand", "price": 999.0, "stock": 10},
    }

    display_inventory(store_inventory)
    sample_order = [("P101", 2), ("P102", 1), ("P103", 1)]
    process_order(store_inventory, sample_order)
    display_inventory(store_inventory)

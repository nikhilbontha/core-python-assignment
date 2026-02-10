def calculate_total(cart_items):
    """
    Calculates total price of items in the cart.
    Applies 10% discount if more than 5 items.
    """
    if not cart_items:
        return 0

    total = sum(cart_items.values())

    if len(cart_items) > 5:
        total = total * 0.9  # 10% discount

    return total


cart_items = {
    'Laptop': 50000,
    'Headphones': 2000,
    'Mouse': 500,
    'Keyboard': 1500
}

total_price = calculate_total(cart_items)

if total_price == 0:
    print("Cart is empty")
else:
    print("Total Price:", int(total_price))

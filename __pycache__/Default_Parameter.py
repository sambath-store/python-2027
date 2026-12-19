def calculate_discount(price: float, rate: float = 0.10) -> float:
    """Return the price after discount."""
    return price * (1 - rate)


prices = [100.0, 200.0, 300.0]

for price in prices:
    final_price = calculate_discount(price)
    print(f"Final price: ${final_price:.2f}")
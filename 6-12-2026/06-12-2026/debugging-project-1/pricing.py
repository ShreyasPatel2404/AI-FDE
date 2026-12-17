def apply_discount(price: float, discount_pct: float) -> float:
    if discount_pct < 0 or discount_pct > 100:
        raise ValueError("Discount must be between 0 and 100")

    multiplier = 1 - (discount_pct / 100)
    final_price = round(price * multiplier, 2)

    return final_price


def calculate_cart_total(prices: list[float], discount_pct: float) -> tuple:
    subtotal = sum(prices)
    discounted = apply_discount(subtotal, discount_pct)
    return subtotal,discounted
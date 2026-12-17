from pricing import calculate_cart_total

def main() -> None:
    cart_items = [499.0, 299.0, 150.0]
    discount = 15.0

    cart_total, final_price = calculate_cart_total(cart_items, discount)
    print(f"Cart total original: {cart_total}")
    print(f"Final total: {final_price}")

    discount = 20.0
    cart_total, final_price = calculate_cart_total(cart_items, discount)
    print(f"SPECIAL OFFER Final total: {final_price}")

def say_hello():
    print("hello")

if __name__ == "__main__":
    main()
    say_hello()
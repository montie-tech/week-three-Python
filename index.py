def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Example usage:
print(calculate_discount(100, 25))  # Output: 75.0 (25% discount applied)
print(calculate_discount(100, 15))  # Output: 100 (no discount applied)

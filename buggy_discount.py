def calculate_discount(price, discount_percent):
    discount = price * discount_percent
    return price - discount


print(calculate_discount(1000, 20))
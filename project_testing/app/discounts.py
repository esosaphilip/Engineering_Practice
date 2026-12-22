
def calculate_discount(price: float, discount_percentage: float) -> float:
    if price <= 0:
        raise ValueError("Price must be greater than zero.")
    if discount_percentage < 0:
            raise ValueError("discount percentage must be greater than zero.")
    if discount_percentage > 100:
            raise ValueError("discount must not be greater than 100.")

    discount = price - (price * discount_percentage / 100)
    
    return discount
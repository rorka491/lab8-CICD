def final_price(amount: int) -> int:
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть больше нуля")

    if amount >= 1000:
        return amount * 95 // 100
    return amount
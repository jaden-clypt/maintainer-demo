_DB: list[dict] = []


def insert_subscription(plan: str, price: float, coupon_code: str | None) -> dict:
    record = {
        "id": len(_DB) + 1,
        "plan": plan,
        "price": price,
        "coupon_code": coupon_code,
    }
    _DB.append(record)
    return record

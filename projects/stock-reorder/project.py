"""Calculate reorder quantities from inventory position and supplier constraints."""


def analyze(data):
    orders = []
    seen = set()
    for item in data["inventory"]:
        sku = item["sku"]
        if not isinstance(sku, str) or not sku or sku in seen:
            raise ValueError("require unique nonempty SKUs")
        seen.add(sku)
        for field in ("on_hand", "inbound", "reserved", "daily_demand", "lead_days", "safety", "pack"):
            if type(item[field]) is not int or item[field] < 0:
                raise ValueError("inventory quantities must be nonnegative integers")
        pack = item["pack"]
        if not pack:
            raise ValueError("pack must be positive")
        position = item["on_hand"] + item["inbound"] - item["reserved"]
        target = item["daily_demand"] * item["lead_days"] + item["safety"]
        shortfall = max(0, target - position)
        if shortfall:
            orders.append({"sku": sku, "position": position, "target": target,
                           "order_units": ((shortfall + pack - 1) // pack) * pack})
    return sorted(orders, key=lambda row: row["sku"])

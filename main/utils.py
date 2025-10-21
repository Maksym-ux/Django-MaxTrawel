def calculate_price(data):
    base_rate = 25
    weight_rate = 12 * data["weight"]
    volume = (data["length"] * data["width"] * data["height"]) / 5000
    volume_rate = 5 * volume

    total = base_rate + weight_rate + volume_rate

    if data["insurance"]:
        total *= 1.1
    if data["express"]:
        total *= 1.2
    if data["pickup"]:
        total += 30

    return round(total, 2)

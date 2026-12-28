def check_prices(prices):
    missing_values = 0
    duplicate_dates = 0
    invalid_closes = 0

    dates = []

    for row in prices:
        close = row["close"]

        if close is None:
            missing_values += 1
        elif isinstance(close, float) and close != close:
            missing_values += 1

        if row["date"] in dates:
            duplicate_dates += 1
        else:
            dates.append(row["date"])

        if close is not None and close <= 0:
            invalid_closes += 1

    return {
        "missing_values": missing_values,
        "duplicate_dates": duplicate_dates,
        "invalid_closes": invalid_closes,
    }

def index_by_date(prices):
    return {row["date"]: row for row in prices}


def align_series(instrument_a_prices, instrument_b_prices, benchmark_prices):
    instrument_a_by_date = index_by_date(instrument_a_prices)
    instrument_b_by_date = index_by_date(instrument_b_prices)
    benchmark_by_date = index_by_date(benchmark_prices)

    common_dates = sorted(
        set(instrument_a_by_date) & set(instrument_b_by_date) & set(benchmark_by_date)
    )

    if not common_dates:
        raise ValueError("No common dates between the three series")

    aligned_instrument_a = [instrument_a_by_date[date] for date in common_dates]

    aligned_instrument_b = [instrument_b_by_date[date] for date in common_dates]

    aligned_benchmark = [benchmark_by_date[date] for date in common_dates]

    return aligned_instrument_a, aligned_instrument_b, aligned_benchmark


def calculate_daily_returns(prices):
    returns = []

    for index in range(1, len(prices)):
        previous = prices[index - 1]
        current = prices[index]

        value = (current["close"] / previous["close"] - 1) * 100

        returns.append(
            {
                "date": current["date"],
                "ticker": current["ticker"],
                "return": value,
            }
        )

    return returns


def calculate_period_return(prices):
    first_close = prices[0]["close"]
    last_close = prices[-1]["close"]

    return (last_close / first_close - 1) * 100


def calculate_base_100(prices):
    first_close = prices[0]["close"]
    result = []

    for row in prices:
        result.append(
            {
                "date": row["date"],
                "ticker": row["ticker"],
                "value": row["close"] / first_close * 100,
            }
        )

    return result


def calculate_relative_performance(
    instrument_return,
    benchmark_return,
):
    return instrument_return - benchmark_return

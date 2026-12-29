from analytics.comparison import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)
from data.check_data import check_prices
from data.yahoo_provider import YAHOO_SYMBOLS, fetch_yahoo_prices


def build_market_snapshot():
    names = {"MSFT": "Microsoft", "NVDA": "NVIDIA", "NASDAQ": "NASDAQ Composite"}
    prices = {}
    checks = {}
    for ticker in names:
        prices[ticker] = fetch_yahoo_prices(YAHOO_SYMBOLS[ticker], ticker)
        checks[ticker] = check_prices(prices[ticker])

    snapshot = {
        "source": "Yahoo Finance",
        "period": "1 an",
        "frequency": "quotidienne",
        "checks": checks,
        "series": {},
    }

    # Vérifier les clôtures avant les calculs, notamment pour éviter une division par zéro.
    problems = {
        "missing_values": "clôture manquante",
        "invalid_closes": "clôture nulle ou négative",
        "duplicate_dates": "date en double",
    }
    for ticker, counts in checks.items():
        for key, count in counts.items():
            if count > 0:
                snapshot["warning"] = f"{ticker} : {problems[key]}."
                return snapshot

    try:
        msft, nvda, nasdaq = align_series(prices["MSFT"], prices["NVDA"], prices["NASDAQ"])
    except ValueError as error:
        raise ValueError("Aucune date commune aux trois séries.") from error

    if len(nasdaq) < 2:
        snapshot["warning"] = "Il faut au moins deux séances communes pour comparer les cours."
        return snapshot

    snapshot["start_date"] = nasdaq[0]["date"]
    snapshot["end_date"] = nasdaq[-1]["date"]
    snapshot["observations"] = len(nasdaq)
    snapshot["dates_filtered"] = any(len(rows) != len(nasdaq) for rows in prices.values())

    series = snapshot["series"]
    for ticker, rows in {"MSFT": msft, "NVDA": nvda, "NASDAQ": nasdaq}.items():
        series[ticker] = {
            "name": names[ticker],
            "symbol": YAHOO_SYMBOLS[ticker],
            "performance": calculate_period_return(rows),
            "base_100": calculate_base_100(rows),
            "daily_returns": calculate_daily_returns(rows),
        }

    for ticker in ("MSFT", "NVDA"):
        series[ticker]["gap"] = calculate_relative_performance(
            series[ticker]["performance"], series["NASDAQ"]["performance"]
        )

    return snapshot

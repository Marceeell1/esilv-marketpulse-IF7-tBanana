import pytest

from analytics.comparison import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)

MSFT = [
    {"date": "2026-01-02", "ticker": "MSFT", "close": 400.0},
    {"date": "2026-01-05", "ticker": "MSFT", "close": 420.0},
    {"date": "2026-01-06", "ticker": "MSFT", "close": 440.0},
]

NVDA = [
    {"date": "2026-01-02", "ticker": "NVDA", "close": 200.0},
    {"date": "2026-01-06", "ticker": "NVDA", "close": 250.0},
    {"date": "2026-01-07", "ticker": "NVDA", "close": 260.0},
]

NASDAQ = [
    {"date": "2026-01-02", "ticker": "NASDAQ", "close": 20000.0},
    {"date": "2026-01-05", "ticker": "NASDAQ", "close": 20500.0},
    {"date": "2026-01-06", "ticker": "NASDAQ", "close": 21000.0},
]


def test_align_series_cas_nominal():
    resultat = align_series(MSFT, NVDA, NASDAQ)
    for prices in resultat:
        assert [row["date"] for row in prices] == ["2026-01-02", "2026-01-06"]


def test_align_series_cas_erreur():
    with pytest.raises(ValueError):
        align_series(MSFT, [], NASDAQ)


def test_calculate_daily_returns_valeur_connue():
    resultat = calculate_daily_returns(MSFT)
    assert resultat[0]["return"] == pytest.approx(5.0)


def test_calculate_daily_returns_cas_limite():
    resultat = calculate_daily_returns([MSFT[0]])
    assert resultat == []


def test_calculate_period_return_valeur_connue():
    resultat = calculate_period_return(MSFT)
    assert resultat == pytest.approx(10.0)


def test_calculate_base_100_cas_nominal():
    resultat = calculate_base_100(MSFT)
    assert resultat[0]["value"] == pytest.approx(100.0)


def test_calculate_base_100_valeur_connue():
    resultat = calculate_base_100(MSFT)
    assert resultat[-1]["value"] == pytest.approx(110.0)


def test_calculate_relative_performance_valeur_connue():
    resultat = calculate_relative_performance(10.0, 5.0)
    assert resultat == pytest.approx(5.0)

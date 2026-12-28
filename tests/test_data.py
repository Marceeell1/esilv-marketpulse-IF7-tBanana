from data.check_data import check_prices


def test_check_prices_cas_nominal():
    prices = [
        {"date": "2026-01-02", "close": 100.0},
        {"date": "2026-01-05", "close": 105.0},
    ]

    resultat = check_prices(prices)

    assert resultat == {
        "missing_values": 0,
        "duplicate_dates": 0,
        "invalid_closes": 0,
    }


def test_check_prices_liste_vide():
    resultat = check_prices([])

    assert resultat == {
        "missing_values": 0,
        "duplicate_dates": 0,
        "invalid_closes": 0,
    }


def test_check_prices_date_en_double():
    prices = [
        {"date": "2026-01-02", "close": 100.0},
        {"date": "2026-01-02", "close": 105.0},
    ]

    resultat = check_prices(prices)

    assert resultat["duplicate_dates"] == 1


def test_check_prices_prix_zero():
    prices = [
        {"date": "2026-01-02", "close": 0.0},
    ]

    resultat = check_prices(prices)

    assert resultat["invalid_closes"] == 1


def test_check_prices_valeur_manquante():
    prices = [
        {"date": "2026-01-02", "close": None},
    ]

    resultat = check_prices(prices)

    assert resultat["missing_values"] == 1


def test_check_prices_nan():
    prices = [
        {"date": "2026-01-02", "close": float("nan")},
    ]

    resultat = check_prices(prices)

    assert resultat["missing_values"] == 1

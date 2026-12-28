# Data Pipeline – MarketPulse

## 1. Source des données

Les données financières sont récupérées depuis Yahoo Finance avec la bibliothèque Python `yfinance`.

`yfinance` est une bibliothèque communautaire. Ce n'est pas l'API officielle de Yahoo Finance.

## 2. Instruments financiers

Le projet utilise trois instruments :

- Microsoft : ticker `MSFT`, symbole Yahoo `MSFT`.
- NVIDIA : ticker `NVDA`, symbole Yahoo `NVDA`.
- NASDAQ Composite : ticker `NASDAQ`, symbole Yahoo `^IXIC`.

Microsoft et NVIDIA sont cotées au NASDAQ. L'indice NASDAQ Composite sert de benchmark pour les comparer.

## 3. Récupération des données

Le fichier `src/data/yahoo_provider.py` contient la fonction `fetch_yahoo_prices()`.

Elle récupère un an d'historique avec une fréquence quotidienne :

- Période : `1y`
- Intervalle : `1d`
- Prix non ajustés : `auto_adjust=False`

Les données sont renvoyées sous forme d'une liste de dictionnaires.

Chaque ligne contient :

- `date` : date au format AAAA-MM-JJ.
- `ticker` : ticker de l'instrument.
- `open` : prix d'ouverture.
- `high` : prix le plus haut.
- `low` : prix le plus bas.
- `close` : prix de clôture non ajusté.
- `volume` : volume échangé.

## 4. Jours sans cotation

Les trois séries ne contiennent pas nécessairement les mêmes dates.

La fonction `align_series()` de la partie Analytics conserve uniquement les dates communes aux trois séries afin de permettre une comparaison correcte.

## 5. Contrôle de qualité

Le fichier `src/data/check_data.py` contient la fonction `check_prices()`.

Elle vérifie trois éléments :

- Les prix de clôture manquants (`None` ou `NaN`).
- Les dates en double.
- Les prix de clôture nuls ou négatifs.

La fonction renvoie un dictionnaire avec trois compteurs.

## 6. Tests

Les tests de la partie Data se trouvent dans `tests/test_data.py`.

Ils utilisent des données locales inventées. Ils ne nécessitent ni fichier CSV ni connexion à Yahoo Finance.

Pour lancer les tests depuis un terminal Linux, à la racine du projet :

```bash
python -m pytest -q
ruff check .
ruff format --check .
```

## 7. Limites

La récupération des données avec `yfinance` nécessite une connexion Internet et dépend du service Yahoo Finance.

La fonction de récupération n'est pas appelée dans les tests automatisés. Les contrôles de qualité sont testés séparément avec des données locales.
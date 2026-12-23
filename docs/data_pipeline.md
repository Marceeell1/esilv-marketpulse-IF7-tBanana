# Documentation de la partie Data – MarketPulse

## 1. Présentation

La partie Data du projet MarketPulse permet de récupérer les données financières de trois instruments :

- NASDAQ Composite (`^IXIC`)
- Microsoft (`MSFT`)
- NVIDIA (`NVDA`)

Les données sont récupérées avec la bibliothèque Python `yfinance`.

## 2. Récupération des données

Le fichier `src/data/download_data.py` permet de télécharger les cours quotidiens sur une période d'un an.

Les données récupérées sont enregistrées dans trois fichiers CSV :

- `nasdaq_data.csv`
- `microsoft_data.csv`
- `nvidia_data.csv`

Chaque fichier contient les colonnes suivantes :

- `Date` : date de cotation
- `Close` : prix de clôture
- `High` : prix le plus haut
- `Low` : prix le plus bas
- `Open` : prix d'ouverture
- `Volume` : volume échangé

## 3. Vérification des données

Le fichier `src/data/check_data.py` permet de vérifier automatiquement la qualité des données.

Il contrôle trois éléments :

- Les valeurs manquantes
- Les dates en double
- Les prix de clôture négatifs ou nuls

Le programme affiche un résultat pour chaque fichier CSV.

## 4. Tests automatiques

Le fichier `tests/test_data.py` contient trois tests réalisés avec `pytest`.

Ils vérifient que :

- Les données ne contiennent pas de valeurs manquantes.
- Les dates ne sont pas dupliquées.
- Les prix de clôture sont positifs.

Pour lancer les tests :

```powershell
python -m pytest -v
```

## 5. Commandes utiles

Pour télécharger les données :

```powershell
python src/data/download_data.py
```

Pour vérifier leur qualité :

```powershell
python src/data/check_data.py
```

Pour lancer les tests :

```powershell
python -m pytest -v
```

## 6. Remarque

Les fichiers CSV sont générés automatiquement par le programme. Ils sont ignorés par Git et ne sont donc pas envoyés sur GitHub.
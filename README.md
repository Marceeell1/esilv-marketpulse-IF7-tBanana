# MarketPulse

## Présentation

MarketPulse est un tableau de bord financier interactif dont l'objectif est de comparer les performances de deux actions, Microsoft et NVIDIA, à celles de leur indice de référence, le NASDAQ Composite.

Le projet utilise les données de Yahoo Finance pour étudier l'évolution des cours sur une période d'un an et présenter les résultats de manière claire.

## Cahier des charges

Le cahier des charges complet du projet est disponible dans [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).

## Instruments étudiés

- Microsoft : `MSFT`
- NVIDIA : `NVDA`
- Indice de référence : NASDAQ Composite (`^IXIC`)

Les données sont récupérées à l'aide de la bibliothèque `yfinance`.

## Technologies

- Python 3.12
- Dash et Plotly
- yfinance
- Git et GitHub
- pytest
- Ruff

## Installation

1. Cloner le dépôt :

```bash
git clone https://github.com/Marceeell1/esilv-marketpulse-IF7-tBanana.git
cd esilv-marketpulse-IF7-tBanana
```

2. Créer un environnement virtuel :

```bash
python -m venv .venv
```

3. Activer l'environnement virtuel.

Sous Windows PowerShell :

```powershell
.\.venv\Scripts\Activate.ps1
```

Sous Linux ou macOS :

```bash
source .venv/bin/activate
```

4. Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

## Tests

Pour exécuter les tests automatisés :

```bash
python -m pytest -q
```

Pour vérifier la qualité et le formatage du code avec Ruff :

```bash
ruff check .
ruff format --check .
```

Les tests des couches données et analyses sont conçus pour fonctionner sans connexion à Yahoo Finance.

## Lancement

À la racine du dépôt, avec l'environnement virtuel activé :

```bash
bash scripts/run_dashboard.sh
```

Ouvrir http://127.0.0.1:8050 dans le navigateur.

## Équipe

- Arnaud Bourbotte : récupération et préparation des données
- Loïs Patane : calculs et analyses
- Marcellin Milcent : tableau de bord et visualisations

## État du projet

Ce qui est fait et dans la branche `main` :

- les données de Yahoo Finance pour Microsoft, NVIDIA et le NASDAQ
- les contrôles sur les données
- les calculs : rendements, performance, base 100 et écart avec l'indice
- le dashboard Dash
- les tests
- le cahier des charges

## Limites connues

- Il faut internet pour lancer le dashboard, parce que les prix viennent de Yahoo Finance.
- `yfinance` n'est pas officiel, donc ça peut ne plus marcher si Yahoo change quelque chose.
- Les prix sont téléchargés une seule fois, au lancement. Pour les mettre à jour, il faut relancer le dashboard.
- On prend les prix de clôture, sans compter les dividendes.
- On garde seulement les jours où on a les trois prix.
- Les tests ne vérifient pas Yahoo ni l'affichage du dashboard.

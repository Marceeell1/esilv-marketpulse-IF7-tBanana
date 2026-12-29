# Cahier des charges - MarketPulse (IF7 Banana)

## 1. Équipe

- Dépôt : https://github.com/Marceeell1/esilv-marketpulse-IF7-tBanana
- Référent : Marcellin Milcent
- Arnaud Bourbotte : données
- Loïs Patane : calculs
- Marcellin Milcent : dashboard
- Date : 28/12/2026

## 2. Question financière et public visé

Est-ce que Microsoft et NVIDIA ont fait mieux ou moins bien que le NASDAQ sur un an ?

On compare ces deux actions à cet indice parce qu'elles sont cotées au NASDAQ et qu'elles sont dans l'indice.

Public visé : quelqu'un qui débute et qui veut comparer deux actions à leur indice.

## 3. Indice et instruments

- Indice de référence : NASDAQ Composite (`^IXIC`)
- Instrument A : Microsoft (`MSFT`), cotée au NASDAQ
- Instrument B : NVIDIA (`NVDA`), cotée au NASDAQ
- Pourquoi ce choix : deux grosses entreprises de la tech, comparées à l'indice de leur marché
- Source : Yahoo Finance, avec `yfinance`
- Disponibilité : gratuit, sans compte, mais il faut internet

## 4. Données

- Période : 1 an
- Fréquence : un prix par jour de bourse
- Prix retenu : le prix de clôture
- Ajustement : clôture non ajustée des dividendes
- Valeurs manquantes : on garde seulement les dates communes aux trois séries, et on vérifie qu'il n'y a pas de valeur manquante

## 5. Indicateurs, graphiques et page Dash

Indicateurs :

- rendement de chaque jour
- performance sur la période
- écart de Microsoft et de NVIDIA avec le NASDAQ

Graphique : les trois courbes en base 100.

Page Dash : le nom de l'indice et des deux instruments, le graphique, les indicateurs, et un message si les données manquent.

Interaction minimum : un contrôle pour choisir la période ou l'indicateur.

## 6. Backlog

Toutes les Issues : https://github.com/Marceeell1/esilv-marketpulse-IF7-tBanana/issues

- [Issue #3](https://github.com/Marceeell1/esilv-marketpulse-IF7-tBanana/issues/3) : Comparer deux instruments au benchmark. Développeur : Loïs. Reviewers : Arnaud et Marcellin.
- [Issue #5](https://github.com/Marceeell1/esilv-marketpulse-IF7-tBanana/issues/5) : Écrire le cahier des charges du projet. Développeur : Loïs. Reviewers : Arnaud et Marcellin.
- [Issue #6](https://github.com/Marceeell1/esilv-marketpulse-IF7-tBanana/issues/6) : Fix data provider and make data tests work offline. Développeur : Arnaud. Reviewer : Loïs.

Chaque Issue donne les critères d'acceptation.

## 7. Lancement, test, risques et exclusions

Installation :

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Test :

```bash
pytest -q
```

Lancement :

```bash
bash scripts/run_dashboard.sh
```

Puis ouvrir http://127.0.0.1:8050 dans le navigateur.

- Risques et dépendances externes : Yahoo Finance peut ne pas répondre, et il faut internet pour récupérer les données.
- Exclusions : Bloomberg, mise en ligne, Docker, et les indicateurs facultatifs (volatilité, drawdown, corrélation, Sharpe).
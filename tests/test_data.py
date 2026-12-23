
import pandas as pd

# Fichiers à tester
fichiers = [
    "src/data/nasdaq_data.csv",
    "src/data/microsoft_data.csv",
    "src/data/nvidia_data.csv"
]


def test_donnees_sans_valeurs_manquantes():
    for fichier in fichiers:
        data = pd.read_csv(fichier)
        assert data.isnull().sum().sum() == 0


def test_dates_sans_doublons():
    for fichier in fichiers:
        data = pd.read_csv(fichier)
        assert data["Date"].duplicated().sum() == 0


def test_prix_positifs():
    for fichier in fichiers:
        data = pd.read_csv(fichier)
        assert (data["Close"] > 0).all()


import pandas as pd

# Liste des fichiers à vérifier
fichiers = [
    "src/data/nasdaq_data.csv",
    "src/data/microsoft_data.csv",
    "src/data/nvidia_data.csv"
]

# Vérifier chaque fichier
for fichier in fichiers:
    data = pd.read_csv(fichier)

    valeurs_manquantes = data.isnull().sum().sum()
    dates_doubles = data["Date"].duplicated().sum()
    prix_invalides = (data["Close"] <= 0).sum()

    print("\nVérification :", fichier)
    print("Valeurs manquantes :", valeurs_manquantes)
    print("Dates en double :", dates_doubles)
    print("Prix négatifs ou nuls :", prix_invalides)

    if valeurs_manquantes == 0 and dates_doubles == 0 and prix_invalides == 0:
        print("Résultat : Données correctes")
    else:
        print("Résultat : Problème détecté")


import yfinance as yf

# Les trois instruments financiers 
instruments = {
    "NASDAQ": "^IXIC",
    "Microsoft": "MSFT",
    "NVIDIA": "NVDA"
}

# Télécharger les données sur une année
for nom, symbole in instruments.items():
    data = yf.download(
        symbole,
        period="1y",
        interval="1d",
        multi_level_index=False
    )

    if data.empty:
        print(f"Aucune donnée récupérée pour {nom}.")
    else:
        nom_fichier = f"src/data/{nom.lower()}_data.csv"
        data.to_csv(nom_fichier)
        print(f"Données de {nom} téléchargées avec succès !")

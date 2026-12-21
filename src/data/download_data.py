
import yfinance as yf

# Test
ticker = "MSFT"

# Récupérer les cours sur une année
data = yf.download(ticker, period="1y", interval="1d")

# Vérifier que les données ont bien été récupérées
if data.empty:
    print("Aucune donnée récupérée.")
else:
    data.to_csv("src/data/msft_data.csv")
    print("Données téléchargées avec succès !")
    print(data.head())

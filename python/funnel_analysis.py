import pandas as pd
from pathlib import Path

# Resolve project root dynamically
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "ab_test_data.csv"

df = pd.read_csv(DATA_PATH)

impressions = df["impression"].sum()
clicks = df["click"].sum()
purchases = df["purchase"].sum()

print("Impressions:", impressions)
print("Clicks:", clicks)
print("Purchases:", purchases)

print("CTR (%):", round(clicks / impressions * 100, 2))
print("Purchase Rate (%):", round(purchases / clicks * 100, 2))

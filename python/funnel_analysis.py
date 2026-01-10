import os
import pandas as pd

# -----------------------------
# Paths
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "ab_test_data.csv")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

os.makedirs(RESULTS_DIR, exist_ok=True)

# -----------------------------
# Load Data
# -----------------------------

df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.lower().str.strip()

# -----------------------------
# USER-LEVEL FUNNEL AGGREGATION
# -----------------------------

user_funnel = (
    df.groupby("user_id")
      .agg(
          impression=("impression", "max"),
          click=("click", "max"),
          purchase=("purchase", "max")
      )
      .reset_index()
)

# -----------------------------
# Funnel Metrics
# -----------------------------

impression_users = user_funnel[user_funnel["impression"] == 1].shape[0]
click_users = user_funnel[user_funnel["click"] == 1].shape[0]
purchase_users = user_funnel[user_funnel["purchase"] == 1].shape[0]

funnel_df = pd.DataFrame({
    "stage": ["Impression", "Click", "Purchase"],
    "users": [impression_users, click_users, purchase_users]
})

# Conversion rate from previous stage
funnel_df["conversion_rate"] = funnel_df["users"] / funnel_df["users"].iloc[0]

# -----------------------------
# Save Results
# -----------------------------

funnel_df.to_csv(
    os.path.join(RESULTS_DIR, "funnel_metrics.csv"),
    index=False
)

print("✅ Funnel metrics saved in results/funnel_metrics.csv")


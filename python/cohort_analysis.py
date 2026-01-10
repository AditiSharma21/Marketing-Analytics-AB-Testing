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

required_cols = {"user_id", "impression", "click", "purchase"}
missing = required_cols - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {missing}")

# -----------------------------
# USER-LEVEL AGGREGATION
# -----------------------------

user_level = (
    df.groupby("user_id")
      .agg(
          impression=("impression", "max"),
          click=("click", "max"),
          purchase=("purchase", "max")
      )
      .reset_index()
)

# -----------------------------
# COHORT ASSIGNMENT
# -----------------------------
# Cohort based on highest funnel stage reached

def assign_cohort(row):
    if row["purchase"] == 1:
        return "Purchase Cohort"
    elif row["click"] == 1:
        return "Click Cohort"
    elif row["impression"] == 1:
        return "Impression Cohort"
    else:
        return "No Engagement"

user_level["cohort"] = user_level.apply(assign_cohort, axis=1)

# -----------------------------
# COHORT METRICS
# -----------------------------

cohort_metrics = (
    user_level.groupby("cohort")
    .agg(
        users=("user_id", "count"),
        purchasers=("purchase", "sum")
    )
    .reset_index()
)

cohort_metrics["conversion_rate"] = (
    cohort_metrics["purchasers"] / cohort_metrics["users"]
)

# -----------------------------
# Save Results
# -----------------------------

cohort_metrics.to_csv(
    os.path.join(RESULTS_DIR, "cohort_analysis.csv"),
    index=False
)

print("✅ Cohort analysis saved in results/cohort_analysis.csv")

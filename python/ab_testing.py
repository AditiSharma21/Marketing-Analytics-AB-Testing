# ----------------------------------
# Marketing A/B Testing Analysis
# Metric: Purchase per Click
# ----------------------------------

import os
import pandas as pd
import numpy as np
from statsmodels.stats.proportion import proportions_ztest
from scipy import stats

# ----------------------------------
# Paths
# ----------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "ab_test_data.csv")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

# ----------------------------------
# Load Data
# ----------------------------------

df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.lower().str.strip()

required_cols = {"user_id", "variant", "click", "purchase"}
missing = required_cols - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {missing}")

# ----------------------------------
# User-level aggregation
# ----------------------------------

user_level = (
    df.groupby(["user_id", "variant"])
      .agg(
          clicks=("click", "sum"),
          purchases=("purchase", "sum")
      )
      .reset_index()
)

# Keep only users with at least one click
user_level = user_level[user_level["clicks"] > 0]

# ----------------------------------
# Split Control & Variant
# ----------------------------------

groups = user_level["variant"].unique()
if len(groups) != 2:
    raise ValueError(f"A/B test requires exactly 2 groups, found: {groups}")

control_label, variant_label = groups[0], groups[1]

control = user_level[user_level["variant"] == control_label]
variant = user_level[user_level["variant"] == variant_label]

# ----------------------------------
# Purchase per Click
# ----------------------------------

control_purchases = control["purchases"].sum()
variant_purchases = variant["purchases"].sum()

control_clicks = control["clicks"].sum()
variant_clicks = variant["clicks"].sum()

control_rate = control_purchases / control_clicks
variant_rate = variant_purchases / variant_clicks

# ----------------------------------
# Z-test (Proportions)
# ----------------------------------

z_stat, p_value = proportions_ztest(
    [variant_purchases, control_purchases],
    [variant_clicks, control_clicks]
)

# ----------------------------------
# Lift
# ----------------------------------

lift = ((variant_rate - control_rate) / control_rate) * 100

# ----------------------------------
# Confidence Intervals (95%)
# ----------------------------------

def proportion_ci(successes, trials, alpha=0.05):
    p = successes / trials
    z = stats.norm.ppf(1 - alpha / 2)
    margin = z * np.sqrt((p * (1 - p)) / trials)
    return p - margin, p + margin

control_ci = proportion_ci(control_purchases, control_clicks)
variant_ci = proportion_ci(variant_purchases, variant_clicks)

# ----------------------------------
# Save Results
# ----------------------------------

# A/B summary
pd.DataFrame({
    "group": ["Control", "Variant"],
    "purchase_per_click": [control_rate, variant_rate]
}).to_csv(
    os.path.join(RESULTS_DIR, "ab_test_summary.csv"),
    index=False
)

# Lift
pd.DataFrame({
    "metric": ["Lift (%)"],
    "value": [round(lift, 2)]
}).to_csv(
    os.path.join(RESULTS_DIR, "lift_analysis.csv"),
    index=False
)

# Confidence intervals
pd.DataFrame({
    "group": ["Control", "Variant"],
    "lower_ci": [control_ci[0], variant_ci[0]],
    "upper_ci": [control_ci[1], variant_ci[1]]
}).to_csv(
    os.path.join(RESULTS_DIR, "confidence_intervals.csv"),
    index=False
)

# Statistical summary
with open(os.path.join(RESULTS_DIR, "statistical_results.txt"), "w") as f:
    f.write("A/B Testing Results (Purchase per Click)\n")
    f.write("--------------------------------------\n")
    f.write(f"Control purchase/click: {control_rate:.4f}\n")
    f.write(f"Variant purchase/click: {variant_rate:.4f}\n")
    f.write(f"Lift: {lift:.2f}%\n")
    f.write(f"Z-statistic: {z_stat:.4f}\n")
    f.write(f"P-value: {p_value:.4f}\n")
    f.write(
        "Decision: Reject Null Hypothesis\n"
        if p_value < 0.05
        else "Decision: Fail to Reject Null Hypothesis\n"
    )

# ----------------------------------
# Console Output
# ----------------------------------

print("✅ A/B Test completed successfully")
print(f"Control purchase/click: {control_rate:.4f}")
print(f"Variant purchase/click: {variant_rate:.4f}")
print(f"Lift: {lift:.2f}%")
print(f"P-value: {p_value:.4f}")
print("📁 Results saved in /results")

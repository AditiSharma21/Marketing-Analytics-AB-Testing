import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

df = pd.read_csv("../data/ab_test_data.csv")

control = df[df["variant"] == "control"]["purchase"]
variant = df[df["variant"] == "variant"]["purchase"]

count = [control.sum(), variant.sum()]
nobs = [len(control), len(variant)]

z_stat, p_value = proportions_ztest(count, nobs)

control_cr = control.mean()
variant_cr = variant.mean()
lift = ((variant_cr - control_cr) / control_cr) * 100

print("Control Conversion Rate:", round(control_cr, 4))
print("Variant Conversion Rate:", round(variant_cr, 4))
print("Lift (%):", round(lift, 2))
print("Z-Statistic:", round(z_stat, 2))
print("P-Value:", round(p_value, 4))

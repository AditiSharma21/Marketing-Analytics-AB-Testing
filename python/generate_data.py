import pandas as pd
import numpy as np

np.random.seed(42)

n_users = 3000

df = pd.DataFrame({
    "user_id": range(1, n_users + 1),
    "variant": np.random.choice(["control", "variant"], n_users),
    "campaign": np.random.choice(["Email", "Paid Ads", "Organic"], n_users),
    "impression": 1
})

df["click"] = np.random.binomial(1, 0.42, n_users)

df["purchase"] = df.apply(
    lambda x: np.random.binomial(
        1,
        0.13 if x["variant"] == "variant" else 0.11
    ) if x["click"] == 1 else 0,
    axis=1
)

df.to_csv("../data/ab_test_data.csv", index=False)
print("✅ Dataset generated successfully!")

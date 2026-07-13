import numpy as np
import pandas as pd

# ==========================
# SETTINGS
# ==========================
np.random.seed(42)
n = 421

# ==========================
# LATENT VARIABLES
# ==========================

PA = np.random.normal(0, 1, n)      # Perceived Authenticity
PHV = np.random.normal(0, 1, n)     # Perceived Health Value
PAT = np.random.normal(0, 1, n)     # Place Attachment

# Destination Image
DI = (
    0.35 * PA +
    0.40 * PHV +
    0.30 * PAT +
    np.random.normal(0, 0.40, n)
)

# Tourist Satisfaction
TS = (
    0.75 * DI +
    np.random.normal(0, 0.35, n)
)

# Revisit Intention
RI = (
    0.80 * TS +
    np.random.normal(0, 0.30, n)
)

# ==========================
# FUNCTION TO CREATE ITEMS
# ==========================

def create_items(latent, prefix):
    items = {}
    for i in range(1, 6):
        item = latent + np.random.normal(0, 0.35, len(latent))

        # Convert to Likert Scale (1-5)
        item = pd.qcut(
            item,
            q=5,
            labels=[1, 2, 3, 4, 5]
        ).astype(int)

        items[f"{prefix}{i}"] = item

    return items

# ==========================
# GENERATE ITEMS
# ==========================

data = {}

data.update(create_items(PA, "PA"))
data.update(create_items(PHV, "PHV"))
data.update(create_items(PAT, "PAT"))
data.update(create_items(DI, "DI"))
data.update(create_items(TS, "TS"))
data.update(create_items(RI, "RI"))

df = pd.DataFrame(data)

# ==========================
# DEMOGRAPHICS
# ==========================

df["Gender"] = np.random.choice(
    ["Male", "Female"],
    size=n,
    p=[0.52, 0.48]
)

df["Age"] = np.random.choice(
    ["18-24", "25-34", "35-44", "45-54", "55+"],
    size=n,
    p=[0.28, 0.32, 0.20, 0.12, 0.08]
)

df["Education"] = np.random.choice(
    ["High School", "Bachelor", "Master", "Doctoral", "Other"],
    size=n,
    p=[0.10, 0.45, 0.30, 0.10, 0.05]
)

df["Visit_Frequency"] = np.random.choice(
    ["Once", "2-3 Times", "4-5 Times", "More than 5 Times"],
    size=n,
    p=[0.25, 0.40, 0.20, 0.15]
)

# ==========================
# SAVE FILE
# ==========================

df.to_excel(
    "Wellness_Tourism_421_Samples.xlsx",
    index=False
)

print("Dataset created successfully!")
print("Shape:", df.shape)
print(df.head())
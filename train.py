import os
import pandas as pd
from prophet import Prophet
import pickle

BASE_DIR = os.path.dirname(__file__)

DATA_PATH = os.path.join(BASE_DIR, "data", "walmart.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model", "model.pkl")

os.makedirs(os.path.join(BASE_DIR, "model"), exist_ok=True)

# =========================
# LOAD DATA
# =========================
df = pd.read_csv(DATA_PATH)

df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# 🔥 IMPORTANT: use only ONE store
df = df[df["Store"] == 1]

df = df.rename(columns={
    "Date": "ds",
    "Weekly_Sales": "y"
})

df = df[["ds", "y"]]
df = df.sort_values("ds")

# =========================
# TRAIN MODEL
# =========================
model = Prophet()
model.fit(df)

# =========================
# SAVE MODEL
# =========================
with open(MODEL_PATH, "wb") as f:
    pickle.dump(model, f)

print("Model trained on Walmart dataset ✔")
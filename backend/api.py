from fastapi import FastAPI
import pickle
import os

app = FastAPI()

BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "..", "model", "model.pkl")

model = pickle.load(open(MODEL_PATH, "rb"))

@app.get("/")
def home():
    return {"message": "API is running"}

@app.get("/predict")
def predict(days: int = 30):

    future = model.make_future_dataframe(periods=days)
    forecast = model.predict(future)

    return {
        "forecast": forecast["yhat"].tail(days).tolist()
    }
import streamlit as st
import requests

st.title("🚀 Demand Forecasting System (Level 5)")

days = st.slider("Forecast Days", 1, 60, 30)

API_URL = "http://127.0.0.1:8000/predict"

if st.button("Get Forecast"):

    try:
        response = requests.get(API_URL, params={"days": days})
        data = response.json()["forecast"]

        st.subheader("📊 Forecast Output")
        st.line_chart(data)

        st.success("Data fetched from FastAPI backend ✔")

    except Exception as e:
        st.error(f"Error connecting to API: {e}")
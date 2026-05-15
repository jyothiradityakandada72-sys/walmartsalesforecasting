📊 Walmart Sales Forecasting System
🧠 Project Overview

This project is an end-to-end machine learning system that forecasts Walmart retail sales using historical store-level data. It uses time-series forecasting to capture trends and patterns in weekly sales across different stores.

The system is built with a production-style architecture consisting of a trained ML model, a FastAPI backend for serving predictions, and a Streamlit frontend for interactive visualization.

🚀 Key Features
Forecast weekly sales using historical Walmart data
Time-series modeling using Facebook Prophet
REST API for real-time predictions
Interactive dashboard for visualization
Modular ML pipeline (training, backend, frontend separated)
🛠 Tech Stack
Python
Pandas, NumPy
Facebook Prophet
FastAPI
Streamlit
REST APIs
Pickle (model serialization)

📁 Project Structure
dflevel5/
│
├── backend/        # FastAPI backend
├── frontend/       # Streamlit UI
├── data/           # Walmart dataset
├── model/          # Trained ML model
├── train.py        # Model training script

⚙️ How to Run
1️⃣ Install dependencies
pip install -r requirements.txt
2️⃣ Train the model
python train.py
3️⃣ Run backend API
uvicorn backend.api:app --reload
4️⃣ Run frontend UI
streamlit run frontend/app.py

📊 Example Output
Input: Forecast days (e.g., 30)
Output: Predicted weekly sales trend
Visualization: Interactive line chart of forecasted sales

🧠 What I Learned
Time-series forecasting using Prophet
API development using FastAPI
Frontend integration using Streamlit
End-to-end ML system design
Real-world data preprocessing and modeling

📌 Project Type

End-to-End Machine Learning + Deployment Project

🔥 Future Improvements
Add store-wise forecasting
Improve accuracy with feature engineering
Deploy on cloud (AWS / Render / HuggingFace)
Add authentication and database integration

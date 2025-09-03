# model/test_model.py
import joblib
import os
import pandas as pd
from model.preprocess import load_data_from_conn, transform
from database.db_connection import get_connection

MODEL_PATH = os.getenv("MODEL_PATH", "model/fraud_model.pkl")
ARTIFACT_PATH = os.getenv("ARTIFACT_DIR", "model")

def test_model():
    conn = None
    try:
        conn = get_connection()
        df = load_data_from_conn(conn)
        # load artifacts and model
        artifacts = joblib.load(os.path.join(ARTIFACT_PATH, "preprocess_artifacts.pkl"))
        scaler = artifacts["scaler"]
        enc_m = artifacts["enc_merchant"]
        enc_l = artifacts["enc_location"]
        X = transform(df[["amount","balance","merchant","location"]], scaler, enc_m, enc_l)
        model = joblib.load(MODEL_PATH)
        sample = X.iloc[[0]]
        pred = model.predict(sample)[0]
        proba = model.predict_proba(sample)[0][1] if hasattr(model, "predict_proba") else None
        print("Prediction:", pred, "Prob:", proba)
    finally:
        if conn: conn.close()

if __name__ == "__main__":
    test_model()

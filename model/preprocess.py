# model/preprocess.py
import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib
import os

ARTIFACT_DIR = os.getenv("ARTIFACT_DIR", ".")

def load_data_from_conn(conn):
    """Load transactions table into DataFrame. Returns df."""
    df = pd.read_sql("SELECT * FROM transactions", con=conn)
    # Ensure required columns exist
    for col in ("amount", "balance", "merchant", "location", "is_fraud"):
        if col not in df.columns:
            if col in ("amount", "balance"):
                df[col] = 0.0
            elif col == "is_fraud":
                df[col] = 0
            else:
                df[col] = "Unknown"
    if df.empty:
        # create a small synthetic row if DB empty
        df = pd.DataFrame([{
            "amount": 100.0, "balance": 1000.0, "merchant": "sample", "location": "Unknown", "is_fraud": 0
        }])
    return df

def fit_preprocessors(X):
    """Fit and return (scaler, enc_merchant, enc_location)."""
    scaler = StandardScaler()
    scaler.fit(X[["amount", "balance"]])
    enc_merchant = LabelEncoder().fit(X["merchant"].astype(str))
    enc_location = LabelEncoder().fit(X["location"].astype(str))
    return scaler, enc_merchant, enc_location

def transform(X, scaler, enc_merchant, enc_location):
    Xc = X.copy()
    Xc["merchant"] = enc_merchant.transform(Xc["merchant"].astype(str))
    Xc["location"] = enc_location.transform(Xc["location"].astype(str))
    Xc[["amount", "balance"]] = scaler.transform(Xc[["amount", "balance"]])
    features = Xc[["amount", "balance", "merchant", "location"]]
    return features

def build_and_save_artifacts(df, artifact_path=None):
    artifact_path = artifact_path or ARTIFACT_DIR
    X = df[["amount", "balance", "merchant", "location"]]
    scaler, enc_merchant, enc_location = fit_preprocessors(X)
    joblib.dump({"scaler": scaler, "enc_merchant": enc_merchant, "enc_location": enc_location},
                os.path.join(artifact_path, "preprocess_artifacts.pkl"))
    return scaler, enc_merchant, enc_location

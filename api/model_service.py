import os
import joblib
import numpy as np
from pathlib import Path
from loguru import logger

MODEL_PATH = os.getenv(
    "MODEL_PATH",
    str(Path(__file__).resolve().parents[1] / "model" / "fraud_model.pkl")
)
ART_PATH = os.getenv(
    "ARTIFACT_DIR",
    str(Path(__file__).resolve().parents[1] / "model" / "preprocess_artifacts.pkl")
)

# Load model + preprocessing artifacts at import
try:
    _model = joblib.load(MODEL_PATH)
    _artifacts = joblib.load(ART_PATH)
    _scaler = _artifacts["scaler"]
    _enc_merchant = _artifacts["enc_merchant"]
    _enc_location = _artifacts["enc_location"]
except Exception as e:
    logger.error(f"Model or artifact loading failed: {e}")
    raise


def _to_feature_array(payload: dict) -> np.ndarray:
    """Convert transaction payload into model feature array"""
    amount = float(payload.get("amount", 0.0))
    balance = float(payload.get("balance", 0.0))
    merchant = str(payload.get("merchant", "Unknown"))
    location = str(payload.get("location", "Unknown"))

    try:
        m_enc = _enc_merchant.transform([merchant])[0]
    except Exception:
        m_enc = 0

    try:
        l_enc = _enc_location.transform([location])[0]
    except Exception:
        l_enc = 0

    arr = np.array([[amount, balance, m_enc, l_enc]], dtype=float)
    arr[:, :2] = _scaler.transform(arr[:, :2])  # scale numeric features
    return arr


def predict(payload: dict) -> dict:
    """Run fraud prediction and return structured result"""
    X = _to_feature_array(payload)
    pred = int(_model.predict(X)[0])
    proba = (
        float(_model.predict_proba(X)[0][1])
        if hasattr(_model, "predict_proba")
        else float(pred)
    )
    return {"label": "Fraud" if pred == 1 else "Legit", "fraud_probability": proba}

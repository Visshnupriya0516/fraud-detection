# model/train_model.py
import os
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from model.preprocess import load_data_from_conn, build_and_save_artifacts, transform
from database.db_connection import get_connection

MODEL_PATH = os.getenv("MODEL_PATH", "model/fraud_model.pkl")
ARTIFACT_PATH = os.getenv("ARTIFACT_DIR", "model")

def train_model():
    conn = None
    try:
        conn = get_connection()
        df = load_data_from_conn(conn)
        # target may be is_fraud column
        y = df["is_fraud"].astype(int)
        # prepare preprocessors and features
        scaler, enc_merchant, enc_location = build_and_save_artifacts(df, artifact_path=ARTIFACT_PATH)
        X = transform(df[["amount","balance","merchant","location"]], scaler, enc_merchant, enc_location)

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y if len(y.unique())>1 else None)
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        print(classification_report(y_test, preds))
        os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
        joblib.dump(model, MODEL_PATH)
        print("Saved model to", MODEL_PATH)
    finally:
        if conn: conn.close()

if __name__ == "__main__":
    train_model()

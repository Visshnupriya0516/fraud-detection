import json
import os
import sys
import requests
from kafka import KafkaConsumer
from loguru import logger

# Ensure database imports work in Docker
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.db_connection import insert_transaction

# Config
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC", "transactions")
KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
PREDICT_API_URL = os.getenv("PREDICT_API_URL", "http://api:5000/predict")

consumer = KafkaConsumer(
    KAFKA_TOPIC,
    bootstrap_servers=KAFKA_BOOTSTRAP,
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    enable_auto_commit=True,
    auto_offset_reset="earliest",
)

logger.info(f"Subscribed to topic '{KAFKA_TOPIC}' on {KAFKA_BOOTSTRAP}")

# Main loop
for message in consumer:
    transaction = message.value
    try:
        if not isinstance(transaction, dict):
            logger.warning(f"Skipping invalid transaction: {transaction}")
            continue

        response = requests.post(PREDICT_API_URL, json=transaction, timeout=5)
        if response.status_code != 200:
            logger.error(f"Prediction API error: {response.text}")
            continue

        result = response.json()
        label = result.get("label")
        fraud_prob = result.get("fraud_probability")

        if label is None or fraud_prob is None:
            logger.error(f"Invalid prediction response: {result}")
            continue

        insert_transaction(
            account_id=transaction.get("account_id"),
            amount=transaction.get("amount"),
            merchant=transaction.get("merchant"),
            balance=transaction.get("balance"),
            location=transaction.get("location"),
            prediction=label,
            fraud_probability=fraud_prob,
        )

        logger.info(
            f"Tx {transaction} → Label: {label} (Fraud Prob={fraud_prob:.2f})"
        )

    except requests.exceptions.RequestException as e:
        logger.error(f"Request to prediction API failed: {e}")
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")

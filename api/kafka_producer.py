import os
import json
import time
import random
from kafka import KafkaProducer

KAFKA_TOPIC = os.getenv("KAFKA_TOPIC", "transactions")
KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

LOCATIONS = ["US", "IN", "EU", "SG", "BR"]
MERCHANTS = ["Amazon", "Walmart", "Flipkart", "Uber", "PayTM"]


def generate_transaction():
    return {
        "account_id": random.randint(1000, 9999),
        "amount": round(random.uniform(10, 5000), 2),
        "balance": round(random.uniform(0, 20000), 2),
        "merchant": random.choice(MERCHANTS),
        "location": random.choice(LOCATIONS)
    }


if __name__ == "__main__":
    interval = float(os.getenv("PRODUCER_INTERVAL", 1.0))
    while True:
        tx = generate_transaction()
        producer.send(KAFKA_TOPIC, tx)
        print("Sent:", tx)
        time.sleep(interval)

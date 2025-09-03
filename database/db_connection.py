import os
import logging
from mysql.connector import connect, Error

logging.basicConfig(level=logging.INFO)
LOG = logging.getLogger("db")

# DB config
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "fraud_detection")


def get_connection():
    """Return a new MySQL connection."""
    try:
        return connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            autocommit=False,
        )
    except Error as e:
        LOG.error("DB connection failed: %s", e)
        raise


def insert_transaction(account_id, amount, merchant=None, balance=None,
                       location=None, prediction="Legit", fraud_probability=None):
    """Insert a transaction and return inserted id."""
    conn, cursor = None, None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        sql = """
        INSERT INTO transactions
        (account_id, amount, merchant, balance, location, is_fraud, prediction, fraud_probability)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        is_fraud = 1 if str(prediction).lower().startswith("fraud") else 0
        cursor.execute(sql, (
            account_id, amount, merchant, balance,
            location, is_fraud, prediction, fraud_probability
        ))
        conn.commit()
        return cursor.lastrowid
    except Error as e:
        LOG.error("Insert transaction failed: %s", e)
        if conn:
            conn.rollback()
        return None
    finally:
        if cursor: cursor.close()
        if conn: conn.close()


def fetch_transactions(limit=50):
    """Return most recent transactions as list of dicts."""
    conn, cursor = None, None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT id, account_id, amount, merchant, balance, location,
                   prediction, fraud_probability, created_at
            FROM transactions
            ORDER BY created_at DESC
            LIMIT %s
        """
        cursor.execute(sql, (limit,))
        return cursor.fetchall()
    except Error as e:
        LOG.error("Fetch transactions failed: %s", e)
        return []
    finally:
        if cursor: cursor.close()
        if conn: conn.close()

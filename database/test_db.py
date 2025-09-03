# database/test_db.py
from database.db_connection import get_connection
import logging

LOG = logging.getLogger("test_db")
logging.basicConfig(level=logging.INFO)

def test_db_connection():
    conn = None
    try:
        conn = get_connection()
        LOG.info("Connection OK")
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES")
        LOG.info("Tables: %s", cursor.fetchall())
        cursor.close()
    except Exception as e:
        LOG.error("DB test failed: %s", e)
    finally:
        if conn: conn.close()

if __name__ == "__main__":
    test_db_connection()

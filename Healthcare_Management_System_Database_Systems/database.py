import os
from contextlib import contextmanager
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
load_dotenv()
def get_connection():
    return psycopg2.connect(host=os.getenv("DB_HOST","localhost"),port=os.getenv("DB_PORT","5432"),
        dbname=os.getenv("DB_NAME","healthcare_db"),user=os.getenv("DB_USER","postgres"),
        password=os.getenv("DB_PASSWORD",""),cursor_factory=RealDictCursor)
@contextmanager
def db_cursor():
    conn=get_connection()
    try:
        with conn:
            with conn.cursor() as cur: yield cur
    finally: conn.close()
def test_connection():
    with db_cursor() as cur:
        cur.execute("SELECT current_database() AS database")
        return cur.fetchone()

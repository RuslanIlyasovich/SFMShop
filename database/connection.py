import psycopg2
from psycopg2.extras import RealDictCursor

from os import environ
from dotenv import load_dotenv


def connect_to_db():
    # Подключение к БД
    load_dotenv()
    return psycopg2.connect(
        host=environ.get("DB_HOST"),
        port=environ.get("DB_PORT"),
        database=environ.get("DB_NAME"),
        user=environ.get("DB_USER"),
        password=environ.get("DB_PASSWORD", "admin")
    )

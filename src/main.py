import psycopg2

from os import environ
from dotenv import load_dotenv


load_dotenv()
conn = psycopg2.connect(
    host=environ.get("DB_HOST"),
    port=environ.get("DB_PORT"),
    database=environ.get("DB_NAME"),
    user=environ.get("DB_USER"),
    password=environ.get("DB_PASSWORD", "admin")
)


cursor = conn.cursor()
cursor.execute(
    "insert into products (name, price, quantity) values (%s, %s, %s)",
    ("Видеокарта", 130000, 20)
)
conn.commit()

cursor.close()
conn.close()

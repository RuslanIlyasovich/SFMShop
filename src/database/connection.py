from psycopg2 import  connect, sql
from psycopg2.extensions import connection

from os import environ
from dotenv import load_dotenv


def connect_to_db():
    # Подключение к БД
    load_dotenv()
    return connect(
        host=environ.get("DB_HOST"),
        port=environ.get("DB_PORT"),
        database=environ.get("DB_NAME"),
        user=environ.get("DB_USER"),
        password=environ.get("DB_PASSWORD", "admin")
    )


def select_by_id(conn: connection, table: str, record_id: int) -> tuple | None:
    """Получить запись таблицы по id"""
    with conn.cursor() as cur:
        query = sql.SQL("SELECT * FROM {table_name} WHERE id=%s").format(
            table_name=sql.Identifier(table)
        )
        cur.execute(query, (record_id,))
        return cur.fetchone()


def select_all(conn: connection, table: str) -> list[tuple]:
    """Получить все записи таблицы"""
    with conn.cursor() as cur:
        query = sql.SQL("SELECT * FROM {table_name}").format(
            table_name=sql.Identifier(table)
        )
        cur.execute(query)
        return cur.fetchall()


def insert_data(conn: connection, table: str, data: dict) -> tuple | None:
    """Универсальная вставка. Словарь {колонка: значение}"""
    if not data:
        return None

    with conn:
        with conn.cursor() as cur:
            query = sql.SQL("INSERT INTO {table_name} ({columns}) values ({items}) RETURNING *").format(
                table_name=sql.Identifier(table),
                columns=sql.SQL(", ").join(map(sql.Identifier, data.keys())),
                items=sql.SQL(", ").join(sql.Placeholder() * len(data))
            )
            cur.execute(query, tuple(data.values()))
            return cur.fetchone()


def update_data(conn: connection, table: str, record_id: int, data: dict) -> tuple | None:
    """Универсальное обновление. Словарь {колонка: новое значение}"""
    if not data:
        return None

    with conn:
        with conn.cursor() as cur:
            query = sql.SQL("UPDATE {table_name} SET {items} WHERE id=%s RETURNING *").format(
                table_name=sql.Identifier(table),
                items=sql.SQL(", ").join(
                    sql.SQL("{}=%s").format(sql.Identifier(col)
                ) for col in data
            ))
            cur.execute(query, (*data.values(), record_id))
            return cur.fetchone()


def delete_data(conn: connection, table: str, record_id: int) -> int:
    with conn:
        with conn.cursor() as cur:
            query = sql.SQL("DELETE FROM {table_name} WHERE id=%s").format(
                table_name=sql.Identifier(table)
            )
            cur.execute(query, (record_id,))
            return cur.rowcount

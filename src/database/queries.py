from psycopg2 import sql, Error

from src.database import connection as db


def  get_user_order_history(conn, user_id) -> list[tuple]:
    with conn:
        with conn.cursor() as cur:
            query = sql.SQL("""
                SELECT *
                FROM ...
                WHERE orders.user_id=%s
                ORDER BY users.created_at DESC
            """)
            cur.execute(query, (user_id,))
            return cur.fetchall()


def get_order_statistics(conn) -> list[tuple]:
    with conn:
        with conn.cursor() as cur:
            query = sql.SQL("""
                SELECT user_id, COUNT(*) as order_count, SUM(total) as total_sum
                FROM orders
                GROUP BY user_id
                ORDER BY total_sum DESC
            """)
            cur.execute(query)
            return cur.fetchall()


if __name__ == "__main__":
    try:
        db_connection = db.connect_to_db()
        ...
    except Error as err:
        print("Ошибка в get_orders_with_products", err)
    finally:
        db_connection.close()

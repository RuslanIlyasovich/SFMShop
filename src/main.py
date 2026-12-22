from psycopg2 import Error

from src.database import connection as db


def main(conn) -> None:
    # Добавление и получение пользователя
    try:
        new_user = db.insert_data(
            conn,
            table="users",
            data={"name": "Иван", "email": "iva@test.ru"})
        conn.commit()

        get_user = db.select_by_id(conn, "users", new_user[0])

        print(f"Пользователь создан:", new_user[1] + ", " + new_user[2])
        print("Пользователь найден: ", get_user[:3])
    except Error as err:
        conn.rollback()
        print(f"Ошибка при создании пользователя: {err}")
    finally:
        conn.close()

    # Добавление и получение заказа
    try:
        new_order = db.insert_data(
            conn,
            table="orders",
            data={"user_id": 19, "total": 25000}
        )
        conn.commit()

        get_order = db.select_by_id(conn, "orders", new_order[0])
        print(f"Заказ создан: {new_order}")
        print(f"Заказы пользователя: {get_order}")
    except Error as err:
        print(f"Ошибка при создании заказа: {err}")
    finally:
        conn.close()


if __name__ == "__main__":
    main(db.connect_to_db())

# Ссылочную целостность (заказ ссылается на существующего пользователя) здесь
# проверяем вручную. В реляционной БД это делает внешний ключ REFERENCES сам.

users = {1: "Иван", 2: "Мария"}   # id -> имя
orders = []                        # каждый заказ: {"user_id": ..., "total": ...}


def add_order(user_id, total):
    # Ручная проверка целостности: пользователь должен существовать
    if user_id not in users:
        print(f"Заказ для несуществующего пользователя {user_id} отклонён")
        return
    orders.append({"user_id": user_id, "total": total})


add_order(1, 1500)
add_order(1, 500)
add_order(2, 3000)
add_order(99, 100)   # пользователя 99 нет — заказ отклонён

# Сумма заказов по каждому пользователю
for user_id, name in users.items():
    total = sum(o["total"] for o in orders if o["user_id"] == user_id)
    print(f"{name}: заказы на {total}")

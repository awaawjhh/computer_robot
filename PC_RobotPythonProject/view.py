def decor_func(input_func):
    def outer_func(*args, **kwargs):
        print(30*"-")
        result = input_func(*args, **kwargs)
        print(30*"-")
        return result
    return outer_func



def get_positive_int(prompt):
    while True:
        try:
            num = int(input(prompt))
            if num > 0:
                return num
            print("Введите корректное число!")
        except ValueError:
            print("Введите число!")



def get_text(prompt):
    return input(prompt)



def show_text(text):
    print(text)



@decor_func
def say_hi():
    print("Приветсутвуем вас в админ панели! (V1.5.0)")



@decor_func
def show_stats(user):
    if user["is_admin"] == 1:
        str_admin = "Есть"
    else:
        str_admin = "Нету"
    print("Статистика аккаунта:\n"
          f"Аккаунт: {user['login']}\n"
          f"Возраст: {user['age']}\n"
          f"Админка: {str_admin}\n"
          f"Наиграно часов: {user['total_hours']}\n"
          f"Потрачено денег: {user['total_revenue']}")
    if user["inv"]:
        print("Инвентарь:")
        for key, value in user["inv"].items():
            print(f"   {key}: {value} шт.")
    else:
        print("Инвентарь: Пусто")



@decor_func
def show_cheques_view(orders, generator):
    if not orders:
        print("Чеков пока нет.")
        return
    print(f"Всего чеков в базе: {len(orders)}\n")
    limit = get_positive_int("Введите кол-во чеков которые вы хотите вывести:  ")
    for index, order in generator(orders, limit):
        print(f"--- Чек №{index} ---")
        for key, value in order.items():
            print(f"{key}: {value}")
        print()



def show_pcs_list(sorted_pcs):
    for pc in sorted_pcs:
        print(f"ПК №{pc['id']} Цена: {pc['price_per_hour']} руб/час\n"
              f"   Видеокарта: {pc['stats']['GPU']}\n"
              f"   Процессор: {pc['stats']['CPU']}'\n"
              f"   ОЗУ: {pc['stats']['RAM']}\n")



def show_parts_list(parts, selected_type):
    for part in parts:
        if part["type"] == selected_type:
            print(f"Номер №{part['id']} Цена: {part['price']}\n"
                  f"   Название {part['name']}\n"
                  f"   Кол-во на складе: {part['stock']}\n")



@decor_func
def show_part_cheque_view(account, part_name, price, str_method, change):
    print(f"ЧЕК {' '*22} ЧЕК\n"
          f"Аккаунтом: {account}\n"
          f"Куплено комплектующее: {part_name}\n"
          f"Оплачено: {price} руб.\n"
          f"Метод оплаты: {str_method}\n"
          f"Сдача: {change}")



@decor_func
def show_pc_cheque_view(account, pc_id, hours, price, str_method, change):
    print(f"ЧЕК {' '*22} ЧЕК\n"
          f"Аккаунтом: {account}\n"
          f"Арендован пк: №{pc_id}\n"
          f"На {hours} часов\n"
          f"Оплачено: {price} руб.\n"
          f"Метод оплаты: {str_method}\n"
          f"Сдача: {change}")

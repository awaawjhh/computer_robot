import json
import os
from itertools import cycle



def load_json(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_json(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)



def decor_func(input_func):
     def outer_func(*args, **kwargs):
         print(30*"-")
         result = input_func(*args, **kwargs)
         print(30*"-")
         return result
     return outer_func



def cheque_generator(orders, limit):
    for i, order in list(enumerate(orders, start=1))[-limit:]:
        yield i, order



def crypt(text):
    key = "12345678dota2"
    return "".join(chr(ord(c) ^ ord(k)) for c, k in zip(text, cycle(key)))



def find_user(name, users = None):
    if users == None:
        users = load_json("database.json")
    for user in users:
        if user["login"] == name:
            return user
            break



def give_admin():
    users = load_json("database.json")
    login = input("Введите логин пользователя админ панель которого вы хотите включить/выключить:  ")
    user = find_user(login, users)
    if user == None:
        print("\nТакого пользователя нету!")
    else:
        if user["is_admin"] == 0:
            user["is_admin"] = 1
            print(f"Админка пользователю {login} выдана успешно!")
            save_json("database.json", users)
        else:
            user["is_admin"] = 0
            print(f"Вы забрали админа у пользователя {login}")
            save_json("database.json", users)



@decor_func
def show_all_cheques():
    orders = load_json("orders.json")

    if not orders:
        print("Чеков пока нет.")
        return
    print(f"Всего чеков в базе: {len(orders)}\n")
    limit = get_positive_int("Введите кол-во чеков которые вы хотите вывести:  ")
    for index, order in cheque_generator(orders, limit):
        print(f"--- Чек №{index} ---")
        for key, value in order.items():
            print(f"{key}: {value}")
        print()



def get_positive_int(prompt):
    while True:
        try:
            num = int(input(prompt))
            if num > 0:
                return num
            print("Введите корректное число!")
        except ValueError:
            print("Введите число!")



@decor_func
def say_hi():
    print("Приветсутвуем вас в админ панели! (V1.4.0)")



def admin_panel():
    say_hi()
    while True:
        choice = get_positive_int("\nВыберите один из следующих пунктов:\n"
                                    "1. Переключить администратора по логину\n"
                                    "2. Вывести определённое кол-во чеков\n" 
                                    "3. Вывести информацию пользователя по логину\n"
                                    "4. Вывести общее кол-во зареганных аккаунтов\n"
                                    "5. Вывести общую выручку и кол-во наигранных часов\n"
                                    "6. Выйти из админ панели\n")
        if choice == 1:
            give_admin()
        elif choice == 2:
            show_all_cheques()
        elif choice == 3:
            login = input("Введите логин пользователя информацию о котором вы хотите посмотреть:  ")
            user = find_user(login)
            if user == None:
                print("\nТакого пользователя нету")
            else:
                show_stats(user)
        elif choice == 4:
            users = load_json("database.json")
            print(f"Кол-во аккаунтов: {len(users)}")
        elif choice == 5:
            total_revenue = 0
            total_hours = 0
            orders = load_json("orders.json")
            for order in orders:
                total_revenue += order["К оплате"]
                total_hours += order["Часы игры"]
            print(f"Общая выручка: {total_revenue}\n"
                  f"Общее кол-во наигранных часов: {total_hours}")
        elif choice == 6:
            break
        else:
            print("Неверный выбор.")




def reg_or_log():
        print("\nПриветствуем вас, вам нужен аккаунт\n")
        while True:
            choice = get_positive_int("Выберите один из пунктов:\n" \
            "1. Регистрация аккаунта\n"
            "2. Вход в аккаунт\n"
            "3. Выйти из магазина\n")
            if choice == 1:
                registration()
            elif choice == 2:
                login()
            elif choice == 3:
                print("Досвидания, всего доброго!")
                break
            else:
                print("Неверный выбор.")



def registration():
    users = load_json("database.json")
    name = input("Введите имя: ")
    password = input("Придумайте пароль: ")
    age = get_positive_int("Введите возраст: ")

    for user in users:
        if user["login"] == name:
            return print("Ошибка, такой пользователь уже есть")
        
    account = {"login": name, "password": crypt(password), "age": age, "total_revenue": 0, "total_hours": 0, "is_admin": 0, "inv": {}}
    users.append(account)
    save_json("database.json", users)
    start(name)



def login():
    users = load_json("database.json")

    name = input("Введите логин: ")
    password = input("Введите ваш пароль: ")

    for user in users:
        if user["login"] == name and crypt(user["password"]) == password:
            print("Вход выполнен")
            start(name)
            return user
    print("Неверный пароль или неправильный логин")



@decor_func
def show_stats(user):
    if user["is_admin"] == 1:
        str_admin = "Есть"
    else:
        str_admin = "Нету"
    print("Статистика аккаунта:\n" 
        f"Аккаунт: {user["login"]}\n"
        f"Возраст: {user["age"]}\n"
        f"Админка: {str_admin}\n"
        f"Наиграно часов: {user["total_hours"]}\n"
        f"Потрачено денег: {user["total_revenue"]}")
    if user["inv"]:
        print("Инвентарь:")
        for key, value in user["inv"].items():
            print(f"   {key}: {value} шт.")
    else:
        print("Инвентарь: Пусто")



def start(name):
    while True:
        choice = get_positive_int(f"\n\nПриветствуем вас, {name}. Я ваш помощник, выберите что вы хотите сделать:\n"
                        "1. Поиграть в компьютер\n"
                        "2. Купить комплектующие для своего ПК\n"
                        "3. Посмотреть статистику часов и потраченных денег в пк-клубе\n"
                        "4. Зайти в админ панель\n"
                        "5. Выйти из аккаунта\n")
        if choice == 1:
            pc_choosing(name)
        elif choice == 2:
            part_choosing(name)
        elif choice == 3:
             user = find_user(name)
             show_stats(user)
        elif choice == 4:
            user = find_user(name)
            if user["is_admin"] == 0:
                print("У вас нету доступа к админ панели!")
            else:
                password = input("Введите пароль еще раз, для того чтобы я понял что это ты:  ")
                if password == crypt(user["password"]):
                    admin_panel()
                else:
                    print("\nПароль неверный!")
        elif choice == 5:
            print("Выход из аккаунта...")
            break
        else:
            print("Неверный пункт.")



def payment(price, pc_id, hours, account, action, count):
    while True:
        method = get_positive_int("Чем будете оплачивать?\n"
        "1. Картой\n"
        "2. Наличными\n"
        "3. Отменить оплату\n")
        if method == 1:
            print("Прикладывайте. Бзим. Оплата прошла, удачи и заберите свой чек!")
            if action == 1:
                cheque(price, pc_id, hours, method, 0, account)
                break
            else:
                part_cheque(price, pc_id, account, method, 0, count)
                break
            break
        elif method == 2:
            money = get_positive_int("Сколько наличных вы хотите дать?:  ")
            if money < price:
                print("Недостаточно денег, вы обманщик!")
            else:
                change = money - price
                print(f"Вот ваша сдача: {change}, удачи, и заберите свой чек!")
                if action == 1:
                    cheque(price, pc_id, hours, method, change, account)
                    break
                else:
                    part_cheque(price, pc_id, account, method, change, count)
                    break
        elif method == 3:
            print("\nОтменяем оплату...")
            break
        else:
            print("Неправильный выбор.")



def pc_choosing(account):
    pcs = load_json("pc_menu.json")
    sorted_pcs = sorted(pcs, key=lambda x: x["price_per_hour"])
    for pc in sorted_pcs:
        print(f"ПК №{pc['id']} Цена: {pc['price_per_hour']} руб/час\n"
              f"   Видеокарта: {pc['stats']['GPU']}\n"
              f"   Процессор: {pc['stats']['CPU']}'\n"
              f"   ОЗУ: {pc['stats']['RAM']}\n")
    choice = get_positive_int("Хорошо, вот пк которые у нас есть, введите номер ПК:  ")
    for pc in pcs:
        if choice == pc["id"]:
            hours = get_positive_int("И еще вопрос, сколько вы хотите играть(в часах, и не больше 8!):  ")
            if hours > 8:
                print("\nБольше 8 часов запрещено!")
                break
            else:
                price = pc["price_per_hour"] * hours
                print(f"Все отлично, к оплате {price} руб.")
                payment(price, choice, hours, account, 1, 0)
                break
    else:
        print("Такого пк нету!")



def part_choosing(account):
    print("Добро пожаловать! Здесь вы можете купить комплектующие")
    types = {1: "RAM", 2: "CPU", 3: "GPU"}
    while True:
        parts = load_json("warehouse.json")
        choice = get_positive_int("Выберите один из пяти пунктов:\n"
                                "1. Посмотреть ОЗУ\n"
                                "2. Посмотреть процессоры\n"
                                "3. Посмотреть видеокарты\n" 
                                "4. Начать вводить id товара\n"
                                "5. Выйти из раздела\n")
        if choice in types:
            selected_type = types[choice]
            for part in parts:
                if part["type"] == selected_type:
                    print(f"Номер №{part["id"]} Цена: {part["price"]}\n"
                        f"   Название {part["name"]}\n"
                        f"   Кол-во на складе: {part["stock"]}\n")
        elif choice == 4:
            target_id = get_positive_int("Введите id товара который хотите купить:  ")
            count = get_positive_int("Введите кол-во:  ")
            for part in parts:
                if part["id"] == target_id:
                    if part["stock"] >= 0+count:
                        print(f"Вы выбрали: {part["name"]} в количестве {count} штук\n")
                        price = part["price"]*count
                        print(f"К оплате: {price}")
                        payment(price, part["name"], None, account, 2, count)
                        break
                    else:
                        print("\nКомплектующего нету в наличии!")
                        break
            else:
                print("Такого id нету!")
        elif choice == 5:
            print("Выходим.")
            break
        else:
            print("\nНеверный выбор.\n")



@decor_func
def part_cheque(price, part_name, account, method, change, count):
    parts = load_json("warehouse.json")
    users = load_json("database.json")
    user = find_user(account, users)
    user["inv"][part_name] = user["inv"].get(part_name, 0) + count
    user["total_revenue"] += price
    for part in parts:
        if part_name == part["name"]:
            part["stock"] -= count
    save_json("database.json", users)
    save_json("warehouse.json", parts)

    orders = load_json("orders.json")
    if method == 1:
        str_method = "Карта"
    else:
        str_method = "Наличные"
    cheque = {"Аккаунт": account,
              "Название комплектующего": part_name,
              "Часы игры": 0,
              "К оплате": price,
              "Метод оплаты": str_method,
              "Сдача": change}

    orders.append(cheque)
    save_json("orders.json", orders)
    print(f"ЧЕК {' '*22} ЧЕК\n"
          f"Аккаунтом: {account}\n"
          f"Куплено комплектующее: {part_name}\n"
          f"Оплачено: {price} руб.\n"
          f"Метод оплаты: {str_method}\n"
          f"Сдача: {change}")



@decor_func
def cheque(price, pc_id, hours, method, change, account):
    users = load_json("database.json")
    user = find_user(account, users)
    user["total_revenue"] += price
    user["total_hours"] += hours
    save_json("database.json", users)

    orders = load_json("orders.json")
    if method == 1:
        str_method = "Карта"
    else:
        str_method = "Наличные"
    cheque = {"Аккаунт": account,
              "id ПК": pc_id,
              "Часы игры": hours,
              "К оплате": price,
              "Метод оплаты": str_method,
              "Сдача": change}

    orders.append(cheque)
    save_json("orders.json", orders)
    print(f"ЧЕК {' '*22} ЧЕК\n"
          f"Аккаунтом: {account}\n"
          f"Арендован пк: №{pc_id}\n"
          f"На {hours} часов\n"
          f"Оплачено: {price} руб.\n"
          f"Метод оплаты: {str_method}\n"
          f"Сдача: {change}")



reg_or_log()
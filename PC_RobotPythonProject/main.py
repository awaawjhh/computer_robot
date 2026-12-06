import json
import os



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
         input_func(*args, **kwargs)
         print(30*"-")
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



def reg_or_log():
        while True:
            choice = get_positive_int("\nПриветствуем вас, вам нужен аккаунт чтобы зайти сюда, выберите один из пунктов:\n" \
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
        
    account = {"login": name, "password": password, "age": age, "total_revenue": 0, "total_hours": 0}
    users.append(account)
    save_json("database.json", users)
    start(name)



def login():
    users = load_json("database.json")

    name = input("Введите логин: ")
    password = input("Введите ваш пароль: ")

    for user in users:
        if user["login"] == name and user["password"] == password:
            print("Вход выполнен")
            start(name)
            return user
    print("Неверный пароль или неправильный логин")



@decor_func
def show_stats(user):
    print("Статистика аккаунта:\n" 
        f"Аккаунт: {user["login"]}\n"
        f"Наиграно часов: {user["total_hours"]}\n"
        f"Потрачено денег: {user["total_revenue"]}")



def start(name):
    while True:
        choice = get_positive_int(f"\n\nПриветствуем вас, {name}. Я ваш помощник, выберите что вы хотите сделать:\n"
                        "1. Поиграть в компьютер\n"
                        "2. Купить комплектующие для своего ПК\n"
                        "3. Посмотреть статистику часов и потраченных денег в пк-клубе\n"
                        "4. Выйти из аккаунта.\n ")
        if choice == 1:
            pc_choosing(name)
        elif choice == 2:
            pc_choosing(name)
        elif choice == 3:
             users = load_json("database.json")
             for user in users:
                if name == user["login"]:
                    show_stats(user)
                    break
        elif choice == 4:
            print("Досвидания, всего доброго!")
            break
        else:
            print("Неверный пункт.")



def payment(price, pc_id, hours, account):
    method = get_positive_int("Чем будете оплачивать?\n"
    "1. Картой\n"
    "2. Наличными\n")
    if method == 1:
        print("Прикладывайте. Бзим. Оплата прошла, удачной игры, и заберите свой чек!")
        cheque(price, pc_id, hours, method, 0, account)
    elif method == 2:
        money = get_positive_int("Сколько наличных вы хотите дать?:  ")
        if money < price:
            print("Недростаточно денег, вы обманщик!")
        else:
            change = money - price
            print(f"Вот ваша сдача: {change}, удачной игры, и заберите свой чек!")
            cheque(price, pc_id, hours, method, change, account)
    else:
        print("Неправильный выбор.")



def pc_choosing(account):
    pcs = load_json("pc_menu.json")
    for pc in pcs:
        print(f"ПК №{pc['id']} Цена: {pc['price_per_hour']} руб/час")
        print(f"   Видеокарта: {pc['stats']['GPU']}")
        print(f"   Процессор: {pc['stats']['CPU']}")
        print(f"   ОЗУ: {pc['stats']['RAM']}\n")
    choice = get_positive_int("Хорошо, вот пк которые у нас есть, введите номер ПК:  ")
    hours = get_positive_int("И еще вопрос, сколько вы хотите играть(в часах, и не больше 8!):  ")
    if hours > 8:
        print("Мы же написали, не больше 8!")
        return None
    selected_pc = None
    for pc in pcs:
        if pc["id"] == choice:
            selected_pc = pc
            price = pc["price_per_hour"] * hours

    if selected_pc:
        print(f"Итак, с вас {price} рублей.")
        payment(price, choice, hours, account)
    else:
        print("Такого пк нету.")



@decor_func
def cheque(price, pc_id, hours, method, change, account):
    users = load_json("database.json")
    for user in users:
        if account == user["login"]:
            user["total_hours"] += hours
            user["total_revenue"] += price
            break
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
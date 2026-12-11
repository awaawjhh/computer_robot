from model import (
    cheque_generator, crypt, find_user,
    get_users, save_users, get_orders, save_orders,
    get_pcs, get_parts, save_parts, add_user
)
from view import (
    get_positive_int, get_text, show_text,
    say_hi, show_stats, show_cheques_view,
    show_pcs_list, show_parts_list,
    show_part_cheque_view, show_pc_cheque_view
)



def give_admin():
    users = get_users()
    login = get_text("Введите логин пользователя админ панель которого вы хотите включить/выключить:  ")
    user = find_user(login, users)
    if user == None:
        show_text("\nТакого пользователя нету!")
    else:
        if user["is_admin"] == 0:
            user["is_admin"] = 1
            show_text(f"Админка пользователю {login} выдана успешно!")
            save_users(users)
        else:
            user["is_admin"] = 0
            show_text(f"Вы забрали админа у пользователя {login}")
            save_users(users)



def show_all_cheques():
    orders = get_orders()
    show_cheques_view(orders, cheque_generator)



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
            login = get_text("Введите логин пользователя информацию о котором вы хотите посмотреть:  ")
            user = find_user(login)
            if user == None:
                show_text("\nТакого пользователя нету")
            else:
                show_stats(user)
        elif choice == 4:
            users = get_users()
            show_text(f"Кол-во аккаунтов: {len(users)}")
        elif choice == 5:
            total_revenue = 0
            total_hours = 0
            orders = get_orders()
            for order in orders:
                total_revenue += order["К оплате"]
                total_hours += order["Часы игры"]
            show_text(f"Общая выручка: {total_revenue}\n"
                      f"Общее кол-во наигранных часов: {total_hours}")
        elif choice == 6:
            break
        else:
            show_text("Неверный выбор.")



def reg_or_log():
    show_text("\nПриветствуем вас, вам нужен аккаунт\n")
    while True:
        choice = get_positive_int("Выберите один из пунктов:\n"
                                  "1. Регистрация аккаунта\n"
                                  "2. Вход в аккаунт\n"
                                  "3. Выйти из магазина\n")
        if choice == 1:
            registration()
        elif choice == 2:
            login()
        elif choice == 3:
            show_text("Досвидания, всего доброго!")
            break
        else:
            show_text("Неверный выбор.")



def registration():
    users = get_users()
    name = get_text("Введите имя: ")
    password = get_text("Придумайте пароль: ")
    age = get_positive_int("Введите возраст: ")

    for user in users:
        if user["login"] == name:
            return show_text("Ошибка, такой пользователь уже есть")

    add_user(users, name, password, age)
    start(name)



def login():
    users = get_users()

    name = get_text("Введите логин: ")
    password = get_text("Введите ваш пароль: ")

    for user in users:
        if user["login"] == name and crypt(user["password"]) == password:
            show_text("Вход выполнен")
            start(name)
            return user
    show_text("Неверный пароль или неправильный логин")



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
                show_text("У вас нету доступа к админ панели!")
            else:
                password = get_text("Введите пароль еще раз, для того чтобы я понял что это ты:  ")
                if password == crypt(user["password"]):
                    admin_panel()
                else:
                    show_text("\nПароль неверный!")
        elif choice == 5:
            show_text("Выход из аккаунта...")
            break
        else:
            show_text("Неверный пункт.")



def payment(price, pc_id, hours, account, action, count):
    while True:
        method = get_positive_int("Чем будете оплачивать?\n"
                                  "1. Картой\n"
                                  "2. Наличными\n"
                                  "3. Отменить оплату\n")
        if method == 1:
            show_text("Прикладывайте. Бзим. Оплата прошла, удачи и заберите свой чек!")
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
                show_text("Недостаточно денег, вы обманщик!")
            else:
                change = money - price
                show_text(f"Вот ваша сдача: {change}, удачи, и заберите свой чек!")
                if action == 1:
                    cheque(price, pc_id, hours, method, change, account)
                    break
                else:
                    part_cheque(price, pc_id, account, method, change, count)
                    break
        elif method == 3:
            show_text("\nОтменяем оплату...")
            break
        else:
            show_text("Неправильный выбор.")



def pc_choosing(account):
    pcs = get_pcs()
    sorted_pcs = sorted(pcs, key=lambda x: x["price_per_hour"])
    show_pcs_list(sorted_pcs)
    choice = get_positive_int("Хорошо, вот пк которые у нас есть, введите номер ПК:  ")
    for pc in pcs:
        if choice == pc["id"]:
            hours = get_positive_int("И еще вопрос, сколько вы хотите играть(в часах, и не больше 8!):  ")
            if hours > 8:
                show_text("\nБольше 8 часов запрещено!")
                break
            else:
                price = pc["price_per_hour"] * hours
                show_text(f"Все отлично, к оплате {price} руб.")
                payment(price, choice, hours, account, 1, 0)
                break
    else:
        show_text("Такого пк нету!")




def part_choosing(account):
    show_text("Добро пожаловать! Здесь вы можете купить комплектующие")
    types = {1: "RAM", 2: "CPU", 3: "GPU"}
    while True:
        parts = get_parts()
        choice = get_positive_int("Выберите один из пяти пунктов:\n"
                                  "1. Посмотреть ОЗУ\n"
                                  "2. Посмотреть процессоры\n"
                                  "3. Посмотреть видеокарты\n"
                                  "4. Начать вводить id товара\n"
                                  "5. Выйти из раздела\n")
        if choice in types:
            selected_type = types[choice]
            show_parts_list(parts, selected_type)
        elif choice == 4:
            target_id = get_positive_int("Введите id товара который хотите купить:  ")
            count = get_positive_int("Введите кол-во:  ")
            for part in parts:
                if part["id"] == target_id:
                    if part["stock"] >= 0+count:
                        show_text(f"Вы выбрали: {part['name']} в количестве {count} штук\n")
                        price = part["price"]*count
                        show_text(f"К оплате: {price}")
                        payment(price, part["name"], None, account, 2, count)
                        break
                    else:
                        show_text("\nКомплектующего нету в наличии!")
                        break
            else:
                show_text("Такого id нету!")
        elif choice == 5:
            show_text("Выходим.")
            break
        else:
            show_text("\nНеверный выбор.\n")



def part_cheque(price, part_name, account, method, change, count):
    parts = get_parts()
    users = get_users()
    user = find_user(account, users)
    user["inv"][part_name] = user["inv"].get(part_name, 0) + count
    user["total_revenue"] += price
    for part in parts:
        if part_name == part["name"]:
            part["stock"] -= count
    save_users(users)
    save_parts(parts)

    orders = get_orders()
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
    save_orders(orders)
    show_part_cheque_view(account, part_name, price, str_method, change)



def cheque(price, pc_id, hours, method, change, account):
    users = get_users()
    user = find_user(account, users)
    user["total_revenue"] += price
    user["total_hours"] += hours
    save_users(users)
    orders = get_orders()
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
    save_orders(orders)
    show_pc_cheque_view(account, pc_id, hours, price, str_method, change)
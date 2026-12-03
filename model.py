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


def registration():
    users = load_json("database.json")
    name = input("Введите имя: ")
    age = int(input("Введите возраст: "))
    password = input("Придумайте пароль: ")

    for user in users:
        if user["login"] == name:
            print("Ошибка, такой пользователь уже есть")

    account = {"login": name, "password": password, "age": age}
    users = load_json("database.json")
    users.append(account)
    save_json("database.json", users)

def login():
    users = load_json("database.json")

    name = input("Введите логин: ")
    password = input("Введите ваш пароль: ")

    for user in users:
        if user["login"] == name and user["password"] == password:
            print("Вход выполнен")
            return user
        else:
            print("Неверный пароль или неправильный логин")

login()

def action_choice():
    choice = int(input("Приветствуем вас в нашем ПК Клубе-магазине! Я ваш помощник, выберите что вы хотите сделать:"
                       "1. Поиграть в компьютер\n"
                       "2. Купить комплектующие для своего ПК\n "))
    if choice == 1:
        pc_choosing()
    elif choice == 2:
        buy_details()
    else:
        print("Неверный пункт.")

def pc_choosing():

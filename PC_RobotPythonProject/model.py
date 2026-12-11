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



def cheque_generator(orders, limit):
    for i, order in list(enumerate(orders, start=1))[-limit:]:
        yield i, order



def crypt(text):
    key = "12345678dota2"
    return "".join(chr(ord(c) ^ ord(k)) for c, k in zip(text, cycle(key)))



def find_user(name, users=None):
    if users == None:
        users = load_json("database.json")
    for user in users:
        if user["login"] == name:
            return user
            break



def get_users():
    return load_json("database.json")



def save_users(users):
    save_json("database.json", users)



def get_orders():
    return load_json("orders.json")



def save_orders(orders):
    save_json("orders.json", orders)



def get_pcs():
    return load_json("pc_menu.json")



def get_parts():
    return load_json("warehouse.json")



def save_parts(parts):
    save_json("warehouse.json", parts)



def add_user(users, name, password, age):
    account = {"login": name, "password": crypt(password), "age": age, "total_revenue": 0, "total_hours": 0, "is_admin": 0, "inv": {}}
    users.append(account)
    save_json("database.json", users)
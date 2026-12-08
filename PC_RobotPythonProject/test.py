import json
import os

def load_json(filename):
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def find_user(name):
    users = load_json("database.json")
    for user in users:
        if user["login"] == name:
            return user
        
def is_admin():
    name = "Платон"
    user = find_user(name)
    print(f"твой статус админа = {user["is_admin"]}")

is_admin()
# auth.py
from utils_persistent import load_json, save_json

USERS_FILE = "users.json"

# Load users from file, or create default
users = load_json(USERS_FILE, {
    "admin": {"password": "admin123", "role": "admin"},
    "user": {"password": "user123", "role": "user"}
})

def login():
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username]["password"] == password:
        print("Login successful!\n")
        return users[username]["role"]
    else:
        print("Invalid credentials\n")
        return None

def add_admin():
    print("\n--- Add New Admin ---")
    username = input("New admin username: ")
    if username in users:
        print("User already exists!")
        return
    password = input("Password: ")
    users[username] = {"password": password, "role": "admin"}
    save_json(USERS_FILE, users)
    print("New admin account created successfully!\n")

# auth.py
import hashlib
import json
import os

users_file = "users.json"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(username, password):
    if os.path.exists(users_file):
        with open(users_file, 'r') as f:
            users = json.load(f)
    else:
        users = {}

    if username in users:
        return False, "Username already exists."
    
    users[username] = hash_password(password)
    
    with open(users_file, 'w') as f:
        json.dump(users, f)
    
    return True, "Registered successfully."

def login(username, password):
    if not os.path.exists(users_file):
        return False, "No users registered."
    
    with open(users_file, 'r') as f:
        users = json.load(f)
    
    if username not in users:
        return False, "User does not exist."
    
    if users[username] == hash_password(password):
        return True, "Login successful."
    else:
        return False, "Incorrect password."

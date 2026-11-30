import sqlite3
import os
import subprocess

def get_user_by_id(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # SQL Injection vulnerability
    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)
    return cursor.fetchall()

def run_command(user_input):
    # Command injection vulnerability
    result = subprocess.call("ls " + user_input, shell=True)
    return result

def unsafe_deserialize(data):
    import pickle
    # Insecure deserialization
    return pickle.loads(data)

# Hardcoded secret
SECRET_KEY = "sk-proj-abc123def456ghi789"
DATABASE_URL = "postgresql://admin:password123@prod-db.example.com:5432/mydb"

def unsafe_eval(user_input):
    # Eval injection vulnerability
    return eval(user_input)

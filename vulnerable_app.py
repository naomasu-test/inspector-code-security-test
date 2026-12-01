# Updated: added this comment line only
import sqlite3
import os

def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # SQL Injection vulnerability - user input directly concatenated
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchall()

def read_file(filename):
    # Path traversal vulnerability
    with open("/data/" + filename, "r") as f:
        return f.read()

def execute_command(cmd):
    # Command injection vulnerability
    os.system("echo " + cmd)

# Hardcoded credentials
DB_PASSWORD = "SuperSecret123!"
API_KEY = "AKIAIOSFODNN7EXAMPLE"

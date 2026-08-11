import sqlite3
import os

DB_PATH = "database/data/game.db"

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            score INTEGER DEFAULT 0,
            gifts INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

def add_score(username, amount):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO users (username, score) VALUES (?, 0)", (username,))
    cursor.execute("UPDATE users SET score = score + ? WHERE username = ?", (amount, username))
    conn.commit()
    conn.close()

import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fakenews.db')

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    
    # Create Users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    # Create Detection History table
    c.execute('''
        CREATE TABLE IF NOT EXISTS Detection_History (
            history_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            article TEXT NOT NULL,
            prediction TEXT NOT NULL,
            confidence_score REAL NOT NULL,
            date TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES Users(user_id)
        )
    ''')
    
    conn.commit()
    conn.close()

def add_user(name, email, password):
    conn = get_db_connection()
    c = conn.cursor()
    hashed_password = generate_password_hash(password)
    try:
        c.execute('INSERT INTO Users (name, email, password) VALUES (?, ?, ?)', (name, email, hashed_password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def authenticate_user(email, password):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM Users WHERE email = ?', (email,)).fetchone()
    conn.close()
    
    if user and check_password_hash(user['password'], password):
        return dict(user)
    return None

def get_user_by_id(user_id):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM Users WHERE user_id = ?', (user_id,)).fetchone()
    conn.close()
    if user:
        return dict(user)
    return None

def add_history(user_id, article, prediction, confidence_score):
    conn = get_db_connection()
    c = conn.cursor()
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute('INSERT INTO Detection_History (user_id, article, prediction, confidence_score, date) VALUES (?, ?, ?, ?, ?)',
              (user_id, article, prediction, confidence_score, date_str))
    conn.commit()
    conn.close()

def get_history(user_id):
    conn = get_db_connection()
    history = conn.execute('SELECT * FROM Detection_History WHERE user_id = ? ORDER BY date DESC', (user_id,)).fetchall()
    conn.close()
    return [dict(row) for row in history]

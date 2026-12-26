import bcrypt
import sqlite3
from bcrypt import *

def register_user(username: str, password: str):
    """Регистрация пользователя"""
    # 1. Хешируем пароль с солью
    salt = bcrypt.gensalt(rounds=12)
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    
    # 2. Сохраняем в БД (хеш уже содержит соль внутри!)
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, hashed_password.decode('utf-8'))
    )
    conn.commit()
    conn.close()


def get_db():
    conn = sqlite3.connect('users.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def login_user(username: str, password: str) -> bool:
    """Проверка пароля при входе"""
    # 1. Получаем хеш из БД по username
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT password_hash FROM users WHERE username = ?",
        (username,)
    )
    result = cursor.fetchone()
    conn.close()
    
    if not result:
        return False  # Пользователь не найден
    
    stored_hash = result[0]
    
    # 2. Сравниваем введенный пароль с сохраненным хешем
    # bcrypt сам извлекает соль из хеша и использует её
    try:
        is_valid = bcrypt.checkpw(
            password.encode('utf-8'),
            stored_hash.encode('utf-8')
        )
        return is_valid
    except Exception:
        return False

#init_db()
#register_user("u1", "123")
login_user("u1", "124")
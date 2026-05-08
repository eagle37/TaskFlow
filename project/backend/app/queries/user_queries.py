from app.database.connection import get_connection


def find_user_by_email(email):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, username, email, password_hash, role, created_at FROM users WHERE email = %s",
                (email,),
            )
            return cursor.fetchone()
    finally:
        conn.close()


def find_user_by_username(username):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, username, email, password_hash, role, created_at FROM users WHERE username = %s",
                (username,),
            )
            return cursor.fetchone()
    finally:
        conn.close()


def find_user_by_id(user_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, username, email, role, created_at FROM users WHERE id = %s",
                (user_id,),
            )
            return cursor.fetchone()
    finally:
        conn.close()


def insert_user(username, email, password_hash, role="user"):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (username, email, password_hash, role) VALUES (%s, %s, %s, %s)",
                (username, email, password_hash, role),
            )
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()


def fetch_all_users():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, username, email, role, created_at FROM users ORDER BY created_at DESC"
            )
            return cursor.fetchall()
    finally:
        conn.close()

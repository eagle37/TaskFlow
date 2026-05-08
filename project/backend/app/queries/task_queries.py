from app.database.connection import get_connection


def insert_task(title, description, user_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO tasks (title, description, user_id) VALUES (%s, %s, %s)",
                (title, description, user_id),
            )
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()


def fetch_tasks_by_user(user_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, title, description, completed, user_id, created_at FROM tasks WHERE user_id = %s ORDER BY created_at DESC",
                (user_id,),
            )
            return cursor.fetchall()
    finally:
        conn.close()


def fetch_task_by_id(task_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, title, description, completed, user_id, created_at FROM tasks WHERE id = %s",
                (task_id,),
            )
            return cursor.fetchone()
    finally:
        conn.close()


def update_task_by_id(task_id, updates):
    if not updates:
        return 0
    fields = ", ".join(f"{k} = %s" for k in updates.keys())
    values = list(updates.values()) + [task_id]
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(f"UPDATE tasks SET {fields} WHERE id = %s", values)
            conn.commit()
            return cursor.rowcount
    finally:
        conn.close()


def delete_task_by_id(task_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
            conn.commit()
            return cursor.rowcount
    finally:
        conn.close()


def fetch_all_tasks():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT t.id, t.title, t.description, t.completed, t.user_id, t.created_at,
                       u.username, u.email
                FROM tasks t
                JOIN users u ON t.user_id = u.id
                ORDER BY t.created_at DESC
                """
            )
            return cursor.fetchall()
    finally:
        conn.close()

from app.queries.task_queries import (
    insert_task,
    fetch_tasks_by_user,
    fetch_task_by_id,
    update_task_by_id,
    delete_task_by_id,
    fetch_all_tasks,
)
from app.database.cache import cache_set, cache_get, cache_delete_pattern


def _serialize_task(task):
    return {
        "id": task["id"],
        "title": task["title"],
        "description": task["description"],
        "completed": bool(task["completed"]),
        "user_id": task["user_id"],
        "created_at": str(task["created_at"]),
        **({"username": task["username"], "email": task["email"]} if "username" in task else {}),
    }


def create_task(title, description, user_id):
    task_id = insert_task(title, description, user_id)
    cache_delete_pattern(f"tasks:user:{user_id}")
    cache_delete_pattern("tasks:admin:all")
    task = fetch_task_by_id(task_id)
    return _serialize_task(task)


def get_user_tasks(user_id):
    cache_key = f"tasks:user:{user_id}"
    cached = cache_get(cache_key)
    if cached is not None:
        return cached
    tasks = fetch_tasks_by_user(user_id)
    result = [_serialize_task(t) for t in tasks]
    cache_set(cache_key, result)
    return result


def get_task(task_id, user_id, role):
    task = fetch_task_by_id(task_id)
    if not task:
        return None, "Task not found"
    if role != "admin" and task["user_id"] != user_id:
        return None, "Access denied"
    return _serialize_task(task), None


def update_task(task_id, user_id, role, data):
    task = fetch_task_by_id(task_id)
    if not task:
        return None, "Task not found"
    if role != "admin" and task["user_id"] != user_id:
        return None, "Access denied"
    updates = {}
    if "title" in data:
        updates["title"] = data["title"]
    if "description" in data:
        updates["description"] = data["description"]
    if "completed" in data:
        updates["completed"] = data["completed"]
    if not updates:
        return None, "No valid fields to update"
    update_task_by_id(task_id, updates)
    cache_delete_pattern(f"tasks:user:{task['user_id']}")
    cache_delete_pattern("tasks:admin:all")
    updated = fetch_task_by_id(task_id)
    return _serialize_task(updated), None


def delete_task(task_id, user_id, role):
    task = fetch_task_by_id(task_id)
    if not task:
        return False, "Task not found"
    if role != "admin" and task["user_id"] != user_id:
        return False, "Access denied"
    delete_task_by_id(task_id)
    cache_delete_pattern(f"tasks:user:{task['user_id']}")
    cache_delete_pattern("tasks:admin:all")
    return True, None


def get_all_tasks():
    cache_key = "tasks:admin:all"
    cached = cache_get(cache_key)
    if cached is not None:
        return cached
    tasks = fetch_all_tasks()
    result = [_serialize_task(t) for t in tasks]
    cache_set(cache_key, result)
    return result

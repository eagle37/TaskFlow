from flask import Blueprint
from app.middleware.auth import admin_required
from app.services.admin_service import get_all_users
from app.services.task_service import get_all_tasks, delete_task
from app.utils.response import success_response, error_response

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/users", methods=["GET"])
@admin_required
def list_users():
    users = get_all_users()
    return success_response(users, "Users retrieved successfully")


@admin_bp.route("/tasks", methods=["GET"])
@admin_required
def list_all_tasks():
    tasks = get_all_tasks()
    return success_response(tasks, "All tasks retrieved successfully")


@admin_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
@admin_required
def delete_any_task(task_id):
    from flask import g
    success, err = delete_task(task_id, g.current_user_id, g.current_user_role)
    if err:
        status = 404 if err == "Task not found" else 403
        return error_response(err, status)
    return success_response(None, "Task deleted successfully")

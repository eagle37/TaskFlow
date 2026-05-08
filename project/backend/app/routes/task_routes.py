from flask import Blueprint, request, g
from marshmallow import ValidationError
from app.middleware.auth import token_required
from app.services.task_service import create_task, get_user_tasks, get_task, update_task, delete_task
from app.validators.task_validator import create_task_schema, update_task_schema
from app.utils.response import success_response, error_response

task_bp = Blueprint("tasks", __name__)


@task_bp.route("", methods=["POST"])
@token_required
def create():
    try:
        data = create_task_schema.load(request.get_json() or {})
    except ValidationError as e:
        return error_response("Validation failed", 422, e.messages)

    task = create_task(data["title"], data.get("description", ""), g.current_user_id)
    return success_response(task, "Task created successfully", 201)


@task_bp.route("", methods=["GET"])
@token_required
def list_tasks():
    tasks = get_user_tasks(g.current_user_id)
    return success_response(tasks, "Tasks retrieved successfully")


@task_bp.route("/<int:task_id>", methods=["GET"])
@token_required
def get_single_task(task_id):
    task, err = get_task(task_id, g.current_user_id, g.current_user_role)
    if err:
        status = 404 if err == "Task not found" else 403
        return error_response(err, status)
    return success_response(task, "Task retrieved successfully")


@task_bp.route("/<int:task_id>", methods=["PUT"])
@token_required
def update(task_id):
    try:
        data = update_task_schema.load(request.get_json() or {})
    except ValidationError as e:
        return error_response("Validation failed", 422, e.messages)

    task, err = update_task(task_id, g.current_user_id, g.current_user_role, data)
    if err:
        status = 404 if err == "Task not found" else 403
        return error_response(err, status)
    return success_response(task, "Task updated successfully")


@task_bp.route("/<int:task_id>", methods=["DELETE"])
@token_required
def delete(task_id):
    success, err = delete_task(task_id, g.current_user_id, g.current_user_role)
    if err:
        status = 404 if err == "Task not found" else 403
        return error_response(err, status)
    return success_response(None, "Task deleted successfully")

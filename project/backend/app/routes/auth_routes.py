from flask import Blueprint, request
from marshmallow import ValidationError
from app.services.auth_service import register_user, login_user
from app.validators.auth_validator import register_schema, login_schema
from app.utils.response import success_response, error_response

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    try:
        data = register_schema.load(request.get_json() or {})
    except ValidationError as e:
        return error_response("Validation failed", 422, e.messages)

    user, err = register_user(data["username"], data["email"], data["password"])
    if err:
        return error_response(err, 409)

    safe_user = {
        "id": user["id"],
        "username": user["username"],
        "email": user["email"],
        "role": user["role"],
        "created_at": str(user["created_at"]),
    }
    return success_response(safe_user, "User registered successfully", 201)


@auth_bp.route("/login", methods=["POST"])
def login():
    try:
        data = login_schema.load(request.get_json() or {})
    except ValidationError as e:
        return error_response("Validation failed", 422, e.messages)

    token, user, err = login_user(data["email"], data["password"])
    if err:
        return error_response(err, 401)

    return success_response({"token": token, "user": user}, "Login successful")

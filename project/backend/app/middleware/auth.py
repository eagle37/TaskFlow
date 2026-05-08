from functools import wraps
from flask import request, g
import jwt
from app.utils.jwt_helper import decode_token
from app.utils.response import error_response


def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return error_response("Authorization token missing or malformed", 401)
        token = auth_header.split(" ")[1]
        try:
            payload = decode_token(token)
            g.current_user_id = payload["user_id"]
            g.current_user_role = payload["role"]
        except jwt.ExpiredSignatureError:
            return error_response("Token has expired", 401)
        except jwt.InvalidTokenError:
            return error_response("Invalid token", 401)
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return error_response("Authorization token missing or malformed", 401)
        token = auth_header.split(" ")[1]
        try:
            payload = decode_token(token)
            g.current_user_id = payload["user_id"]
            g.current_user_role = payload["role"]
        except jwt.ExpiredSignatureError:
            return error_response("Token has expired", 401)
        except jwt.InvalidTokenError:
            return error_response("Invalid token", 401)
        if g.current_user_role != "admin":
            return error_response("Admin access required", 403)
        return f(*args, **kwargs)
    return decorated

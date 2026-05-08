from app.queries.user_queries import find_user_by_email, find_user_by_username, insert_user, find_user_by_id
from app.utils.password import hash_password, verify_password
from app.utils.jwt_helper import generate_token


def register_user(username, email, password):
    if find_user_by_email(email):
        return None, "Email already registered"
    if find_user_by_username(username):
        return None, "Username already taken"
    password_hash = hash_password(password)
    user_id = insert_user(username, email, password_hash)
    user = find_user_by_id(user_id)
    return user, None


def login_user(email, password):
    user = find_user_by_email(email)
    if not user:
        return None, None, "Invalid email or password"
    if not verify_password(password, user["password_hash"]):
        return None, None, "Invalid email or password"
    token = generate_token(user["id"], user["role"])
    safe_user = {
        "id": user["id"],
        "username": user["username"],
        "email": user["email"],
        "role": user["role"],
        "created_at": str(user["created_at"]),
    }
    return token, safe_user, None

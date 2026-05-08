from app.queries.user_queries import fetch_all_users


def get_all_users():
    users = fetch_all_users()
    return [
        {
            "id": u["id"],
            "username": u["username"],
            "email": u["email"],
            "role": u["role"],
            "created_at": str(u["created_at"]),
        }
        for u in users
    ]

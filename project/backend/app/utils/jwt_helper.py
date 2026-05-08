import jwt
import datetime
from app.config.settings import get_config

config = get_config()


def generate_token(user_id, role):
    payload = {
        "user_id": user_id,
        "role": role,
        "iat": datetime.datetime.utcnow(),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=config.JWT_EXPIRATION_HOURS),
    }
    return jwt.encode(payload, config.JWT_SECRET_KEY, algorithm="HS256")


def decode_token(token):
    return jwt.decode(token, config.JWT_SECRET_KEY, algorithms=["HS256"])

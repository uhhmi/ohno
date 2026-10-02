# utils.py

import hashlib
import secrets
import string

POST_ID_CHARS = string.ascii_uppercase + string.digits

def get_or_create_cookie_token(request):
    cookie_token = request.COOKIES.get("token")

    if cookie_token is None:
        return secrets.token_hex(32), True

    return cookie_token, False

def generate_post_id(cookie_token, post_type):
    cookie_part = hashlib.sha256(
        cookie_token.encode()
    ).hexdigest().upper()[:4]

    random_part = "".join(
        secrets.choice(POST_ID_CHARS)
        for _ in range(5)
    )

    return f"{post_type}{cookie_part}{random_part}"

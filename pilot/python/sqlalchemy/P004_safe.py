from flask import request
from sqlalchemy import text


def search_user(session):
    username = request.args.get("username", "")

    query = text(
        "SELECT * FROM users WHERE username = :username"
    )

    result = session.execute(
        query, {"username": username}
    )

    return result.fetchall()

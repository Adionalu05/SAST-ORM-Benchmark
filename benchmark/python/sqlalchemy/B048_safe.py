from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    field = request.args.get("field", "email")
    users = table(
        "users",
        column("email"),
        column("username")
    )
    allowed = {
        "email": users.c.email,
        "username": users.c.username
    }
    stmt = select(allowed.get(field, users.c.email))
    return session.execute(stmt).fetchall()

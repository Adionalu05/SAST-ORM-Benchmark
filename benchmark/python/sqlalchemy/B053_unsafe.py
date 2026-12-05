from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    value = request.args.get("username", "")
    users = table("users", column("username"))
    stmt = select(users).where(
        text("username = '" + value + "'")
    )
    return session.execute(stmt).fetchall()

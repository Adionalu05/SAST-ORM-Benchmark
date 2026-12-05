from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    field = request.args.get("field", "email")
    sql = "SELECT " + field + " FROM users"
    return session.execute(text(sql)).fetchall()

from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    sort = request.args.get("sort", "id")
    sql = "SELECT * FROM products ORDER BY " + sort
    return session.execute(text(sql)).fetchall()

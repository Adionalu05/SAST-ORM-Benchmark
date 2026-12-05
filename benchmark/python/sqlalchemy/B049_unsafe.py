from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    term = request.args.get("term", "")
    sql = f"SELECT * FROM products WHERE name LIKE '%{term}%'"
    return session.execute(text(sql)).fetchall()

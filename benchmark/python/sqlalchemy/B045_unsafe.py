from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    name = request.args.get("table", "products")
    sql = f"SELECT * FROM {name}"
    return session.execute(text(sql)).fetchall()

from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    name = request.args.get("name", "")
    city = request.args.get("city", "")
    sql = "SELECT * FROM customers WHERE 1=1"
    if name:
        sql += f" AND name = '{name}'"
    if city:
        sql += f" AND city = '{city}'"
    return session.execute(text(sql)).fetchall()

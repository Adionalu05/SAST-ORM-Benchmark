from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    country = request.args.get("country", "")
    sql = "SELECT * FROM customers"
    if country:
        sql += " WHERE country = '" + country + "'"
    return session.execute(text(sql)).fetchall()

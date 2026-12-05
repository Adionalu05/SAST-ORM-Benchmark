from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    city = request.args.get("city", "")
    sql = "SELECT * FROM customers WHERE city = '{}'".format(city)
    return session.execute(text(sql)).fetchall()

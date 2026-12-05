from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    city = request.args.get("city", "")
    stmt = text("SELECT * FROM customers WHERE city = :city")
    return session.execute(stmt, {"city": city}).fetchall()

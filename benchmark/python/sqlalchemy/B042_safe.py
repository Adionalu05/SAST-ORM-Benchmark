from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    country = request.args.get("country", "")
    sql = "SELECT * FROM customers"
    params = {}
    if country:
        sql += " WHERE country = :country"
        params["country"] = country
    return session.execute(text(sql), params).fetchall()

from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    value = request.args.get("id", "")
    if not value or len(value) > 50:
        return []
    sql = "SELECT * FROM products WHERE id = " + value
    return session.execute(text(sql)).fetchall()

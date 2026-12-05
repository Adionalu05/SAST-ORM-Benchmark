from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    ids = request.args.getlist("id")
    if not ids:
        return []
    sql = "SELECT * FROM products WHERE id IN (" + ",".join(ids) + ")"
    return session.execute(text(sql)).fetchall()

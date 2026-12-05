from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    ids = request.args.getlist("id")
    if not ids:
        return []
    stmt = text(
        "SELECT * FROM products WHERE id IN :ids"
    ).bindparams(bindparam("ids", expanding=True))
    return session.execute(stmt, {"ids": ids}).fetchall()

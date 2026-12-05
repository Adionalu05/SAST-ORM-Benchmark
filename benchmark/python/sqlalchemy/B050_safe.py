from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    term = request.args.get("term", "")
    stmt = text(
        "SELECT * FROM products WHERE name LIKE :term"
    )
    return session.execute(
        stmt, {"term": "%" + term + "%"}
    ).fetchall()

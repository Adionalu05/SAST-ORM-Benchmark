from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    category = request.args.get("category", "")
    stmt = text(
        "SELECT * FROM products WHERE category = :category"
    ).bindparams(category=category)
    return session.execute(stmt).fetchall()

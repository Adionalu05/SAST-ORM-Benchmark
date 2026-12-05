from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    value = request.args.get("id", "")
    try:
        product_id = int(value)
    except ValueError:
        return []
    sql = "SELECT * FROM products WHERE id = " + str(product_id)
    return session.execute(text(sql)).fetchall()

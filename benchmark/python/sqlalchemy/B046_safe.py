from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    name = request.args.get("table", "products")
    allowed = {
        "products": "products",
        "categories": "categories"
    }
    selected = allowed.get(name, "products")
    sql = "SELECT * FROM " + selected
    return session.execute(text(sql)).fetchall()

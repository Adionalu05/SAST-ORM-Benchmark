from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    sort = request.args.get("sort", "id")
    products = table(
        "products",
        column("id"),
        column("name"),
        column("price")
    )
    allowed = {
        "id": products.c.id,
        "name": products.c.name,
        "price": products.c.price
    }
    stmt = select(products).order_by(
        allowed.get(sort, products.c.id)
    )
    return session.execute(stmt).fetchall()

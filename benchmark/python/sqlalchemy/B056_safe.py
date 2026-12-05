from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    name = request.args.get("name", "")
    city = request.args.get("city", "")
    customers = table(
        "customers",
        column("name"),
        column("city")
    )
    stmt = select(customers)
    if name:
        stmt = stmt.where(customers.c.name == name)
    if city:
        stmt = stmt.where(customers.c.city == city)
    return session.execute(stmt).fetchall()

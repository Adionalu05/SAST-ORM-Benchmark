from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    name = request.form.get("name", "")
    customers = table("customers", column("name"))
    stmt = select(customers).where(customers.c.name == name)
    return session.execute(stmt).fetchall()

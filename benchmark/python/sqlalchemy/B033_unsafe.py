from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    name = request.form.get("name", "")
    sql = f"SELECT * FROM customers WHERE name = '{name}'"
    return session.execute(text(sql)).fetchall()

from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    category = request.args.get("category", "")
    sql = "SELECT * FROM products WHERE category = '%(cat)s'" % {
        "cat": category
    }
    return session.execute(text(sql)).fetchall()

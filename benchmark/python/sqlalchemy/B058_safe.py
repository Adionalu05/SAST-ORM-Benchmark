from sqlalchemy import text, select, table, column, bindparam


def build_query(value):
    stmt = text("SELECT * FROM users WHERE email = :email")
    return stmt, {"email": value}

def search(request, session):
    email = request.args.get("email", "")
    stmt, params = build_query(email)
    return session.execute(stmt, params).fetchall()

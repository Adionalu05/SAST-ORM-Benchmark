from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    email = request.args.get("email", "")
    sql = text("SELECT * FROM users WHERE email = :email")
    return session.execute(sql, {"email": email}).fetchall()

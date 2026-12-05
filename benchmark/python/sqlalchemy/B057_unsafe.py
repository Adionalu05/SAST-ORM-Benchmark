from sqlalchemy import text, select, table, column, bindparam


def build_query(value):
    return "SELECT * FROM users WHERE email = '" + value + "'"

def search(request, session):
    email = request.args.get("email", "")
    query = build_query(email)
    return session.execute(text(query)).fetchall()

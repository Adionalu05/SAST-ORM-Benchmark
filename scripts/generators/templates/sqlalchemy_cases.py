IMPORTS = """
from sqlalchemy import text, select, table, column, bindparam
"""

SQLALCHEMY_CASES = []


def add_pair(pattern, unsafe, safe):
    SQLALCHEMY_CASES.append(
        (pattern, "unsafe", IMPORTS + "\n" + unsafe)
    )
    SQLALCHEMY_CASES.append(
        (pattern, "safe", IMPORTS + "\n" + safe)
    )


# 01 - String concatenation

add_pair(
    "string_concatenation",
    '''
def search(request, session):
    email = request.args.get("email", "")
    sql = "SELECT * FROM users WHERE email = '" + email + "'"
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    email = request.args.get("email", "")
    sql = text("SELECT * FROM users WHERE email = :email")
    return session.execute(sql, {"email": email}).fetchall()
'''
)


# 02 - String interpolation

add_pair(
    "string_interpolation",
    '''
def search(request, session):
    name = request.form.get("name", "")
    sql = f"SELECT * FROM customers WHERE name = '{name}'"
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    name = request.form.get("name", "")
    customers = table("customers", column("name"))
    stmt = select(customers).where(customers.c.name == name)
    return session.execute(stmt).fetchall()
'''
)


# 03 - String formatting

add_pair(
    "string_formatting",
    '''
def search(request, session):
    city = request.args.get("city", "")
    sql = "SELECT * FROM customers WHERE city = '{}'".format(city)
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    city = request.args.get("city", "")
    stmt = text("SELECT * FROM customers WHERE city = :city")
    return session.execute(stmt, {"city": city}).fetchall()
'''
)


# 04 - Positional parameters

add_pair(
    "positional_parameters",
    '''
def search(request, conn):
    status = request.args.get("status", "")
    sql = "SELECT * FROM orders WHERE status = '%s'" % status
    return conn.exec_driver_sql(sql).fetchall()
''',
    '''
def search(request, conn):
    status = request.args.get("status", "")
    sql = "SELECT * FROM orders WHERE status = %s"
    return conn.exec_driver_sql(sql, (status,)).fetchall()
'''
)


# 05 - Named parameters

add_pair(
    "named_parameters",
    '''
def search(request, session):
    category = request.args.get("category", "")
    sql = "SELECT * FROM products WHERE category = '%(cat)s'" % {
        "cat": category
    }
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    category = request.args.get("category", "")
    stmt = text(
        "SELECT * FROM products WHERE category = :category"
    ).bindparams(category=category)
    return session.execute(stmt).fetchall()
'''
)


# 06 - Dynamic WHERE clause

add_pair(
    "dynamic_where",
    '''
def search(request, session):
    country = request.args.get("country", "")
    sql = "SELECT * FROM customers"
    if country:
        sql += " WHERE country = '" + country + "'"
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    country = request.args.get("country", "")
    sql = "SELECT * FROM customers"
    params = {}
    if country:
        sql += " WHERE country = :country"
        params["country"] = country
    return session.execute(text(sql), params).fetchall()
'''
)


# 07 - Dynamic ORDER BY

add_pair(
    "dynamic_order_by",
    '''
def search(request, session):
    sort = request.args.get("sort", "id")
    sql = "SELECT * FROM products ORDER BY " + sort
    return session.execute(text(sql)).fetchall()
''',
    '''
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
'''
)


# 08 - Dynamic table name

add_pair(
    "dynamic_table_name",
    '''
def search(request, session):
    name = request.args.get("table", "products")
    sql = f"SELECT * FROM {name}"
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    name = request.args.get("table", "products")
    allowed = {
        "products": "products",
        "categories": "categories"
    }
    selected = allowed.get(name, "products")
    sql = "SELECT * FROM " + selected
    return session.execute(text(sql)).fetchall()
'''
)


# 09 - Dynamic column name

add_pair(
    "dynamic_column_name",
    '''
def search(request, session):
    field = request.args.get("field", "email")
    sql = "SELECT " + field + " FROM users"
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    field = request.args.get("field", "email")
    users = table(
        "users",
        column("email"),
        column("username")
    )
    allowed = {
        "email": users.c.email,
        "username": users.c.username
    }
    stmt = select(allowed.get(field, users.c.email))
    return session.execute(stmt).fetchall()
'''
)


# 10 - LIKE query

add_pair(
    "like_query",
    '''
def search(request, session):
    term = request.args.get("term", "")
    sql = f"SELECT * FROM products WHERE name LIKE '%{term}%'"
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    term = request.args.get("term", "")
    stmt = text(
        "SELECT * FROM products WHERE name LIKE :term"
    )
    return session.execute(
        stmt, {"term": "%" + term + "%"}
    ).fetchall()
'''
)


# 11 - IN clause

add_pair(
    "in_clause",
    '''
def search(request, session):
    ids = request.args.getlist("id")
    if not ids:
        return []
    sql = "SELECT * FROM products WHERE id IN (" + ",".join(ids) + ")"
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    ids = request.args.getlist("id")
    if not ids:
        return []
    stmt = text(
        "SELECT * FROM products WHERE id IN :ids"
    ).bindparams(bindparam("ids", expanding=True))
    return session.execute(stmt, {"ids": ids}).fetchall()
'''
)


# 12 - Query builder expressions

add_pair(
    "query_builder",
    '''
def search(request, session):
    value = request.args.get("username", "")
    users = table("users", column("username"))
    stmt = select(users).where(
        text("username = '" + value + "'")
    )
    return session.execute(stmt).fetchall()
''',
    '''
def search(request, session):
    value = request.args.get("username", "")
    users = table("users", column("username"))
    stmt = select(users).where(
        users.c.username == value
    )
    return session.execute(stmt).fetchall()
'''
)


# 13 - Conditional query construction

add_pair(
    "conditional_query",
    '''
def search(request, session):
    name = request.args.get("name", "")
    city = request.args.get("city", "")
    sql = "SELECT * FROM customers WHERE 1=1"
    if name:
        sql += f" AND name = '{name}'"
    if city:
        sql += f" AND city = '{city}'"
    return session.execute(text(sql)).fetchall()
''',
    '''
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
'''
)


# 14 - Indirect data flow

add_pair(
    "indirect_data_flow",
    '''
def build_query(value):
    return "SELECT * FROM users WHERE email = '" + value + "'"

def search(request, session):
    email = request.args.get("email", "")
    query = build_query(email)
    return session.execute(text(query)).fetchall()
''',
    '''
def build_query(value):
    stmt = text("SELECT * FROM users WHERE email = :email")
    return stmt, {"email": value}

def search(request, session):
    email = request.args.get("email", "")
    stmt, params = build_query(email)
    return session.execute(stmt, params).fetchall()
'''
)


# 15 - Input validation and allowlisting

add_pair(
    "input_validation",
    '''
def search(request, session):
    value = request.args.get("id", "")
    if not value or len(value) > 50:
        return []
    sql = "SELECT * FROM products WHERE id = " + value
    return session.execute(text(sql)).fetchall()
''',
    '''
def search(request, session):
    value = request.args.get("id", "")
    try:
        product_id = int(value)
    except ValueError:
        return []
    sql = "SELECT * FROM products WHERE id = " + str(product_id)
    return session.execute(text(sql)).fetchall()
'''
)

from textwrap import indent

IMPORTS = """
from django.db import connection
from django.contrib.auth.models import User
"""

DJANGO_CASES = []


def add_pair(pattern, unsafe, safe):
    DJANGO_CASES.append(
        (pattern, "unsafe", IMPORTS + "\n" + unsafe)
    )
    DJANGO_CASES.append(
        (pattern, "safe", IMPORTS + "\n" + safe)
    )


# 01 - String concatenation

add_pair(
    "string_concatenation",
    '''
def search(request):
    email = request.GET.get("email", "")
    sql = "SELECT * FROM auth_user WHERE email = '" + email + "'"
    return list(User.objects.raw(sql))
''',
    '''
def search(request):
    email = request.GET.get("email", "")
    sql = "SELECT * FROM auth_user WHERE email = %s"
    return list(User.objects.raw(sql, [email]))
'''
)


# 02 - String interpolation

add_pair(
    "string_interpolation",
    '''
def search(request):
    name = request.POST.get("name", "")
    sql = f"SELECT * FROM auth_user WHERE first_name = '{name}'"
    return list(User.objects.raw(sql))
''',
    '''
def search(request):
    name = request.POST.get("name", "")
    return list(User.objects.filter(first_name=name))
'''
)


# 03 - String formatting

add_pair(
    "string_formatting",
    '''
def search(request):
    city = request.GET.get("city", "")
    sql = "SELECT * FROM customers WHERE city = '{}'".format(city)
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()
''',
    '''
def search(request):
    city = request.GET.get("city", "")
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM customers WHERE city = %s",
            [city]
        )
        return cursor.fetchall()
'''
)


# 04 - Positional parameters

add_pair(
    "positional_parameters",
    '''
def search(request):
    status = request.GET.get("status", "")
    sql = "SELECT * FROM orders WHERE status = '%s'" % status
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()
''',
    '''
def search(request):
    status = request.GET.get("status", "")
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM orders WHERE status = %s",
            [status]
        )
        return cursor.fetchall()
'''
)


# 05 - Named parameters

add_pair(
    "named_parameters",
    '''
def search(request):
    category = request.GET.get("category", "")
    sql = "SELECT * FROM products WHERE category = '%(cat)s'" % {
        "cat": category
    }
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()
''',
    '''
def search(request):
    category = request.GET.get("category", "")
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM products WHERE category = %(cat)s",
            {"cat": category}
        )
        return cursor.fetchall()
'''
)


# 06 - Dynamic WHERE clause

add_pair(
    "dynamic_where",
    '''
def search(request):
    country = request.GET.get("country", "")
    sql = "SELECT * FROM customers"
    if country:
        sql += " WHERE country = '" + country + "'"
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()
''',
    '''
def search(request):
    country = request.GET.get("country", "")
    sql = "SELECT * FROM customers"
    params = []
    if country:
        sql += " WHERE country = %s"
        params.append(country)
    with connection.cursor() as cursor:
        cursor.execute(sql, params)
        return cursor.fetchall()
'''
)


# 07 - Dynamic ORDER BY

add_pair(
    "dynamic_order_by",
    '''
def search(request):
    sort = request.GET.get("sort", "username")
    sql = "SELECT * FROM auth_user ORDER BY " + sort
    return list(User.objects.raw(sql))
''',
    '''
def search(request):
    sort = request.GET.get("sort", "username")
    allowed = {
        "username": "username",
        "email": "email",
        "id": "id"
    }
    column = allowed.get(sort, "username")
    sql = "SELECT * FROM auth_user ORDER BY " + column
    return list(User.objects.raw(sql))
'''
)


# 08 - Dynamic table name

add_pair(
    "dynamic_table_name",
    '''
def search(request):
    table = request.GET.get("table", "products")
    sql = "SELECT * FROM " + table
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()
''',
    '''
def search(request):
    table = request.GET.get("table", "products")
    allowed = {
        "products": "products",
        "categories": "categories"
    }
    selected = allowed.get(table, "products")
    sql = "SELECT * FROM " + selected
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()
'''
)


# 09 - Dynamic column name

add_pair(
    "dynamic_column_name",
    '''
def search(request):
    column = request.GET.get("column", "email")
    sql = f"SELECT {column} FROM auth_user"
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()
''',
    '''
def search(request):
    column = request.GET.get("column", "email")
    allowed = {
        "email": "email",
        "username": "username"
    }
    selected = allowed.get(column, "email")
    sql = f"SELECT {selected} FROM auth_user"
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()
'''
)


# 10 - LIKE query

add_pair(
    "like_query",
    '''
def search(request):
    term = request.GET.get("term", "")
    sql = "SELECT * FROM auth_user WHERE username LIKE '%" + term + "%'"
    return list(User.objects.raw(sql))
''',
    '''
def search(request):
    term = request.GET.get("term", "")
    return list(User.objects.filter(username__contains=term))
'''
)


# 11 - IN clause

add_pair(
    "in_clause",
    '''
def search(request):
    ids = request.GET.getlist("id")
    if not ids:
        return []
    sql = "SELECT * FROM auth_user WHERE id IN (" + ",".join(ids) + ")"
    return list(User.objects.raw(sql))
''',
    '''
def search(request):
    ids = request.GET.getlist("id")
    if not ids:
        return []
    placeholders = ",".join(["%s"] * len(ids))
    sql = "SELECT * FROM auth_user WHERE id IN (" + placeholders + ")"
    return list(User.objects.raw(sql, ids))
'''
)


# 12 - Query builder expressions

add_pair(
    "query_builder",
    '''
from django.db.models.expressions import RawSQL

def search(request):
    name = request.GET.get("name", "")
    expression = RawSQL(
        "SELECT id FROM auth_user WHERE username = '" + name + "'",
        []
    )
    return list(User.objects.filter(id__in=expression))
''',
    '''
from django.db.models.expressions import RawSQL

def search(request):
    name = request.GET.get("name", "")
    expression = RawSQL(
        "SELECT id FROM auth_user WHERE username = %s",
        [name]
    )
    return list(User.objects.filter(id__in=expression))
'''
)


# 13 - Conditional query construction

add_pair(
    "conditional_query",
    '''
def search(request):
    email = request.GET.get("email", "")
    username = request.GET.get("username", "")
    sql = "SELECT * FROM auth_user WHERE 1=1"
    if email:
        sql += f" AND email = '{email}'"
    if username:
        sql += f" AND username = '{username}'"
    return list(User.objects.raw(sql))
''',
    '''
def search(request):
    email = request.GET.get("email", "")
    username = request.GET.get("username", "")
    users = User.objects.all()
    if email:
        users = users.filter(email=email)
    if username:
        users = users.filter(username=username)
    return list(users)
'''
)


# 14 - Indirect data flow

add_pair(
    "indirect_data_flow",
    '''
def build_query(value):
    return "SELECT * FROM auth_user WHERE last_name = '" + value + "'"

def search(request):
    value = request.GET.get("surname", "")
    sql = build_query(value)
    return list(User.objects.raw(sql))
''',
    '''
def build_query(value):
    sql = "SELECT * FROM auth_user WHERE last_name = %s"
    return sql, [value]

def search(request):
    value = request.GET.get("surname", "")
    sql, params = build_query(value)
    return list(User.objects.raw(sql, params))
'''
)


# 15 - Input validation and allowlisting

add_pair(
    "input_validation",
    '''
def search(request):
    value = request.GET.get("user_id", "")
    if not value or len(value) > 100:
        return []
    sql = "SELECT * FROM auth_user WHERE id = " + value
    return list(User.objects.raw(sql))
''',
    '''
def search(request):
    value = request.GET.get("user_id", "")
    try:
        user_id = int(value)
    except ValueError:
        return []
    sql = "SELECT * FROM auth_user WHERE id = " + str(user_id)
    return list(User.objects.raw(sql))
'''
)

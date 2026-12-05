from django.db import connection
from django.contrib.auth.models import User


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

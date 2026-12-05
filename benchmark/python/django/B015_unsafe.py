from django.db import connection
from django.contrib.auth.models import User


def search(request):
    table = request.GET.get("table", "products")
    sql = "SELECT * FROM " + table
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()

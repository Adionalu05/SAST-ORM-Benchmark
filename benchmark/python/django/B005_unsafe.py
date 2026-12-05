from django.db import connection
from django.contrib.auth.models import User


def search(request):
    city = request.GET.get("city", "")
    sql = "SELECT * FROM customers WHERE city = '{}'".format(city)
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()

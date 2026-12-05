from django.db import connection
from django.contrib.auth.models import User


def search(request):
    country = request.GET.get("country", "")
    sql = "SELECT * FROM customers"
    if country:
        sql += " WHERE country = '" + country + "'"
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()

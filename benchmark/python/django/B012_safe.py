from django.db import connection
from django.contrib.auth.models import User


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

from django.db import connection
from django.contrib.auth.models import User


def search(request):
    city = request.GET.get("city", "")
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM customers WHERE city = %s",
            [city]
        )
        return cursor.fetchall()

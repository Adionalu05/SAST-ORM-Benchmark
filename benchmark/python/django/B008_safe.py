from django.db import connection
from django.contrib.auth.models import User


def search(request):
    status = request.GET.get("status", "")
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM orders WHERE status = %s",
            [status]
        )
        return cursor.fetchall()

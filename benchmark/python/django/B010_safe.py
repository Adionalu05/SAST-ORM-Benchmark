from django.db import connection
from django.contrib.auth.models import User


def search(request):
    category = request.GET.get("category", "")
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM products WHERE category = %(cat)s",
            {"cat": category}
        )
        return cursor.fetchall()

from django.db import connection
from django.contrib.auth.models import User


def search(request):
    category = request.GET.get("category", "")
    sql = "SELECT * FROM products WHERE category = '%(cat)s'" % {
        "cat": category
    }
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()

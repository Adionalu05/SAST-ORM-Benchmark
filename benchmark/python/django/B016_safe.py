from django.db import connection
from django.contrib.auth.models import User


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

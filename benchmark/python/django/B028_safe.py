from django.db import connection
from django.contrib.auth.models import User


def build_query(value):
    sql = "SELECT * FROM auth_user WHERE last_name = %s"
    return sql, [value]

def search(request):
    value = request.GET.get("surname", "")
    sql, params = build_query(value)
    return list(User.objects.raw(sql, params))

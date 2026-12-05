from django.db import connection
from django.contrib.auth.models import User


def build_query(value):
    return "SELECT * FROM auth_user WHERE last_name = '" + value + "'"

def search(request):
    value = request.GET.get("surname", "")
    sql = build_query(value)
    return list(User.objects.raw(sql))

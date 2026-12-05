from django.db import connection
from django.contrib.auth.models import User


def search(request):
    email = request.GET.get("email", "")
    username = request.GET.get("username", "")
    sql = "SELECT * FROM auth_user WHERE 1=1"
    if email:
        sql += f" AND email = '{email}'"
    if username:
        sql += f" AND username = '{username}'"
    return list(User.objects.raw(sql))

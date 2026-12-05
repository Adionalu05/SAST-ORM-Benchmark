from django.db import connection
from django.contrib.auth.models import User


def search(request):
    term = request.GET.get("term", "")
    sql = "SELECT * FROM auth_user WHERE username LIKE '%" + term + "%'"
    return list(User.objects.raw(sql))

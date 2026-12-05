from django.db import connection
from django.contrib.auth.models import User


def search(request):
    name = request.POST.get("name", "")
    sql = f"SELECT * FROM auth_user WHERE first_name = '{name}'"
    return list(User.objects.raw(sql))

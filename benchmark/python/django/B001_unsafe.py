from django.db import connection
from django.contrib.auth.models import User


def search(request):
    email = request.GET.get("email", "")
    sql = "SELECT * FROM auth_user WHERE email = '" + email + "'"
    return list(User.objects.raw(sql))

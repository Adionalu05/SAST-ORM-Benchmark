from django.db import connection
from django.contrib.auth.models import User


def search(request):
    sort = request.GET.get("sort", "username")
    sql = "SELECT * FROM auth_user ORDER BY " + sort
    return list(User.objects.raw(sql))

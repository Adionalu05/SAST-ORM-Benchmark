from django.db import connection
from django.contrib.auth.models import User


def search(request):
    sort = request.GET.get("sort", "username")
    allowed = {
        "username": "username",
        "email": "email",
        "id": "id"
    }
    column = allowed.get(sort, "username")
    sql = "SELECT * FROM auth_user ORDER BY " + column
    return list(User.objects.raw(sql))

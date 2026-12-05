from django.db import connection
from django.contrib.auth.models import User


def search(request):
    value = request.GET.get("user_id", "")
    try:
        user_id = int(value)
    except ValueError:
        return []
    sql = "SELECT * FROM auth_user WHERE id = " + str(user_id)
    return list(User.objects.raw(sql))

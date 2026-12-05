from django.db import connection
from django.contrib.auth.models import User


def search(request):
    value = request.GET.get("user_id", "")
    if not value or len(value) > 100:
        return []
    sql = "SELECT * FROM auth_user WHERE id = " + value
    return list(User.objects.raw(sql))

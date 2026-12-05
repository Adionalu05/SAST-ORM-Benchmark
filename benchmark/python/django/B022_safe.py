from django.db import connection
from django.contrib.auth.models import User


def search(request):
    ids = request.GET.getlist("id")
    if not ids:
        return []
    placeholders = ",".join(["%s"] * len(ids))
    sql = "SELECT * FROM auth_user WHERE id IN (" + placeholders + ")"
    return list(User.objects.raw(sql, ids))

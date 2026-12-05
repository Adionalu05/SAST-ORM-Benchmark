from django.db import connection
from django.contrib.auth.models import User


def search(request):
    email = request.GET.get("email", "")
    username = request.GET.get("username", "")
    users = User.objects.all()
    if email:
        users = users.filter(email=email)
    if username:
        users = users.filter(username=username)
    return list(users)

from django.db import connection
from django.contrib.auth.models import User


def search(request):
    term = request.GET.get("term", "")
    return list(User.objects.filter(username__contains=term))

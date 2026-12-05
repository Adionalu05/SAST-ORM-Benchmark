from django.db import connection
from django.contrib.auth.models import User


def search(request):
    name = request.POST.get("name", "")
    return list(User.objects.filter(first_name=name))

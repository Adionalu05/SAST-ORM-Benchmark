from django.http import JsonResponse
from django.contrib.auth.models import User


def search_user(request):
    username = request.GET.get("username", "")

    query = f"SELECT * FROM auth_user WHERE username = '{username}'"

    users = User.objects.raw(query)

    return JsonResponse({
        "users": [user.username for user in users]
    })

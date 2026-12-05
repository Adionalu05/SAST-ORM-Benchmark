from django.http import JsonResponse
from django.contrib.auth.models import User


def search_user(request):
    username = request.GET.get("username", "")

    query = "SELECT * FROM auth_user WHERE username = %s"

    users = User.objects.raw(query, [username])

    return JsonResponse({
        "users": [user.username for user in users]
    })

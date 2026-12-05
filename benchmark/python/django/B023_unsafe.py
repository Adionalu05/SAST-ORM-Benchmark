from django.db import connection
from django.contrib.auth.models import User


from django.db.models.expressions import RawSQL

def search(request):
    name = request.GET.get("name", "")
    expression = RawSQL(
        "SELECT id FROM auth_user WHERE username = '" + name + "'",
        []
    )
    return list(User.objects.filter(id__in=expression))

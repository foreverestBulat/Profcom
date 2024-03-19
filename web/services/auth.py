from django.contrib.auth.models import User
from django.contrib.auth import login
from django.http import HttpRequest

def login_with_unienv_user_profile(request: HttpRequest, unienv_user_profile: dict):
    email = unienv_user_profile["email"]
    user, _ = User.objects.get_or_create(email=email)
    login(request, user)
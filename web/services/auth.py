from django.contrib.auth import authenticate, login
from django.urls import reverse
from django.contrib.sites import requests
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.http import HttpRequest

from profcom.settings import UNIENV_HOST, UNIENV_CLIENT_ID, UNIENV_CLIENT_SECRET

def login_with_unienv_user_profile(request: HttpRequest, unienv_user_profile: dict):
    email = unienv_user_profile["email"]
    user, _ = User.objects.get_or_create(email=email)
    login(request, user)
    
def _get_redirect_uri(request):
    return request.build_absolute_uri(reverse("source"))


def get_authorization_start_url(request):
    return (
        f"{UNIENV_HOST}/oauth/authorize/?"
        f"response_type=code&"
        f"client_id={UNIENV_CLIENT_ID}"
        f"redirect_uri={_get_redirect_uri(request)}"
    )


def get_token(request: HttpRequest, code: str) -> str:
    response = requests.post(
        f"{UNIENV_HOST}/oauth/token/",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "client_id": f"{UNIENV_CLIENT_ID}",
            "client_secret": f"{UNIENV_CLIENT_SECRET}",
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": _get_redirect_uri(request),
        },
    )
    response.raise_for_status()
    response_data = response.json()
    return response_data["access_token"]


def get_profile(token: str) -> dict:
    response = requests.get(f"{UNIENV_HOST}/api/v1.0/profile/", headers={"Authorization": f"Bearer {token}"})
    response.raise_for_status()
    return response.json()
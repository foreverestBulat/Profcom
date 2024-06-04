import random
import string

from django.contrib.auth import login
from django.urls import reverse
from django.http import HttpRequest
import requests

from profcom.settings import UNIENV_HOST, UNIENV_CLIENT_ID, UNIENV_CLIENT_SECRET
from web.models import User, PersonalData


def _get_redirect_uri(request):
    return request.build_absolute_uri(reverse("unienv-auth-callback"))


def get_authorization_start_url(request):
    return (
        f"{UNIENV_HOST}/oauth/authorize/?"
        f"response_type=code&"
        f"client_id={UNIENV_CLIENT_ID}&"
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
    response = requests.get(
        f"{UNIENV_HOST}/api/v1.0/profile/", headers={"Authorization": f"Bearer {token}"}
    )
    response.raise_for_status()
    return response.json()


def generate_random_string(min_length=10):
  characters = string.ascii_letters + string.digits
  return ''.join(random.choice(characters) for _ in range(random.randint(min_length, 20)))


def create_unique_username(id_kfu, name, surname):
    username = f'{id_kfu}_{generate_random_string(15)}_{name}_{surname}'
    if (User.objects.filter(username=username).exists()):
        return create_unique_username(id_kfu, name, username)
    return username

def login_my(request: HttpRequest, profile: dict) -> User:
    user = User.objects.filter(id_kfu=profile["id"]).first()
    if user is None:
        user = User.objects.create(
            username=create_unique_username(profile["id"], profile["first_name"], profile["last_name"]),
            id_kfu=profile["id"],
            email=profile["email"],
            name=profile["first_name"],
            last_name=profile["last_name"],
            personal_data=PersonalData.objects.create(
                name=profile["first_name"],
                surname=profile["last_name"],
                middle_name=profile["middle_name"],
                group_number=profile["student_group"]["title"],
                cours=profile["course_number"],
            ),
            personal_data_for_form=PersonalData.objects.create(
                name=profile["first_name"],
                surname=profile["last_name"],
                middle_name=profile["middle_name"],
                group_number=profile["student_group"]["title"],
                cours=profile["course_number"],
            )
        )

    login(request, user)

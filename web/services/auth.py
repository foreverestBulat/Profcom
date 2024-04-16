from django.contrib.auth import authenticate, login
from django.urls import reverse
import requests
from web.models import User, PersonalData
from django.contrib.auth import login
from django.http import HttpRequest

from profcom.settings import UNIENV_HOST, UNIENV_CLIENT_ID, UNIENV_CLIENT_SECRET


def login_with_unienv_user_profile(request: HttpRequest, unienv_user_profile: dict):
    email = unienv_user_profile["email"]
    id_kfu = unienv_user_profile["id"]
    name = unienv_user_profile["first_name"]
    last_name = unienv_user_profile["last_name"]
    middle_name = unienv_user_profile["middle_name"]
    cours = unienv_user_profile["course_number"]
    group_number = unienv_user_profile["student_group"]["title"]
    personalData, _ = PersonalData.objects.get_or_create(name=name, middle_name=middle_name, surname=last_name,
                                                         cours=cours, group_number=group_number)
    user, _ = User.objects.get_or_create(email=email, id_kfu=id_kfu, name=name, last_name=last_name,
                                         personal_data=personalData)
    login(request, user)
    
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
    response = requests.get(f"{UNIENV_HOST}/api/v1.0/profile/", headers={"Authorization": f"Bearer {token}"})
    response.raise_for_status()
    return response.json()

def login_my(request: HttpRequest, profile: dict) -> User:
    user = User.objects.filter(id_kfu=profile['id']).first()
    if user is None:
        user = User.objects.create(
            username=profile['first_name'],
            id_kfu=profile['id'],
            email=profile['email'],
            name=profile['first_name'],
            last_name=profile['last_name'],
            personal_data=PersonalData.objects.create(
                name=profile['first_name'],
                surname=profile['last_name'],
                middle_name=profile['middle_name'],
                group_number=profile['student_group']['title'],
                cours=profile['course_number']
            )
            # middle_name=profile['middle_name'],
            # group_number=profile['student_group']['title'],
            # cours=profile['course_number']

        )
        
    login(request, user)
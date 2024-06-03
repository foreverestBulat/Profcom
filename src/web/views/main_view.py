from django.http import HttpRequest
from django.shortcuts import render

from services.auth import get_authorization_start_url


def main_view(request: HttpRequest):
    return render(
        request,
        "web/auth.html",
        {"unienv_auth_link": get_authorization_start_url(request)},
    )

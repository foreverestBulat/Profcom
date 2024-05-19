from django.http import HttpRequest
from django.shortcuts import render

from services.auth import get_authorization_start_url


def main_view(request: HttpRequest):
    if request.session.session_key is None:
        request.session.create()
        request.session.set_expiry(86400)
    request.session.create()
    return render(
        request,
        "web/auth.html",
        {"unienv_auth_link": get_authorization_start_url(request)},
    )

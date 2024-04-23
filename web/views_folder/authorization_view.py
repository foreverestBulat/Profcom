# region Imports
from django.http import HttpRequest
from django.contrib.auth import logout
from django.shortcuts import render, redirect

from web.services.auth import login_my, get_profile, get_token


def unienv_auth_callback(request):
    token = get_token(request, request.GET.get('code'))
    profile = get_profile(token)
    login_my(request, profile)
    return redirect('source')


def source_view(request):
    return render(
        request,
        "web/source.html"
    )


def logout_view(request: HttpRequest):
    request.session.delete()
    logout(request)
    return redirect('main')
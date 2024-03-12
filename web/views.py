from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

from web.forms import AuthForm, RegistrationForm
from web.models import User


def main_view(request):
    # здесь предполагается реализация авторизвция через UniEnv
    form = AuthForm()
    if request.method == "POST":
        form = AuthForm(data=request.POST)
        if form.is_valid():
            user = authenticate(**form.cleaned_data)
            if user is None:
                form.add_error(None, 'Введены неверные данные')
            else:
                login(request, user)
                return redirect('main')
    type_of_authorization = "Авторизация через аккаунт КФУ"
    return render(request, 'web/auth.html', {
        "form": form,
        "type_of_authorization": type_of_authorization
    })


def auth_view(request):
    form = AuthForm()
    if request.method == "POST":
        form = AuthForm(data=request.POST)
        if form.is_valid():
            user = authenticate(**form.cleaned_data)
            if user is None:
                form.add_error(None, 'Введены неверные данные')
            else:
                login(request, user)
                return redirect('main')
    type_of_authorization = "Авторизация"
    return render(request, 'web/auth.html', {
        "form": form,
        "type_of_authorization": type_of_authorization
    })


def registration_view(request):
    form = RegistrationForm()
    is_success = False
    if request.method == 'POST':
        form = RegistrationForm(data=request.POST)
        if form.is_valid():
            user = User(username=form.cleaned_data["username"],
                        email=form.cleaned_data["email"]
                        )
            user.set_password(form.cleaned_data["password"])
            user.save()
            print(form.cleaned_data)
            is_success = True
    return render(request, 'web/registration.html', {
        "form": form, "is_success": is_success
    })

from django.contrib.auth import authenticate, login
from django.contrib.sites import requests
from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db.models import Q
from django.urls import reverse

from web.forms import (
    AuthForm,
    RegistrationForm,
    PersonalDataForm
)

from web.models import (
    User,
    CategoriesNeed,
    PersonalData,
    AssistanceTypes
)

from web.services.generator import Generator
# from web.services.auth import login_with_unienv_user_profile


UNIENV_HOST = "https://uenv-core.kpfu.ru"


def _get_redirect_uri(request):
    return request.build_absolute_uri(reverse("source"))


def get_authorization_start_url(request):
    return (
        f"{UNIENV_HOST}/oauth/authorize/?"
        f"response_type=code&"
        f"client_id=aOETjGIDDbOkzc81HbrPC5fsIUTlGFICz7gXXin8&"
        f"redirect_uri={_get_redirect_uri(request)}"
    )


def get_token(request: HttpRequest, code: str) -> str:
    response = requests.post(
        f"{UNIENV_HOST}/oauth/token/",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "client_id": "aOETjGIDDbOkzc81HbrPC5fsIUTlGFICz7gXXin8",
            "client_secret": "x023p5I1uI1UTturVETyMh23XttaPdb15HeDKZ9PX6rbcJ05lVrbJ2MlUsXIrI4Z9QZ21PGY7ObAsuxUtC54CgleZWXiyTtT95RbbJM2MmbbUd9eWF0mx1xLtDX8FqTr",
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


def main_view(request):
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
    return render(request, 'web/auth.html', {
        "form": form,
        "unienv_auth_link": get_authorization_start_url(request)
    })


def table_need_categories_state_employees_view(request):
    categories = CategoriesNeed.objects.filter(Q(role=CategoriesNeed.Select.SE) | Q(role=CategoriesNeed.Select.GC))
    if request.method == 'GET':
        return render(
            request,
            'web/table_need.html',
            {
                'table_name': 'Бюджетники',
                'categories': categories
            }
        )


def table_need_categories_union_members_view(request):
    categories = CategoriesNeed.objects.filter(Q(role=CategoriesNeed.Select.UM) | Q(role=CategoriesNeed.Select.GC))
    if request.method == 'GET':
        return render(
            request,
            'web/table_need.html',
            {
                'table_name': 'Члены профсоюза',
                'categories': categories
            }
        )


def source_view(request):
    return render(
        request,
        "web/source.html"
    )


def choose_type_view(request):
    assistances = AssistanceTypes.objects.filter(source='U')
    type = None
    if 'U' in request.POST:
        assistances = AssistanceTypes.objects.filter(source='U')
        type = 'U'
    elif 'P' in request.POST:
        assistances = AssistanceTypes.objects.filter(source='P')
        type = 'P'
    return render(
        request,
        "web/app_types.html",
        {
            "assistances": assistances,
            "type": type
        }
    )


def generator_view(request):
    assistance_name = request.POST.get('assistance_name')
    print(assistance_name)
    
    user = User.objects.get(id=1)
    gen = Generator(user)
    Generator.Context['type_financial_assistace'] = assistance_name
    gen.generate()
    # gen = Generator.generate(template='2.2', user=user)
    # # login_with_unienv_user_profile(request, 
    # print(get_profile(get))
    
    if ('export' in request.GET):
        print('export')
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = 'inline; filename="exported_document.docx"'
        gen = Generator(user, '2.2')
        gen.generate()
        gen.save_get(response)
        return response
    
    type = request.POST.get('type')
    return render(
        request,
        "web/generator.html",
        {
            "assistance_name": assistance_name, 
            "type": type
        }
    )


def university_aid_view(request):
    # класс PersonalData из моделей юзай
    form = PersonalDataForm()
    if request.method == 'POST':
        form = PersonalDataForm(data=request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            form.save()

    return render(request, 'web/university_aid_form.html', {'form': form})

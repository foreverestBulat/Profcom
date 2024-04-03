from django.contrib.auth import authenticate, login, logout
from django.contrib.sites import requests
from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.db.models import Q
from django.urls import reverse
from django.contrib.auth.decorators import login_required

from web.services.auth import get_authorization_start_url, login_my, get_profile, get_token

from web.forms import (
    AuthForm,
    RegistrationForm,
    PersonalDataForm,
    UnionGrantApplicationForm,
    UniversityForm,
)

from web.models import (
    User,
    CategoriesNeed,
    PersonalData,
    AssistanceTypes
)

from web.services.generator import Generator


def main_view(request):
    # form = AuthForm()
    # if request.method == "POST":
    #     form = AuthForm(data=request.POST)
    #     if form.is_valid():
    #         user = authenticate(**form.cleaned_data)
    #         if user is None:
    #             form.add_error(None, 'Введены неверные данные')
    #         else:
    #             login(request, user)
    #             return redirect('main')
            
    return render(request, 'web/auth.html', {
        # "form": form,
        "unienv_auth_link": get_authorization_start_url(request)
    })


def table_need_categories_state_employees_view(request):
    categories = CategoriesNeed.objects.filter(
        Q(role=CategoriesNeed.Select.SE) | Q(role=CategoriesNeed.Select.GC)
    )
    if request.method == "GET":
        return render(
            request,
            'web/table_need.html',
            {
                'table_name': 'Бюджетники',
                'categories': categories
            }
        )


def table_need_categories_union_members_view(request):
    categories = CategoriesNeed.objects.filter(
        Q(role=CategoriesNeed.Select.UM) | Q(role=CategoriesNeed.Select.GC)
    )
    if request.method == "GET":
        return render(
            request,
            'web/table_need.html',
            {
                'table_name': 'Члены профсоюза',
                'categories': categories
            }
        )


def unienv_auth_callback(request):
    token = get_token(request, request.GET.get('code'))
    profile = get_profile(token)
    login_my(request, profile)
    return redirect('source')


def source_view(request):
    # print(request.user.name)
    return render(
        request,
        "web/source.html"
    )


def logout_view(request):
    logout(request)
    return redirect('main')


#@login_required
def choose_type_view(request):
    print(request.user.is_anonymous)
    assistances = AssistanceTypes.objects.filter(source='U')
    type = None
    if "U" in request.POST:
        assistances = AssistanceTypes.objects.filter(source="U")
        type = "U"
    elif "P" in request.POST:
        assistances = AssistanceTypes.objects.filter(source="P")
        type = "P"
    return render(
        request,
        "web/app_types.html",
        {
            "assistances": assistances,
            "type": type
        }
    )


#@login_required
def generator_view(request):
    assistance_name = request.POST.get('assistance_name')
    user = request.user
    gen = Generator(user)
    Generator.Context['type_financial_assistace'] = assistance_name
    none_fields = user.personal_data.get_none_fields()
    is_none_fields = False
    if len(none_fields) > 0:
        is_none_fields = True
    else:
        Generator.set_context(user)
        
    if 'export' in request.GET:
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
            "type": type,
            "is_none_fields": is_none_fields,
            "none_fields": none_fields
        }
    )


# @login_required
def university_aid_view(request):
    # класс PersonalData из моделей юзай
    form = UniversityForm()
    if request.method == 'POST':
        form = UniversityForm(data=request.POST)
        if form.is_valid():
            context = form.cleaned_data
            form.save()
    return render(request, 'web/university_aid_form.html', {'form': form})


@login_required
def union_grant_view(request):
    form = UnionGrantApplicationForm()
    if request.method == "POST":
        form = UnionGrantApplicationForm(data=request.POST)
        if form.is_valid():
            print(form.cleaned_data)
        else:
            return render(request, "web/union_grant_form.html", {"form": form})
    return render(request, "web/union_grant_form.html", {"form": form})


def profile_view(request):
    return render(
        request,
        "web/profile.html"
    )

def primary_view(request):
    return render(
        request,
        "web/primary.html"
    )

def additional_view(request):
    return render(
        request,
        "web/additional.html"
    )
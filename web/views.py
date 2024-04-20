import json
import urllib.parse
from django.core.cache import cache
# from django.apps import apps
from django.contrib.sessions.backends.db import SessionStore
from django.contrib.sessions.backends.base import SessionBase
from django.http import HttpRequest
from django.http import HttpResponse
# from django.contrib.sites import requests
# from django.contrib.sessions.models import Session
from django.db.models import Q
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.contrib.auth.decorators import login_required

from web.services.auth import get_authorization_start_url, login_my, get_profile, get_token

from web.forms import (
    AuthForm,
    RegistrationForm,
    PersonalDataForm,
    UnionGrantApplicationForm,
    UniversityForm,
    ProfileForm
)

from web.models import (
    User,
    CategoriesNeed,
    PersonalData,
    AssistanceTypes,
    UserCategories,
    DopDocuments
)

from web.services.generator import Generator



def main_view(request: HttpRequest):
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
    
    
    request.session.create()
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
def generator_view(request: HttpRequest):    
    
    if not cache.has_key(f'session_key_{request.session.session_key}'):
        return redirect('source')
    
    selected_categories = []
    if request.user.is_authenticated:
        user_categories = UserCategories.objects.filter(user=request.user)
        for item in user_categories:
            selected_categories.append(item.category)
    
    if request.method == 'POST':
        decoded_data = urllib.parse.parse_qs(request.body.decode('utf-8'))
        data = json.loads(json.dumps(decoded_data))
        values = list(map(int, data.get('data[]', [])))
        
        cache.set(f'session_key_{request.session.session_key}_categories', values, timeout=600)
        
        if request.user.is_authenticated:
            for user_category in UserCategories.objects.filter(user=request.user):
                if user_category.category.id not in values:
                    user_category.delete()
            for category_id in values:
                UserCategories.objects.get_or_create(user=request.user, category=CategoriesNeed.objects.get(id=category_id))    
        
    type = AssistanceTypes.objects.get(identifier='2.2.4')
    dop_documents = DopDocuments.objects.filter(assistance_type=type)
    if 'export' in request.GET:
        values = cache.get(f'session_key_{request.session.session_key}_categories')
        for category_id in values:
            selected_categories.append(CategoriesNeed.objects.get(id=category_id))
        print('export')
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = 'inline; filename="exported_document.docx"'
        context = cache.get(f'session_key_{request.session.session_key}')
        gen = Generator(context=context, assistance_type=type)
        gen.set_data()
        gen.set_categories(selected_categories)
        gen.set_dop_documents(dop_documents, selected_categories)
        gen.fill_template()
        gen.save(response)
        return response

    return render(
        request,
        "web/generator.html",
        {
            # "assistance_name": assistance_name,
            "categories" : CategoriesNeed.objects.all(),
            "selected_categories" : selected_categories,
            "dop_documents" : dop_documents
        }
    )


# @login_required
def university_aid_view(request):
    # cache.set('assistance_name', request.POST.get('assistance_name'))
    
    form = UniversityForm()
    if request.method == 'POST':
        form = UniversityForm(data=request.POST)
        if form.is_valid():
            context = form.cleaned_data
            context['type_form'] = 'university'
            cache.set(f'session_key_{request.session.session_key}', form.cleaned_data, timeout=600)
            if request.user.is_authenticated:
                form.save()
            return redirect('generator')
        
    return render(request, 'web/university_aid_form.html', {'form': form})


@login_required
def union_grant_view(request):
    form = UnionGrantApplicationForm()
    if request.method == "POST":
        form = UnionGrantApplicationForm(data=request.POST)
        if form.is_valid():
            # print(form.cleaned_data)
            context = form.cleaned_data
            context['type_form'] = 'grant'
            cache.set(f'session_key_{request.session.session_key}', form.cleaned_data, timeout=600)
            return redirect('generator')
        else:
            return render(request, "web/union_grant_form.html", {"form": form})
    return render(request, "web/union_grant_form.html", {"form": form})


def profile_view(request):
    return render(
        request,
        "web/primary.html"
    )

def primary_view(request):
    user = request.user
    personal_data = get_object_or_404(PersonalData, id=user.personal_data_id)
    return render(
        request,
        "web/primary.html",
        {"personaldata": personal_data}
    )

def additional_view(request):
    user = request.user
    personal_data = get_object_or_404(PersonalData, id=user.personal_data_id)
    return render(
        request,
        "web/additional.html",
        {"personaldata": personal_data}
    )


def edit_data_view(request):
    form = ProfileForm()
    personal_data = get_object_or_404(PersonalData, id=request.user.personal_data_id)
    if request.method == "POST":
        form = ProfileForm(data=request.POST)
        if form.is_valid():
            birth_date = form.cleaned_data["birth_date"]
            address = form.cleaned_data["address"]
            passport_serial = form.cleaned_data["passport_serial"]
            passport_number = form.cleaned_data["passport_number"]
            issue_date = form.cleaned_data["issue_date"]
            issue_by_whom = form.cleaned_data["issue_by_whom"]
            inn = form.cleaned_data["inn"]
            snils = form.cleaned_data["snils"]
            disability = form.cleaned_data["disability"]
            state_provision = form.cleaned_data["state_provision"]
            study_type = form.cleaned_data["study_type"]
            contact_number = form.cleaned_data["contact_number"]
            address_reg = form.cleaned_data["address_reg"]

            personal_data.birth_date = birth_date
            personal_data.address = address
            personal_data.address_reg = address_reg
            personal_data.passport_serial = passport_serial
            personal_data.passport_number = passport_number
            personal_data.issue_date = issue_date
            personal_data.issue_by_whom = issue_by_whom
            personal_data.inn = inn
            personal_data.snils = snils
            personal_data.disability = disability
            personal_data.state_provision = state_provision
            personal_data.study_type = study_type
            personal_data.contact_number = contact_number

            personal_data.save()
            return redirect('additional')
        else:
            return render(request, "web/edit_profile.html", {"form": form})
    return render(request, "web/edit_profile.html", {"form": form})
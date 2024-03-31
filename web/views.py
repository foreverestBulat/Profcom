import json
import urllib.parse
from django.core.cache import cache
# from django.apps import apps
# from django.http import HttpRequest
from django.http import HttpResponse
# from django.contrib.sites import requests
# from django.contrib.sessions.models import Session
from django.db.models import Q
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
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
    data = cache.get('personal_data')
    
    print(request.user.is_anonymous)

    assistance_name=cache.get('assistance_name')
    # assistance_name = request.POST.get('assistance_name')
    print(assistance_name)
    selected_categories = []
    if request.user.is_authenticated:
        user_categories = UserCategories.objects.filter(user=request.user)
        for item in user_categories:
            selected_categories.append(item.category)
    else:
        pass
    
    assis_type = AssistanceTypes.objects.get(identifier='2.2.7')
    dop_documents = DopDocuments.objects.filter(assistance_type=assis_type)
    
    # for doc in documents:
    #     print(doc.document_name)
    # print(documents)
    # context=cache.get('personal_data')
    # print(context.get('type_form'))
    gen = Generator(context=cache.get('personal_data'), assistance_type=assis_type)
    
    gen.set_data()
    gen.set_categories(selected_categories)
    gen.set_dop_documents(dop_documents, selected_categories)
    
    # print('names')
    # print(gen.data['names_categories'])
    # print('dop')
    # print(gen.data['dop_documents'])
    
    
    
    # gen.set_documents(selected_categories)
    # # gen.set_data()
    # print('gen_CONTEXT')
    # print(gen.data)
    # user = request.user
    # gen = Generator(user)
    # Generator.Context['type_financial_assistace'] = assistance_name
    # # none_fields = user.personal_data.get_none_fields()
    # is_none_fields = False
    # if len(none_fields) > 0:
    #     is_none_fields = True
    # else:
    #     Generator.set_context(user)
        
    if 'export' in request.GET:
        print('export')
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = 'inline; filename="exported_document.docx"'
        # gen = Generator(user, '2.2')
        # gen.generate()
        gen.fill_template()
        gen.save(response)
        return response

    if request.method == 'POST':
        decoded_data = urllib.parse.parse_qs(request.body.decode('utf-8'))
        data = json.loads(json.dumps(decoded_data))
        values = list(map(int, data.get('data[]', [])))
        
        if request.user.is_authenticated:
            for user_category in UserCategories.objects.filter(user=request.user):
                if user_category.category.id not in values:
                    user_category.delete()
            for category_id in values:
                UserCategories.objects.get_or_create(user=request.user, category=CategoriesNeed.objects.get(id=category_id))
    
    return render(
        request,
        "web/generator.html",
        {
            "assistance_name": assistance_name,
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
            cache.set('personal_data', form.cleaned_data)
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
            cache.set('personal_data', form.cleaned_data)
            return redirect('generator')
        else:
            return render(request, "web/union_grant_form.html", {"form": form})
    return render(request, "web/union_grant_form.html", {"form": form})
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db.models import Q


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
    # Generator.Context['type_financial_assistace'] = assistance_name
    # Generator.generate(template='2.2', user=user)
    
    if ('export' in request.GET):
        print('export')
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = 'inline; filename="exported_document.docx"'  # Изменение Content-Disposition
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
    return render(request, 'web/university_aid_form.html', {'form': form})
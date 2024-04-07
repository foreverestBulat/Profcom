import json
import urllib.parse
from django.core.cache import cache
from django.views import View
from django.http import HttpRequest
from django.http import HttpResponse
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
    AssistanceDocuments,
    CategoriesDocuments,
    Document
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
    
    
    if request.session.session_key is None:
        request.session.create()
        request.session.set_expiry(86400)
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
    return render(
        request,
        "web/source.html"
    )


def logout_view(request: HttpRequest):
    request.session.delete()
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


class GeneratorView(View):
    template_name = 'generator.html'
    
    def get(self, request):
        if not cache.has_key(f'data_{request.session.session_key}'):
            return redirect('source')
        cache_data = cache.get(f'data_{request.session.session_key}')
        if cache_data is None:
            return redirect('source')
        
        selected_categories = []
        if request.user.is_authenticated:
            user_categories = UserCategories.objects.filter(user=request.user)
            for item in user_categories:
                selected_categories.append(item.category)

        if 'values' in cache_data:
            values = cache_data['values']
            for category in selected_categories:
                if category.id not in values:
                    values.append(category.id)
            for item in values:
                category = CategoriesNeed.objects.get(id=item)
                if category not in selected_categories:
                    selected_categories.append(CategoriesNeed.objects.get(id=item))
            cache_data['values'] = values
            cache.set(f'data_{request.session.session_key}', cache_data, timeout=600)
        
        # if 'app_documents' in cache_data:
        #     values = cache_data['app_documents']
        #     print(values)
        #     for id in values:
        #         application_documents.append(Document.objects.get(id=id))

        application_documents = []
        type = AssistanceTypes.objects.get(id=cache_data['assistance_id'])
        for doc in AssistanceDocuments.objects.filter(assistance_type=type):
            if doc.document not in application_documents:
                application_documents.append(doc.document)
        
        groups_select_documents = []
        number_group = 0
        for category in selected_categories:
            category_documents = []
            documents = CategoriesDocuments.objects.filter(category=category)
            for doc in documents:
                if not doc.document.is_choice:
                    application_documents.append(doc.document)
                else:
                    category_documents.append(doc.document)
            if len(category_documents) > 0:
                groups_select_documents.append(category_documents)

        
        if 'export' in request.GET:
            return self._export_docx(cache_data, selected_categories)
        
        selected_categories.remove(None)
        category_role = CategoriesNeed.Select.SE if cache_data['context']['type_form'] == 'university' else CategoriesNeed.Select.UM
        return render(
            request,
            f"web/{self.template_name}",
            {
                "assistance_type": type,
                "categories" : CategoriesNeed.objects.filter(Q(role=category_role) | Q(role=CategoriesNeed.Select.GC)),
                "selected_categories" : selected_categories,
                "dop_documents" : application_documents,
                "groups_select_documents": groups_select_documents
            }
        )
    
    def _add_category(self, request, cache_data, value):
        if 'values' not in cache_data:
            cache_data['values'] = [value, ]
        else: 
            cache_data['values'].append(value)
        cache.set(f'data_{request.session.session_key}', cache_data, timeout=600)
        if request.user.is_authenticated:
            UserCategories.objects.get_or_create(user=request.user, category=CategoriesNeed.objects.get(id=value))
    
    def _select_document(self, request, cache_data, value):
        if 'app_documents' not in cache_data:
            cache_data['app_documents'] = [value, ]
        else:
            cache_data['app_documents'].append(value)
        cache.set(f'data_{request.session.session_key}', cache_data, timeout=600)
    
    def post(self, request: HttpRequest):
        decoded_data = urllib.parse.parse_qs(request.body.decode('utf-8'))
        data = json.loads(json.dumps(decoded_data))
        value = int(data.get('data')[0])
        cache_data = cache.get(f'data_{request.session.session_key}')
        if cache_data is None:
            return redirect('source')
        if request.path.endswith('add_category/'):
            self._add_category(request, cache_data, value)
        elif request.path.endswith('select_document/'):
            self._select_document(request, cache_data, value)
        # print(cache_data)
        return HttpResponse(status=200)
    
    def delete(self, request):
        decoded_data = urllib.parse.parse_qs(request.body.decode('utf-8'))
        data = json.loads(json.dumps(decoded_data))
        value = int(data.get('data')[0])
        cache_data = cache.get(f'data_{request.session.session_key}')
        
        if cache_data is None:
            return redirect('source')

        if 'values' in cache_data and len(cache_data['values']) > 0:
            cache_data['values'].remove(value)
        cache.set(f'data_{request.session.session_key}', cache_data, timeout=600)
        if request.user.is_authenticated:
            UserCategories.objects.get(user=request.user, category=CategoriesNeed.objects.get(id=value)).delete()
        return HttpResponse(status=200)
    
    def _export_docx(self, cache_data, selected_categories):
        print(cache_data['app_documents'])
        
        type = AssistanceTypes.objects.get(id=cache_data['assistance_id'])
        dop_documents = [] # DopDocuments.objects.filter(assistance_type=type)
        values = [] if 'values' not in cache_data else cache_data['values']
        for category_id in values:
            category = CategoriesNeed.objects.get(id=category_id)
            if category not in selected_categories:
                selected_categories.append(CategoriesNeed.objects.get(id=category_id))
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = 'inline; filename="exported_document.docx"'
        context = cache_data['context']
        gen = Generator(context=context, assistance_type=type)
        gen.set_data()
        gen.set_categories(selected_categories)
        gen.set_dop_documents(dop_documents, selected_categories)
        gen.fill_template()
        gen.save(response)
        return response 


def university_aid_view(request, id=None):
    if id is None:
        return redirect('source')
    cache_data = { 'assistance_id': id, }
    
    form = UniversityForm() if request.user.is_anonymous else UniversityForm(instance=request.user.personal_data)
    if request.method == 'POST':
        form = UniversityForm(data=request.POST) if request.user.is_anonymous else UniversityForm(data=request.POST, instance=request.user.personal_data)
        if form.is_valid():
            context = form.cleaned_data
            context['type_form'] = 'university'
            cache_data['context'] = context
            cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)
            if request.user.is_authenticated:
                form.save()
            return redirect('generator')
    return render(request, 'web/university_aid_form.html', {'form': form})


def union_grant_view(request, id=None):
    if id is None:
        return redirect('source')
    cache_data = { 'assistance_id': id, }
    form = UnionGrantApplicationForm()
    if request.method == "POST":
        form = UnionGrantApplicationForm(data=request.POST)
        if form.is_valid():
            context = form.cleaned_data
            context['type_form'] = 'grant'
            cache_data['context'] = context
            cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)
            return redirect('generator')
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
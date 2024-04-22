# region Imports
import json
import urllib.parse
from django.core.cache import cache
from django.views import View
from django.http import HttpRequest
from django.http import HttpResponse
from django.db.models import Q
from django.core.serializers import serialize
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.shortcuts import render, redirect, get_object_or_404

from web.decorators import redirect_generator_to_source

from web.services.auth import get_authorization_start_url, login_my, get_profile, get_token

from web.forms import (
    UnionGrantApplicationForm,
    UniversityForm,
    ProfileForm
)

from web.models import (
    CategoriesNeed,
    PersonalData,
    AssistanceTypes,
    UserCategories,
    AssistanceDocuments,
    CategoriesDocuments,
    Document
)

from web.services.generator import Generator
# endregion


# region EveryResourceAvailable
def main_view(request: HttpRequest):
    if request.session.session_key is None:
        request.session.create()
        request.session.set_expiry(86400)
    request.session.create()
    return render(request, 'web/auth.html', {
        "unienv_auth_link": get_authorization_start_url(request)
    })


def table_need_categories_state_employees_view(request):
    categories = CategoriesNeed.objects.filter(
        role=CategoriesNeed.Select.SE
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
        role=CategoriesNeed.Select.UM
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
# endregion


# region GeneratorView
@method_decorator(redirect_generator_to_source, name='dispatch')
class GeneratorView(View):
    template_name = 'generator_2.html'
    
    def get(self, request: HttpRequest):
        self.request = request
        self.cache_data = cache.get(f'data_{request.session.session_key}')

        if 'export' in request.GET:
            format_file = request.GET.get('export')
            if format_file == 'DOCX':
                return self._export_docx(self.cache_data)
            elif format_file == 'PDF':
                return self._export_pdf(self.cache_data)

        return render(
            request=request,
            template_name=f"web/{self.template_name}",
            context=self.get_context_data()
        )

    def _add_category(self, request, cache_data, data):
        id_category = int(data['data[idCategory]'][0])
        if 'values' not in cache_data:
            cache_data['values'] = [id_category, ]
        else:
            cache_data['values'].append(id_category)
        cache.set(f'data_{request.session.session_key}', cache_data, timeout=600)
        
        type = AssistanceTypes.objects.get(id=cache_data['assistance_id'])
        UserCategories.objects.get_or_create(user=request.user, assistance_type=type, category=CategoriesNeed.objects.get(id=id_category))
        
        if 'data[docs][]' in data:
            cache_data['app_documents'] = list(map(int, data['data[docs][]']))
        return cache_data

    def _edit_documents(self, name_key, cache_data, data):
        print(data)
        if name_key not in data:
            docs = []
        else:
            docs = list(map(int, data[name_key]))
        cache_data['app_documents'] = docs
        return cache_data

    def post(self, request: HttpRequest):
        decoded_data = urllib.parse.parse_qs(request.body.decode('utf-8'))
        data = json.loads(json.dumps(decoded_data))
        cache_data = cache.get(f'data_{request.session.session_key}')
        if cache_data is None:
            return redirect('source')
        if request.path.endswith('add_category/'):
            cache_data = self._add_category(request, cache_data, data)
        elif request.path.endswith('edit_documents/'):
            cache_data = self._edit_documents('data[]', cache_data, data)

        cache.set(f'data_{request.session.session_key}', cache_data, timeout=600)
        return HttpResponse(status=200)

    def delete(self, request):
        decoded_data = urllib.parse.parse_qs(request.body.decode('utf-8'))
        data = json.loads(json.dumps(decoded_data))
        cache_data = cache.get(f'data_{request.session.session_key}')
        if cache_data is None:
            return redirect('source')
        id_category = int(data['data[idCategory]'][0])
        if 'values' in cache_data and len(cache_data['values']) > 0:
            cache_data['values'].remove(id_category)

        type = AssistanceTypes.objects.get(id=cache_data['assistance_id'])
        UserCategories.objects.get(user=request.user, assistance_type=type, category=CategoriesNeed.objects.get(id=id_category)).delete()

        if 'data[docs][]' in data:
            cache_data = self._edit_documents('data[docs][]', cache_data, data)
        cache.set(f'data_{request.session.session_key}', cache_data, timeout=600)
        return HttpResponse(status=200)
    
    def _export_docx(self, cache_data):
        selected_categories = list(set(cache_data['values']))
        if 'app_documents' in cache_data:
            application_documents = list(set(cache_data['app_documents']))
        else:
            application_documents = []
        written_categories = []
        for category_id in selected_categories:
            written_categories.append(CategoriesNeed.objects.get(id=category_id).written)
        written_docs = []
        for doc_id in application_documents:
            written_docs.append(Document.objects.get(id=doc_id).written_document)
        type = AssistanceTypes.objects.get(id=cache_data['assistance_id'])
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = 'inline; filename="exported_document.docx"'
        context = cache_data['context']
        gen = Generator(assistance_type=type, type_form=context.get('type_form'))
        gen.set_data(context_personal_data=context)
        gen.set_categories(written_categories)
        gen.set_documents(written_docs)
        gen.fill_template()
        gen.save(response, 'docx')
        return response

    def _export_pdf(self, cache_data):
        selected_categories = list(set(cache_data['values']))
        application_documents = list(set(cache_data['app_documents']))
        print(application_documents)
        written_categories = []
        for category_id in selected_categories:
            written_categories.append(CategoriesNeed.objects.get(id=category_id).written)
        written_docs = []
        for doc_id in application_documents:
            written_docs.append(Document.objects.get(id=doc_id).written_document)
        type = AssistanceTypes.objects.get(id=cache_data['assistance_id'])
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'inline; filename="exported_document.pdf"'
        context = cache_data['context']
        gen = Generator(assistance_type=type, type_form=context.get('type_form'))
        gen.set_data(context_personal_data=context)
        gen.set_categories(written_categories)
        gen.set_documents(written_docs)
        gen.fill_template()
        gen.save(response, 'pdf')
        return response
    
    def get_context_data(self):
        type = AssistanceTypes.objects.get(id=self.cache_data['assistance_id'])
        selected_categories = []
        user_categories = UserCategories.objects.filter(user=self.request.user, assistance_type=type)
        for item in user_categories:
            if item.category is not None:
                selected_categories.append(item.category)
                if 'app_documents' not in self.cache_data:
                    self.cache_data['app_documents'] = []
                    for cat_doc in CategoriesDocuments.objects.filter(category=item.category):
                        if not cat_doc.document.is_choice:
                            self.cache_data['app_documents'].append(cat_doc.document.id)

        if 'values' not in self.cache_data:
            values = []
            for category in selected_categories:
                values.append(category.id)
            self.cache_data['values'] = values

        application_documents = []
        group_docs_assistance_types = []
        for doc in AssistanceDocuments.objects.filter(assistance_type=type):
            if doc.document not in application_documents:
                if doc.document.is_choice:
                    group_docs_assistance_types.append(doc.document)
                else:
                    application_documents.append(doc.document)
            if 'app_documents' in self.cache_data:
                if doc.document.id not in self.cache_data['app_documents']:
                    if not doc.document.is_choice:
                        self.cache_data['app_documents'].append(doc.document.id)
            else:
                self.cache_data['app_documents'] = [doc.document.id, ]
        
        docs_cats = []
        groups = []
        for category in selected_categories:
            group = []
            for cat_doc in CategoriesDocuments.objects.filter(category=category):
                if cat_doc.document.is_choice:
                    group.append(cat_doc)
                else:
                    docs_cats.append(cat_doc)
            groups.append(group)
        cache.set(f'data_{self.request.session.session_key}', self.cache_data, timeout=600)

        category_role = CategoriesNeed.Select.SE if self.cache_data['context']['type_form'] == 'university' else CategoriesNeed.Select.UM

        all_documents_json = serialize('json', Document.objects.all())
        all_categories_documents_json = serialize('json', CategoriesDocuments.objects.all())
        docs_assistance_type = serialize('json', AssistanceDocuments.objects.filter(assistance_type=type))
        
        return {
            "assistance_type": type,
            "categories": CategoriesNeed.objects.filter(role=category_role),
            "selected_categories": selected_categories,
            "dop_documents": application_documents,
            "docs_assistance_types_is_exist": len(group_docs_assistance_types) > 0,
            "docs_assistance_types": group_docs_assistance_types,
            "docs_cats": docs_cats,
            "groups": groups,
            "all_documents": all_documents_json,
            "all_categories_documents": all_categories_documents_json,
            "docs_assistance_type": docs_assistance_type
        }
# endregion


# region Forms
def university_aid_view(request: HttpRequest, id=None):
    if id is None:
        return redirect('source')
    cache_data = {'assistance_id': id, }

    form = UniversityForm()
    if request.user.is_authenticated:
        if request.user.personal_data == None:
            data_initial = {
                'name': request.user.name,
                'middle_name': request.user.middle_name,
                'surname': request.user.last_name,
                'cours': request.user.cours,
                'group_number': request.user.group_number,
            }
        else:
            personal_data_form = request.user.personal_data
            data_initial = {
                'name': personal_data_form.name,
                'middle_name': personal_data_form.middle_name,
                'surname': personal_data_form.surname,
                'cours': personal_data_form.cours,
                'group_number': personal_data_form.group_number,
                'birth_date': personal_data_form.birth_date,
                'address': personal_data_form.address,
                'passport_serial': personal_data_form.passport_serial,
                'passport_number': personal_data_form.passport_number,
                'issue_date': personal_data_form.issue_date,
                'issue_by_whom': personal_data_form.issue_by_whom,
                'inn': personal_data_form.inn,
                'snils': personal_data_form.snils,
                'disability': personal_data_form.disability,
                'state_provision': personal_data_form.state_provision,
                'contact_number': personal_data_form.contact_number,
                'details_disability': personal_data_form.details_disability,
            }
        form = UniversityForm(initial=data_initial)
    if request.method == 'POST':
        needing_fill = False
        if request.user.is_authenticated:
            instance = request.user.personal_data
            form = UniversityForm(data=request.POST, instance=instance)
            passport_serial_filled = instance.passport_serial == None
            passport_number_filled = instance.passport_number == None
            print(passport_number_filled, passport_serial_filled)
            needing_fill = passport_number_filled and passport_serial_filled
        else:
            form = UniversityForm(data=request.POST)
            
        form = UniversityForm(data=request.POST)
        if form.is_valid():
            context = form.cleaned_data
            context['type_form'] = 'university'
            cache_data['context'] = context
            cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)
            if needing_fill:
                form.save()
            return redirect('generator')
        
    return render(request, 'web/university_aid_form.html', {'form': form})


def union_grant_view(request: HttpRequest, id):
    if id is None:
        return redirect('source')

    cache_data = {'assistance_id': id}
    form = UnionGrantApplicationForm()

    if request.user.is_authenticated:
        try:
            personal_data = request.user.personal_data
            initial_data = {
                "group_number": personal_data.group_number,
                "cours": personal_data.cours,
                "surname": personal_data.surname,
                "name": personal_data.name,
                "middle_name": personal_data.middle_name,
                "study_type": personal_data.study_type,
                "address": personal_data.address,
                "passport_serial": personal_data.passport_serial,
                "passport_number": personal_data.passport_number,
                "issue_by_whom": personal_data.issue_by_whom,
                "issue_date": personal_data.issue_date,
                "inn": personal_data.inn,
                "birth_date": personal_data.birth_date,
                "contact_number": personal_data.contact_number,
            }
            form = UnionGrantApplicationForm(initial=initial_data)
        except:
            print("Personal data does not exist for this user")

    if request.method == "POST":
        needing_fill = False
        
        if request.user.is_authenticated:
            instance = request.user.personal_data
            form = UnionGrantApplicationForm(data=request.POST, instance=instance)
            passport_serial_filled = instance.passport_serial == None
            passport_number_filled = instance.passport_number == None
            print(passport_number_filled, passport_serial_filled)
            needing_fill = passport_number_filled and passport_serial_filled
        else:
            form = UnionGrantApplicationForm(data=request.POST)

        if form.is_valid():
            context = form.cleaned_data
            context['type_form'] = 'union'
            cache_data['context'] = context
            cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)
            if needing_fill:
                personal_data = request.user.personal_data
                form.save()
            return redirect('generator')
            
        # try:
        #     instance = request.user.personal_data
        #     form = UnionGrantApplicationForm(data=request.POST, instance=instance)

        #     passport_serial_filled = bool(instance.passport_serial)
        #     passport_number_filled = bool(instance.passport_number)

        #     if form.is_valid():
        #         context = form.cleaned_data
        #         context['type_form'] = 'union'
        #         cache_data['context'] = context
        #         cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)

        #         if not passport_serial_filled and not passport_number_filled:
        #             form.save()

        #         return redirect('generator')
        # except:
        #     print("Personal data does not exist for this user")
    return render(request, "web/union_grant_form.html", {"form": form})
# endregion


# region Profile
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

            personal_data.birth_date = birth_date
            personal_data.address = address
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
# endregion
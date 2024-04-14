import json
import urllib.parse
from django.core.cache import cache
from django.views import View
from django.http import HttpRequest
from django.http import HttpResponse
from django.db.models import Q
from django.core.serializers import serialize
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
    AssistanceDocuments,
    CategoriesDocuments,
    Document,
    AnonymousPersonalData,
    UserDocument,
    # UserSelectDocument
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


class GeneratorView(View):
    template_name = 'generator_2.html'

    def get(self, request: HttpRequest):
        if request.session.session_key is None:
            return redirect('source')
        
        anon_personal_data = AnonymousPersonalData.objects.get(session_key=request.session.session_key)
        type = anon_personal_data.assistance_type
        print(anon_personal_data.personal_data.name)

        selected_categories = []
        user_categories = UserCategories.objects.filter(session_key=request.session.session_key, assistance_type=type)
        for item in user_categories:
            if (item.category is not None):
                selected_categories.append(item.category)

        application_documents = []
        for doc in AssistanceDocuments.objects.filter(assistance_type=type):
            if doc.document not in application_documents:
                application_documents.append(doc.document)
                
        groups = []
        docs_cats = []
        for category in selected_categories:
            group = []
            for cat_doc in CategoriesDocuments.objects.filter(category=category):
                if cat_doc.document.is_choice:
                    group.append(cat_doc)
                else:
                    docs_cats.append(cat_doc)
            groups.append(group)

        if 'export' in request.GET:
            if request.path.endswith('export_docx/'):
                return self._export_docx(request, type)

        category_role = CategoriesNeed.Select.SE if anon_personal_data.type_form == AnonymousPersonalData.Select.UNIVER else CategoriesNeed.Select.UM
        all_documents_json = serialize('json', Document.objects.all())
        all_categories_documents_json = serialize('json', CategoriesDocuments.objects.all())
        return render(
            request,
            f"web/{self.template_name}",
            {
                "assistance_type": type,
                "categories": CategoriesNeed.objects.filter(Q(role=category_role) | Q(role=CategoriesNeed.Select.GC)),
                "selected_categories": selected_categories,
                "dop_documents": application_documents,
                "docs_cats": docs_cats,
                "groups": groups,
                "all_documents": all_documents_json,
                "all_categories_documents": all_categories_documents_json
            }
        )

    def _add_category(self, request, data):
        id_category = int(data['data[idCategory]'][0])
        category = CategoriesNeed.objects.get(id=id_category)
        anon_personal_data = AnonymousPersonalData.objects.get(session_key=request.session.session_key)
        UserCategories.objects.get_or_create(session_key=request.session.session_key, assistance_type=anon_personal_data.assistance_type, category=category)
        print(data)
        if 'data[docs][]' in data:
            print('add doc')
            list_docs = list(map(int, data['data[docs][]']))
            self._edit_documents(request.session.session_key, list_docs, anon_personal_data, category)

    def _edit_documents(self, session_key, list_docs, anon_personal_data, category):
        user_docs = UserDocument.objects.filter(session_key=session_key, assistance_type=anon_personal_data.assistance_type)
        print(user_docs)
        for user_doc in user_docs:
            if user_doc.id not in list_docs:
                user_doc.delete()
        for doc_id in list_docs:
            doc = Document.objects.get(id=doc_id)
            UserDocument.objects.get_or_create(session_key=session_key, document=doc, assistance_type=anon_personal_data.assistance_type)

    def post(self, request: HttpRequest):
        decoded_data = urllib.parse.parse_qs(request.body.decode('utf-8'))
        data = json.loads(json.dumps(decoded_data))
        if request.path.endswith('add_category/'):
            self._add_category(request, data)
        elif request.path.endswith('edit_documents/'):
            print(data, 'docs edit')
            list_docs = list(map(int, data['data[docs][]']))
            id_category = int(data['data[idCategory]'][0])
            self._edit_documents(request.session.session_key, list_docs, AnonymousPersonalData.objects.get(session_key=request.session.session_key), CategoriesNeed.objects.get(id=id_category))
        return HttpResponse(status=200)

    def delete(self, request):
        decoded_data = urllib.parse.parse_qs(request.body.decode('utf-8'))
        data = json.loads(json.dumps(decoded_data))
        id_category = int(data['data[idCategory]'][0])
        category=CategoriesNeed.objects.get(id=id_category)
        anon_personal_data = AnonymousPersonalData.objects.get(session_key=request.session.session_key)
        UserCategories.objects.filter(session_key=request.session.session_key, assistance_type=anon_personal_data.assistance_type, category=category).delete()
        print(data)
        if 'data[docs][]' in data:
            list_docs = list(map(int, data['data[docs][]']))
            self._edit_documents(request.session.session_key, list_docs, anon_personal_data, category)
        else:
            UserDocument.objects.filter(session_key=request.session.session_key, assistance_type=anon_personal_data.assistance_type).delete()
        return HttpResponse(status=200)

    def _export_docx(self, request: HttpRequest, type):
        selected_categories = UserCategories.objects.filter(session_key=request.session.session_key)
        print(selected_categories)
        # selected_categories = # list(set(cache_data['values']))
        # application_documents = list(set(cache_data['app_documents']))
        written_categories = []
        for user_category in selected_categories:
            writing = CategoriesDocuments.objects.filter(category=user_category.category).first().writing_men
            written_categories.append(writing)
        print(written_categories)
        # for category_id in selected_categories:
        #     writing = CategoriesDocuments.objects.filter(
        #         category=CategoriesNeed.objects.get(id=category_id)).first().writing_men
        #     writing_categories.append(writing)
        user_docs = UserDocument.objects.filter(session_key=request.session.session_key, assistance_type=type)
        written_docs = []
        for user_doc in user_docs:
            written_docs.append(user_doc.document.writing_document)
        # for doc_id in application_documents:
        #     writing_docs.append(Document.objects.get(id=doc_id).writing_document)
        # type = AssistanceTypes.objects.get(id=cache_data['assistance_id'])
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = 'inline; filename="exported_document.docx"'
        print(AnonymousPersonalData.objects.get(session_key=request.session.session_key).personal_data.name)
        print('EXPORT')
        print(request.user)
        # context = cache_data['context']
        # gen = Generator(context=context, assistance_type=type)
        # gen.set_data()
        # gen.set_categories(writing_categories)
        # gen.set_documents(writing_docs)
        # gen.fill_template()
        # gen.save(response)
        return response

    def _export_pdf(self, cache_data):
        selected_categories = list(set(cache_data['values']))
        application_documents = list(set(cache_data['app_documents']))
        writing_categories = []
        for category_id in selected_categories:
            writing = CategoriesDocuments.objects.filter(
                category=CategoriesNeed.objects.get(id=category_id)).first().writing_men
            writing_categories.append(writing)
        writing_docs = []
        for doc_id in application_documents:
            writing_docs.append(Document.objects.get(id=doc_id).writing_document)
        type = AssistanceTypes.objects.get(id=cache_data['assistance_id'])

        context = cache_data['context']
        gen = Generator(context=context, assistance_type=type)
        gen.set_data()
        gen.set_categories(writing_categories)
        gen.set_documents(writing_docs)
        gen.fill_template()
        response = gen.save_pdf()
        return response


def university_aid_view(request, id=None):
    if id is None:
        return redirect('source')
    # cache_data = {'assistance_id': id, }

    form = UniversityForm()
    if request.user.is_authenticated:
        personal_data = request.user.personal_data
        try:
            personal_data_form = PersonalData.objects.get(id=personal_data.id)
        except:
            print("такого пользователя нет")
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
        if request.user.is_authenticated:
            instance = PersonalData.objects.get(id=request.user.personal_data_id)
            form = UniversityForm(data=request.POST, instance=instance)
        else:
            form = UniversityForm(data=request.POST)
        if form.is_valid():
            print('-----------------------------')
            AnonymousPersonalData.objects.filter(session_key=request.session.session_key).delete()
            print(form.instance)
            AnonymousPersonalData.objects.create(
                session_key = request.session.session_key,
                personal_data = form.save(),
                assistance_type = AssistanceTypes.objects.get(id=id),
                type_form = AnonymousPersonalData.Select.UNIVER
            )

            
            # context = form.cleaned_data
            # context['type_form'] = 'university'
            # cache_data['context'] = context
            # cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)
            # if request.user.is_authenticated:
            #     print(context)
            #     form.save()
            # print(context)
            return redirect('generator')
    return render(request, 'web/university_aid_form.html', {'form': form})


def union_grant_view(request, id=None):
    if id is None:
        return redirect('source')
    cache_data = {'assistance_id': id, }
    
    if request.user.is_authenticated:
        personal_data = request.user.personal_data
        initial_data = {
            "group_number": personal_data.group_number,
            "cours": personal_data.cours,
            "surname": personal_data.surname,
            "name": personal_data.name,
            "middle_name": personal_data.middle_name,
            #   "study_type": personal_data.study_type,
            #   "address": personal_data.address,
            #   "passport_serial": personal_data.passport_serial,
            #   "passport_number": personal_data.passport_number,
            #   "issue_by_whom": personal_data.issue_by_whom,
            #   "issue_date": personal_data.issue_date,
            #   "inn": personal_data.inn,
            #   "birth_date": personal_data.birth_date,
            #   "contact_number": personal_data.contact_number,
        }
        form = UnionGrantApplicationForm(initial=initial_data)
    else:
        form = UnionGrantApplicationForm()

    if request.method == "POST":
        form = UnionGrantApplicationForm(data=request.POST)
        if form.is_valid():
            context = form.cleaned_data
            context['type_form'] = 'grant'
            cache_data['context'] = context
            cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)
            if request.user.is_authenticated:
                print(context)
                form.save()
            print(context)
            return redirect('generator')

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
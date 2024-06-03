import json
import urllib.parse
from django.views import View
from django.http import HttpRequest
from django.http import HttpResponse
from django.core.serializers import serialize
from django.utils.decorators import method_decorator
from django.shortcuts import render, redirect

from web.decorators import authorize_redirect

from web.models import (
    CategoriesNeed,
    AssistanceTypes,
    UserCategories,
    AssistanceDocuments,
    CategoriesDocuments,
    UserDocument,
    Document,
)

from services.generator import Generator


@method_decorator(authorize_redirect, name="dispatch")
class GeneratorView(View):
    template_name = "generator_vue.html"

    def get(self, request: HttpRequest, id=None):
        self.user = request.user
        self.type = AssistanceTypes.objects.get(id=id)
        self.personal_data = request.user.personal_data_for_form
        if (self.personal_data.passport_serial is None and self.personal_data.passport_nuumber is None):
            self.personal_data = request.user.personal_data
            
        self.selected_categories = [item.category for item in UserCategories.objects.filter(
            user=self.user, assistance_type=self.type
        ).select_related('category')]

        
        if "export" in request.GET:
            format_file = request.GET.get("export").lower()
            return self._export(format_file)

        return render(
            request=request,
            template_name=f"web/{self.template_name}",
            context=self.get_context_data(),
        )

    def _add_category(self, request, data):
        type = AssistanceTypes.objects.get(id=int(data["idType"]))
        UserCategories.objects.get_or_create(
            user=request.user,
            assistance_type=type,
            category=CategoriesNeed.objects.get(id=int(data["idCategory"])),
        )

        for id_doc in data["docs"]:
            UserDocument.objects.get_or_create(
                user=request.user,
                assistance_type=type,
                document=Document.objects.get(id=int(id_doc))
            )

    def _edit_documents(self, request, data):
        type = AssistanceTypes.objects.get(id=int(data["idType"]))
        UserDocument.objects.filter(user=request.user, assistance_type=type).delete()
        for id_doc in data['docs']:
            UserDocument.objects.get_or_create(
                user=request.user,
                assistance_type=type,
                document=Document.objects.get(id=id_doc)
            )

    def post(self, request: HttpRequest):
        decoded_data = urllib.parse.parse_qs(request.body.decode("utf-8"))
        data = json.loads(json.loads(json.dumps(decoded_data))['data'][0])        
        if request.path.endswith("add_category/"):
            self._add_category(request, data)
        elif request.path.endswith("edit_documents/"):
            self._edit_documents(request, data)
        return HttpResponse(status=200)

    def delete(self, request: HttpRequest):
        decoded_data = urllib.parse.parse_qs(request.body.decode("utf-8"))
        data = json.loads(json.loads(json.dumps(decoded_data))['data'][0])
        type = AssistanceTypes.objects.get(id=data["idType"])
        UserCategories.objects.get(
            user=request.user,
            assistance_type=type,
            category=CategoriesNeed.objects.get(id=data["idCategory"]),
        ).delete()
        UserDocument.objects.filter(user=request.user, assistance_type=type).delete()
        for id_doc in data['docs']:
            UserDocument.objects.get_or_create(
                user=request.user,
                assistance_type=type,
                document=Document.objects.get(id=id_doc)
            )
        return HttpResponse(status=200)

    def _export(self, export_type):
        written_categories = [
            CategoriesNeed.objects.get(id=item.id).written for item in self.selected_categories
        ]
        written_docs = [
            item.document.written_document for item in UserDocument.objects.filter(user=self.user, assistance_type=self.type)
        ]
        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        ) if export_type == "docx" else HttpResponse(
            content_type="application/pdf"
        )
        response["Content-Disposition"] = f'inline; filename="exported_document.{export_type}"'
        type_form = "university" if self.type.identifier is not None else "grant"
        gen = Generator(assistance_type=self.type, type_form=type_form)
        gen.set_data(personal_data=self.personal_data)
        gen.set_categories(written_categories)
        gen.set_documents(written_docs)
        gen.fill_template()
        gen.save(response, export_type)
        return response
    
    def get_context_data(self):                
        UserDocument.objects.filter(user=self.user, assistance_type=self.type).delete()
        
        add_documents = [
            item.document for user_category in UserCategories.objects.filter(user=self.user, assistance_type=self.type).select_related("category")
            for item in CategoriesDocuments.objects.filter(category=user_category.category).select_related("document") if not item.document.is_choice
        ]
        for doc in add_documents:
            UserDocument.objects.get_or_create(user=self.user, assistance_type=self.type, document=doc)
        
        category_role = (
            CategoriesNeed.Select.SE
            if self.type.identifier is not None
            else CategoriesNeed.Select.UM
        )

        assistance_documents = AssistanceDocuments.objects.filter(assistance_type=self.type).select_related('document')
        documents_not_choice = [
            item.document for item in assistance_documents 
            if not item.document.is_choice
        ]
        documents_choice = [
            item.document for item in assistance_documents 
            if item.document.is_choice
        ]
        return {
            "id_type": self.type.id,
            "categories_json": serialize(
                "json", CategoriesNeed.objects.filter(role=category_role)
            ),
            "required_documents": serialize("json", documents_not_choice),
            "all_documents": serialize("json", Document.objects.all()),
            "all_categories_documents": serialize("json", CategoriesDocuments.objects.all()),
            "select_documents_type": serialize("json", documents_choice),
            "saving_categories": serialize("json", self.selected_categories),
        }
        
                # application_documents = [
        #     item.document for item in assistance_documents 
        #     if not item.document.is_choice
        # ]
        # group_docs_assistance_types = [
        #     item.document for item in assistance_documents 
        #     if item.document.is_choice
        # ]
        
                # categories_documents = [
        #     item for category in selected_categories 
        #     for item in CategoriesDocuments.objects.filter(category=category)
        # ]
        # required_documents = [
        #     item for item in categories_documents 
        #     if not item.document.is_choice
        # ]
        # groups = [
        #     [
        #         item for item in CategoriesDocuments.objects.filter(category=category) 
        #         if item.document.is_choice
        #     ] 
        #     for category in selected_categories
        # ]
        
        # for doc in AssistanceDocuments.objects.filter(assistance_type=type):
        #     if doc.document not in application_documents:
        #         if doc.document.is_choice:
        #             group_docs_assistance_types.append(doc.document)
        #         else:
        #             application_documents.append(doc.document)
            # if "app_documents" in self.cache_data:
            #     if doc.document.id not in self.cache_data["app_documents"]:
            #         if not doc.document.is_choice:
            #             self.cache_data["app_documents"].append(doc.document.id)
            # else:
            #     self.cache_data["app_documents"] = [
            #         doc.document.id,
            #     ]
        # return None

    # def get_context_data_2(self):
    #     # type = AssistanceTypes.objects.get()
    #     selected_categories = []
    #     user_categories = UserCategories.objects.filter(
    #         user=self.request.user, assistance_type=self.type
    #     )
    #     for item in user_categories:
    #         if item.category is not None:
    #             selected_categories.append(item.category)
    #             if "app_documents" not in self.cache_data:
    #                 self.cache_data["app_documents"] = []
    #                 for cat_doc in CategoriesDocuments.objects.filter(
    #                     category=item.category
    #                 ):
    #                     if not cat_doc.document.is_choice:
    #                         self.cache_data["app_documents"].append(cat_doc.document.id)

    #     if "values" not in self.cache_data:
    #         values = []
    #         for category in selected_categories:
    #             values.append(category.id)
    #         self.cache_data["values"] = values

    #     application_documents = []
    #     group_docs_assistance_types = []
    #     for doc in AssistanceDocuments.objects.filter(assistance_type=type):
    #         if doc.document not in application_documents:
    #             if doc.document.is_choice:
    #                 group_docs_assistance_types.append(doc.document)
    #             else:
    #                 application_documents.append(doc.document)
    #         if "app_documents" in self.cache_data:
    #             if doc.document.id not in self.cache_data["app_documents"]:
    #                 if not doc.document.is_choice:
    #                     self.cache_data["app_documents"].append(doc.document.id)
    #         else:
    #             self.cache_data["app_documents"] = [
    #                 doc.document.id,
    #             ]

    #     docs_cats = []
    #     groups = []
    #     for category in selected_categories:
    #         group = []
    #         for cat_doc in CategoriesDocuments.objects.filter(category=category):
    #             if cat_doc.document.is_choice:
    #                 group.append(cat_doc)
    #             else:
    #                 docs_cats.append(cat_doc)
    #         groups.append(group)
    #     cache.set(
    #         f"data_{self.request.session.session_key}", self.cache_data, timeout=600
    #     )

    #     category_role = (
    #         CategoriesNeed.Select.SE
    #         if self.cache_data["context"]["type_form"] == "university"
    #         else CategoriesNeed.Select.UM
    #     )
    #     # docs_assistance_type = serialize(
    #     #     "json", AssistanceDocuments.objects.filter(assistance_type=type)
    #     # )

    #     all_documents_json = serialize("json", Document.objects.all())
    #     all_categories_documents_json = serialize(
    #         "json", CategoriesDocuments.objects.all()
    #     )

    #     documents_not_choice, documents_choice = [], []
    #     for entity in AssistanceDocuments.objects.filter(assistance_type=type):
    #         if entity.document.is_choice:
    #             documents_choice.append(entity.document)
    #         else:
    #             documents_not_choice.append(entity.document)

    #     docs_assistance_type_not_choice = serialize("json", documents_not_choice)
    #     docs_assistance_type_choice = serialize("json", documents_choice)

    #     # documents_not_choice, documents_choice = zip(*[(entity.document, entity.document.is_choice) for entity in AssistanceDocuments.objects.filter(assistance_type=type)])
    #     # print(documents_not_choice)
    #     # print(documents_choice)
    #     # print(requiredDocuments)

    #     return {
    #         "categories_json": serialize(
    #             "json", CategoriesNeed.objects.filter(role=category_role)
    #         ),
    #         "required_documents": docs_assistance_type_not_choice,
    #         "all_documents": all_documents_json,
    #         "all_categories_documents": all_categories_documents_json,
    #         "select_documents_type": docs_assistance_type_choice,
    #         "groups_documents_categories": groups,
    #         "saving_categories": serialize("json", selected_categories),
    #     }

        # для версии без vue
        # return {
        #     "assistance_type": type,
        #     "categories": CategoriesNeed.objects.filter(role=category_role),
        #     "selected_categories": selected_categories,
        #     "dop_documents": application_documents,
        #     "docs_assistance_types_is_exist": len(group_docs_assistance_types) > 0,
        #     "docs_assistance_types": group_docs_assistance_types,
        #     "docs_cats": docs_cats,
        #     "groups": groups,
        #     "all_documents": all_documents_json,
        #     "all_categories_documents": all_categories_documents_json,
        #     "docs_assistance_type": docs_assistance_type,
        # }

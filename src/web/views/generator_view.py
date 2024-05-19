import json
import urllib.parse
from django.core.cache import cache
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
    Document,
)

from services.generator import Generator


@method_decorator(authorize_redirect, name="dispatch")
class GeneratorView(View):
    template_name = "generator_vue.html"
    # template_name = "generator_test_vue.html"

    def get(self, request: HttpRequest):
        self.request = request
        self.cache_data = cache.get(f"data_{request.session.session_key}")

        print(request.GET, "-----------------GET DOCSX")
        if "export" in request.GET:
            format_file = request.GET.get("export")
            print(request.GET, "-----------EXPORT")
            if format_file == "DOCX":
                print(request.GET)
                return self._export_docx(self.cache_data)
            elif format_file == "PDF":
                print(request.GET)
                return self._export_pdf(self.cache_data)

        return render(
            request=request,
            template_name=f"web/{self.template_name}",
            context=self.get_context_data(),
        )

    def _add_category(self, request, cache_data, data):
        print(data)
        id_category = int(data["data[idCategory]"][0])
        if "values" not in cache_data:
            cache_data["values"] = [
                id_category,
            ]
        else:
            cache_data["values"].append(id_category)
        cache.set(f"data_{request.session.session_key}", cache_data, timeout=600)

        type = AssistanceTypes.objects.get(id=cache_data["assistance_id"])
        UserCategories.objects.get_or_create(
            user=request.user,
            assistance_type=type,
            category=CategoriesNeed.objects.get(id=id_category),
        )

        if "data[docs][]" in data:
            cache_data["app_documents"] = list(map(int, data["data[docs][]"]))
        return cache_data

    def _edit_documents(self, name_key, cache_data, data):
        if name_key not in data:
            docs = []
        else:
            docs = list(map(int, data[name_key]))
        cache_data["app_documents"] = docs
        return cache_data

    def post(self, request: HttpRequest):
        decoded_data = urllib.parse.parse_qs(request.body.decode("utf-8"))
        data = json.loads(json.dumps(decoded_data))
        print(data)
        cache_data = cache.get(f"data_{request.session.session_key}")
        if cache_data is None:
            return redirect("source")
        if request.path.endswith("add_category/"):
            cache_data = self._add_category(request, cache_data, data)
        elif request.path.endswith("edit_documents/"):
            cache_data = self._edit_documents("data[]", cache_data, data)

        cache.set(f"data_{request.session.session_key}", cache_data, timeout=600)
        return HttpResponse(status=200)

    def delete(self, request):
        decoded_data = urllib.parse.parse_qs(request.body.decode("utf-8"))
        data = json.loads(json.dumps(decoded_data))
        cache_data = cache.get(f"data_{request.session.session_key}")
        if cache_data is None:
            return redirect("source")
        id_category = int(data["data[idCategory]"][0])
        if "values" in cache_data and len(cache_data["values"]) > 0:
            cache_data["values"].remove(id_category)

        type = AssistanceTypes.objects.get(id=cache_data["assistance_id"])
        UserCategories.objects.get(
            user=request.user,
            assistance_type=type,
            category=CategoriesNeed.objects.get(id=id_category),
        ).delete()

        if "data[docs][]" in data:
            cache_data = self._edit_documents("data[docs][]", cache_data, data)
        cache.set(f"data_{request.session.session_key}", cache_data, timeout=600)
        return HttpResponse(status=200)

    def _export_docx(self, cache_data):
        selected_categories = list(set(cache_data["values"]))
        if "app_documents" in cache_data:
            application_documents = list(set(cache_data["app_documents"]))
        else:
            application_documents = []
        written_categories = []
        for category_id in selected_categories:
            written_categories.append(
                CategoriesNeed.objects.get(id=category_id).written
            )
        written_docs = []
        for doc_id in application_documents:
            written_docs.append(Document.objects.get(id=doc_id).written_document)
        type = AssistanceTypes.objects.get(id=cache_data["assistance_id"])
        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
        response["Content-Disposition"] = 'inline; filename="exported_document.docx"'
        context = cache_data["context"]
        gen = Generator(assistance_type=type, type_form=context.get("type_form"))
        gen.set_data(context_personal_data=context)
        gen.set_categories(written_categories)
        gen.set_documents(written_docs)
        gen.fill_template()
        gen.save(response, "docx")
        return response

    def _export_pdf(self, cache_data):
        selected_categories = list(set(cache_data["values"]))
        application_documents = list(set(cache_data["app_documents"]))
        print(application_documents)
        written_categories = []
        for category_id in selected_categories:
            written_categories.append(
                CategoriesNeed.objects.get(id=category_id).written
            )
        written_docs = []
        for doc_id in application_documents:
            written_docs.append(Document.objects.get(id=doc_id).written_document)
        type = AssistanceTypes.objects.get(id=cache_data["assistance_id"])
        response = HttpResponse(content_type="application/pdf")
        response["Content-Disposition"] = 'inline; filename="exported_document.pdf"'
        context = cache_data["context"]
        gen = Generator(assistance_type=type, type_form=context.get("type_form"))
        gen.set_data(context_personal_data=context)
        gen.set_categories(written_categories)
        gen.set_documents(written_docs)
        gen.fill_template()
        gen.save(response, "pdf")
        return response

    def get_context_data(self):
        type = AssistanceTypes.objects.get(id=self.cache_data["assistance_id"])
        selected_categories = []
        user_categories = UserCategories.objects.filter(
            user=self.request.user, assistance_type=type
        )
        for item in user_categories:
            if item.category is not None:
                selected_categories.append(item.category)
                if "app_documents" not in self.cache_data:
                    self.cache_data["app_documents"] = []
                    for cat_doc in CategoriesDocuments.objects.filter(
                        category=item.category
                    ):
                        if not cat_doc.document.is_choice:
                            self.cache_data["app_documents"].append(cat_doc.document.id)

        if "values" not in self.cache_data:
            values = []
            for category in selected_categories:
                values.append(category.id)
            self.cache_data["values"] = values

        application_documents = []
        group_docs_assistance_types = []
        for doc in AssistanceDocuments.objects.filter(assistance_type=type):
            if doc.document not in application_documents:
                if doc.document.is_choice:
                    group_docs_assistance_types.append(doc.document)
                else:
                    application_documents.append(doc.document)
            if "app_documents" in self.cache_data:
                if doc.document.id not in self.cache_data["app_documents"]:
                    if not doc.document.is_choice:
                        self.cache_data["app_documents"].append(doc.document.id)
            else:
                self.cache_data["app_documents"] = [
                    doc.document.id,
                ]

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
        cache.set(
            f"data_{self.request.session.session_key}", self.cache_data, timeout=600
        )

        category_role = (
            CategoriesNeed.Select.SE
            if self.cache_data["context"]["type_form"] == "university"
            else CategoriesNeed.Select.UM
        )
        docs_assistance_type = serialize(
            "json", AssistanceDocuments.objects.filter(assistance_type=type)
        )

        all_documents_json = serialize("json", Document.objects.all())
        all_categories_documents_json = serialize(
            "json", CategoriesDocuments.objects.all()
        )

        documents_not_choice, documents_choice = [], []
        for entity in AssistanceDocuments.objects.filter(assistance_type=type):
            if entity.document.is_choice:
                documents_choice.append(entity.document)
            else:
                documents_not_choice.append(entity.document)

        docs_assistance_type_not_choice = serialize("json", documents_not_choice)
        docs_assistance_type_choice = serialize("json", documents_choice)

        # documents_not_choice, documents_choice = zip(*[(entity.document, entity.document.is_choice) for entity in AssistanceDocuments.objects.filter(assistance_type=type)])
        # print(documents_not_choice)
        # print(documents_choice)
        # print(requiredDocuments)

        return {
            "categories_json": serialize(
                "json", CategoriesNeed.objects.filter(role=category_role)
            ),
            "required_documents": docs_assistance_type_not_choice,
            "all_documents": all_documents_json,
            "all_categories_documents": all_categories_documents_json,
            "select_documents_type": docs_assistance_type_choice,
            "groups_documents_categories": groups,
            "saving_categories": serialize("json", selected_categories),
        }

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
        #     "docs_assistance_type": docs_assistance_type
        # }

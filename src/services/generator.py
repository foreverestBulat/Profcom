from django.http import HttpResponse

from docx2pdf import convert
from docxtpl import DocxTemplate
# import aspose
import subprocess

import platform
import os
import tempfile

from web.models import AssistanceTypes, PersonalData


class Generator:
    def __init__(self, assistance_type: AssistanceTypes, type_form):
        self.type_form = type_form
        self.assistance_type = assistance_type
        if type_form == "university":
            self.doc = DocxTemplate(
                f"{os.path.dirname(os.path.abspath(__file__))}/template_docx/university/newTemplate_2.2.docx"
            )
        else:
            if assistance_type.name == "Материальная помощь":
                self.doc = DocxTemplate(
                    f"src/services/template_docx/profburo/template_prof_1.docx"
                )
            elif assistance_type.name == "Электронный кошелёк (общественный транспорт)":
                self.doc = DocxTemplate(
                    f"src/services/template_docx/profburo/template_prof_2.docx"
                )
            else:
                self.doc = DocxTemplate(
                    f"src/services/template_docx/profburo/template_prof_3.docx"
                )

    def set_data(self, personal_data: PersonalData):
        name = personal_data.name
        surname = personal_data.surname
        middle_name = personal_data.middle_name
        self.data = {
            "name": name,
            "middle_name": middle_name,
            "surname": surname,
            "full_name": f"{surname} {name} {middle_name}",
            "group": personal_data.group_number,
            "number_mat": self.assistance_type.identifier,
            "course": personal_data.cours,
            "passport_serial": personal_data.passport_serial,
            "passport_number": personal_data.passport_number,
            "issue_date": personal_data.issue_date.strftime("%d.%m.%Y"),
            "issue_by_whom": personal_data.issue_by_whom,
            "snils": personal_data.snils,
            "inn": personal_data.inn,
            "address": personal_data.address,
            "birth_date": personal_data.birth_date.strftime("%d.%m.%Y"),
            "disability": "",
            "state_provision": "",
            "contact_number": self._get_formatted_contact_number(
                personal_data.contact_number
            ),
            "categories": "",
            "documents": "",
            "disability_and_state_provision": "",
            "study_type": personal_data.study_type,
        }
        disability_and_state_provision = ""

        if self.data["study_type"] == "budget":
            self.data["study_type"] = "бюджет"
        elif self.data["study_type"] == "contract":
            self.data["study_type"] = "контракт"

        if personal_data.disability == "1":
            details = personal_data.details_disability
            self.data["disability"] = f"Инвалидность 1 группы\nОсобые условия: {details}"
            disability_and_state_provision += self.data["disability"] + "\n"
        elif personal_data.disability == "2":
            details = personal_data.details_disability
            self.data["disability"] = f"Инвалидность 2 группы\nОсобые условия: {details}"
            disability_and_state_provision += self.data["disability"]

        if (
            personal_data.state_provision != None
            and personal_data.state_provision != "нет"
        ):
            state_provision = personal_data.state_provision
            self.data[
                "state_provision"
            ] = f"Полное государственное обеспечение: {state_provision}"
            disability_and_state_provision += self.data["state_provision"] + "\n"

        self.data["disability_and_state_provision"] = disability_and_state_provision

    def set_data_2(self, context_personal_data: dict):
        name = context_personal_data.get("name")
        surname = context_personal_data.get("surname")
        middle_name = context_personal_data.get("middle_name")
        self.data = {
            "name": name,
            "middle_name": middle_name,
            "surname": surname,
            "full_name": f"{surname} {name} {middle_name}",
            "group": context_personal_data.get("group_number"),
            "number_mat": self.assistance_type.identifier,
            "course": context_personal_data.get("cours"),
            "passport_serial": context_personal_data.get("passport_serial"),
            "passport_number": context_personal_data.get("passport_number"),
            "issue_date": context_personal_data.get("issue_date").strftime("%d.%m.%Y"),
            "issue_by_whom": context_personal_data.get("issue_by_whom"),
            "snils": context_personal_data.get("snils"),
            "inn": context_personal_data.get("inn"),
            "address": context_personal_data.get("address"),
            "birth_date": context_personal_data.get("birth_date").strftime("%d.%m.%Y"),
            "disability": "",
            "state_provision": "",
            "contact_number": self._get_formatted_contact_number(
                context_personal_data.get("contact_number")
            ),
            "categories": "",
            "documents": "",
            "disability_and_state_provision": "",
            "study_type": context_personal_data.get("study_type"),
        }
        disability_and_state_provision = ""

        if self.data["study_type"] == "budget":
            self.data["study_type"] = "бюджет"
        elif self.data["study_type"] == "contract":
            self.data["study_type"] = "контракт"

        if context_personal_data.get("disability") == "1":
            details = context_personal_data.get("details_disability")
            self.data[
                "disability"
            ] = f"Инвалидность 1 группы\nОсобые условия: {details}"
            disability_and_state_provision += self.data["disability"] + "\n"
        elif context_personal_data.get("disability") == "2":
            details = context_personal_data.get("details_disability")
            self.data[
                "disability"
            ] = f"Инвалидность 2 группы\nОсобые условия: {details}"
            disability_and_state_provision += self.data["disability"]

        if (
            context_personal_data.get("state_provision") != None
            and context_personal_data.get("state_provision") != "нет"
        ):
            state_provision = context_personal_data.get("state_provision")
            self.data[
                "state_provision"
            ] = f"Полное государственное обеспечение: {state_provision}"
            disability_and_state_provision += self.data["state_provision"] + "\n"

        self.data["disability_and_state_provision"] = disability_and_state_provision

    def set_categories(self, categories):
        str_categories = ""
        for category in categories:
            str_categories += category
            if category != categories[len(categories) - 1]:
                str_categories += ", "
        self.data["categories"] = str_categories

    def set_documents(self, documents):
        str_documents = ""
        for doc in documents:
            str_documents += doc
            if doc != documents[len(documents) - 1]:
                str_documents += ", "
        self.data["documents"] = str_documents

    def fill_template(self):
        self.doc.render(self.data)

    def save(self, response: HttpResponse, format):
        if format == "docx":
            self.doc.save(response)
        else:
            temp_docx = tempfile.NamedTemporaryFile(suffix=".docx", delete=False)#TemporaryFile(suffix=".docx", delete=False)
            temp_pdf = tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)
            temp_pdf.close()
            temp_docx.close()
            self.doc.save(temp_docx.name)
            if platform.system() == "Windows":
                from pythoncom import CoInitialize
                CoInitialize()
            convert(temp_docx.name, temp_pdf.name)
            with open(temp_pdf.name, "rb") as pdf_file:
                pdf_data = pdf_file.read()
            response.write(pdf_data)
            os.remove(temp_pdf.name)
            os.remove(temp_docx.name)

    def _get_formatted_contact_number(self, number: str):
        if number[0] == "+":
            return number
        if number[0] == "8":
            return number.replace("8", "+7", 1)
        if number[0] == "7":
            return number.replace("7", "+7", 1)
        return f"+7{number}"

    # def generate_pdf(self, doc_path, path):

    #     subprocess.call(['soffice',
    #              # '--headless',
    #              '--convert-to',
    #              'pdf',
    #              '--outdir',
    #              path,
    #              doc_path])
    #     return doc_path

    # fields_grant = [
    #     'surname', 'name', 'middle_name', 'study_type', 'address', 'course', 'address',
    #     'passport_number', 'passport_serial', 'issue_by_whom', 'issue_date', 'snils',
    #     'birth_date', 'contact_number', 'documents', 'dop_documents', 'names_categories'
    # ]

    # fields_university = [
    #     'number_mat', 'course', 'group', 'full_name', 'address', 'passport_number', 'passport_serial',
    #     'issue_by_whom', 'issue_date', 'snils', 'birth_date', 'contact_number',
    #     'documents', 'dop_documents', 'names_categories', 'inn', 'state_provision'
    # ]


#     fields_grant = [
#         'surname', 'name', 'middle_name', 'study_type', 'address', 'course', 'address',
#         'passport_number', 'passport_serial', 'issue_by_whom', 'issue_date', 'snils',
#         'birth_date', 'contact_number', 'documents', 'dop_documents', 'names_categories'
#     ]

#     fields_university = [
#         'number_mat', 'course', 'group', 'full_name', 'address', 'passport_number', 'passport_serial',
#         'issue_by_whom', 'issue_date', 'snils', 'birth_date', 'contact_number',
#         'documents', 'dop_documents', 'names_categories', 'inn', 'state_provision'
#     ]

import os
import subprocess
from subprocess import Popen

from docxtpl import DocxTemplate
from spire.doc import *
from spire.doc.common import *
import convertapi

from django.http import HttpResponse

from web.models import AssistanceTypes, PersonalData

from profcom.settings import CONVERTAPI_API_SECRET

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
                    f"{os.path.dirname(os.path.abspath(__file__))}/template_docx/profburo/template_prof_1.docx"
                )
            elif assistance_type.name == "Электронный кошелёк (общественный транспорт)":
                self.doc = DocxTemplate(
                    f"{os.path.dirname(os.path.abspath(__file__))}/template_docx/profburo/template_prof_2.docx"
                )
            else:
                self.doc = DocxTemplate(
                    f"{os.path.dirname(os.path.abspath(__file__))}/template_docx/profburo/template_prof_3.docx"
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
            "address_reg": personal_data.address_reg,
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
    
    def convertapi_convert_to_pdf(self, doc_path, path):
        convertapi.api_secret = CONVERTAPI_API_SECRET
        convertapi.convert('pdf', {
            'File': doc_path
        }, from_format = 'docx').save_files(path)
    
    def spire_office_convert_to_pdf(self, doc_path, path):
        document = Document()
        document.LoadFromFile(doc_path)
        parameter = ToPdfParameterList()
        parameter.DisableLink = True
        parameter.IsEmbeddedAllFonts = True
        document.SaveToFile(path, parameter)
        document.Close()
    
    def soffice_convert_to_pdf(self, doc_path, path):
        # print('SOFFICE ?')
        # SOFFICE = subprocess.check_output(['which', 'soffice']).decode().strip()
        # print(SOFFICE)
        subprocess.call(['/usr/bin/soffice',
                        '--headless',
                        '--convert-to',
                        'pdf',
                        '--outdir',
                        path,
                        doc_path])
        return doc_path
    
    def convert_to_pdf(self, input_docx, out_folder):
        p = Popen(['soffice', '--headless', '--convert-to', 'pdf', '--outdir',
                out_folder, input_docx])
        print(['soffice', '--convert-to', 'pdf', input_docx])
        p.communicate()
    
    def pdf_file_save(self):
        path = f'{os.path.dirname(os.path.abspath(__file__))}/template_docx/pdf/intermediate.pdf'
        readed = None
        with open(path, "rb") as pdf:
            readed = pdf.read()
        return readed
    
    def save(self, format):
        if format == "docx":
            response = HttpResponse(
                content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
            response["Content-Disposition"] = f'inline; filename="document.{format}"'            
            self.doc.save(response)
            return response
        else:
            doc_path = f'{os.path.dirname(os.path.abspath(__file__))}/template_docx/pdf/intermediate.docx'
            pdf_path = f'{os.path.dirname(os.path.abspath(__file__))}/template_docx/pdf/intermediate.pdf'
            self.doc.save(doc_path)
            self.convertapi_convert_to_pdf(doc_path, pdf_path)
            response = HttpResponse(
                self.pdf_file_save(),
                content_type="application/pdf"
            )
            return response

    def _get_formatted_contact_number(self, number: str):
        if number[0] == "+":
            return number
        if number[0] == "8":
            return number.replace("8", "+7", 1)
        if number[0] == "7":
            return number.replace("7", "+7", 1)
        return f"+7{number}"
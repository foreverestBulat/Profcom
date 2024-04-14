import tempfile
import docx
import os
from docxtpl import DocxTemplate
from docx2pdf import convert

from django.http import HttpResponse

from web.models import User, CategoriesNeed, AssistanceTypes


class Generator:
    fields_grant = [
        'surname', 'name', 'middle_name', 'study_type', 'address', 'course', 'address',
        'passport_number', 'passport_serial', 'issue_by_whom', 'issue_date', 'snils',
        'birth_date', 'contact_number', 'documents', 'dop_documents', 'names_categories'
    ]

    fields_university = [
        'number_mat', 'course', 'group', 'full_name', 'address', 'passport_number', 'passport_serial',
        'issue_by_whom', 'issue_date', 'snils', 'birth_date', 'contact_number',
        'documents', 'dop_documents', 'names_categories'
    ]

    # templates = {
    #     'university': 'template_2.2',
    #     'prof': 'template_prof'
    # }

    def __init__(self, context, assistance_type: AssistanceTypes):
        # budget - True, prof - False
        self.type_form = (context.get('type_form') == 'university') is True
        self.context = context
        self.assistance_type = assistance_type
        self.data = {}
        if self.type_form:
            self.doc = DocxTemplate(f'web/services/template_docx/university/newTemplate_2.2.docx')
        else:
            if assistance_type.name == 'Материальная помощь':
                self.doc = DocxTemplate(f'web/services/template_docx/profburo/template_prof_1.docx')
            elif assistance_type.name == 'Электронный кошелёк (общественный транспорт)':
                self.doc = DocxTemplate(f'web/services/template_docx/profburo/template_prof_2.docx')
            else:
                self.doc = DocxTemplate(f'web/services/template_docx/profburo/template_prof_3.docx')

    def set_data(self):
        if self.type_form:
            for field in Generator.fields_university:
                self.data[field] = self.context.get(field)
            self.data['course'] = self.context.get('cours')
            self.data['number_mat'] = self.assistance_type.identifier
        else:
            for field in Generator.fields_grant:
                self.data[field] = self.context.get(field)
            self.data['course'] = self.context.get('cours')

    def set_categories(self, categories):
        str_categories = f''
        for category in categories:
            str_categories += f'{category.name},'
        self.data['names_categories'] = str_categories

    def set_dop_documents(self, documents, categories):
        str_categories = f''
        for category in categories:
            str_categories += f'{category.documents},'
        str_documents = f'{str_categories}'
        for document in documents:
            str_documents += f'{document.document_name},'
        self.data['dop_documents'] = str_documents

    def fill_template(self):
        self.doc.render(self.data)

    def save(self, response: HttpResponse, format):
        if format == 'docx':
            self.doc.save(response)
        else:
            # doc = docx.Document('document.docs')
            # self.doc.save(doc)
            # doc.save('document.pdf')
            temp_docx = tempfile.TemporaryFile(suffix='.docx', delete=False)
            temp_pdf = tempfile.TemporaryFile(suffix='.pdf', delete=False)
            temp_pdf.close()
            temp_docx.close()
            self.doc.save(temp_docx.name)
            convert(temp_docx.name, temp_pdf.name)
            with open(temp_pdf.name, 'rb') as pdf_file:
                pdf_data = pdf_file.read()
            response.write(pdf_data)
            os.remove(temp_pdf.name)
            os.remove(temp_docx.name)
            # temp_pdf.seek(0)
            # response.write(temp_pdf.read())
            # temp_docx.delete()
            # temp_pdf.close()

    # def generate(self):
    #     Generator.set_context(self.data)
    #     self.doc.render(Generator.Context)

    # def save_get(self, response: HttpResponse):
    #     self.doc.save(response)

    # def __init__(self, user: User, template='default'):
    #     self.data = user
    #     self.doc = DocxTemplate(f'web/services/template_docx/{Generator.Docxs[template]}')
    #     pass

    # Docxs = {
    #     '2.2': 'template_2.2.docx',
    #     'default': 'template_2.2.docx'
    # }

    # month_names = {
    #     1 : 'января',
    #     2 : 'февраля',
    #     3 : 'марта',
    #     4 : 'апреля',x
    #     5 : 'мая',
    #     6 : 'июня',
    #     7 : 'июля',
    #     8 : 'августа',
    #     9 : 'сентября',
    #     10 : 'октября',
    #     11 : 'ноября',
    #     12 : 'декабря'
    # }

    # Context = {
    #     'name': '',
    #     'middle_name': '',
    #     'surname': '',
    #     'group_number': '',
    #     'cours': '',
    #     'passport_serial': '',
    #     'passport_number': '',
    #     'issue_date': '',
    #     'month_name': '',
    #     'date_day': '',
    #     'year': '',
    #     'issue_by_whom': '',
    #     'inn': '',
    #     'snils': '',
    #     'address': '',
    #     'number': '',
    #     'category_need_name': '',
    #     'type_financial_assistace': '',
    #     'category_need_documents': '',
    #     '': '',
    # }

    # def generate(self):
    #     Generator.set_context(self.data)
    #     self.doc.render(Generator.Context)

    # def save_get(self, response: HttpResponse):
    #     self.doc.save(response)

    # def set_context(user: User):
    #     Generator.Context['name'] = user.personal_data.name
    #     Generator.Context['middle_name'] = user.personal_data.middle_name
    #     Generator.Context['surname'] = user.personal_data.surname
    #     Generator.Context['group_number'] = user.personal_data.group_number
    #     Generator.Context['cours'] = user.personal_data.cours

    #     print(user.personal_data.passport_serial)

    #     Generator.Context['passport_serial'] = user.personal_data.passport_serial
    #     Generator.Context['passport_number'] = user.personal_data.passport_number
    #     Generator.Context['issue_date'] = user.personal_data.issue_date
    #     Generator.Context['month_name'] = Generator.month_names[user.personal_data.issue_date.month]
    #     Generator.Context['date_day'] = user.personal_data.issue_date.day
    #     Generator.Context['year'] = user.personal_data.issue_date.year
    #     Generator.Context['issue_by_whom'] = user.personal_data.issue_by_whom
    #     Generator.Context['inn'] = user.personal_data.inn
    #     Generator.Context['snils'] = user.personal_data.snils
    #     Generator.Context['address'] = user.personal_data.address
    #     Generator.Context['number'] = user.personal_data.contact_number
    #     # Generator.Context['category_need_name'] = ''
    #     # Generator.Context['type_financial_assistace'] = ''
    #     # Generator.Context['category_need_documents'] = ''
    #     # Generator.Context[''] = ''

    # def check_none_values(user: User):
    #     print('check')
    #     for key, value in user.__dict__.items():
    #         print(key)
    #         print(value)
    #     print('check')

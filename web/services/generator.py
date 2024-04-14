import os
from docx2pdf import convert
# from docx import Document
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import letter
from django.http import FileResponse

from docxtpl import DocxTemplate

from django.http import HttpResponse

from web.models import User, CategoriesNeed, AssistanceTypes, PersonalData


class Generator:
    
    fields_grant = [
        'surname', 'name', 'middle_name', 'study_type', 'address', 'course', 'address', 
        'passport_number', 'passport_serial', 'issue_by_whom', 'issue_date', 'snils', 
        'birth_date', 'contact_number', 'documents', 'dop_documents', 'names_categories'
    ]
    
    fields_university = [
        'number_mat', 'course', 'group', 'full_name', 'address', 'passport_number', 'passport_serial', 
        'issue_by_whom', 'issue_date', 'snils', 'birth_date', 'contact_number',
        'documents', 'dop_documents', 'names_categories', 'inn', 'state_provision'
    ]
    
    def __init__(self, assistance_type: AssistanceTypes, type_form):
        # budget - True, prof - False
        self.type_form = type_form
        # self.context = context
        self.assistance_type = assistance_type
        if self.type_form:
            self.doc = DocxTemplate(f'web/services/template_docx/university/newTemplate_2.2.docx')
        else:
            if assistance_type.name == 'Материальная помощь':
                self.doc = DocxTemplate(f'web/services/template_docx/profburo/template_prof_1.docx')
            elif assistance_type.name == 'Электронный кошелёк (общественный транспорт)':
                self.doc = DocxTemplate(f'web/services/template_docx/profburo/template_prof_2.docx')
            else:
                self.doc = DocxTemplate(f'web/services/template_docx/profburo/template_prof_3.docx')
                
    
    def set_data(self, personal_data: PersonalData):
        self.data = {
            'name': personal_data.name,
            'middle_name': personal_data.middle_name,
            'surname': personal_data.surname,
            'full_name': f'{personal_data.surname} {personal_data.name} {personal_data.middle_name}',
            'group': personal_data.group_number,
            'number_mat' : self.assistance_type.identifier,
            'course': personal_data.cours,
            'passport_serial': personal_data.passport_serial,
            'passport_number': personal_data.passport_number,
            'issue_date': personal_data.issue_date.strftime('%d.%m.%y'),
            'issue_by_whom': personal_data.issue_by_whom,
            'snils': personal_data.snils,
            'inn': personal_data.inn,
            'address': personal_data.address,
            'birth_date': personal_data.birth_date.strftime('%d.%m.%y'),
            'write_disability': '',
            'disability': '',
            'state_provision' : personal_data.state_provision,
            'contact_number': personal_data.contact_number,
            'categories': '',
            'documents': '',
            'study_type': personal_data.study_type,
        }
        
        if personal_data.disability == '0':
            return
        self.data['disability'] = f'Инвалидность {personal_data.disability}'
        # if self.type_form:
        #     for field in Generator.fields_university:
        #         self.data[field] = self.context.get(field)
        #     self.data['course'] = self.context.get('cours')
        #     self.data['number_mat'] = self.assistance_type.identifier
        # else:
        #     for field in Generator.fields_grant:
        #         self.data[field] = self.context.get(field)
        #     self.data['course'] = self.context.get('cours')
        # surname = self.context.get('surname')
        # name = self.context.get('name')
        # middle_name = self.context.get('middle_name')
        
        # self.data['full_name'] = f'{surname} {name} {middle_name}'
        # self.data['group'] = self.context.get('group_number')
        # if self.context.get('disability') == '2':
        #     self.data['disability'] = '2 группы'
        # elif self.context.get('disability') == '1':
        #     self.data['disability'] = '1 группы'
        # else:
        #     self.data['disability'] = 'нет'
        
        # self.data['birth_date'] = Generator.get_format_date(self.context.get('birth_date'))
        # self.data['issue_date'] = Generator.get_format_date(self.context.get('issue_date'))

    def set_categories(self, categories):
        str_categories = ''
        for category in categories:
            str_categories += f'{category}'
            if category != categories[len(categories) - 1]:
                str_categories += ', '
        self.data['categories'] = str_categories


    def set_documents(self, documents):    
        str_documents = 'копии '
        for doc in documents:
            str_documents += f'{doc}, '
            if doc != documents[len(documents) - 1]:
                str_documents += ', '
        self.data['documents'] = str_documents

    def fill_template(self):
        self.doc.render(self.data)

    
    def save(self, response: HttpResponse):
        self.doc.save(response)
    
    def save_pdf(self):
        # temp_docx = BytesIO()
        self.doc.save('input.docx')
        convert('input.docx', 'document.pdf')
        with open('document.pdf', 'rb') as file:
            response = FileResponse(file)
            response['Content-Type'] = 'application/pdf'
            response['Content-Disposition'] = 'attachment; filename="example.pdf"'
            # os.remove('input.docx')
            # os.remove('input.docx')
            return response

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
    #     4 : 'апреля',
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
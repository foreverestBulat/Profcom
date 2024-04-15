from django.http import FileResponse
from django.http import HttpResponse

from docx2pdf import convert
from docxtpl import DocxTemplate

from web.models import AssistanceTypes, PersonalData, AnonymousPersonalData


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
        self.type_form = type_form
        self.assistance_type = assistance_type
        if type_form == AnonymousPersonalData.Select.UNIVER:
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
            'issue_date': personal_data.issue_date.strftime('%d.%m.%Y'),
            'issue_by_whom': personal_data.issue_by_whom,
            'snils': personal_data.snils,
            'inn': personal_data.inn,
            'address': personal_data.address,
            'birth_date': personal_data.birth_date.strftime('%d.%m.%Y'),
            'disability': '',
            'state_provision' : '',
            'contact_number': Generator._get_formatted_contact_number(personal_data.contact_number),
            'categories': '',
            'documents': '',
            'study_type': personal_data.study_type,
        }
        
        if personal_data.disability == '0': return
        self.data['disability'] = f'Инвалидность {personal_data.disability}\nОсобые условия: {personal_data.details_disability}\n'
        if personal_data.state_provision == None: return
        self.data['state_provision'] = f'Полное государственное обеспечение: {personal_data.state_provision}'

    def set_categories(self, categories):
        str_categories = ''
        for category in categories:
            str_categories += category
            if category != categories[len(categories) - 1]:
                str_categories += ', '
        self.data['categories'] = str_categories

    def set_documents(self, documents):    
        str_documents = ''
        for doc in documents:
            str_documents += doc
            if doc != documents[len(documents) - 1]:
                str_documents += ', '
        self.data['documents'] = str_documents

    def fill_template(self):
        self.doc.render(self.data)
    
    def save(self, response: HttpResponse):
        self.doc.save(response)
    
    def save_pdf(self):
        self.doc.save('input.docx')
        convert('input.docx', 'document.pdf')
        with open('document.pdf', 'rb') as file:
            response = FileResponse(file)
            response['Content-Type'] = 'application/pdf'
            response['Content-Disposition'] = 'attachment; filename="example.pdf"'
            return response
        
    def _get_formatted_contact_number(number: str):
        if number[0] == '+': return number
        if number[0] == '8':
            number.replace('8', '+7')
            return number
        return number
from docxtpl import DocxTemplate

from django.http import HttpResponse

from web.models import User


class Generator:
    
    def __init__(self, user: User, template='default'):
        self.data = user
        self.doc = DocxTemplate(f'web/services/template_docx/{Generator.Docxs[template]}')
        pass
    
    Docxs = {
        '2.2': 'template_2.2.docx',
        'default': 'template_2.2.docx'
    }
    
    month_names = {
        1 : 'января',
        2 : 'февраля',
        3 : 'марта',
        4 : 'апреля',
        5 : 'мая',
        6 : 'июня',
        7 : 'июля',
        8 : 'августа',
        9 : 'сентября',
        10 : 'октября',
        11 : 'ноября',
        12 : 'декабря'
    }
    
    Context = {
        'name': '',
        'middle_name': '',
        'surname': '',
        'group_number': '',
        'cours': '',
        'passport_serial': '',
        'passport_number': '',
        'issue_date': '',
        'month_name': '',
        'date_day': '',
        'year': '',
        'issue_by_whom': '',
        'inn': '',
        'snils': '',
        'address': '',
        'number': '',
        'category_need_name': '',
        'type_financial_assistace': '',
        'category_need_documents': '',
        '': '',
    }


    def generate(self):
        Generator.set_context(self.data)
        self.doc.render(Generator.Context)
    
    def save_get(self, response: HttpResponse):
        self.doc.save(response)
        
    def set_context(user: User):
        Generator.Context['name'] = user.personal_data.name
        Generator.Context['middle_name'] = user.personal_data.middle_name
        Generator.Context['surname'] = user.personal_data.surname
        Generator.Context['group_number'] = user.personal_data.group_number
        Generator.Context['cours'] = user.personal_data.cours
        
        print(user.personal_data.passport_serial)
        
        
        
        Generator.Context['passport_serial'] = user.personal_data.passport_serial
        Generator.Context['passport_number'] = user.personal_data.passport_number
        Generator.Context['issue_date'] = user.personal_data.issue_date
        Generator.Context['month_name'] = Generator.month_names[user.personal_data.issue_date.month]
        Generator.Context['date_day'] = user.personal_data.issue_date.day
        Generator.Context['year'] = user.personal_data.issue_date.year
        Generator.Context['issue_by_whom'] = user.personal_data.issue_by_whom
        Generator.Context['inn'] = user.personal_data.inn
        Generator.Context['snils'] = user.personal_data.snils
        Generator.Context['address'] = user.personal_data.address
        Generator.Context['number'] = user.personal_data.contact_number
        # Generator.Context['category_need_name'] = ''
        # Generator.Context['type_financial_assistace'] = ''
        # Generator.Context['category_need_documents'] = ''
        # Generator.Context[''] = ''
        
    def check_none_values(user: User):
        print('check')
        for key, value in user.__dict__.items():
            print(key)
            print(value)
        print('check')
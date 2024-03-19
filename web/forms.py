from django import forms

from web.models import User, PersonalData
from django.forms import DateInput, TextInput, NumberInput, RadioSelect


class PersonalDataForm(forms.ModelForm):
    DISABILITY_GROUP_CHOICES = {
        'нет': 'Нет',
        '1': '1 группа',
        '2': '2 группа'
    }

    YES_NO_CHOICES = {
        'да': 'Да',
        'нет': 'Нет',
    }

    class Meta:
        model = PersonalData
        fields = ['name', 'middle_name', 'surname', 'cours', 'group_number', 'birth_date', 'address',
                  'passport_serial', 'passport_number', 'issue_date', 'issue_by_whom', 'snils',
                  'inn', 'disability', 'state_provision', 'contact_number', ]
        widgets = {
            'name': TextInput(attrs={'class': 'form-control form-label'}),
            'middle_name': TextInput(attrs={'class': 'form-control form-label'}),
            'surname': TextInput(attrs={'class': 'form-control form-label'}),
            'issue_by_whom': TextInput(attrs={'class': 'form-control form-label'}),
            'address': TextInput(attrs={'class': 'form-control form-label'}),
            'passport_number': NumberInput(attrs={'class': 'form-control form-label'}),
            'passport_serial': NumberInput(attrs={'class': 'form-control form-label'}),
            'cours': NumberInput(attrs={'class': 'form-control form-label'}),
            'group_number': TextInput(attrs={'class': 'form-control form-label'}),
            'snils': NumberInput(attrs={'class': 'form-control form-label'}),
            'contact_number': NumberInput(attrs={'class': 'form-control form-label'}),
            'inn': NumberInput(attrs={'class': 'form-control form-label'}),
            'birth_date': DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'issue_date': DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'state_provision': RadioSelect(
                attrs={'class': 'form-check form-label'},
                choices=[('да', 'Да'), ('нет', 'Нет')]),
            'disability': RadioSelect(
                attrs={'class': 'form-check form-label'},
                choices=[('0', 'Нет'), ('1', '1 группа'), ('2', '2 группа')])
        }

    def clean(self):
        cleaned_data = super().clean()
        if len(str(cleaned_data['passport_serial'])) > 4:
            self.add_error('passport_serial', 'Серия не может быть больше 4 цифр')
        else:
            self.add_error('passport_serial', 'Серия не может быть меньше 4 цифр')
        if len(str(cleaned_data['passport_number'])) > 4:
            self.add_error('passport_number', 'Номер не может быть больше 6 цифр')
        else:
            self.add_error('passport_number', 'Номер не может быть меньше 6 цифр')
        if len(str(cleaned_data['inn'])) > 4:
            self.add_error('inn', 'ИНН не может быть больше 12 цифр')
        else:
            self.add_error('inn', 'ИНН не может быть меньше 12 цифр')
        if len(str(cleaned_data['snils'])) > 4:
            self.add_error('snils', 'СНИЛС не может быть больше 12 цифр')
        else:
            self.add_error('snils', 'СНИЛС не может быть меньше 12 цифр')
        if cleaned_data['contact_number'][0] != '8':
            self.add_error('contact_number', 'Номер должен начинаться с 8')


class AuthForm(forms.Form):
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data['password'] != cleaned_data['password2']:
            self.add_error("password", "Пароли не совпадают")
        return cleaned_data

    class Meta:
        model = User
        fields = ("name", "last_name", "password")

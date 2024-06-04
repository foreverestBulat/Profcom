from django import forms

from web.models import User, PersonalData
from django.forms import DateInput, TextInput, NumberInput, RadioSelect


class UniversityForm(forms.ModelForm):
    class Meta:
        YES_NO_CHOICES = (("да", "Да"), ("нет", "Нет"))
        DISABILITY_GROUP_CHOICES = {"нет": "Нет", "1": "1 группа", "2": "2 группа"}
        model = PersonalData
        fields = [
            "name",
            "middle_name",
            "surname",
            "cours",
            "group_number",
            "birth_date",
            "address_reg",
            "passport_serial",
            "passport_number",
            "issue_date",
            "issue_by_whom",
            "snils",
            "inn",
            "disability",
            "state_provision",
            "contact_number",
            "details_disability",
        ]
        widgets = {
            "name": TextInput(attrs={"class": "form-control form-label"}),
            "middle_name": TextInput(
                attrs={
                    "class": "form-control form-label",
                    "placeholder": "необязательное поле",
                }
            ),
            "surname": TextInput(attrs={"class": "form-control form-label"}),
            "issue_by_whom": TextInput(attrs={"class": "form-control form-label"}),
            "address_reg": TextInput(
                attrs={
                    "class": "form-control form-label",
                    "placeholder": "Точно так же, как в паспорте",
                }
            ),
            "passport_number": NumberInput(attrs={"class": "form-control form-label"}),
            "passport_serial": NumberInput(attrs={"class": "form-control form-label"}),
            "cours": NumberInput(attrs={"class": "form-control form-label"}),
            "group_number": TextInput(attrs={"class": "form-control form-label"}),
            "snils": NumberInput(attrs={"class": "form-control form-label"}),
            "contact_number": NumberInput(attrs={"class": "form-control form-label"}),
            "inn": NumberInput(attrs={"class": "form-control form-label"}),
            "birth_date": DateInput(attrs={"type": "date", "class": "form-control"}),
            "issue_date": DateInput(attrs={"type": "date", "class": "form-control"}),
            "state_provision": RadioSelect(
                attrs={"class": "form-label"}, choices=[("да", "Да"), ("нет", "Нет")]
            ),
            "disability": forms.Select(
                attrs={"class": "form-check form-label form-select disability"},
                choices=[("0", "Нет"), ("1", "1 группы"), ("2", "2 группы")],
            ),
            "details_disability": TextInput(attrs={"class": "form-control form-label"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        if "passport_serial" in cleaned_data and len(str(cleaned_data["passport_serial"])) != 4:
            self.add_error("passport_serial", "Серия должна состоять из 4 цифр")
        if "passport_number" in cleaned_data and len(str(cleaned_data["passport_number"])) != 6:
            self.add_error("passport_number", "Номер должен состоять из 6 цифр")
        if len(str(cleaned_data["inn"])) != 12:
            self.add_error("inn", "ИНН должен состоять из  12 цифр")
        if len(str(cleaned_data["snils"])) != 11:
            self.add_error("snils", "СНИЛС должен состоять из 11 цифр")
        if cleaned_data["disability"] != "0":
            if (
                cleaned_data["details_disability"] == None
                or len(cleaned_data["details_disability"]) == 0
            ):
                self.add_error("details_disability", "Укажите подробности инвалидности")

        if (
            "contact_number" in cleaned_data
            and len(str(cleaned_data["contact_number"]).replace("+", "")) != 11
        ):
            self.add_error("contact_number", "Номер должен состоять из 11 цифр")

    def clean_contact_number(self):
        contact_number = self.cleaned_data.get("contact_number", "")
        stripped_number = contact_number.replace("+", "")

        if not (stripped_number.startswith("7") or stripped_number.startswith("8")):
            raise forms.ValidationError("Номер должен начинаться с 8 или +7")

        if len(stripped_number) != 11:
            raise forms.ValidationError("Номер должен состоять из 11 цифрasd")

        return contact_number


class AuthForm(forms.Form):
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data["password"] != cleaned_data["password2"]:
            self.add_error("password", "Пароли не совпадают")
        return cleaned_data

    class Meta:
        model = User
        fields = ("name", "last_name", "password")


class PersonalDataForm(forms.Form):
    cours = forms.ChoiceField(
        choices=[(1, "Курс 1"), (2, "Курс 2"), (3, "Курс 3"), (4, "Курс 4")],
        widget=forms.RadioSelect,
        label="Курс",
    )
    group_number = forms.CharField(
        widget=forms.TextInput(attrs={"list": "group", "class": " form-control"}),
        label="Группа",
    )
    surname = forms.CharField(
        max_length=100,
        label="Фамилия",
        widget=forms.TextInput(attrs={"class": "form-control form-label"}),
    )
    name = forms.CharField(
        max_length=100,
        label="Имя",
        widget=forms.TextInput(attrs={"class": "form-control form-label"}),
    )
    middle_name = forms.CharField(
        max_length=100,
        label="Отчество",
        widget=forms.TextInput(attrs={"class": "form-control form-label"}),
    )
    birth_date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        label="Дата рождения",
    )
    passport_serial = forms.IntegerField(
        label="Серия паспорта",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )
    passport_number = forms.IntegerField(
        label="Номер паспорта",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )
    issue_date = forms.DateField(
        label="Дата выдачи",
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
    )
    issue_by_whom = forms.CharField(
        label="Кем выдано",
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    inn = forms.IntegerField(
        label="ИНН",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )
    snils = forms.IntegerField(
        label="СНИЛС",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )
    disability = forms.CharField(
        max_length=100,
        required=False,
        label="Инвалидность",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    state_provision = forms.ChoiceField(
        choices=[("да", "Да"), ("нет", "Нет")],
        widget=forms.RadioSelect(attrs={"class": "form-check form-label"}),
        label="Государственное обеспечение",
    )

    contact_number = forms.CharField(
        max_length=512,
        label="Контактный номер телефона",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )

    def clean(self):
        cleaned_data = super().clean()
        if len(str(cleaned_data["passport_serial"])) > 4:
            self.add_error("passport_serial", "Серия не может быть больше 4 цифр")
        else:
            self.add_error("passport_serial", "Серия не может быть меньше 4 цифр")
        if len(str(cleaned_data["passport_number"])) > 4:
            self.add_error("passport_number", "Номер не может быть больше 6 цифр")
        else:
            self.add_error("passport_number", "Номер не может быть меньше 6 цифр")
        if len(str(cleaned_data["inn"])) > 4:
            self.add_error("inn", "ИНН не может быть больше 12 цифр")
        else:
            self.add_error("inn", "ИНН не может быть меньше 12 цифр")
        if len(str(cleaned_data["snils"])) > 4:
            self.add_error("snils", "СНИЛС не может быть больше 12 цифр")
        else:
            self.add_error("snils", "СНИЛС не может быть меньше 12 цифр")
        if cleaned_data["contact_number"][0] != "8":
            self.add_error("contact_number", "Номер должен начинаться с 8")


class UnionGrantApplicationForm(forms.ModelForm):
    group_number = forms.CharField(
        max_length=10,
        label="Группа",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    cours = forms.CharField(
        max_length=10,
        label="Курс",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    surname = forms.CharField(
        max_length=100,
        label="Фамилия",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    name = forms.CharField(
        max_length=100,
        label="Имя",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    middle_name = forms.CharField(
        max_length=100,
        label="Отчество",
        required=False,
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    study_type = forms.ChoiceField(
        choices=[("budget", "Бюджет"), ("contract", "Контракт")],
        label="Форма обучения",
        widget=forms.Select(attrs={"class": "form-control"}),
    )
    address = forms.CharField(
        max_length=256,
        label="Адрес проживания",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Адрес места где вы фактически проживаете",
            }
        ),
    )
    passport_serial = forms.IntegerField(
        label="Серия паспорта",
        widget=forms.NumberInput(attrs={"class": "form-control"}),
    )
    passport_number = forms.IntegerField(
        label="Номер паспорта",
        widget=forms.NumberInput(attrs={"class": "form-control"}),
    )
    issue_by_whom = forms.CharField(
        label="Кем выдано",
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    issue_date = forms.DateField(
        label="Дата выдачи",
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
    )
    inn = forms.IntegerField(
        label="ИНН", widget=forms.NumberInput(attrs={"class": "form-control"})
    )
    birth_date = forms.DateField(
        label="Дата рождения",
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
    )
    contact_number = forms.CharField(
        max_length=512,
        label="Контактный номер телефона",
        widget=forms.NumberInput(attrs={"class": "form-control"}),
    )

    def clean(self):
        cleaned_data = super().clean()
        if len(str(cleaned_data["passport_serial"])) != 4:
            self.add_error("passport_serial", "Серия должна состоять из 4 цифр")
        if len(str(cleaned_data["passport_number"])) != 6:
            self.add_error("passport_number", "Номер должен состоять из 6 цифр")
        if len(str(cleaned_data["inn"])) != 12:
            self.add_error("inn", "ИНН должен состоять из 12 цифр")
        if (
            "contact_number" in cleaned_data
            and len(str(cleaned_data["contact_number"]).replace("+", "")) != 11
        ):
            self.add_error("contact_number", "Номер должен состоять из 11 цифр")

    def clean_contact_number(self):
        contact_number = self.cleaned_data.get("contact_number", "")
        stripped_number = contact_number.replace("+", "")

        if not (stripped_number.startswith("7") or stripped_number.startswith("8")):
            raise forms.ValidationError("Номер должен начинаться с 8 или +7")

        if len(stripped_number) != 11:
            raise forms.ValidationError("Номер должен состоять из 11 цифр")

        return contact_number

    class Meta:
        model = PersonalData
        fields = [
            "group_number",
            "cours",
            "surname",
            "name",
            "middle_name",
            "study_type",
            "address",
            "passport_serial",
            "passport_number",
            "issue_by_whom",
            "issue_date",
            "inn",
            "birth_date",
            "contact_number",
        ]


class ProfileForm(forms.Form):
    birth_date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        label="Дата рождения",
    )
    passport_serial = forms.IntegerField(
        label="Серия паспорта",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )
    passport_number = forms.IntegerField(
        label="Номер паспорта",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )
    issue_date = forms.DateField(
        label="Дата выдачи",
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
    )
    issue_by_whom = forms.CharField(
        label="Кем выдано",
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    inn = forms.IntegerField(
        label="ИНН",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )
    snils = forms.IntegerField(
        label="СНИЛС",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )
    disability = forms.CharField(
        label="Инвалидность",
        widget=forms.Select(
            attrs={"class": "form-check form-label form-select"},
            choices=[("0", "Нет"), ("1", "1 группы"), ("2", "2 группы")],
        ),
    )
    details_disability = forms.CharField(
        required=False,
        label="Инвалидность по (если есть)",
        widget=TextInput(attrs={"class": "form-control form-label"}),
    )
    state_provision = forms.ChoiceField(
        choices=[("да", "Да"), ("нет", "Нет")],
        widget=forms.RadioSelect(attrs={"class": "form-check form-label"}),
        label="Государственное обеспечение",
    )
    study_type = forms.ChoiceField(
        choices=[("budget", "Бюджет"), ("contract", "Контракт")],
        label="Форма обучения",
        widget=forms.Select(attrs={"class": "form-control"}),
    )

    address_reg = forms.CharField(
        max_length=256,
        label="Адрес регистрации",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )

    address = forms.CharField(
        max_length=256,
        label="Адрес проживания",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    contact_number = forms.CharField(
        max_length=512,
        label="Контактный номер телефона",
        widget=forms.NumberInput(attrs={"class": "form-control form-label"}),
    )

    def clean(self):
        cleaned_data = super().clean()
        if len(str(cleaned_data["passport_serial"])) != 4:
            self.add_error(
                "passport_serial", "Серия паспорта должна состоять из 4 цифр"
            )
        if len(str(cleaned_data["passport_number"])) != 6:
            self.add_error(
                "passport_number", "Номер паспорта должен состоять из 6 цифр"
            )
        if len(str(cleaned_data["inn"])) != 12:
            self.add_error("inn", "ИНН должен состоять из 12 цифр")
        if len(str(cleaned_data["snils"])) != 11:
            self.add_error("snils", "СНИЛС должен состоять из 11 цифр")
        if (
            "contact_number" in cleaned_data
            and len(str(cleaned_data["contact_number"]).replace("+", "")) != 11
        ):
            self.add_error("contact_number", "Номер должен состоять из 11 цифр")

    def clean_contact_number(self):
        contact_number = self.cleaned_data.get("contact_number", "")
        stripped_number = contact_number.replace("+", "")

        if not (stripped_number.startswith("7") or stripped_number.startswith("8")):
            raise forms.ValidationError("Номер должен начинаться с 8 или +7")

        if len(stripped_number) != 11:
            raise forms.ValidationError("Номер должен состоять из 11 цифр")

        return contact_number

    class Meta:
        model = PersonalData
        fields = (
            "birth_date",
            "passport_serial",
            "passport_number",
            "issue_date",
            "issue_by_whom",
            "inn",
            "snils",
            "disability",
            "details_disability",
            "state_provision",
            "study_type",
            "address_reg",
            "adress",
            "contact_number",
        )

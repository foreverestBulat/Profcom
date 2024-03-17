from django.db import models


class Source(models.TextChoices):
    PROFCOM = "P", "p"
    UNIVERSITY = "U", "u"


class Application(models.Model):
    date = models.DateField(verbose_name="Дата подачи", default=None)


class PersonalData(models.Model):
    name = models.CharField(verbose_name="Имя", max_length=100, default=None)
    middle_name = models.CharField(
        verbose_name="Отчество", max_length=100, default=None
    )
    surname = models.CharField(verbose_name="Фамилия", max_length=100, default=None)
    birth_date = models.DateField(verbose_name="Дата рождения", default=None)
    address = models.CharField(
        max_length=256, verbose_name="Адрес проживания", default=None
    )
    passport_serial = models.IntegerField(verbose_name="Серия", default=None)
    passport_number = models.IntegerField(verbose_name="Номер", default=None)
    issue_date = models.DateField(verbose_name="Дата выдачи", default=None)
    issue_by_whom = models.CharField(verbose_name="Кем выдан", default=None)
    inn = models.IntegerField(verbose_name="ИНН", default=None)
    snils = models.IntegerField(verbose_name="СНИЛС", default=None)
    disability = models.CharField(verbose_name="Инвалидность", default=None)
    state_provision = models.BooleanField(
        verbose_name="Государственное обеспечение", default=None
    )
    contact_number = models.CharField(verbose_name="Контактный номер", default=None)
    cours = models.IntegerField(verbose_name="Курс", default=None)
    group_number = models.CharField(verbose_name="Группа", max_length=10, default=None)


class User(models.Model):
    name = models.CharField(max_length=256, verbose_name="Имя", default=None)
    last_name = models.CharField(max_length=256, verbose_name="Фамилия", default=None)
    personal_data = models.ForeignKey(
        PersonalData,
        on_delete=models.CASCADE,
        verbose_name="Персональные данные",
        default=None,
    )


class AssistanceTypes(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название", default=None)
    source = models.CharField(
        max_length=1,
        choices=Source.choices,
        verbose_name="Источник помощи",
        default=None,
    )
    identifier = models.CharField(
        max_length=10, verbose_name="Номер", default=None, null=True
    )


class CategoriesNeed(models.Model):
    class Select(models.TextChoices):
        UM = "Union members", "Члены профсоюза"
        SE = "State employees", "Бюджетники"
        GC = "General category", "Общая категория"

    role = models.CharField(choices=Select.choices, verbose_name="Роль")
    name = models.CharField(verbose_name="Имя категории")
    documents = models.CharField(verbose_name="Подтверждающие документы")

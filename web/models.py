from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser, Permission, Group
from django.db import models

User = get_user_model()

class Source(models.TextChoices):
    PROFCOM = "P", "p"
    UNIVERSITY = "U", "u"


class Application(models.Model):
    date = models.DateField(verbose_name="Дата подачи", default=None)


class CategoriesNeed(models.Model):
    class Select(models.TextChoices):
        UM = "Union members", "Члены профсоюза"
        SE = "State employees", "Бюджетники"
        GC = "General category", "Общая категория"

    role = models.CharField(choices=Select.choices, verbose_name="Роль")
    name = models.CharField(verbose_name="Имя категории")
    short_name = models.CharField(verbose_name="Краткое название", null=True)
    documents = models.CharField(verbose_name="Подтверждающие документы")

    class Meta:
        verbose_name = 'Категория нуждаемости'
        verbose_name_plural = 'Категории нуждаемости'


# class User(AbstractUser):
#     email = models.EmailField(max_length=254, default='', verbose_name='Почта')
#     id_kfu = models.IntegerField(verbose_name='ID кфу', default=None)
#     name = models.CharField(max_length=256, verbose_name='Имя', default=None)
#     last_name = models.CharField(max_length=256, verbose_name='Фамилия', default=None)
#     last_login = models.DateTimeField(auto_now_add=True, null=True)
#     groups = models.ManyToManyField(
#         Group, related_name="web_user_groups", verbose_name=""
#     )
#     user_permissions = models.ManyToManyField(
#         Permission, related_name="web_user_permissions"
#     )


class PersonalData(models.Model):
    user = models.ForeignKey(User, verbose_name="Пользователь", null=True, on_delete=models.SET_NULL)
    name = models.CharField(verbose_name='Имя', max_length=100, default=None)
    middle_name = models.CharField(verbose_name='Отчество', max_length=100, default=None)
    id_kfu = models.IntegerField(verbose_name='ID кфу', default=None)
    surname = models.CharField(verbose_name='Фамилия', max_length=100, default=None)
    birth_date = models.DateField(verbose_name='Дата рождения', default=None, null=True)
    address = models.CharField(max_length=256, verbose_name='Адрес проживания', default=None, null=True)
    passport_serial = models.CharField(verbose_name='Серия', default=None, null=True)
    passport_number = models.CharField(verbose_name='Номер', default=None, null=True)
    issue_date = models.DateField(verbose_name='Дата выдачи', default=None, null=True)
    issue_by_whom = models.CharField(verbose_name='Кем выдан', default=None, null=True)
    inn = models.CharField(verbose_name='ИНН', default=None, null=True)
    snils = models.PositiveBigIntegerField(verbose_name='СНИЛС', default=None, null=True)
    disability = models.CharField(verbose_name='Инвалидность', default=None, null=True)
    details_disability = models.CharField(verbose_name='Подробности инвалидности', default=None, null=True)
    state_provision = models.CharField(verbose_name='Государственное обеспечение', default=None, max_length=3)
    contact_number = models.CharField(verbose_name='Контактный номер', default=None, null=True)
    cours = models.IntegerField(verbose_name='Курс', default=None)
    group_number = models.CharField(verbose_name='Группа', max_length=10, default=None)
    study_type = models.CharField(verbose_name='Форма обучения', max_length=20, default=None,
                                  choices=[('budget', 'Бюджет'), ('contract', 'Контракт')], null=True)
    details_disability = models.CharField(verbose_name='Подробности инвалидности', max_length=256, default='',
                                          null=True)

    def get_none_fields(self):
        none_fields = [field.verbose_name for field in self._meta.fields if getattr(self, field.name) is None]
        return none_fields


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

    class Meta:
        verbose_name = "Вид помощи"
        verbose_name_plural = "Виды помощи"


class UserCategories(models.Model):
    user = models.ForeignKey(User, verbose_name="Пользователь", null=True, on_delete=models.SET_NULL)
    category = models.ForeignKey(CategoriesNeed, verbose_name="Категория", null=True, on_delete=models.SET_NULL)


class DopDocuments(models.Model):
    assistance_type = models.ForeignKey(AssistanceTypes, verbose_name="Вид помощи", on_delete=models.SET_NULL,
                                        null=True)
    document_name = models.CharField(verbose_name="Доп. документ", null=True)

    class Meta:
        verbose_name = "Дополнительный документ"
        verbose_name_plural = "Дополнительные документы"

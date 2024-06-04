from django.contrib.auth.models import AbstractUser, Permission, Group
from django.db import models


class Source(models.TextChoices):
    PROFCOM = "P", "p"
    UNIVERSITY = "U", "u"


class Application(models.Model):
    date = models.DateField(verbose_name="Дата подачи", default=None)


class CategoriesNeed(models.Model):
    class Select(models.TextChoices):
        UM = "Union members", "Члены профсоюза"
        SE = "State employees", "Бюджетники"

    role = models.CharField(choices=Select.choices, verbose_name="Роль", max_length=20)
    name = models.CharField(verbose_name="Имя категории", max_length=400)
    short_name = models.CharField(
        verbose_name="Краткое название", null=True, max_length=400
    )
    documents = models.CharField(verbose_name="Документы", null=True, max_length=400)
    written = models.CharField(verbose_name="Писменный вид", null=True, max_length=400)

    class Meta:
        verbose_name = "Категория нуждаемости"
        verbose_name_plural = "Категории нуждаемости"


class PersonalData(models.Model):
    name = models.CharField(verbose_name="Имя", max_length=100, default=None)
    middle_name = models.CharField(
        verbose_name="Отчество", max_length=100, default=None, blank=True
    )
    surname = models.CharField(verbose_name="Фамилия", max_length=100, default=None)
    birth_date = models.DateField(verbose_name="Дата рождения", default=None, null=True)
    address = models.CharField(
        max_length=256, verbose_name="Адрес проживания", default=None, null=True
    )
    address_reg = models.CharField(
        max_length=256, verbose_name="Адрес регистрации", default=None, null=True
    )
    passport_serial = models.CharField(
        verbose_name="Серия", default=None, null=True, max_length=4
    )
    passport_number = models.CharField(
        verbose_name="Номер", default=None, null=True, max_length=6
    )
    issue_date = models.DateField(verbose_name="Дата выдачи", default=None, null=True)
    issue_by_whom = models.CharField(
        verbose_name="Кем выдан", default=None, null=True, max_length=256
    )
    inn = models.CharField(verbose_name="ИНН", default=None, null=True, max_length=20)
    snils = models.PositiveBigIntegerField(
        verbose_name="СНИЛС", default=None, null=True, max_length=20
    )
    disability = models.CharField(
        verbose_name="Инвалидность", default=None, null=True, max_length=256
    )
    details_disability = models.CharField(
        verbose_name="Подробности инвалидности", default=None, null=True, max_length=512
    )
    state_provision = models.CharField(
        verbose_name="Государственное обеспечение",
        default=None,
        max_length=3,
        null=True,
    )
    contact_number = models.CharField(
        verbose_name="Контактный номер", default=None, null=True, max_length=20
    )
    cours = models.IntegerField(verbose_name="Курс", default=None)
    group_number = models.CharField(verbose_name="Группа", max_length=10, default=None)
    study_type = models.CharField(
        verbose_name="Форма обучения",
        max_length=20,
        default="нет",
        choices=[("budget", "Бюджет"), ("contract", "Контракт")],
        null=True,
    )
    details_disability = models.CharField(
        verbose_name="Подробности инвалидности",
        max_length=256,
        default=None,
        null=True,
        blank=True,
    )

    # def get_model_fields(self):
    #     return self._meta.fields

    class Meta:
        verbose_name = "Персональные данные"
        verbose_name_plural = "Персональные данные"


class User(AbstractUser):
    email = models.EmailField(max_length=254, default="", verbose_name="Почта")
    id_kfu = models.IntegerField(verbose_name="ID кфу", default=None)
    name = models.CharField(max_length=256, verbose_name="Имя", default=None)
    last_name = models.CharField(max_length=256, verbose_name="Фамилия", default=None)
    personal_data = models.ForeignKey(
        PersonalData,
        on_delete=models.CASCADE,
        verbose_name="Персональные данные",
        null=True,
    )
    personal_data_for_form = models.ForeignKey(
        PersonalData,
        on_delete=models.CASCADE,
        related_name="personal_data_for_form",
        verbose_name="Персональные данные для формы",
        null=True,
    )
    last_login = models.DateTimeField(auto_now_add=True, null=True)
    groups = models.ManyToManyField(
        Group, related_name="web_user_groups", verbose_name=""
    )
    user_permissions = models.ManyToManyField(
        Permission, related_name="web_user_permissions"
    )

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"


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


class Document(models.Model):
    name = models.CharField(verbose_name="Название", null=True, max_length=512)
    written_document = models.CharField(
        verbose_name="Писменный вид документа", null=True, max_length=512
    )
    is_choice = models.BooleanField(verbose_name="Выбирать или нет", null=True)

    class Meta:
        verbose_name = "Документ"
        verbose_name_plural = "Документы"


class AssistanceDocuments(models.Model):
    assistance_type = models.ForeignKey(
        AssistanceTypes, verbose_name="Вид помощи", on_delete=models.SET_NULL, null=True
    )
    document = models.ForeignKey(
        Document, verbose_name="Приложение", null=True, on_delete=models.SET_NULL
    )

    class Meta:
        verbose_name = "Вид помощи и прилежащий к ней документ"
        verbose_name_plural = "Виды помощи и прилежащие к ней документы"


class CategoriesDocuments(models.Model):
    category = models.ForeignKey(
        CategoriesNeed, verbose_name="Категория", null=True, on_delete=models.SET_NULL
    )
    document = models.ForeignKey(
        Document,
        verbose_name="Документ, доказывающий категорию",
        null=True,
        on_delete=models.SET_NULL,
    )

    class Meta:
        verbose_name = "Категория и прележащий к ней документ"
        verbose_name_plural = "Категории и прележащие к ней документы"


class UserCategories(models.Model):
    user = models.ForeignKey(
        User, verbose_name="Пользователь", null=True, on_delete=models.SET_NULL
    )
    assistance_type = models.ForeignKey(
        AssistanceTypes, verbose_name="Тип помощи", null=True, on_delete=models.SET_NULL
    )
    category = models.ForeignKey(
        CategoriesNeed, verbose_name="Категория", null=True, on_delete=models.SET_NULL
    )

    class Meta:
        verbose_name = "Выбранная категория по виду помощи"
        verbose_name_plural = "Выбранные категории по видам помощи"


class UserDocument(models.Model):
    user = models.ForeignKey(
        User, verbose_name="Пользователь", null=False, on_delete=models.CASCADE
    )
    assistance_type = models.ForeignKey(
        AssistanceTypes, verbose_name="Вид помощи", null=False, on_delete=models.CASCADE
    )
    document = models.ForeignKey(
        Document, verbose_name="Документ", null=False, on_delete=models.CASCADE
    )
    
    class Meta:
        verbose_name = "Пользователь и выбранный документ"
        verbose_name_plural = "Пользователи и выбранные документы"
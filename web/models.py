from django.db import models


class Application(models.Model):
    date = models.DateField(verbose_name='Дата подачи', default=None)


class PersonalData(models.Model):
    date_birth = models.DateField(verbose_name='Дата рождения', default=None)
    address = models.CharField(max_length=256, verbose_name='Адрес проживания', default=None)


class User(models.Model):
    name = models.CharField(max_length=256, verbose_name='Имя', default=None)
    last_name = models.CharField(max_length=256, verbose_name='Фамилия', default=None)
    personal_data = models.ForeignKey(PersonalData, on_delete=models.CASCADE, verbose_name='Персональные данные', default=None)

class CategoriesNeed(models.Model):
    class Select(models.TextChoices):
        UM = "Union members", "Члены профсоюза"
        SE = "State employees", "Бюджетники"
        GC = "General category", "Общая категория"

    role = models.CharField(choices=Select.choices, verbose_name='Роль')
    name = models.CharField(verbose_name='Имя категории')
    documents = models.CharField(verbose_name='Подтверждающие документы')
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
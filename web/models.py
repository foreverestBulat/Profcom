from django.db import models


class Application(models.Model):
    date = models.DateField(verbose_name='Дата подачи')


class PersonalData(models.Model):
    address = models.CharField(max_length=256, verbose_name='Адрес проживания')


class User(models.Model):
    name = models.CharField(max_length=256, verbose_name='Имя')
    last_name = models.CharField(max_length=256, verbose_name='Фамилия')
    personal_data = models.ForeignKey(PersonalData, on_delete=models.CASCADE, verbose_name='Персональные данные')
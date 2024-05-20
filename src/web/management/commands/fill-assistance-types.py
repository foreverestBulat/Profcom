from django.db import connection
from django.core.management.base import BaseCommand

from web.models import AssistanceTypes


class Command(BaseCommand):
    help = "Fills in the tables of types of assistance"

    def handle(self, *args, **kwargs):
        if AssistanceTypes.objects.count() == 0:
            with connection.cursor() as cursor:
                sql_command = "insert into web_assistancetypes(name, source, identifier) values('Единовременная выплата на усиленное питание', 'U', '2.2.1'),('Единовременная выплата на проезд в общественном городском транспорте', 'U', '2.2.2'),('Единовременная выплата для приобретения учебной литературы', 'U', '2.2.3'),('Единовременная выплата в связи с затратами на поездку домой в каникулярное время', 'U', '2.2.4'),('Единовременная выплата для приобретения лекарственных средств', 'U', '2.2.5'),('Предоставление талонов на социальное питание', 'U', '2.2.6'),('Единовременная материальная поддержка', 'U', '2.2.7'),('Материальная помощь', 'P', NULL), ('Электронный кошелёк (общественный транспорт)', 'P', NULL),('Социальное питание', 'P', NULL)"
                cursor.execute(sql_command)
            print("The assistanceTypes Table is filled")

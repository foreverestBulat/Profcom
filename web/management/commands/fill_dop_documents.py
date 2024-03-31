from typing import Any
from django.core.management.base import BaseCommand


from web.models import AssistanceTypes, DopDocuments


class Command(BaseCommand):
    """Комманда для заполнения категорий на стороне каждого разработчика"""

    def handle(self, *args, **kwargs):
        DopDocuments.objects.all().delete()
        
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.4'),
            document_name = 'оригинал справки из домоуправления о месте проживания родителей'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.4'),
            document_name = 'оригиналы проездных документов до населенного пункта и обратно, где проживают родители (дата документов должна соответствовать каникулярному времени, предшествующему текущему или текущему семестру)'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.5'),
            document_name = 'справку из медицинского учреждения о назначении лечения'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.5'),
            document_name = 'оригиналы чеков на покупку лекарственных препаратов либо договор на оказание платных медицинских услуг и т.п. (документы действительны в течение шести месяцев со дня установления диагноза)'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.6'),
            document_name = 'Приложить к нему копию договора из Акибанка: Для получения талонов на соц.питание необходимо заполнить заявление, приложить копии документов и сходить (1 раз за время обучения) в Акибанк, чтобы открыть лицевой счет. Адрес Акибанка: ул. Московская, д. 27. График работы: 9.00-20.00.'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            document_name = 'в случае смерти матери, отца, супруга/супруги, детей, родных братьев/сестер: копии свидетельства о смерти и документов, подтверждающих родственные отношения'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            document_name = 'в случае тяжелого заболевания самого обучающегося: копия справки ВТЭК, МСЭ об инвалидности, справка из медицинского учреждения о назначении лечения'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            document_name = 'в случае тяжелого заболевания матери, отца, супруга / супруги, детей, родных братьев / сестер: копии документов, подтверждающих родственные отношения, медицинские документы, подтверждающие болезнь (справка из медицинского учреждения о назначении лечения, оригиналы чеков на покупку лекарственных препаратов либо договор на оказание платных медицинских услуг и т.п., документы действительны в течение шести месяцев со дня установления диагноза)'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            document_name = 'в случае утраты имущества в результате пожара, кражи имущества, стихийного бедствия: справки из соответствующих органов местного самоуправления, внутренних дел, противопожарной службы и др.'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            document_name = 'Приложить копию продленного профсоюзного билета'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Материальная помощь'),
            document_name = 'Приложить реквизиты банковской карты для перевода материальной помощи в распечатанном виде (профсоюз осуществляет выплаты непосредственно на карту)'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Материальная помощь'),
            document_name = 'Приложить реквизиты банковской карты для перевода материальной помощи в распечатанном виде (профсоюз осуществляет выплаты непосредственно на карту)'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            document_name = 'Приложить реквизиты банковской карты для перевода материальной помощи в распечатанном виде (профсоюз осуществляет выплаты непосредственно на карту)'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            document_name = 'Приложить чек от транспортной карты на сумму более восьмисот рублей. Обращаем ваше внимание на то, что на чеке должен быть напечатан номер транспортной карты'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            document_name = 'Приложить копию продленного профсоюзного билета'
        )
        DopDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Социальное питание'),
            document_name = 'Приложить копию продленного профсоюзного билета'
        )
        
        print('The Dop_documents table is filled in!')
        
        
        
        
            

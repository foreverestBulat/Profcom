from typing import Any
from django.core.management.base import BaseCommand


from web.models import AssistanceTypes, Document, AssistanceDocuments, CategoriesNeed, CategoriesDocuments


class Command(BaseCommand):
    """Комманда для заполнения категорий на стороне каждого разработчика"""

    def handle(self, *args, **kwargs):
        # Document.objects.all().delete()
        Document.objects.all().delete()
        AssistanceDocuments.objects.all().delete()
        
        doc_2_2_4__1 = Document.objects.create(
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.4'),
            is_choice = False,
            role = Document.Select.ORIG,
            name = 'оригинал справки из домоуправления о месте проживания родителей',
            written_document = 'оригинал справки из домоуправления о месте проживания'
        )
        doc_2_2_4__2 = Document.objects.create(
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.4'),
            is_choice = False,
            role = Document.Select.ORIG,
            name = 'оригиналы проездных документов до населенного пункта и обратно, где проживают родители (дата документов должна соответствовать каникулярному времени, предшествующему текущему или текущему семестру)',
            written_document = 'оригинал проездного до проживания родителей'
        )
        doc_2_2_5__1 = Document.objects.create(
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.5'),
            is_choice = False,
            role = Document.Select.CERT,
            name = 'справку из медицинского учреждения о назначении лечения',
            written_document = 'справка из мед. учреждения о назначении лечения'
        )
        doc_2_2_5__2 = Document.objects.create(
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.5'),
            is_choice = False,
            role = Document.Select.ORIG,
            name = 'оригиналы чеков на покупку лекарственных препаратов либо договор на оказание платных медицинских услуг и т.п. (документы действительны в течение шести месяцев со дня установления диагноза)',
            written_document = 'оригинал чеков лекарственных препаратов'
        )
        doc_2_2_5__3 = Document.objects.create(
            is_choice = False,
            role = Document.Select.ORIG,
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.5'),
            name = 'оригиналы чеков на покупку лекарственных препаратов либо договор на оказание платных медицинских услуг и т.п. (документы действительны в течение шести месяцев со дня установления диагноза)',
            written_document = 'договор на оказание медицинских услуг'
        )
        doc_2_2_6__1 = Document.objects.create(
            is_choice = False,
            role = Document.Select.COPY,
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.6'),
            name = 'Приложить к нему копию договора из Акибанка: Для получения талонов на соц.питание необходимо заполнить заявление, приложить копии документов и сходить (1 раз за время обучения) в Акибанк, чтобы открыть лицевой счет. Адрес Акибанка: ул. Московская, д. 27. График работы: 9.00-20.00.',
            written_document = 'копия договора из Акибанка'
        )
        doc_2_2_7__1 = Document.objects.create(
            is_choice = True,
            role = Document.Select.COPY,
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            name = 'в случае смерти матери, отца, супруга/супруги, детей, родных братьев/сестер: копии свидетельства о смерти и документов, подтверждающих родственные отношения',
            written_document = 'копия свидетельства о смерти родственника, копия документа подтверждающие родственные отношения'
        )
        doc_2_2_7__2 = Document.objects.create(
            is_choice = True,
            role = Document.Select.COPY,
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            name = 'в случае тяжелого заболевания самого обучающегося: копия справки ВТЭК, МСЭ об инвалидности, справка из медицинского учреждения о назначении лечения',
            written_document = 'копия справки ВТЭК, МСЭ об инвалидности, справка из медицинского учреждения о назначении лечения'
        )
        doc_2_2_7__3 = Document.objects.create(
            is_choice = True,
            role = Document.Select.COPY,
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            name = 'в случае тяжелого заболевания матери, отца, супруга / супруги, детей, родных братьев / сестер: копии документов, подтверждающих родственные отношения, медицинские документы, подтверждающие болезнь (справка из медицинского учреждения о назначении лечения, оригиналы чеков на покупку лекарственных препаратов либо договор на оказание платных медицинских услуг и т.п., документы действительны в течение шести месяцев со дня установления диагноза)',
            written_document = 'документа подтверждающий тяжелое заболевание близкого родственника'
        )
        doc_2_2_7__4 = Document.objects.create(
            is_choice = True,
            role = Document.Select.COPY,
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            name = 'в случае утраты имущества в результате пожара, кражи имущества, стихийного бедствия: справки из соответствующих органов местного самоуправления, внутренних дел, противопожарной службы и др.',
            written_document = 'справки из огранов самоуправления'
        )
        doc_2_2_7__5 = Document.objects.create(
            is_choice = True,
            role = Document.Select.COPY,
            # assistance_type = AssistanceTypes.objects.get(identifier='2.2.7'),
            # document_name = 'Приложить копию продленного профсоюзного билета',
            name = 'другие документы, подтверждающие тяжелую жизненную ситуацию',
            written_document = 'документов, подтверждающие тяжелую жизненную ситуацию'
        )
        doc_mat_help_1 = Document.objects.create(
            is_choice = False,
            role = Document.Select.COPY,
            # assistance_type = AssistanceTypes.objects.get(name='Материальная помощь'),
            name = 'Приложить копию продленного профсоюзного билета',
            written_document = 'копия продленного профсоюного билета'
        )
        doc_mat_help_2 = Document.objects.create(
            is_choice = False,
            role = Document.Select.DOCT,
            # assistance_type = AssistanceTypes.objects.get(name='Материальная помощь'),
            name = 'Приложить реквизиты банковской карты для перевода материальной помощи в распечатанном виде (профсоюз осуществляет выплаты непосредственно на карту)',
            written_document = 'реквизиты банковской карты'
        )
        doc_wallet_1 = Document.objects.create(
            is_choice = False,
            role = Document.Select.DOCT,
            # assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            name = 'Приложить копию продленного профсоюзного билета',
            written_document = 'копия продленного профсоюного билета'
        )
        doc_wallet_2 = Document.objects.create(
            is_choice = False,
            role = Document.Select.DOCT,
            # assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            name = 'Приложить реквизиты банковской карты для перевода материальной помощи в распечатанном виде (профсоюз осуществляет выплаты непосредственно на карту)',
            written_document = 'реквизиты банковской карты'
        )
        doc_wallet_3 = Document.objects.create(
            is_choice = False,
            role = Document.Select.DOCT,
            # assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            name = 'Приложить чек от транспортной карты на сумму более восьмисот рублей. Обращаем ваше внимание на то, что на чеке должен быть напечатан номер транспортной карты.',
            written_document = 'чек от транспортной карты'
        )
        doc_social_nutrition_1 = Document.objects.create(
            is_choice = False,
            role = Document.Select.COPY,
            # assistance_type = AssistanceTypes.objects.get(name='Социальное питание'),
            name = 'Приложить копию продленного профсоюзного билета',
            written_document = 'копия продленного профсоюного билета'
        )
        
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.4'),
            document = doc_2_2_4__1
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.4'),
            document = doc_2_2_4__2
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.5'),
            document = doc_2_2_5__1
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.5'),
            document = doc_2_2_5__2
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.5'),
            document = doc_2_2_5__3
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.6'),
            document = doc_2_2_6__1
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.6'),
            document = doc_2_2_7__1
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.6'),
            document = doc_2_2_7__2
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.6'),
            document = doc_2_2_7__3
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.6'),
            document = doc_2_2_7__4
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(identifier='2.2.6'),
            document = doc_2_2_7__5
        )
        
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Материальная помощь'),
            document = doc_mat_help_1
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Материальная помощь'),
            document = doc_mat_help_2
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            document = doc_wallet_1
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            document = doc_wallet_2
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Электронный кошелёк (общественный транспорт)'),
            document = doc_wallet_3
        )
        AssistanceDocuments.objects.create(
            assistance_type = AssistanceTypes.objects.get(name='Социальное питание'),
            document = doc_social_nutrition_1
        )
        
        print('The documents table is filled in!')
        
        
        
        
            

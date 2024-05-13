from django.core.cache import cache
from django.core.serializers import serialize
from django.http import HttpRequest
from django.shortcuts import render, redirect
import docxtpl
import time
import datetime

from web.decorators import redirect_to_source

from web.forms import (
    UniversityForm,
)

from web.models import (
    PersonalData,
)


@redirect_to_source
def university_aid_view(request: HttpRequest, id=None):
    if id is None:
        return redirect('source')
    cache_data = {'assistance_id': id, }
    personal_data_form = request.user.personal_data
    data_initial = {
        'name': personal_data_form.name,
        'middle_name': personal_data_form.middle_name,
        'surname': personal_data_form.surname,
        'cours': personal_data_form.cours,
        'group_number': personal_data_form.group_number,
        'birth_date': personal_data_form.birth_date.strftime(
            '%Y-%m-%d') if personal_data_form.birth_date is not None else None,
        'address_reg': personal_data_form.address_reg,
        'passport_serial': personal_data_form.passport_serial,
        'passport_number': personal_data_form.passport_number,
        'issue_date': personal_data_form.issue_date.strftime(
            '%Y-%m-%d') if personal_data_form.issue_date is not None else None,
        'issue_by_whom': personal_data_form.issue_by_whom,
        'inn': personal_data_form.inn,
        'snils': personal_data_form.snils,
        'disability': personal_data_form.disability,
        'state_provision': personal_data_form.state_provision,
        'contact_number': personal_data_form.contact_number,
        'details_disability': personal_data_form.details_disability,
    }
    form = UniversityForm(initial=data_initial)

    if request.method == 'POST':
        needing_fill = False
        instance = PersonalData.objects.get(id=request.user.personal_data.id)
        form = UniversityForm(data=request.POST, instance=instance)
        passport_serial_filled = instance.passport_serial == None
        passport_number_filled = instance.passport_number == None
        print(passport_number_filled, passport_serial_filled)
        needing_fill = passport_number_filled and passport_serial_filled

        if form.is_valid():
            context = form.cleaned_data
            context['type_form'] = 'university'
            cache_data['context'] = context
            cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)
            if needing_fill:
                form.save()
            return redirect('generator')

    return render(request, 'web/university_aid_form.html', {'form': form})
    # return render(request, 'web/university_test.html', {"university_json": serialize('json', data_initial)})

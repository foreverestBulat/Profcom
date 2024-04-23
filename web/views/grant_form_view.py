# region Imports
from django.core.cache import cache
from django.http import HttpRequest
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from web.decorators import redirect_generator_to_source

from web.forms import (
    UnionGrantApplicationForm,
)
# endregion


def union_grant_view(request: HttpRequest, id):
    if id is None:
        return redirect('source')

    cache_data = {'assistance_id': id}
    form = UnionGrantApplicationForm()

    if request.user.is_authenticated:
        try:
            personal_data = request.user.personal_data
            initial_data = {
                "group_number": personal_data.group_number,
                "cours": personal_data.cours,
                "surname": personal_data.surname,
                "name": personal_data.name,
                "middle_name": personal_data.middle_name,
                "study_type": personal_data.study_type,
                "address": personal_data.address,
                "passport_serial": personal_data.passport_serial,
                "passport_number": personal_data.passport_number,
                "issue_by_whom": personal_data.issue_by_whom,
                "issue_date": personal_data.issue_date,
                "inn": personal_data.inn,
                "birth_date": personal_data.birth_date,
                "contact_number": personal_data.contact_number,
            }
            form = UnionGrantApplicationForm(initial=initial_data)
        except:
            print("Personal data does not exist for this user")

    if request.method == "POST":
        needing_fill = False

        if request.user.is_authenticated:
            instance = request.user.personal_data
            form = UnionGrantApplicationForm(data=request.POST, instance=instance)
            passport_serial_filled = instance.passport_serial == None
            passport_number_filled = instance.passport_number == None
            print(passport_number_filled, passport_serial_filled)
            needing_fill = passport_number_filled and passport_serial_filled
        else:
            form = UnionGrantApplicationForm(data=request.POST)

        if form.is_valid():
            context = form.cleaned_data
            context['type_form'] = 'union'
            cache_data['context'] = context
            cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)
            if needing_fill:
                personal_data = request.user.personal_data
                form.save()
            return redirect('generator')

        # try:
        #     instance = request.user.personal_data
        #     form = UnionGrantApplicationForm(data=request.POST, instance=instance)

        #     passport_serial_filled = bool(instance.passport_serial)
        #     passport_number_filled = bool(instance.passport_number)

        #     if form.is_valid():
        #         context = form.cleaned_data
        #         context['type_form'] = 'union'
        #         cache_data['context'] = context
        #         cache.set(f'data_{request.session.session_key}', cache_data, timeout=1200)

        #         if not passport_serial_filled and not passport_number_filled:
        #             form.save()

        #         return redirect('generator')
        # except:
        #     print("Personal data does not exist for this user")
    return render(request, "web/union_grant_form.html", {"form": form})
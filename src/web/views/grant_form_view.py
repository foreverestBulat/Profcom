from django.core.cache import cache
from django.http import HttpRequest
from django.shortcuts import render, redirect

from web.decorators import authorize_redirect

from web.forms import (
    UnionGrantApplicationForm,
)


@authorize_redirect
def union_grant_view(request: HttpRequest, id):
    if id is None:
        return redirect("source")

    cache_data = {"assistance_id": id}
    form = UnionGrantApplicationForm()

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
            "issue_date": personal_data.issue_date.strftime("%Y-%m-%d")
            if personal_data.issue_date is not None
            else None,
            "inn": personal_data.inn,
            "birth_date": personal_data.birth_date.strftime("%Y-%m-%d")
            if personal_data.birth_date is not None
            else None,
            "contact_number": personal_data.contact_number,
        }
        form = UnionGrantApplicationForm(initial=initial_data)
    except:
        print("Personal data does not exist for this user")

    if request.method == "POST":
        needing_fill = False
        instance = request.user.personal_data
        form = UnionGrantApplicationForm(data=request.POST, instance=instance)
        passport_serial_filled = instance.passport_serial == None
        passport_number_filled = instance.passport_number == None
        print(passport_number_filled, passport_serial_filled)
        needing_fill = passport_number_filled and passport_serial_filled

        if form.is_valid():
            context = form.cleaned_data
            context["type_form"] = "union"
            cache_data["context"] = context
            cache.set(f"data_{request.session.session_key}", cache_data, timeout=1200)
            if needing_fill:
                personal_data = request.user.personal_data
                form.save()
            return redirect("generator")

    return render(request, "web/union_grant_form.html", {"form": form})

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
        needing_fill = instance.passport_serial == None and instance.passport_serial == None
        if not needing_fill:
            instance = request.user.personal_data_for_form
        form = UnionGrantApplicationForm(data=request.POST, instance=instance)
        
        if form.is_valid():
            form.save()
            return redirect("generator", id=id)

    return render(request, "web/union_grant_form.html", {"form": form})

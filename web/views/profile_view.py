# region Imports
from django.core.serializers import serialize
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.shortcuts import render, redirect, get_object_or_404

from web.services.auth import get_authorization_start_url, login_my, get_profile, get_token

from web.forms import (
    ProfileForm
)

from web.models import (
    PersonalData,
)
# endregion


def profile_view(request):
    return render(
        request,
        "web/primary.html"
    )


def primary_view(request):
    user = request.user
    personal_data = get_object_or_404(PersonalData, id=user.personal_data_id)
    return render(
        request,
        "web/primary.html",
        {"personaldata": personal_data}
    )


def additional_view(request):
    user = request.user
    personal_data = get_object_or_404(PersonalData, id=user.personal_data_id)
    return render(
        request,
        "web/additional.html",
        {"personaldata": personal_data}
    )


def edit_data_view(request):
    form = ProfileForm()
    personal_data = get_object_or_404(PersonalData, id=request.user.personal_data_id)
    if request.method == "POST":
        form = ProfileForm(data=request.POST)
        if form.is_valid():
            birth_date = form.cleaned_data["birth_date"]
            address = form.cleaned_data["address"]
            passport_serial = form.cleaned_data["passport_serial"]
            passport_number = form.cleaned_data["passport_number"]
            issue_date = form.cleaned_data["issue_date"]
            issue_by_whom = form.cleaned_data["issue_by_whom"]
            inn = form.cleaned_data["inn"]
            snils = form.cleaned_data["snils"]
            disability = form.cleaned_data["disability"]
            state_provision = form.cleaned_data["state_provision"]
            study_type = form.cleaned_data["study_type"]
            contact_number = form.cleaned_data["contact_number"]
            address_reg = form.cleaned_data["address_reg"]

            personal_data.birth_date = birth_date
            personal_data.address = address
            personal_data.address_reg = address_reg
            personal_data.passport_serial = passport_serial
            personal_data.passport_number = passport_number
            personal_data.issue_date = issue_date
            personal_data.issue_by_whom = issue_by_whom
            personal_data.inn = inn
            personal_data.snils = snils
            personal_data.disability = disability
            personal_data.state_provision = state_provision
            personal_data.study_type = study_type
            personal_data.contact_number = contact_number

            personal_data.save()
            return redirect('additional')
        else:
            return render(request, "web/edit_profile.html", {"form": form})
    return render(request, "web/edit_profile.html", {"form": form})
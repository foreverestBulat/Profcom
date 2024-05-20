from django.shortcuts import render, redirect, get_object_or_404
from django.core.serializers import serialize
from django.forms.models import model_to_dict
from django.utils.decorators import method_decorator
from django.views import View
from django.http import HttpRequest
from django.http import HttpResponse

from web.decorators import authorize_redirect

from web.forms import ProfileForm

from web.models import (
    PersonalData,
)


@authorize_redirect
def profile_view(request):
    return render(request, "web/primary.html")


@method_decorator(authorize_redirect, name="dispatch")
class PrimaryView(View):
    template_name = "primary.html"

    def get(self, request: HttpRequest):
        self.request = request
        if (request.GET):
            print("get request")
        return render(
            request=request,
            template_name=f"web/{self.template_name}",
            context=self.get_context_data(),
        )

    def get_context_data(self):
        # user = request.user
        # personal_data = get_object_or_404(PersonalData, id=user.personal_data_id)
        personal_datas = PersonalData.objects.all()
        #
        data_fields = []
        for data in personal_datas:
            data_fields.append(data)

        # personal_data = model_to_dict(personal_data_obj)
        # personal_data = personal_data_obj._meta.get_fields()
        # return render(request, "web/primary.html", {"personaldata": personal_data})
        return {
            "primary_data": serialize(
                "json", data_fields
            ),

        }


@authorize_redirect
def additional_view(request):
    user = request.user
    personal_data = get_object_or_404(PersonalData, id=user.personal_data_id)
    return render(request, "web/additional.html", {"personaldata": personal_data})


@authorize_redirect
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
            return redirect("additional")
        else:
            return render(request, "web/edit_profile.html", {"form": form})
    return render(request, "web/edit_profile.html", {"form": form})

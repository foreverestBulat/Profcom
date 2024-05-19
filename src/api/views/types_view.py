from django.shortcuts import render

from web.decorators import authorize_redirect

from web.models import (
    AssistanceTypes,
)


@authorize_redirect
def choose_type_view(request):
    assistances = AssistanceTypes.objects.filter(source="U")
    type = None
    if "U" in request.POST:
        assistances = AssistanceTypes.objects.filter(source="U")
        type = "U"
    elif "P" in request.POST:
        assistances = AssistanceTypes.objects.filter(source="P")
        type = "P"
    return render(
        request, "web/app_types.html", {"assistances": assistances, "type": type}
    )

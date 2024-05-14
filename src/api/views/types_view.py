from django.shortcuts import render

from web.decorators import redirect_to_source

from web.models import (
    AssistanceTypes,
)


@redirect_to_source
def choose_type_view(request):
    assistances = AssistanceTypes.objects.filter(source='U')
    type = None
    if "U" in request.POST:
        assistances = AssistanceTypes.objects.filter(source="U")
        type = "U"
    elif "P" in request.POST:
        assistances = AssistanceTypes.objects.filter(source="P")
        type = "P"
    return render(
        request,
        "web/app_types.html",
        {
            "assistances": assistances,
            "type": type
        }
    )

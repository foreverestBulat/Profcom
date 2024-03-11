from django.shortcuts import render

from web.models import AssistanceTypes


def source_view(request):
    return render(
        request,
        "web/source.html"
    )

def choose_type_view(request):
    assistances = AssistanceTypes.objects.filter(source='U')
    type = None
    if 'U' in request.POST:
        assistances = AssistanceTypes.objects.filter(source='U')
        type = 'U'
    elif 'P' in request.POST:
        assistances = AssistanceTypes.objects.filter(source='P')
        type = 'P'
    return render(
        request,
        "web/app_types.html",
        {
            "assistances": assistances,
            "type": type
        }
    )

def generator_view(request):
    assistance_name = request.POST.get('assistance_name')
    type = request.POST.get('type')
    return render(
        request,
        "web/generator.html",
        {"assistance_name": assistance_name, "type": type}
    )

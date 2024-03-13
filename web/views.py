from django.shortcuts import render

from web.forms import PesonalData


def university_aid_view(request):
    form = PesonalData()
    if request.method == 'POST':
        form = PesonalData(data=request.POST)
        if form.is_valid():
            print(form.cleaned_data)
    return render(request, 'web/university_aid_form.html', {'form': form})

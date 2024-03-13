from django.contrib import admin
from django.urls import path, include

from web.views import university_aid_view

urlpatterns = [
    path('generator_form/university_aid/', university_aid_view)
]

from django.urls import path

from web.views import (
    source_view,
    choose_type_view,
    generator_view,
)

urlpatterns = [
    path("", source_view, name="source"),
    path("choose_type", choose_type_view, name="choose_type"),
    path("generator_form", generator_view, name="generator")
]

from django.contrib import admin
from django.urls import path

from web.views import (
    main_view,
    auth_view,
    registration_view,
    table_need_categories_state_employees_view,
    table_need_categories_union_members_view,
    source_view,
    choose_type_view,
    generator_view,
    university_aid_view,
    union_grant_view,
)

urlpatterns = [
    path("", main_view, name="main"),
    path("auth/", auth_view, name="auth"),
    path("registration/", registration_view, name="registration"),
    path(
        "table_need/state_employees/",
        table_need_categories_state_employees_view,
        name="table_need_state_employees",
    ),
    path(
        "table_need/union_members/",
        table_need_categories_union_members_view,
        name="table_need_union_members",
    ),
    path("source/", source_view, name="source"),
    path("choose_type/", choose_type_view, name="choose_type"),
    path("generator_form/", generator_view, name="generator"),
    path("generator_form/university_aid/", university_aid_view),
    path("generator_form/union_grant/", union_grant_view),
]

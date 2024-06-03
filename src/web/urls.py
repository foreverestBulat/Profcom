from django.urls import path

from web.views.main_view import *
from web.views.authorization_view import *
from web.views.profile_view import *
from web.views.tables_view import *
from web.views.types_view import *
from web.views.generator_view import *
from web.views.university_form_view import *
from web.views.grant_form_view import *


urlpatterns = [
    # main
    path("", main_view, name="main"),
    # auth
    path("unienv_auth_callback/", unienv_auth_callback, name="unienv-auth-callback"),
    path("logout/", logout_view, name="logout"),
    path("source/", source_view, name="source"),
    path("choose_type/", choose_type_view, name="choose_type"),
    # tables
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
    # profile
    path("profile/", profile_view, name="profile"),
    path("profile/primary/", PrimaryView.as_view(), name="get"),
    path("profile/additional/", additional_view, name="additional"),
    path("profile/additional/edit/", edit_data_view, name="edit_view"),
    # university view
    path(
        "generator_form/university_aid/",
        university_aid_view,
        name="generator_university",
    ),
    path(
        "generator_form/university_aid/<int:id>/",
        university_aid_view,
        name="gen_form_budget",
    ),
    # grant view
    path("generator_form/union_grant/", union_grant_view, name="generator_union"),
    path(
        "generator_form/union_grant/<int:id>/", union_grant_view, name="gen_union_grant"
    ),
    # generator
    path("generator_form/<int:id>", GeneratorView.as_view(), name="generator"),
    path("generator_form/add_category/", GeneratorView.as_view(), name="add_category"),
    path(
        "generator_form/delete_category/",
        GeneratorView.as_view(),
        name="delete_category",
    ),
    path(
        "generator_form/edit_documents/", GeneratorView.as_view(), name="edit_documents"
    ),
    path("generator_form/export/<int:id>", GeneratorView.as_view(), name="export"),
]

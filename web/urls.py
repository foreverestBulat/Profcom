from django.contrib import admin
from django.urls import path

from web.views import (
    main_view,
    table_need_categories_state_employees_view,
    table_need_categories_union_members_view,
    source_view,
    choose_type_view,
    # generator_view,
    university_aid_view,
    union_grant_view,
    unienv_auth_callback,
    university_aid_view,
    unienv_auth_callback,
    logout_view,
    profile_view,
    primary_view,
    additional_view,
    GeneratorView
)

urlpatterns = [
    path("source/", source_view, name="source"),
    path('', main_view, name='main'),
    path('profile/', profile_view, name='profile'),
    path("profile/primary/", primary_view, name="primary"),
    path("profile/additional/", additional_view, name="additional"),
    path('table_need/state_employees/', table_need_categories_state_employees_view, name='table_need_state_employees'),
    path('table_need/union_members/', table_need_categories_union_members_view, name='table_need_union_members'),
    path("unienv_auth_callback/", unienv_auth_callback, name="unienv-auth-callback"),
    path("choose_type/", choose_type_view, name="choose_type"),
    path("generator_form/", GeneratorView.as_view(), name="generator"),
    path('generator_form/university_aid/', university_aid_view, name="generator_university"),
    # path('generator_form/<str:type_aid>/<str:category_aid>', university_aid_view)
    path('generator_form/university_aid/<int:id>/', university_aid_view, name='gen_form_budget'),
    path('generator_form/export_docx/', GeneratorView.as_view(), name='export_docx'),
    path("generator_form/union_grant/<int:id>/", union_grant_view, name="gen_union_grant"),
    path('unienv_auth_callback/', unienv_auth_callback, name="unienv-auth-callback"),
    path("logout/", logout_view, name="logout"),
    path("generator_form/add_category/", GeneratorView.as_view(), name="add_category"),
    path("generator_form/delete_category/", GeneratorView.as_view(), name="delete_category"),
    path("generator_form/edit_documents/", GeneratorView.as_view(), name="edit_documents")
    # path("generator_form/select_document/", GeneratorView.as_view(), name="select_document"),
    # path("generator_form/delete_document/", GeneratorView.as_view(), name="delete_document"),
    # path("generator_form/add_document/", GeneratorView.as_view(), name="add_document"),
]

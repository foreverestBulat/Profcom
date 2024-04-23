from django.contrib import admin
from django.urls import path

from web.views_folder.main_view import *
from web.views_folder.authorization_view import *
from web.views_folder.profile_view import *
from web.views_folder.tables_view import *
from web.views_folder.types_view import *
from web.views_folder.generator_view import *
from web.views_folder.university_form_view import *
from web.views_folder.grant_form_view import *
# from web.views_folder 

# from web.views import (
#     main_view,
#     table_need_categories_state_employees_view,
#     table_need_categories_union_members_view,
#     source_view,
#     choose_type_view,
#     university_aid_view,
#     union_grant_view,
#     unienv_auth_callback,
#     university_aid_view,
#     unienv_auth_callback,
#     logout_view,
#     profile_view,
#     primary_view,
#     additional_view,
#     edit_data_view,
#     GeneratorView
# )

urlpatterns = [
    path("source/", source_view, name="source"),
    path('', main_view, name='main'),
    path('profile/', profile_view, name='profile'),
    path("profile/primary/", primary_view, name="primary"),
    path("profile/additional/", additional_view, name="additional"),
    path("profile/additional/edit/", edit_data_view, name="edit_view"),
    path('table_need/state_employees/', table_need_categories_state_employees_view, name='table_need_state_employees'),
    path('table_need/union_members/', table_need_categories_union_members_view, name='table_need_union_members'),
    path("unienv_auth_callback/", unienv_auth_callback, name="unienv-auth-callback"),
    path("choose_type/", choose_type_view, name="choose_type"),
    path("generator_form/", GeneratorView.as_view(), name="generator"),
    path('generator_form/university_aid/', university_aid_view, name="generator_university"),
    path('generator_form/university_aid/<int:id>/', university_aid_view, name='gen_form_budget'),
    path('generator_form/union_grant/', union_grant_view, name="generator_union"),
    path("generator_form/union_grant/<int:id>/", union_grant_view, name="gen_union_grant"),
    path('unienv_auth_callback/', unienv_auth_callback, name="unienv-auth-callback"),
    path("logout/", logout_view, name="logout"),
    path("generator_form/add_category/", GeneratorView.as_view(), name="add_category"),
    path("generator_form/delete_category/", GeneratorView.as_view(), name="delete_category"),
    path("generator_form/edit_documents/", GeneratorView.as_view(), name="edit_documents"),
    path('generator_form/export/', GeneratorView.as_view(), name='export')
]

from django.urls import path, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from api.views import auth_view, table_categories, GeneratorView


schema_view = get_schema_view(
    openapi.Info(
        title="Profcom API",
        default_version="v1",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # path('table/budget', table_budget_categories_view, name='table_budget'),
    # path('table/union_employees', table_union_employees_categories_view, name='table_union_employees'),
    path("unienv/url", auth_view, name="auth"),
    # path("unienv_auth_callback/", unienv_auth_callback, name="unienv-auth-callback"),
    path("table/<str:name>", table_categories, name="table_categories"),
    path("generator", GeneratorView.as_view(), name="generator_api"),
    path(
        "swagger/file.<format>",
        schema_view.without_ui(cache_timeout=0),
        name="schema-json",
    ),
    path(
        "swagger",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    path("redoc", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
]

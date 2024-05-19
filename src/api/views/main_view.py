from rest_framework.decorators import api_view, permission_classes
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from drf_yasg.utils import swagger_auto_schema

# from django_filters import rest_framework as filters

from api.serializers import (
    UserSerializer,
    PersonalDataSerializer,
    CategoriesNeedSerializer,
    AssistanceTypesSerializer,
    UserCategoriesSerializer,
    DocumentSerializer,
    AssistanceDocumentsSerializer,
    CategoriesDocumentsSerializer,
)

from web.models import (
    User,
    PersonalData,
    CategoriesNeed,
    AssistanceTypes,
    UserCategories,
    Document,
    AssistanceDocuments,
    CategoriesDocuments,
)

from django.http import HttpRequest
from django.shortcuts import render

from services.auth import get_authorization_start_url

# def main_view(request: HttpRequest):
#     if request.session.session_key is None:
#         request.session.create()
#         request.session.set_expiry(86400)
#     request.session.create()
#     return render(request, 'web/auth.html', {
#         "unienv_auth_link": get_authorization_start_url(request)
#     })

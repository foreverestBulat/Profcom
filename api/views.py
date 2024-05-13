from rest_framework.decorators import api_view, permission_classes
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from rest_framework.views import APIView
from rest_framework.decorators import permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import AllowAny

from drf_yasg.utils import swagger_auto_schema

from api.serializers import (
    UserSerializer,
    PersonalDataSerializer,
    TableSerializer,
    CategoriesNeedSerializer,
    AssistanceTypesSerializer,
    UserCategoriesSerializer,
    DocumentSerializer,
    AssistanceDocumentsSerializer,
    CategoriesDocumentsSerializer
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

from services.auth import *


@api_view(["GET"])
@permission_classes([])
def auth_view(request):
    return Response({
        'unienv_url': get_authorization_start_url(request)
    })

# def unienv_auth_callback(request):
#     token = get_token(request, request.GET.get('code'))
#     profile = get_profile(token)
#     login_my(request, profile)
#     return redirect('source')


# def source_view(request):
#     return render(
#         request,
#         "web/source.html"
#     )


# def logout_view(request: HttpRequest):
#     request.session.delete()
#     logout(request)
#     return redirect('main')


@api_view(["GET"])
@permission_classes([])
def table_categories(request, name: str):
    if name == 'budget':
        return Response(TableSerializer( instance=CategoriesNeed.objects.filter(role=CategoriesNeed.Select.SE), many=True).data)
    return Response(TableSerializer(instance=CategoriesNeed.objects.filter(role=CategoriesNeed.Select.UM),many=True).data)



@api_view(["GET"])
@permission_classes([])
def generator_categories(request, form: str):
    if (form == 'univer'):
        categoties = CategoriesNeed.objects.filter(role=CategoriesNeed.Select.SE)
    else:
        categoties = CategoriesNeed.objects.filter(role=CategoriesNeed.Select.UM)
    return Response({
        'categories': CategoriesNeedSerializer(
            instance=categoties, 
            many=True
        ).data
    })


@api_view(["POST"])
def test(request):
    print(request)
    print(request.data)
    print(request.data.get('danil'))
    return Response(status=status.HTTP_201_CREATED)
    


# class GeneratorView(APIView):
#     def get(self, request, form):
#         if (form == 'univer'):
#             categoties = CategoriesNeed.objects.filter(role=CategoriesNeed.Select.SE)
#         else:
#             categoties = CategoriesNeed.objects.filter(role=CategoriesNeed.Select.UM)
#         return Response({
#             'categories': CategoriesNeedSerializer(
#                 instance=categoties, 
#                 many=True
#             )
#         })
        # documents_queryset = Document.objects.all()
        # categories_queryset = CategoriesNeed.objects.all()
        # # user_categories_queryset = UserCategories.objects.filter(user=request.user)
        # serailzer_documents = DocumentSerializer(
        #     instance=documents_queryset,
        #     many=True
        # )
        # serailzer_categories = CategoriesNeedSerializer(
        #     instance=categories_queryset,
        #     many=True
        # )
        # data = {
        #     'categories': serailzer_categories.data,
        #     'documents': serailzer_documents.data
        # }
        
        # return Response(data)
    

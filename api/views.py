from rest_framework.decorators import api_view, permission_classes
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from rest_framework.response import Response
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


@api_view(["GET"])
@permission_classes([AllowAny])
def table_categories(request, table: str):
    if table == 'budget':
        return Response(TableSerializer( instance=CategoriesNeed.objects.filter(role=CategoriesNeed.Select.SE), many=True).data)
    return Response(TableSerializer(instance=CategoriesNeed.objects.filter(role=CategoriesNeed.Select.UM),many=True).data)


# @permission_classes
# @api_view(["GET"])
# def table_budget_categories_view(request):
#     return Response(
#         TableSerializer(
#             instance=CategoriesNeed.objects.filter(role=CategoriesNeed.Select.SE),
#             many=True
#         ).data
#     )
    

# @api_view(["GET"])
# def table_union_employees_categories_view(request):
#     return Response(
#         TableSerializer(
#             instance=CategoriesNeed.objects.filter(role=CategoriesNeed.Select.UM),
#             many=True
#         ).data
#     )   


class GeneratorView(APIView):
    def get(self, request):
        documents_queryset = Document.objects.all()
        categories_queryset = CategoriesNeed.objects.all()
        # user_categories_queryset = UserCategories.objects.filter(user=request.user)
        serailzer_documents = DocumentSerializer(
            instance=documents_queryset,
            many=True
        )
        serailzer_categories = CategoriesNeedSerializer(
            instance=categories_queryset,
            many=True
        )
        data = {
            'categories': serailzer_categories.data,
            'documents': serailzer_documents.data
        }
        
        return Response(data)
    

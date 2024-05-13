from rest_framework import serializers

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


class TableSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriesNeed
        fields = ('name', 'documents')

class CategoriesNeedSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriesNeed
        fields = ('name', 'short_name', 'documents')
        
    
class PersonalDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonalData
        fields = '__all__'
        
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class AssistanceTypesSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssistanceTypes
        fields = '__all__'


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = '__all__'


class AssistanceDocumentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssistanceDocuments
        fields = '__all__'


class CategoriesDocumentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriesDocuments
        fields = '__all__'


class UserCategoriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserCategories
        fields = '__all__'



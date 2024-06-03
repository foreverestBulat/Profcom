from django.contrib import admin

from web.models import (
    User,
    PersonalData,
    CategoriesNeed,
    AssistanceTypes,
    UserCategories,
    Document,
    AssistanceDocuments,
    CategoriesDocuments,
    UserDocument
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("name", "last_name", "id_kfu", "personal_data")
    search_fields = ("name", "last_name", "id_kfu", "personal_data")


@admin.register(UserCategories)
class UserCategoriesAdmin(admin.ModelAdmin):
    list_display = ("user", "assistance_type", "category")
    list_filter = ("assistance_type",)
    search_fields = ("name",)


@admin.register(AssistanceDocuments)
class AssistanceDocumentsAdmin(admin.ModelAdmin):
    list_display = ("assistance_type", "document")
    search_fields = ("assistance_type", "document")


@admin.register(CategoriesDocuments)
class CategoriesDocumentsAdmin(admin.ModelAdmin):
    list_display = ("category", "document")
    list_filter = ("category",)
    search_fields = ("category", "document")


@admin.register(PersonalData)
class PersonalDataAdmin(admin.ModelAdmin):
    list_display = ("name", "middle_name", "surname", "birth_date", "cours")
    list_filter = ("cours",)
    search_fields = ("name", "middle_name", "surname", "birth_date", "cours")


@admin.register(CategoriesNeed)
class CategoriesNeedAdmin(admin.ModelAdmin):
    list_display = ("role", "name", "short_name", "documents")
    list_filter = ("role",)
    search_fields = ("name", "short_name", "documents")


@admin.register(AssistanceTypes)
class AssistanceTypesAdmin(admin.ModelAdmin):
    list_display = ("name", "source", "identifier")
    search_fields = ("source", "identifier")


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(UserDocument)
class UserDocumentAdmin(admin.ModelAdmin):
    list_display = ("user", "assistance_type", "document")
    search_fields = ("name",)
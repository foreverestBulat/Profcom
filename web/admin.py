from django.contrib import admin

from .models import CategoriesNeed, AssistanceTypes, DopDocuments


@admin.register(CategoriesNeed)
class CategoriesNeedAdmin(admin.ModelAdmin):
    list_display = ('role', 'name', 'short_name', 'documents')
    list_filter = ('role',)
    search_fields = ('name', 'short_name', 'documents')


@admin.register(AssistanceTypes)
class AssistanceTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'source', 'identifier')
    list_filter = ('name',)
    search_fields = ('source', 'identifier')


@admin.register(DopDocuments)
class DopDocumentsAdmin(admin.ModelAdmin):
    list_display = ('assistance_type', 'document_name')
    list_filter = ('assistance_type',)
    search_fields = ('document_name',)

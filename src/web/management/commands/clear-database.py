from django.core.management.base import BaseCommand

from web.models import *


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        CategoriesNeed.objects.all().delete()
        PersonalData.objects.all().delete()
        User.objects.all().delete()
        AssistanceTypes.objects.all().delete()
        Document.objects.all().delete()
        AssistanceDocuments.objects.all().delete()
        CategoriesDocuments.objects.all().delete()
        UserCategories.objects.all().delete()

        print("Database cleared")

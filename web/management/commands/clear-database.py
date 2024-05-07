from django.core.management.base import BaseCommand

from web.models import *

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        
        # CategoriesNeed
        # PersonalData
        # User
        # AssistanceTypes
        # Document
        # AssistanceDocuments
        
        print('Test Finished')
        
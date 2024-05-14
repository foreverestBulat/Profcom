from django.core.management.base import BaseCommand

from web.models import User, PersonalData, UserCategories

class Command(BaseCommand):
    help = 'Clears the user table (and related records)'
    
    def handle(self, *args, **kwargs):
        User.objects.all().delete()
        PersonalData.objects.all().delete()
        UserCategories.objects.all().delete()
        print('The user table has been cleared (and related records)!')
        
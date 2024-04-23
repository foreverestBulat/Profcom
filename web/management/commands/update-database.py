from django.core.management.base import BaseCommand
from django.core.management import call_command

class Command(BaseCommand):
    help = 'Erases all web tables and fills in the necessary tables'
    def handle(self, *args, **kwargs):
        call_command('fill-assistance-types')
        call_command('fill-documents')
        call_command('fill-categories')
        call_command('clear-users')
        
from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = (
        "Initialization of the project: Adds all tables and fills in the necessary ones"
    )

    def handle(self, *args, **kwargs):
        call_command("migrate")
        call_command("fill-assistance-types")
        call_command("fill-documents")
        call_command("fill-categories")
        # call_command("clear-users")
        call_command("create-superusers")
        print("Application is initialized!")
        

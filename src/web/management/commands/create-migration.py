import datetime
from typing import Any
from django.core.management.base import BaseCommand
from django.core.management import call_command

class Command(BaseCommand):
    help = 'My custom command rename migration \'makemigration\''
    
    def handle(self, *args, **kwargs):
        migration_name = datetime.datetime.now().strftime('%Y_%m_%d_%H_%M_%S')
        result = f'_{migration_name}_migration'
        print(result)
        call_command(command_name='makemigrations', name=result)
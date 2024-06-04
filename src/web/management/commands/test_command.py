from django.core.management.base import BaseCommand

from web.models import User


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        pass
        # print(User.objects.all())

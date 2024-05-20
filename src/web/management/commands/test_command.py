from django.core.management.base import BaseCommand

from web.models import User


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        print("Test Finished")
        bulat, created = User.objects.get_or_create(
            email="bulatsubuh@mail.ru",
            id_kfu=0,
            name="Bulat",
            last_name="Subuhakhankulov",
        )
        print("BULAT?")
        print(created)

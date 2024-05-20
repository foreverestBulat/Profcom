from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password

from web.models import User


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        bulat, created = User.objects.get_or_create(
            email="bulatsubuh@mail.ru",
            id_kfu=0,
            name="Bulat",
            last_name="Subukhankulov",
            is_staff=True,
            is_superuser=True,
            username="BISubukhankulov",
        )
        if created:
            bulat.set_password("K5FJ79LuPGszU4TadgwvEm")
            bulat.save()
            print("Bulat superuser created")
        else:
            print("Bulat already created")

        danil, created = User.objects.get_or_create(
            email="danil@mail.ru",
            id_kfu=0,
            name="Danil",
            last_name="Martemyanov",
            is_staff=True,
            is_superuser=True,
            username="DMMartemyanov",
        )
        if created:
            danil.set_password("K5FJ79LuPGszU4TadgwvEm")
            danil.save()
            print("Danil superuser created")
        else:
            print("Danil already created")

        evelina, created = User.objects.get_or_create(
            email="evelina@mail.ru",
            id_kfu=0,
            name="Evelina",
            last_name="Derezhenko",
            is_staff=True,
            is_superuser=True,
            username="EVDerezhenko",
        )
        if created:
            evelina.set_password("K5FJ79LuPGszU4TadgwvEm")
            evelina.save()
            print("Evelina superuser created")
        else:
            print("Evelina already created")

        tatyana, created = User.objects.get_or_create(
            email="tatyana@mail.ru",
            id_kfu=0,
            name="Tatyana",
            last_name="Khalopova",
            is_staff=True,
            is_superuser=True,
            username="TAKhalopova",
        )
        if created:
            tatyana.set_password("K5FJ79LuPGszU4TadgwvEm")
            tatyana.save()
            print("Tatyana superuser created")
        else:
            print("Tatyana already created")

        gokay, created = User.objects.get_or_create(
            email="gokay@mail.ru",
            id_kfu=0,
            name="Gokay",
            last_name="Ozdemir",
            is_staff=True,
            is_superuser=True,
            username="GokOzdemir",
        )
        if created:
            gokay.set_password("K5FJ79LuPGszU4TadgwvEm")
            gokay.save()
            print("Gokay superuser created")
        else:
            print("Gokay already created")

        artur, created = User.objects.get_or_create(
            email="artur@mail.ru",
            id_kfu=0,
            name="Artur",
            last_name="Atnagulov",
            is_staff=True,
            is_superuser=True,
            username="ArtAAtnagulov",
        )
        if created:
            artur.set_password("K5FJ79LuPGszU4TadgwvEm")
            artur.save()
            print("Artur superuser created")
        else:
            print("Artur already created")

        rasim, created = User.objects.get_or_create(
            email="rasim@mail.ru",
            id_kfu=0,
            name="Rasim",
            last_name="Garipov",
            is_staff=True,
            is_superuser=True,
            username="RasilGaripov",
        )
        if created:
            rasim.set_password("K5FJ79LuPGszU4TadgwvEm")
            rasim.save()
            print("Rasim superuser created")
        else:
            print("Rasim already created")

import random
from django.core.management.base import BaseCommand
from faker import Faker
from store.models import Product


class Command(BaseCommand):
    help = "Seed database with fake products"

    def handle(self, *args, **kwargs):
        Product.objects.all().delete()

        fake = Faker()

        for i in range(1, 101):
            Product.objects.create(
                name=fake.unique.word().capitalize() + " " + fake.word().capitalize(),
                description=fake.text(max_nb_chars=200),
                price=random.randint(100, 5000),
                stock=random.randint(1, 50),
                image=f"https://picsum.photos/seed/{i}/400/400"
            )

        self.stdout.write(self.style.SUCCESS("Successfully seeded 100 products!"))

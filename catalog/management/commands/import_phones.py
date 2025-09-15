import csv
from decimal import Decimal
from datetime import datetime
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from catalog.models import Phone


class Command(BaseCommand):
    help = "Import phones from CSV"

    def handle(self, *args, **options):
        with open("phones.csv", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                phone = Phone(
                    id=int(row["id"]),
                    name=row["name"],
                    price=Decimal(row["price"]),
                    image=row["image"],
                    release_date=datetime.strptime(row["release_date"], "%Y-%m-%d").date(),
                    lte_exists=(row["lte_exists"].lower() == "true"),
                    slug=slugify(row["name"]),
                )
                phone.save()
        self.stdout.write(self.style.SUCCESS("Phones imported successfully"))

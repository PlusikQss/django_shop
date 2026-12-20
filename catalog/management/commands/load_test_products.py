from django.core.management import call_command
from django.core.management.base import BaseCommand
from catalog.models import Product


class Command(BaseCommand):
    help = "Удаляет все продукты и загружает тестовые данные из фикстур"

    def handle(self, *args, **options):
        self.stdout.write("Удаляем все существующие продукты...")
        Product.objects.all().delete()

        self.stdout.write("Загружаем категории и продукты из фикстур...")
        call_command("loaddata", "categories.json", verbosity=0)
        call_command("loaddata", "products.json", verbosity=0)

        self.stdout.write(self.style.SUCCESS("Тестовые продукты успешно загружены!"))
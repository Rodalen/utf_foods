from django.core.management.base import BaseCommand
from foods.models import Food
from foods.models import FoodCategory


class Command(BaseCommand):
    def handle(self, *args, **options):
        if FoodCategory.objects.exists():
            return

        main_dishes = FoodCategory.objects.create(
            name_ru='Основные блюда', order_id=1,
        )
        Food.objects.create(
            name_ru='Картошка', code=11, internal_code=1,
            cost='10.00', category=main_dishes, is_published=True,
        )
        Food.objects.create(
            name_ru='Котлета', code=12, internal_code=2,
            cost='10.00', category=main_dishes, is_published=True,
        )

        salads = FoodCategory.objects.create(
            name_ru='Салаты', name_en='Salads', name_ch='沙拉', order_id=2,
        )
        Food.objects.create(
            name_ru='Цезарь', code=21, internal_code=3,
            cost='10.00', category=salads, is_published=False,
        )
        Food.objects.create(
            name_ru='Оливье', code=22, internal_code=4,
            cost='10.00', category=salads, is_published=False,
        )

        FoodCategory.objects.create(
            name_ru='Десерты', order_id=3,
        )

        drinks = FoodCategory.objects.create(
            name_ru='Напитки', order_id=4,
        )
        Food.objects.create(
            name_ru='Вода', code=41, internal_code=5,
            cost='10.00', category=drinks, is_published=True,
        )
        Food.objects.create(
            name_ru='Сок', code=42, internal_code=6,
            cost='10.00', category=drinks, is_published=False,
        )

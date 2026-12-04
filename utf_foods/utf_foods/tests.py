from rest_framework.test import APIClient
from rest_framework.test import APITestCase

from foods.models import Food
from foods.models import FoodCategory


class FoodsTests(APITestCase):
    def setUp(self):
        self.client = APIClient()

        self.published_category = FoodCategory.objects.create(name_ru='Основные блюда')
        Food.objects.create(name_ru='Картошка', code=1, cost='10.00',
                            category=self.published_category, is_published=True)
        Food.objects.create(name_ru='Котлета', code=2, cost='10.00',
                            category=self.published_category, is_published=False)

        self.unpublished_category = FoodCategory.objects.create(name_ru='Салаты')
        Food.objects.create(name_ru='Цезарь', code=3, cost='10.00',
                            category=self.unpublished_category, is_published=False)

        self.empty_category = FoodCategory.objects.create(name_ru='Десерты')

    def test_categories(self):
        response = self.client.get('/api/v1/foods/')
        assert response.status_code == 200
        names = [category['name_ru'] for category in response.data]
        assert 'Основные блюда' in names
        assert 'Салаты' not in names
        assert 'Десерты' not in names

    def test_foods(self):
        response = self.client.get('/api/v1/foods/')
        assert len(response.data[0]['foods']) == 1
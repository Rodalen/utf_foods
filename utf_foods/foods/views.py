from django.db.models import Exists
from django.db.models import OuterRef
from django.db.models import Prefetch
from rest_framework.generics import ListAPIView

from .models import Food
from .models import FoodCategory
from .serializers import FoodCategorySerializer


class FoodsListView(ListAPIView):
    serializer_class = FoodCategorySerializer

    def get_queryset(self):
        published_foods = Food.objects.filter(
            category=OuterRef("pk"),
            is_published=True,
        )
        categories = FoodCategory.objects.annotate(
            has_published=Exists(published_foods)
        ).prefetch_related(
            Prefetch(
                'food',
                queryset=Food.objects.filter(is_published=True),
                to_attr='published_foods',
            ),
        ).filter(has_published=True)
        return categories

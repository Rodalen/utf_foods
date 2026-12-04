from django.urls import include
from django.urls import path

from foods.views import FoodsListView


url_v1 = [
    path('foods/', FoodsListView.as_view(), name='foods-list'),
]

urlpatterns = [
    path('v1/', include(url_v1)),
]

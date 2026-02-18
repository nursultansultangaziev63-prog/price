# products/urls.py
from django.urls import path
from . import views

app_name = 'products'  # обязательно, если используешь namespace

urlpatterns = [
    path('<int:id>/', views.product_detail, name='product_detail'),
]

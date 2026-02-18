from django.shortcuts import render, get_object_or_404
from .models import Product  # если models.py есть

def home(request):
    products = Product.objects.all()
    return render(request, 'products/home.html', {'products': products})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'products/product_detail.html', {'product': product})

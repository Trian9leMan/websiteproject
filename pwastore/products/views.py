from django.shortcuts import render
from django.views.generic import ListView #new
from .models import Product, Category #new

# Create your views here.
class Home(ListView):
    model = Product
    template_name = 'products/home.html'
    context_object_name = 'all_products_list'
    def get_queryset(self):
        return Product.objects.filter(category__title='Homepage')

class Mens(ListView):
    model = Product
    template_name = 'products/mens.html'
    context_object_name = 'mens_clothing_list'
    def get_queryset(self):
        return Product.objects.filter(category__title='Mens')

class Womens(ListView):
    model = Product
    template_name = 'products/womens.html'
    context_object_name = 'womens_clothing_list'
    def get_queryset(self):
        return Product.objects.filter(category__title='Womens')

class Childrens(ListView):
    model = Product
    template_name = 'products/childrens.html'
    context_object_name = 'childrens_clothing_list'
    def get_queryset(self):
        return Product.objects.filter(category__title='Childrens')
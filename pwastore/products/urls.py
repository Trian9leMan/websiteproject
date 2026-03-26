from django.urls import path
from cart.views import add_to_cart, CartListView, increase_cart, decrease_cart # new
app_name = 'mainapp'
from .views import Home, Mens, Womens, Childrens

urlpatterns = [
   path('', Home.as_view(), name = 'home'),
   path('cart/<slug>', add_to_cart, name = 'cart'),
   path('increase/<slug>', increase_cart, name='increase-cart'),
   path('decrease/<slug>', decrease_cart, name='decrease-cart'),
   path('cart/', CartListView.as_view(), name = 'cart-home'),
   path('mens/', Mens.as_view(), name = 'mens'),
   path('womens/', Womens.as_view(), name = 'womens'),
   path('childrens/', Childrens.as_view(), name = 'childrens')
]
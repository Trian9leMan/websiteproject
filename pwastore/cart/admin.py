from django.contrib import admin
from .models import Cart # new


# Register your models here.
# admin.site.register(Cart)
@admin.register(Cart) # new
class CartAdmin(admin.ModelAdmin):
   list_display = ('user','item','quantity')
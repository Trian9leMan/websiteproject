from django.contrib import admin
from django.urls import path, include #new
from django.conf import settings #new
from django.conf.urls.static import static #new


urlpatterns = [
   path('', include('products.urls', namespace='mainapp')), #new
   path('admin/', admin.site.urls),
   path('accounts/', include('django.contrib.auth.urls')),
   path('accounts/', include('accounts.urls')),
]+ static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
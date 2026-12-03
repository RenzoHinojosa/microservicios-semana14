from django.urls import path
from catalog.views import health, metrics, products
urlpatterns = [path("health/", health), path("metrics/", metrics), path("api/catalog/products/", products)]

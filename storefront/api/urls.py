from django.urls import path

from .views import product_detail, product_list


urlpatterns = [
    path('products/', product_list, name='product-list'),
    path('products/<str:product_id>/', product_detail, name='product-detail'),
]

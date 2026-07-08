from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list),
    path('add/', views.add_product),
    path('update/<int:id>/', views.update_product),
    path('delete/<int:id>/', views.delete_product),
]
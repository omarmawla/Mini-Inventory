from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add-product/', views.add_product, name='add_product'),
    path('movements/', views.movement_ledger, name='movement_ledger'),
    path('stock-movement/', views.stock_movement, name='stock_movement'),
]
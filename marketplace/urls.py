from django.urls import path
from . import views

urlpatterns = [
    path('', views.item_list, name='marketplace_home'),
    path('item/<int:pk>/', views.item_detail, name='item_detail'),
    path('item/new/', views.item_create, name='item_create'),
    path('item/<int:pk>/edit/', views.item_update, name='item_update'),
    path('item/<int:pk>/delete/', views.item_delete, name='item_delete'),
    path('item/<int:pk>/buy/', views.buy_item, name='buy_item'),
]
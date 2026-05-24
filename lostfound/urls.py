from django.urls import path
from . import views

urlpatterns = [
    path('', views.lostfound_home, name='lostfound_home'),
    path('lost/new/', views.post_lost, name='post_lost'),
    path('found/new/', views.post_found, name='post_found'),
    path('lost/<int:pk>/found/', views.mark_lost_found, name='mark_lost_found'),
    path('found/<int:pk>/returned/', views.mark_found_returned, name='mark_found_returned'),
    path('lost/<int:pk>/delete/', views.delete_lost, name='delete_lost'),
    path('found/<int:pk>/delete/', views.delete_found, name='delete_found'),
]
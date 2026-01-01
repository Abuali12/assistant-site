from django.urls import path
from . import views

urlpatterns =[
    path('', views.locations, name='locations'),
    path('add_location', views.add_location, name='add_location'),
    path('edit_location/<str:location_name>/', views.edit_location, name='edit_location'),
    path('delete_location/<str:location_name>/', views.delete_location, name='delete_location'),
    path('location/<str:location_name>/', views.location, name='location'),
    path('clear', views.clear, name='clear'),
]
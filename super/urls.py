from django.urls import path
from . import views

urlpatterns =[
    path('super_books', views.super_books, name='super_books'),
    path('super_events', views.super_events, name='super_events'),
    path('super_locations', views.super_locations, name='super_locations'),
]
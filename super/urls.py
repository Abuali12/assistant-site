from django.urls import path
from . import views

urlpatterns =[
    path('', views.super_index, name='super_index'),
    path('super_books', views.super_books, name='super_books'),
    path('super_events', views.super_events, name='super_events'),
    path('super_activities', views.super_activities, name='super_activities'),
    path('add_activity', views.add_activity, name='add_activity'),
    path('edit_activity/<str:activity_name>', views.edit_activity, name='edit_activity'),
    path('delete_activity/<str:activity_name>', views.delete_activity, name='delete_activity'),
    path('super_locations', views.super_locations, name='super_locations'),
]
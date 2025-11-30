from django.urls import path
from . import views

urlpatterns =[
    path('', views.events, name='events'),
    path('add_event/', views.add_event, name='add_event'),
    path('not_organizer/', views.not_organizer, name='not_organizer'),
    path('myevents', views.myevents, name='myevents'),
    path('edit_event/<str:event_name>', views.edit_event, name='edit_event'),    
    path('delete_event/<str:event_name>', views.delete_event, name='delete_event'),
    path('event/<str:event_name>/', views.event, name='event'),
    ] 
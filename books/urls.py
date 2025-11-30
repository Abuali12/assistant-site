from django.urls import path
from . import views

urlpatterns =[
    path('', views.books, name='books'),
    path('add_book/', views.add_book, name='add_book'),
    path('mybooks/', views.mybooks, name='mybooks'),
    path('not_teacher/', views.not_teacher, name='not_teacher'),
    path('mylessons/<str:book_title>/', views.mylessons, name='mylessons'),
    path('book/<str:book_title>/', views.book, name='book'),
    path('edit_book/<str:book_title>/', views.edit_book, name='edit_book'),
    path('delete_book/<str:book_title>/', views.delete_book, name='delete_book'),
    path('add_lesson/<str:book_title>/', views.add_lesson, name='add_lesson'),
    path('edit_lesson/<str:lesson_title>/' ,views.edit_lesson, name='edit_lesson'),
    path('delete_lesson/<str:lesson_title>/' ,views.delete_lesson, name='delete_lesson'),
    path('<str:book_title>/<str:lesson_title>/' ,views.lesson, name='lesson'),
]
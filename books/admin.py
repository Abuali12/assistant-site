from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Book, Lesson
# Register your models here.



@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display= ['title', 'author']

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display= ['title', 'order']


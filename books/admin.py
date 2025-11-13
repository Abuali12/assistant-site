from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Book, Line, Voice
# Register your models here.

@admin.register(Line)
class LineAdmin(admin.ModelAdmin):
    list_filter= ['book']

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display= ['title', 'author']

@admin.register(Voice)
class VoiceAdmin(admin.ModelAdmin):
    list_display= ['title']
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from locations.models import Location
from events.models import Event
from books.models import Book

# Static pages (like home, about, contact)
class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'monthly'

    def items(self):
        return ['index', 'about', 'contact']  # replace with your url names

    def location(self, item):
        return reverse(item)


# Locations app
class LocationSitemap(Sitemap):
    priority = 0.7
    changefreq = 'weekly'

    def items(self):
        return Location.objects.all()

    def location(self, obj):
        return obj.get_absolute_url()  # Make sure your model has get_absolute_url()


# Events app
class EventSitemap(Sitemap):
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return Event.objects.all()

    def location(self, obj):
        return obj.get_absolute_url()


# Books app
class BookSitemap(Sitemap):
    priority = 0.6
    changefreq = 'monthly'

    def items(self):
        return Book.objects.all()

    def location(self, obj):
        return obj.get_absolute_url()

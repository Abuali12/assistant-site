from django.shortcuts import render

# Create your views here.
def super_books(request):
    return render(request, 'super_books.html')

def super_events(request):
    return render(request, 'super_events.html')

def super_locations(request):
    return render(request, 'super_locations.html')

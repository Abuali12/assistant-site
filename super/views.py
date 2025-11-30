from django.shortcuts import render, redirect, get_object_or_404
from locations.models import Location
from events.models import Event, Activity
from books.models import Book

# Create your views here.
def super_index(request):
    return render(request, 'super/super_index.html')

def super_books(request):
    books= Book.objects.all()
    context= {'books':books}
    return render(request, 'super/super_books.html', context)

def super_activities(request):
    activities= Activity.objects.all()
    context= {'activities': activities}
    return render(request, 'super/super_activities.html', context)

def add_activity(request):
    return render(request, 'super/add_activity.html')

def edit_activity(request, activity_name):
    activity= get_object_or_404(Activity, name=activity_name)
    context={'activity': activity}
    return render(request, 'super/edit_activity.html', context)

def delete_activity(request, activity_name):
    activity= get_object_or_404(Activity, name=activity_name)
    activity.delete()
    return redirect('super_activities')

def super_events(request):
    events= Event.objects.all()
    context= {'events':events}
    return render(request, 'super/super_events.html', context)

def super_locations(request):
    locations= Location.objects.all()
    context= {'locations': locations}
    return render(request, 'super/super_locations.html', context)

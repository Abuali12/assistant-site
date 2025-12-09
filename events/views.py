from django.shortcuts import render, redirect, get_object_or_404
from .models import Event, Activity
from login.models import Profile
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .forms import EventForm
import os
# Create your views here.

def events(request):
    myevents= Event.objects.all()

    return render(request, 'events/events.html', {'events':myevents})

def event(request, event_name):
    event=get_object_or_404(Event, title= event_name)
    context= {'event': event}
    return render(request, 'events/event.html', context)

@login_required
def myevents(request):
    events= Event.objects.filter(organizer=request.user)
    context= {'events':events}
    return render(request, 'events/myevents.html', context)

@login_required
def add_event(request):
    profile= Profile.objects.get(user= request.user)
    if request.method == 'POST':
        form= EventForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            event= form.save(commit=False)
            event.organizer= request.user
            profile.is_organizer= True
            profile.save()
            event.save()
            form.save_m2m()
            return redirect('events')
    else:
        form= EventForm(user= request.user)

    return render(request, 'events/add_event.html', {'form': form})

@login_required
def edit_event(request, event_name):
    event= get_object_or_404(Event, title=event_name)
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, user=request.user, instance= event)
        if form.is_valid():
            event= form.save(commit=False)
            event.organizer= request.user
            event.save()
            form.save_m2m()
            return redirect('myevents')
    else:
        form= EventForm(user= request.user, instance= event)

    context= {'event': event, 'form': form}
    return render(request, 'events/edit_event.html', context)

@login_required
def not_organizer(request):
    profile= Profile.objects.get(user= request.user)
    profile.is_organizer= False
    profile.save()
    return redirect('index')

@login_required
@require_POST
def delete_event(request, event_name):
    event= get_object_or_404(Event, title=event_name)
    image_path= event.event_img.path if event.event_img else None
    event.delete()
    if image_path and os.path.exists(image_path):
        os.remove(image_path)
    return redirect('myevents')
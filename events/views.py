from django.shortcuts import render, redirect, get_object_or_404
from .models import Event, Activity
from django.contrib.auth.decorators import login_required
from .forms import EventForm
from datetime import datetime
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
    if request.method == 'POST':
        form= EventForm(request.POST, user=request.user)
        if form.is_valid():
            event= form.save(commit=False)
            date= form.cleaned_data['event_date']
            time= form.cleaned_data['event_time']
            event.starting= datetime.combine(date,time)
            event.organizer= request.user
            event.save()
            return redirect('events')
    else:
        form= EventForm(user= request.user)

    return render(request, 'events/add_event.html', {'form': form})

@login_required
def edit_event(request, event_name):
    event= Event.objects.get(title=event_name)
    return render(request, 'events/edit_event.html')

@login_required
def delete_event(request, event_name):
    event= Event.objects.get(title=event_name)
    event.delete()
    return redirect('home')
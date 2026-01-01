from django.shortcuts import render,redirect,get_object_or_404
from .models import Location
from .forms import LocationForm
from django.contrib.auth.decorators import login_required


# Create your views here.
def locations(request):
    locations= Location.objects.all()
    search= request.GET.get('search')
    state= request.GET.get('state')
    city= request.GET.get('city')
    hood= request.GET.get('hood')

    if search:
        locations= locations.filter(name__icontains=search)
    if state:
        locations= locations.filter(state__icontains=state)
    if city:
        locations= locations.filter(city__icontains=city)
    if hood:
        locations= locations.filter(hood__icontains=hood)
    return render(request, 'locations/locations.html', {'locations': locations})

def clear(request):
    if request.method =='POST':
        return redirect('locations')

def location(request, location_name):
    location= get_object_or_404(Location, name=location_name)
    events= location.events.all()
    context= {'location':location, 'events': events}
    return render(request, 'locations/location.html', context)

@login_required
def add_location(request):
    if request.method == 'POST':
        form= LocationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('locations')
    else:
        form= LocationForm()

    return render(request, 'locations/add_location.html', {'form': form})

@login_required
def edit_location(request, location_name):
    location= get_object_or_404(Location, name= location_name)
    context= {'location':location}
    return render(request, 'locations/edit_location.html')

@login_required
def delete_location(request, location_name):
    location= get_object_or_404(Location,name=location_name)
    location.delete()
    location.save()
    return redirect('locations')
from django.shortcuts import render
from django.contrib import messages

# Create your views here.

def profile(request):
    return render(request, 'login/profile.html')

    


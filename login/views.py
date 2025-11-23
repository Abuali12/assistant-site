from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages

# Create your views here.
def login_view(request):
    if request.method == "POST":
        username= request.POST['username']
        password= request.POST['password']
        user= authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request,'invalid username or password')
            return redirect('login')

    return render(request, 'login/login.html')

def signup(request):
    if request.method =="POST":
        username= request.POST['username']
        email= request.POST['email']
        password= request.POST['password']
        confirm= request.POST['confirm password']
        if password != confirm:
            messages.error(request,'passwords do not match')
            return redirect('signup')
        
        elif User.objects.filter(username=username).exists():
            messages.error(request,'Username already exists')
            return redirect('signup')
        else:
            user= User.objects.create_user(username=username,email=email,password=password)
            user.save()
            messages.success(request, 'signup successful you can now login')
            return redirect('login')

    return render(request, 'login/signup.html')

def profile(request):
    return render(request, 'login/profile.html')

def logout_view(request):
    logout(request)
    return redirect('login')
    


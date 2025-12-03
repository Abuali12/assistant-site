from allauth.account.adapter import DefaultAccountAdapter
from django.urls import reverse
from .models import Profile
from django.shortcuts import redirect

# class MyAdapter(DefaultAccountAdapter):
#     def get_login_redirect_url(self, request):
#         user= request.user
#         profile,_=Profile.objects.get_or_create(user=user)
#         if profile.is_organizer:
#             return redirect('index')
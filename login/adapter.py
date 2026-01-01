from allauth.account.adapter import DefaultAccountAdapter
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from .models import Profile
from django.shortcuts import redirect

class MyAdapter(DefaultAccountAdapter):
    def get_message(self, request, message_key):
        messages_ar={
            'account_created':_('تم إنشاء الحساب بنجاح'),
            _('تم تسجيل الدخول بنجاح'):'login_success',
            _('تم تسجيل الخروج بنجاح'):'logout',
        }
        return messages_ar.get(message_key, super().get_message(request, message_key))
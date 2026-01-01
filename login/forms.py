from allauth.account.forms import LoginForm, SignupForm
from django.utils.translation import gettext_lazy as _

class ArabicLoginForm(LoginForm):
    error_messages= {
        'invalid_login':_('اسم المستخدم أو كلمة المرور غير صحيحة'),
        'inactive':_('هذا الحساب غير مفعل')
    }

class ArabicSignupForm(SignupForm):
    error_messages= {
        'email_taken': _('اسم المستخدم مأخوذ مسبقا'),
        'password_mismatch': _('كلمتا السر غير متطابقتين'),
        'password_too_short': _('كلمة السر قصيرة جدا'),        
        'password_too_common': _('كلمة السر شائعة جدا'),        
        'password_entirely_numeric': _('يجب أن تحتوي كلمة السر على أرقام و أحرف'),        
        'username_taken': _('اسم المستخدم مأخوذ مسبقا'),        
        'invalid': _('هذا الحساب غير مفعل'),        
        'required': _('هذا الحقل مطلوب'),        
    }
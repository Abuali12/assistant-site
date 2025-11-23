from django.db import models
from django.contrib.auth.models import User
from locations.models import Location
from django.utils.translation import gettext_lazy as _

# Create your models here.

class Activity(models.Model):
    name= models.CharField(max_length=100, verbose_name=_('نوع النشاط'))
    description= models.TextField(blank=True, verbose_name=_('وصف النشاط'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name=_('النشاط')
        verbose_name_plural=_('الأنشطة')


class Event(models.Model):
    title= models.CharField(max_length=200, verbose_name=_('اسم الفعالية'))
    description= models.TextField(verbose_name=_('وصف الفعالية'))
    organizer= models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('اسم المنظم'), related_name='organizers')
    teacher= models.CharField(max_length=200, verbose_name=_('اسم المدرس'),blank=True, null=True)
    event_img= models.ImageField(upload_to='event_imgs',verbose_name=_('صورة الفعالية'), blank=True, null=True)
    location= models.ForeignKey(Location, on_delete=models.CASCADE, verbose_name=_('المكان'), related_name='events')
    activity_type=models.ForeignKey(Activity,on_delete=models.PROTECT, verbose_name=_('نوع الفعالية'), related_name='type')
    starting= models.DateTimeField(verbose_name=_('وقت البدء'), blank=True, null= True)
    ending= models.DateTimeField(blank=True, null=True, verbose_name=_('وقت الإنتهاء'))
    is_recusive= models.BooleanField(default=False, verbose_name=_('فعالية مكررة'))

    class Meta:
        verbose_name=_('الفعالية')
        verbose_name_plural=_('الفعاليات')

    def __str__(self):
        return self.title


from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.
class Location(models.Model):
    name=models.CharField(max_length=100, verbose_name=_('الاسم'))
    state= models.CharField(max_length=300, verbose_name=_('الولاية'), blank=True, null=True)
    city= models.CharField(max_length=300, verbose_name=_('المدينة'), blank=True, null=True)
    hood= models.CharField(max_length=300, verbose_name=_('الحي'), blank=True, null=True)
    latitude= models.FloatField(verbose_name=_('خط الطول'))
    longitude= models.FloatField(verbose_name=_('خط العرض'))
    contact= models.CharField(max_length=200, verbose_name=_('رقم التواصل'), blank=True, null=True)

    class Meta:
        verbose_name=_('الموقع')
        verbose_name_plural=_('المواقع')

    def __str__(self):
        return self.name


from django.db import models
from django.utils.translation import gettext_lazy as _
# Create your models here.
class Book(models.Model):
    title= models.CharField(max_length=50,unique=True, verbose_name=_("عنوان الكتاب"))
    author= models.CharField(max_length=50, verbose_name=_("اسم الكاتب"))
    image= models.ImageField(blank=True, null=True, verbose_name=_("صورة الكتاب"), upload_to='photos/%y/%m/%d')
    description= models.TextField(blank=True, null=True, verbose_name=_("وصف الكتاب"))
    class Meta:
        verbose_name=_("الكتاب")
        verbose_name_plural=_("الكتب")
    def __str__(self):
        return f"{self.title}"

class Voice(models.Model):
    title= models.CharField(max_length=50, blank=True, verbose_name=_('اسم التسجيل'))
    audio= models.FileField(upload_to='audio/', blank=True, null=True, verbose_name=_('التسجيل'))

    class Meta:
        verbose_name=_("التسجيل")
        verbose_name_plural=_("التسجيلات")
    def __str__(self):
        return self.title


class Line(models.Model):
    book= models.ForeignKey(Book, on_delete=models.CASCADE, related_name='lines', verbose_name=_("الكتاب"))
    voice= models.ForeignKey(Voice, on_delete=models.PROTECT,related_name='lines',blank=True ,null=True, verbose_name=_(" التسجيل"))
    is_header=models.BooleanField(verbose_name=_('ترويسة'), default=False)
    order= models.PositiveIntegerField( verbose_name=_("ترتيب السطر"))
    line= models.TextField( verbose_name=_("السطر"))

    class Meta:
        verbose_name=_("السطر")
        verbose_name_plural=_("الأسطر")
        ordering= ['book','order']

    def __str__(self):
        return f"{self.order}- {self.line[:30]}"


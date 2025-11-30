from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError
# Create your models here.
class Book(models.Model):
    title= models.CharField(max_length=50,unique=True, verbose_name=_("عنوان الكتاب"))
    author= models.CharField(max_length=50, verbose_name=_("اسم الكاتب"))
    image= models.ImageField(blank=True, null=True, verbose_name=_("صورة الكتاب"), upload_to='photos/%y/%m/%d')
    description= models.TextField(blank=True, null=True, verbose_name=_("وصف الكتاب"))
    book_organizer= models.ForeignKey(User, on_delete=models.CASCADE,related_name='connected_book', verbose_name=_('اسم المنظم'), null=True)
    teacher= models.CharField(max_length=100, verbose_name=_('اسم المدرس'), null=True)
    class Meta:
        verbose_name=_("الكتاب")
        verbose_name_plural=_("الكتب")
    def __str__(self):
        return f"{self.title}"
    

# def media_validator(media):  # validators=[media_validator]
#     if not media.type.startswith('video/', 'audio/'):
#         raise ValidationError('يسمح فقط بالملفات الصوتية والفيدوهات.')
    
class Lesson(models.Model):
    book= models.ForeignKey(Book, on_delete=models.CASCADE, related_name='lessons', verbose_name=_('الكتاب'))
    title= models.CharField(max_length=200, verbose_name=_('عنوان الدرس'))
    content= models.TextField(verbose_name=_('المحتوى'))
    order=models.PositiveIntegerField(verbose_name=_('ترتيب الدرس'), blank=True, null=True)
    extra= models.TextField(verbose_name=_('شرح إضافي'), blank=True, null=True)
    audio= models.FileField(upload_to='audio/', verbose_name=_('شرح صوتي'), blank=True, null=True )
    video= models.FileField(upload_to='video/', verbose_name=_('مقطع فيديو'), blank=True, null=True)

    class Meta:
        ordering= ['order']
        verbose_name=_('الدرس')
        verbose_name_plural= _('الدروس')

    def __str__(self):
        return f'{self.book.title}- {self.title}'

# class Voice(models.Model):
#     title= models.CharField(max_length=50, blank=True, verbose_name=_('اسم التسجيل'))
#     audio= models.FileField(upload_to='audio/', blank=True, null=True, verbose_name=_('التسجيل'))

#     class Meta:
#         verbose_name=_("التسجيل")
#         verbose_name_plural=_("التسجيلات")
#     def __str__(self):
#         return self.title


# class Line(models.Model):
#     book= models.ForeignKey(Book, on_delete=models.CASCADE, related_name='lines', verbose_name=_("الكتاب"))
#     voice= models.ForeignKey(Voice, on_delete=models.PROTECT,related_name='lines',blank=True ,null=True, verbose_name=_(" التسجيل"))
#     is_header=models.BooleanField(verbose_name=_('ترويسة'), default=False)
#     order= models.PositiveIntegerField( verbose_name=_("ترتيب السطر"))
#     line= models.TextField( verbose_name=_("السطر"))

#     class Meta:
#         verbose_name=_("السطر")
#         verbose_name_plural=_("الأسطر")
#         ordering= ['book','order']

#     def __str__(self):
#         return f"{self.order}- {self.line[:30]}"


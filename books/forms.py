from django import forms
from .models import Book, Lesson
from django.utils.translation import gettext_lazy as _

class BookForm(forms.ModelForm):

    class Meta:
        model= Book
        fields= '__all__'

    def __init__(self, *args, **kwargs):
        user= kwargs.pop('user', None)

        super().__init__(*args,**kwargs)

        if user:
            self.fields['book_organizer'].initial= user
            self.fields['book_organizer'].disabled= True

class LessonForm(forms.ModelForm):
    class Meta:
        model=Lesson
        exclude= ['book']


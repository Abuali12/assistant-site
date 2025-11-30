from django import forms
from .models import Event
from django.utils.translation import gettext_lazy as _


class EventForm(forms.ModelForm):

    class Meta:
        model= Event
        fields= '__all__'
        widgets={
            'days': forms.CheckboxSelectMultiple,
        }

    def __init__(self, *args, **kwargs):
        user= kwargs.pop('user', None)
        super().__init__(*args,**kwargs)

        if user:
            self.fields['organizer'].initial= user
            self.fields['organizer'].disabled= True

        if 'starting' in self.fields:
            self.fields['starting'].widget= forms.DateInput(attrs={'type':'datetime-local'})
            self.fields['ending'].widget= forms.DateInput(attrs={'type':'datetime-local'})

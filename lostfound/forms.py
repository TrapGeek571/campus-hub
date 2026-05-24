from django import forms
from datetime import date, timedelta
from .models import LostItem, FoundItem


class LostItemForm(forms.ModelForm):
    class Meta:
        model = LostItem
        fields = ['title', 'description', 'location', 'date_lost', 'image']
        widgets = {
            'date_lost': forms.DateInput(attrs={
                'type': 'date',
                'max': str(date.today()),
                'min': str(date.today() - timedelta(days=365)),
            }),
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class FoundItemForm(forms.ModelForm):
    class Meta:
        model = FoundItem
        fields = ['title', 'description', 'location', 'date_found', 'image']
        widgets = {
            'date_found': forms.DateInput(attrs={
                'type': 'date',
                'max': str(date.today()),
                'min': str(date.today() - timedelta(days=365)),
            }),
            'description': forms.Textarea(attrs={'rows': 4}),
        }
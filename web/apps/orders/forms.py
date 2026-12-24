from django import forms
from .models import Order


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'subject',
            'assignment_title',
            'description',
            'deadline'
        ]

        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }
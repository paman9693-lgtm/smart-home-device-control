from django import forms

from .models import Device


class DeviceForm(forms.ModelForm):
    class Meta:
        model = Device
        fields = ['name', 'category']
        labels = {
            'name': 'Device ka naam',
            'category': 'Device ka type',
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Jaise: Bedroom light',
                'maxlength': 80,
            }),
        }

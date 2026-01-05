from django import forms
from .models import OrganismEmployee, Organism, Position


class OrganismEmployeeForm(forms.ModelForm):
    class Meta:
        model = OrganismEmployee
        fields = ['organism', 'firstName', 'lastName', 'email', 'phoneNumber', 'position', 'address', 'nationalId', 'isActive']
        widgets = {
            'organism': forms.Select(attrs={'class': 'form-control'}),
            'firstName': forms.TextInput(attrs={'class': 'form-control'}),
            'lastName': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phoneNumber': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.Select(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'nationalId': forms.TextInput(attrs={'class': 'form-control'}),
            'isActive': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

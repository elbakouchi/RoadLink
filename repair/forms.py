from django import forms
from .models import Maintenance, Intervention

class MaintenanceForm(forms.ModelForm):
    class Meta:
        model = Maintenance
        fields = ('vehicle', 'intervention', 'cost', 'provider', 'status', 'createdBy')
        widgets = {
            'vehicle': forms.Select(attrs={'class': 'form-control'}),
            'intervention': forms.Select(attrs={'class': 'form-control'}),
            'cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'provider': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'createdBy': forms.Select(attrs={'class': 'form-control'}),
        }

class InterventionForm(forms.ModelForm):
    class Meta:
        model = Intervention
        fields = ('name',)
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }

class RepairForm(forms.Form):
    """Legacy form for backward compatibility"""
    issue = forms.CharField(max_length=1000, widget=forms.Textarea(attrs={'class': 'form-control'}))
    vehicle = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))

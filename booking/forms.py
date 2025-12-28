from django import forms
from .models import Book
from django.db.models import Prefetch


class BookForm(forms.ModelForm):
    startDate = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'date'}))
    endDate = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'date'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Limit choices to available vehicles to avoid loading too many objects and cursor issues
        # Use select_related to optimize the parking relationship
        self.fields['vehicle'].queryset = self.fields['vehicle'].queryset.filter(
            vehicle_status__in=['NB', 'A']
        ).select_related('parking')[:100]  # Limit to 100 vehicles and use select_related

    class Meta:
        model = Book
        fields = ('source', 'destination', 'startDate', 'endDate', 'securityDeposit', 'discountId', 'vehicle',)

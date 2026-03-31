from django import forms
from .models import Guest, FastPass, Attraction, TimeSlot
 
 
class GuestLookupForm(forms.Form):
    """Form to find a guest by email."""
    email = forms.EmailField(
        label="Your Email",
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your email address',
            'class': 'form-input'
        })
    )
 
 
class FastPassBookingForm(forms.Form):
    """Form to select a time slot for booking."""
    time_slot = forms.ModelChoiceField(
        queryset=TimeSlot.objects.none(),  # Set dynamically in view
        label="Select Time",
        widget=forms.RadioSelect,
        empty_label=None
    )
    
    def __init__(self, attraction, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show active time slots for this attraction
        self.fields['time_slot'].queryset = TimeSlot.objects.filter(
            attraction=attraction,
            is_active=True
        ).order_by('start_time')

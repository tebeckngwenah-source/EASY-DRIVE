from django import forms
from .models import ContactMessage

SERVICE_CHOICES = [
    ('', '-- Select a Service --'),
    ("Driver's License Support", "Driver's License Support"),
    ("Vehicle Registration Support", "Vehicle Registration Support"),
    ("Residence Permit Assistance", "Residence Permit Assistance"),
    ("Passport Renewal Support", "Passport Renewal Support"),
    ("Work Permit Assistance", "Work Permit Assistance"),
    ("Document Translation", "Document Translation"),
    ("Notarization Guidance", "Notarization Guidance"),
    ("Appointment Booking Support", "Appointment Booking Support"),
    ("Visa Documentation Assistance", "Visa Documentation Assistance"),
    ("Other", "Other"),
]

COUNTRY_CHOICES = [
    ('', '-- Select Your Country --'),
    ('Spain', 'Spain'),
    ('Germany', 'Germany'),
    ('France', 'France'),
    ('Italy', 'Italy'),
    ('Netherlands', 'Netherlands'),
    ('Belgium', 'Belgium'),
    ('Portugal', 'Portugal'),
    ('Sweden', 'Sweden'),
    ('Norway', 'Norway'),
    ('Poland', 'Poland'),
    ('Switzerland', 'Switzerland'),
    ('United Kingdom', 'United Kingdom'),
    ('United States', 'United States'),
    ('Other', 'Other'),
]

class ContactForm(forms.ModelForm):
    service = forms.ChoiceField(choices=SERVICE_CHOICES, required=False)
    country = forms.ChoiceField(choices=COUNTRY_CHOICES, required=False)

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'country', 'service', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Full Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Email Address'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Phone / WhatsApp Number'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe the document service you need...',
                'rows': 5
            }),
        }
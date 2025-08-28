from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Booking, Profile

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(required=False)
    last_name = forms.CharField(required=False)
    email = forms.EmailField(required=False)

    class Meta:
        model = Profile
        fields = ('phone', 'city')

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ('num_seats',)
        widgets = {
            'num_seats': forms.NumberInput(attrs={'min': 1})
        }

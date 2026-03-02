from django import forms
from django.contrib.auth.models import User
from .models import Profile


# REGISTER FORM

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    profile_pic = forms.ImageField(required=False)
    contact_number = forms.CharField(max_length=15)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']


# USER UPDATE FORM
class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']


# PROFILE UPDATE FORM
class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_pic', 'contact_number']
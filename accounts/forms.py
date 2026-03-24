from django import forms
from django.contrib.auth.models import User
from .models import Profile

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password')
        p2 = cleaned_data.get('confirm_password')
        if p1 != p2:
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data


class BioForm(forms.ModelForm):
    last_donated = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})  # ← shows date picker
    )
    class Meta:
        model = Profile
        fields = ['blood_group', 'city', 'state', 'phone', 'is_available', 'last_donated', 'bio', 'profile_pic']
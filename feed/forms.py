from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['patient_name', 'blood_group', 'units_needed', 'hospital', 'location', 'urgency', 'description']
from django import forms
from .models import Chef, Testimonial

class ChefForm(forms.ModelForm):
    class Meta:
        model = Chef
        fields = ['name', 'specialty', 'bio', 'photo']


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = ['name', 'message', 'photo']

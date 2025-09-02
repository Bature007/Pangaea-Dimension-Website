from django import forms
from .models import Form


class Contactform(forms.ModelForm):
    class Meta:
        model=Form
        fields='__all__'

fullname=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
email=forms.CharField(widget=forms.EmailInput(attrs={'class':'form-control'}))
phone_number=forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
message=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
# images=forms.ImageField(widget=forms.ImageInput(attrs={'class':'form-control'}))

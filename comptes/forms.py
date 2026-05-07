from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class RegisterForm(UserCreationForm):
    
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'class': "input my-2 outline outline-purple-500 p-4"})
    )
    email = forms.EmailField(
        max_length=254,
        widget=forms.EmailInput(attrs={'class': 'input my-2 outline outline-purple-500 p-4'})
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'input my-2 outline outline-purple-500 p-4'})
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'input my-2 outline outline-purple-500 p-4'})
    )
    
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    
from .models import Profile 
from django import forms
from django.contrib.auth.models import User 



class UpdateUserForm(forms.ModelForm):
    
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'input my-2 outline outline-purple-500 p-4'}),
            'last_name': forms.TextInput(attrs={'class': 'input my-2 outline outline-purple-500 p-4'}),
            'email': forms.EmailInput(attrs={'class': 'input my-2 outline outline-purple-500 p-4'}),
        }


class ProfileUpdate(forms.ModelForm): 
    
    class Meta: 
        model = Profile
        exclude = ['user', 'name']
        widgets = {
            'photo': forms.FileInput(attrs={
            'class': 'file-input file-input-bordered w-full my-2'
            })
        }
    


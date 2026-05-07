from django.shortcuts import render, redirect, get_object_or_404
from .forms import *
from django.contrib.auth.models import User 
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout 
from django.contrib import messages 


def home(request):
    
    
    
    return render(request, 'comptes/home.html', {} )



def inscription(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save() 
        
            return redirect('login') 
    else:
        form = RegisterForm()
    return render(request, 'comptes/inscription.html', {'form': form})

 
def connexion(request):
    if request.method=='POST':
        username=request.POST.get('username')    
        password=request.POST.get('password') 
        user=authenticate(username=username, password=password)  
        if user is not None:
            login(request, user) 
            return redirect('home')  
        
    return render(request, 'comptes/connexion.html', {})



def log(request):
    
    logout(request) 
      
    return redirect('login')  






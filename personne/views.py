from django.shortcuts import render, redirect, get_object_or_404
from .models import Profile 
from .forms import * 
from django.contrib.auth.models import User 



#creation du profile
def create_profile(request):
    

    profile=get_object_or_404(Profile, user=request.user)
    
    
    return render(request, 'personne/profile.html', {'profile':profile})

       
def page(request):                 

    profile, created=Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        U_f = UpdateUserForm(request.POST, instance=request.user)
        P_f = ProfileUpdate(request.POST, request.FILES, instance=profile)

        if U_f.is_valid(): 
            U_f.save() 
        if P_f.is_valid(): 
            P_f.save()  
            
            return redirect('pro') 
        
    else:   
        U_f = UpdateUserForm(instance=request.user) 
        P_f = ProfileUpdate(instance=profile) 
    
    return render(request, 'personne/page.html', {'U_f': U_f, 'P_f': P_f}) 


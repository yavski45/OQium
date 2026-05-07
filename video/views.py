from django.shortcuts import render, redirect, get_object_or_404
from .models import Video
from .forms import VideoForm
from personne.models import Profile


def video(request):  
     
    videos = Video.objects.all()
    
    return render(request, 'video/video.html', {'videos': videos})


def create_video(request): 
    #o=get_object_or_404(Profile, user=request.user)
    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid(): 
            video = form.save(commit=False) 
            video.profile = request.user.profile
            video.save()  
            
            
            return redirect('video')
        
    else:  
        form = VideoForm()

    return render(request, 'video/create_video.html', {'form': form})


def trend(request):
    
    profile=get_object_or_404(Profile, user=request.user)
    trend = Video.objects.filter(profile=profile) 
    
    return render(request, 'video/trend.html', {'trend': trend})







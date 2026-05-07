from django.db import models
from personne.models import Profile 




class Video(models.Model):
    
    titre=models.CharField(max_length=50, blank=True)
    description=models.TextField(blank=True)
    video=models.FileField(upload_to='video/')
    date=models.DateTimeField(auto_now_add=True)
    profile=models.ForeignKey(Profile, on_delete=models.CASCADE,  null=True, blank=True) 
    
    
    
    def __str__(self):
        return self.titre
    



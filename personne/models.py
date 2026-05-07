from django.db import models
from django.contrib.auth.models import  User 



class Profile(models.Model):
    name = models.CharField(max_length=50, blank=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='profile/photo')
    
    
    def __str__(self):
        return self.user.username  





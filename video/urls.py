from django.urls import path


from . import views 

urlpatterns = [
    
    
    path('video', views.video, name='video'),
    path('create/', views.create_video, name='create_video'),
    path('trend/', views.trend, name='trend'),
    
]   




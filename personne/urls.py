from django.urls import path


from . import views 

urlpatterns = [
    path('page/', views.page, name='lo'),
    path('pro/', views.create_profile, name='pro'),
   
  
] 

    

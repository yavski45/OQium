from django.urls import path


from . import views 

urlpatterns = [
    path('inscription/', views.inscription, name='inscription'),
    path('login/', views.connexion, name='login'),
    path('log/', views.log, name='log'),
    path('home/', views.home, name='home'),
]

    

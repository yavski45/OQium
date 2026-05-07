from .models import Video 
from django import forms

class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['titre', 'description', 'video'] 
        
    
    widgets = {

            'titre': forms.TextInput(attrs={
                'class': 'w-full rounded-2xl border border-gray-300 bg-white px-5 py-4 text-lg text-gray-800 shadow-sm outline-none transition focus:border-blue-500 focus:ring-4 focus:ring-blue-200',
                'placeholder': 'Entrez le titre de la vidéo'
            }),

            'description': forms.Textarea(attrs={
                'class': 'w-full rounded-2xl border border-gray-300 bg-white px-5 py-4 text-lg text-gray-800 shadow-sm outline-none transition focus:border-blue-500 focus:ring-4 focus:ring-blue-200',
                'placeholder': 'Décrivez votre vidéo...',
                'rows': 6
            }),

            'video': forms.FileInput(attrs={
                'class': 'w-full rounded-2xl border-2 border-dashed border-gray-300 bg-gray-50 px-5 py-6 text-gray-700 shadow-sm cursor-pointer transition hover:border-blue-400 hover:bg-blue-50'
            }),
        }









 
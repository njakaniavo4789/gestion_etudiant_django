from django.urls import path
from . import views

urlpatterns = [
    path('liste/', views.liste_etudiant, name='liste_etudiant'),
]

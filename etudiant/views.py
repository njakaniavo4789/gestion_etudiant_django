from django.shortcuts import render
from .models import Etudiant

def liste_etudiant(request):
    etudiants = Etudiant.objects.all()
    return render(request, 'etudiant/liste.html', {'etudiants': etudiants})
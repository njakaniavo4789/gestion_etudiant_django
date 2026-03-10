from django.db import models

class Etudiant(models.Model):
    nom=models.CharField(max_length=200)
    prenom=models.CharField(max_length=200)
    filiere=models.CharField(max_length=100)
    created=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nom
    
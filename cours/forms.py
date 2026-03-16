from django import forms
from .models import Cours, Enseignant


class CoursForm(forms.ModelForm):

    class Meta:
        model = Cours
        fields = ['titre', 'description', 'enseignant', 'credit']


class EnseignantForm(forms.ModelForm):

    class Meta:
        model = Enseignant
        fields = ['nom', 'specialite']
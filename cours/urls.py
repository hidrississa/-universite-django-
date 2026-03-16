from django.urls import path
from .views import *

urlpatterns = [

    path('', accueil, name='accueil'),

    # connexion
    path('connexion/', connexion_utilisateur, name='connexion'),
    path('deconnexion/', deconnexion_utilisateur, name='deconnexion'),

    path('menu/', menu, name='menu'),

    # Cours
    path('cours/', liste_cours, name='liste_cours'),
    path('cours/ajouter/', ajouter_cours, name='ajouter_cours'),
    path('cours/modifier/<int:id>/', modifier_cours, name='modifier_cours'),
    path('cours/supprimer/<int:id>/', supprimer_cours, name='supprimer_cours'),

    # Enseignants
    path('enseignants/', liste_enseignants, name='liste_enseignants'),
    path('enseignants/ajouter/', ajouter_enseignant, name='ajouter_enseignant'),
    path('enseignants/modifier/<int:id>/', modifier_enseignant, name='modifier_enseignant'),
    path('enseignants/supprimer/<int:id>/', supprimer_enseignant, name='supprimer_enseignant'),

]
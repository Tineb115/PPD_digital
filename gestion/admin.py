from django.contrib import admin
from .models import Classe, Matiere, Eleve, Note


@admin.register(Classe)
class ClasseAdmin(admin.ModelAdmin):
    list_display = ['nom', 'niveau', 'effectif']


@admin.register(Matiere)
class MatiereAdmin(admin.ModelAdmin):
    list_display = ['nom', 'coefficient']


@admin.register(Eleve)
class EleveAdmin(admin.ModelAdmin):
    list_display = ['matricule', 'nom', 'prenom', 'classe', 'actif']
    list_filter = ['classe', 'actif']
    search_fields = ['nom', 'prenom', 'matricule']


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['eleve', 'matiere', 'valeur', 'date_evaluation']
    list_filter = ['matiere', 'date_evaluation']

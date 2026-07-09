from django import forms
from .models import Eleve, Classe, Matiere, Note


class EleveForm(forms.ModelForm):
    class Meta:
        model = Eleve
        fields = ['nom', 'prenom', 'date_naissance', 'matricule', 'classe', 'actif']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }


class ClasseForm(forms.ModelForm):
    class Meta:
        model = Classe
        fields = ['nom', 'niveau']


class MatiereForm(forms.ModelForm):
    class Meta:
        model = Matiere
        fields = ['nom', 'coefficient']


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['eleve', 'matiere', 'valeur']

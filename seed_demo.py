"""Script pour peupler la base avec des données de démonstration.
Utilisation : python manage.py shell < seed_demo.py
"""
import random
from gestion.models import Classe, Matiere, Eleve, Note

classes_data = [("6ème A", "6ème"), ("5ème B", "5ème"), ("3ème C", "3ème"), ("Terminale D", "Terminale")]
classes = {}
for nom, niveau in classes_data:
    c, _ = Classe.objects.get_or_create(nom=nom, defaults={'niveau': niveau})
    classes[nom] = c

matieres_data = [("Mathématiques", 4), ("Français", 3), ("Anglais", 2), ("Sciences Physiques", 3), ("Histoire-Géographie", 2)]
matieres = []
for nom, coef in matieres_data:
    m, _ = Matiere.objects.get_or_create(nom=nom, defaults={'coefficient': coef})
    matieres.append(m)

prenoms = ["Marie", "Jean", "Grace", "Paul", "Divine", "Josué", "Nadège", "Christian", "Bella", "Prince", "Merveille", "Dieu-Donné"]
noms = ["Mbemba", "Nkounkou", "Loubaki", "Milandou", "Ondongo", "Bikindou", "Samba", "Ngoma", "Moukala", "Batantou"]

matricule_i = 1
for classe_nom, classe in classes.items():
    for i in range(6):
        nom = random.choice(noms)
        prenom = random.choice(prenoms)
        matricule = f"PPD-2026-{matricule_i:04d}"
        matricule_i += 1
        eleve, created = Eleve.objects.get_or_create(
            matricule=matricule,
            defaults={'nom': nom, 'prenom': prenom, 'classe': classe}
        )
        if created:
            for m in matieres:
                Note.objects.create(eleve=eleve, matiere=m, valeur=round(random.uniform(7, 19), 2))

print("Élèves:", Eleve.objects.count())
print("Classes:", Classe.objects.count())
print("Matières:", Matiere.objects.count())
print("Notes:", Note.objects.count())

# PPD Digital — MVP

Plateforme de gestion scolaire pour l'École Catholique Père Pierre Desport.
Version MVP : authentification, gestion des élèves/classes/matières, saisie des notes,
calcul automatique des moyennes, bulletin imprimable, tableau de bord.

## Installation

```bash
python3 -m venv venv
source venv/bin/activate       # Windows : venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Ouvrir http://127.0.0.1:8000/ et se connecter avec le compte créé.

## Générer des données de démonstration (recommandé avant la présentation)

```bash
python manage.py shell < seed_demo.py
```

Cela crée 4 classes, 5 matières, 24 élèves et 120 notes fictives réalistes,
avec calcul automatique des moyennes — pratique pour montrer un dashboard "vivant"
sans tout saisir à la main.

## Structure du projet

- `gestion/models.py` — Classe, Matière, Élève, Note (avec calcul de moyenne et rang)
- `gestion/views.py` — dashboard, CRUD élèves/classes/matières, saisie de notes, bulletin
- `gestion/forms.py` — formulaires de saisie
- `gestion/templates/gestion/` — interface (thème bleu nuit / or)
- `gestion/static/gestion/style.css` — feuille de style
- `gestion/admin.py` — interface d'administration Django (déjà disponible sur /admin/)

## Ce que le MVP démontre

1. Connexion sécurisée (authentification Django)
2. Tableau de bord avec statistiques réelles (effectifs, moyennes par classe)
3. Gestion des élèves (ajout, modification, suppression, recherche)
4. Gestion des classes et matières (avec coefficients)
5. Saisie des notes
6. Calcul automatique de la moyenne générale pondérée par coefficient
7. Calcul automatique du rang de l'élève dans sa classe
8. Génération d'un bulletin imprimable (PDF via impression navigateur)

## Prochaines étapes (hors MVP, pour la suite du projet complet)

- Gestion des rôles/permissions (Direction, Comptabilité, Surveillant, Enseignant)
- Gestion des paiements, frais scolaires et reçus
- Gestion des absences et discipline
- Journal d'audit, sauvegardes automatiques
- Passage à PostgreSQL + déploiement réseau local (Nginx)
- Génération PDF native (au lieu de l'impression navigateur)
- Module d'analyse pédagogique pour les classes d'examen (3e/Terminale)

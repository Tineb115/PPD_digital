from django.urls import path
from django.contrib.auth.views import LogoutView
# pyrefly: ignore [missing-import]
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.PPDLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),

    path('eleves/', views.liste_eleves, name='liste_eleves'),
    path('eleves/ajouter/', views.creer_eleve, name='creer_eleve'),
    path('eleves/<int:pk>/', views.fiche_eleve, name='fiche_eleve'),
    path('eleves/<int:pk>/modifier/', views.modifier_eleve, name='modifier_eleve'),
    path('eleves/<int:pk>/supprimer/', views.supprimer_eleve, name='supprimer_eleve'),
    path('eleves/<int:pk>/bulletin/', views.bulletin_eleve, name='bulletin_eleve'),

    path('classes/', views.liste_classes, name='liste_classes'),
    path('classes/ajouter/', views.creer_classe, name='creer_classe'),
    path('classes/<int:pk>/modifier/', views.modifier_classe, name='modifier_classe'),
    path('classes/<int:pk>/supprimer/', views.supprimer_classe, name='supprimer_classe'),

    path('matieres/', views.liste_matieres, name='liste_matieres'),
    path('matieres/ajouter/', views.creer_matiere, name='creer_matiere'),
    path('matieres/<int:pk>/supprimer/', views.supprimer_matiere, name='supprimer_matiere'),

    path('notes/saisir/', views.saisir_note, name='saisir_note'),
    path('notes/<int:pk>/modifier/', views.modifier_note, name='modifier_note'),
    path('notes/<int:pk>/supprimer/', views.supprimer_note, name='supprimer_note'),
]

"""Contrôle d'accès basé sur les rôles (Directrice, Secrétaire, Gestionnaire, Surveillant).

Un superutilisateur (compte technique admin) a toujours accès à tout,
quel que soit son profil — utile pour la maintenance et le support.
"""
from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def obtenir_role(user):
    """Retourne le rôle métier de l'utilisateur, ou None si aucun profil n'est défini."""
    if not user.is_authenticated:
        return None
    profil = getattr(user, 'profil', None)
    if profil:
        return profil.role
    if user.is_superuser:
        return 'directrice'  # un superutilisateur sans profil est traité comme Directrice
    return None


def role_requis(*roles_autorises):
    """Restreint une vue aux utilisateurs dont le rôle figure dans roles_autorises.
    Les superutilisateurs passent toujours (accès total pour la maintenance).
    """
    def decorateur(vue):
        @wraps(vue)
        @login_required
        def enveloppe(request, *args, **kwargs):
            if request.user.is_superuser:
                return vue(request, *args, **kwargs)
            role = obtenir_role(request.user)
            if role not in roles_autorises:
                raise PermissionDenied(
                    "Votre profil ne vous donne pas accès à cette fonctionnalité."
                )
            return vue(request, *args, **kwargs)
        return enveloppe
    return decorateur

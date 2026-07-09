from .permissions import obtenir_role


def role_utilisateur(request):
    """Injecte 'role_utilisateur' dans le contexte de tous les templates,
    pour afficher/masquer les liens de la sidebar selon le profil connecté."""
    return {'role_utilisateur': obtenir_role(request.user)}

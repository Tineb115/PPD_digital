from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Classe(models.Model):
    """Une classe scolaire (ex: 6ème A, Terminale C)."""
    nom = models.CharField(max_length=50, unique=True)
    niveau = models.CharField(max_length=50, blank=True)

    class Meta:
        ordering = ['nom']
        verbose_name = "Classe"
        verbose_name_plural = "Classes"

    def __str__(self):
        return self.nom

    @property
    def effectif(self):
        return self.eleves.count()

    @property
    def moyenne_classe(self):
        """Moyenne générale de la classe, calculée sur les moyennes des élèves."""
        moyennes = [e.moyenne_generale for e in self.eleves.all() if e.moyenne_generale is not None]
        if not moyennes:
            return None
        return round(sum(moyennes) / len(moyennes), 2)


class Matiere(models.Model):
    """Une matière enseignée (ex: Mathématiques, Français)."""
    nom = models.CharField(max_length=100, unique=True)
    coefficient = models.PositiveSmallIntegerField(default=1)

    class Meta:
        ordering = ['nom']
        verbose_name = "Matière"
        verbose_name_plural = "Matières"

    def __str__(self):
        return f"{self.nom} (coef. {self.coefficient})"


class Eleve(models.Model):
    """Un élève inscrit à l'établissement."""
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    date_naissance = models.DateField(null=True, blank=True)
    classe = models.ForeignKey(Classe, on_delete=models.SET_NULL, null=True, related_name='eleves')
    matricule = models.CharField(max_length=20, unique=True)
    date_inscription = models.DateField(auto_now_add=True)
    actif = models.BooleanField(default=True)

    class Meta:
        ordering = ['nom', 'prenom']
        verbose_name = "Élève"
        verbose_name_plural = "Élèves"

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.matricule})"

    @property
    def moyenne_generale(self):
        """Moyenne pondérée par les coefficients des matières."""
        notes = self.notes.select_related('matiere').all()
        if not notes:
            return None
        total_points = sum(n.valeur * n.matiere.coefficient for n in notes)
        total_coef = sum(n.matiere.coefficient for n in notes)
        if total_coef == 0:
            return None
        return round(total_points / total_coef, 2)

    @property
    def rang_classe(self):
        """Rang de l'élève dans sa classe, basé sur la moyenne générale."""
        if not self.classe or self.moyenne_generale is None:
            return None
        eleves_classes = [
            (e.id, e.moyenne_generale) for e in self.classe.eleves.all()
            if e.moyenne_generale is not None
        ]
        eleves_classes.sort(key=lambda x: x[1], reverse=True)
        for i, (eid, _) in enumerate(eleves_classes, start=1):
            if eid == self.id:
                return i
        return None


class Note(models.Model):
    """Une note obtenue par un élève dans une matière."""
    eleve = models.ForeignKey(Eleve, on_delete=models.CASCADE, related_name='notes')
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE, related_name='notes')
    valeur = models.DecimalField(
        max_digits=4, decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(20)]
    )
    date_evaluation = models.DateField(auto_now_add=True)
    saisie_par = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ['-date_evaluation']
        verbose_name = "Note"
        verbose_name_plural = "Notes"

    def __str__(self):
        return f"{self.eleve} - {self.matiere.nom}: {self.valeur}/20"

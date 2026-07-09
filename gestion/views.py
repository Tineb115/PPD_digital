from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.db.models import Count

# pyrefly: ignore [missing-import]
from .models import Classe, Eleve, Matiere, Note
# pyrefly: ignore [missing-import]
from .forms import EleveForm, ClasseForm, MatiereForm, NoteForm


class PPDLoginView(LoginView):
    template_name = 'gestion/login.html'


@login_required
def dashboard(request):
    classes = Classe.objects.annotate(nb_eleves=Count('eleves'))
    total_eleves = Eleve.objects.filter(actif=True).count()
    total_classes = Classe.objects.count()
    total_enseignants = 0  # placeholder pour version future (rôles)
    notes_recentes = Note.objects.select_related('eleve', 'matiere').order_by('-date_evaluation')[:8]

    context = {
        'total_eleves': total_eleves,
        'total_classes': total_classes,
        'classes': classes,
        'notes_recentes': notes_recentes,
    }
    return render(request, 'gestion/dashboard.html', context)


# ---------- ÉLÈVES ----------

@login_required
def liste_eleves(request):
    q = request.GET.get('q', '').strip()
    eleves = Eleve.objects.select_related('classe').all()
    if q:
        eleves = eleves.filter(nom__icontains=q) | eleves.filter(prenom__icontains=q) | eleves.filter(matricule__icontains=q)
    return render(request, 'gestion/liste_eleves.html', {'eleves': eleves, 'q': q})


@login_required
def creer_eleve(request):
    if request.method == 'POST':
        form = EleveForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Élève ajouté avec succès.")
            return redirect('liste_eleves')
    else:
        form = EleveForm()
    return render(request, 'gestion/form_eleve.html', {'form': form, 'titre': 'Ajouter un élève'})


@login_required
def modifier_eleve(request, pk):
    eleve = get_object_or_404(Eleve, pk=pk)
    if request.method == 'POST':
        form = EleveForm(request.POST, instance=eleve)
        if form.is_valid():
            form.save()
            messages.success(request, "Élève modifié avec succès.")
            return redirect('liste_eleves')
    else:
        form = EleveForm(instance=eleve)
    return render(request, 'gestion/form_eleve.html', {'form': form, 'titre': 'Modifier un élève'})


@login_required
def supprimer_eleve(request, pk):
    from django.urls import reverse
    eleve = get_object_or_404(Eleve, pk=pk)
    if request.method == 'POST':
        eleve.delete()
        messages.success(request, "Élève supprimé.")
        return redirect('liste_eleves')
    return render(request, 'gestion/confirmer_suppression.html', {'objet': eleve, 'url_retour': reverse('liste_eleves')})


@login_required
def fiche_eleve(request, pk):
    eleve = get_object_or_404(Eleve, pk=pk)
    notes = eleve.notes.select_related('matiere').all()
    return render(request, 'gestion/fiche_eleve.html', {'eleve': eleve, 'notes': notes})


@login_required
def bulletin_eleve(request, pk):
    eleve = get_object_or_404(Eleve, pk=pk)
    notes = eleve.notes.select_related('matiere').order_by('matiere__nom')
    return render(request, 'gestion/bulletin.html', {'eleve': eleve, 'notes': notes})


# ---------- CLASSES ----------

@login_required
def liste_classes(request):
    classes = Classe.objects.annotate(nb_eleves=Count('eleves'))
    return render(request, 'gestion/liste_classes.html', {'classes': classes})


@login_required
def creer_classe(request):
    if request.method == 'POST':
        form = ClasseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Classe créée avec succès.")
            return redirect('liste_classes')
    else:
        form = ClasseForm()
    return render(request, 'gestion/form_classe.html', {'form': form, 'titre': 'Ajouter une classe'})


@login_required
def modifier_classe(request, pk):
    classe = get_object_or_404(Classe, pk=pk)
    if request.method == 'POST':
        form = ClasseForm(request.POST, instance=classe)
        if form.is_valid():
            form.save()
            messages.success(request, "Classe modifiée.")
            return redirect('liste_classes')
    else:
        form = ClasseForm(instance=classe)
    return render(request, 'gestion/form_classe.html', {'form': form, 'titre': 'Modifier la classe'})

@login_required
def supprimer_classe(request, pk):
    from django.urls import reverse
    classe = get_object_or_404(Classe, pk=pk)
    if request.method == 'POST':
        classe.delete()
        messages.success(request, "Classe supprimée.")
        return redirect('liste_classes')
    return render(request, 'gestion/confirmer_suppression.html', {'objet': classe, 'url_retour': reverse('liste_classes')})


# ---------- MATIÈRES ----------

@login_required
def liste_matieres(request):
    matieres = Matiere.objects.all()
    return render(request, 'gestion/liste_matieres.html', {'matieres': matieres})


@login_required
def creer_matiere(request):
    if request.method == 'POST':
        form = MatiereForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Matière ajoutée.")
            return redirect('liste_matieres')
    else:
        form = MatiereForm()
    return render(request, 'gestion/form_matiere.html', {'form': form, 'titre': 'Ajouter une matière'})

@login_required
def supprimer_matiere(request, pk):
    from django.urls import reverse
    matiere = get_object_or_404(Matiere, pk=pk)
    if request.method == 'POST':
        matiere.delete()
        messages.success(request, "Matière supprimée.")
        return redirect('liste_matieres')
    return render(request, 'gestion/confirmer_suppression.html', {'objet': matiere, 'url_retour': reverse('liste_matieres')})


# ---------- NOTES ----------

@login_required
def saisir_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.saisie_par = request.user
            note.save()
            messages.success(request, "Note enregistrée.")
            return redirect('saisir_note')
    else:
        form = NoteForm()
    dernieres_notes = Note.objects.select_related('eleve', 'matiere').order_by('-id')[:10]
    return render(request, 'gestion/saisir_note.html', {'form': form, 'dernieres_notes': dernieres_notes})

@login_required
def modifier_note(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, "Note modifiée avec succès.")
            return redirect('saisir_note')
    else:
        form = NoteForm(instance=note)
    return render(request, 'gestion/saisir_note.html', {'form': form, 'dernieres_notes': [], 'titre': 'Modifier une note'})

@login_required
def supprimer_note(request, pk):
    from django.urls import reverse
    note = get_object_or_404(Note, pk=pk)
    if request.method == 'POST':
        note.delete()
        messages.success(request, "Note supprimée.")
        return redirect('saisir_note')
    return render(request, 'gestion/confirmer_suppression.html', {'objet': note, 'url_retour': reverse('saisir_note')})

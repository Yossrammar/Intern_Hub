from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Stagiaire, Societe, Stage, Candidature, Notification, Feedback
from .forms import StageForm, StagiaireForm, SocieteForm, FeedbackForm


# ─── HOME ────────────────────────────────────────────────────────────────────
def home(request):
    feedbacks = Feedback.objects.filter(approuve=True)[:6]
    form = None
    if request.user.is_authenticated:
        if request.method == 'POST' and 'feedback_submit' in request.POST:
            form = FeedbackForm(request.POST)
            if form.is_valid():
                fb = form.save(commit=False)
                fb.user = request.user
                fb.role = 'societe' if request.user.is_staff else 'stagiaire'
                if not fb.nom_affiche:
                    fb.nom_affiche = request.user.username
                fb.save()
                messages.success(request, "Merci pour votre avis !")
                return redirect('home')
        else:
            form = FeedbackForm()
    return render(request, 'home.html', {'feedbacks': feedbacks, 'feedback_form': form})


# ─── AUTH ─────────────────────────────────────────────────────────────────────
def login_stagiaire(request):
    if request.method == "POST":
        user = authenticate(request, username=request.POST.get("username"), password=request.POST.get("password"))
        if user and Stagiaire.objects.filter(user=user).exists():
            login(request, user)
            return redirect('liste_stages')
        messages.error(request, "Identifiants incorrects ou compte non stagiaire.")
    return render(request, 'stagiaire/login.html')


def login_societe(request):
    if request.method == "POST":
        user = authenticate(request, username=request.POST.get('username'), password=request.POST.get('password'))
        if user and user.is_staff:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, "Identifiants incorrects ou compte non autorisé.")
    return render(request, 'societe/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def signup_stagiaire(request):
    if request.method == "POST":
        user = User.objects.create_user(username=request.POST.get('username'), password=request.POST.get('password'))
        form = StagiaireForm(request.POST, request.FILES)
        if form.is_valid():
            s = form.save(commit=False); s.user = user; s.save()
        login(request, user)
        return redirect('liste_stages')
    return render(request, 'stagiaire/signup.html', {'form': StagiaireForm()})


def signup_societe(request):
    if request.method == "POST":
        user = User.objects.create_user(username=request.POST.get('username'), password=request.POST.get('password'))
        user.is_staff = True; user.save()
        form = SocieteForm(request.POST, request.FILES)
        if form.is_valid():
            s = form.save(commit=False); s.user = user; s.save()
        login(request, user)
        return redirect('dashboard')
    return render(request, 'societe/signup.html', {'form': SocieteForm()})


# ─── STAGIAIRE ────────────────────────────────────────────────────────────────
@login_required
def profil_stagiaire(request):
    if request.user.is_staff:
        return redirect('dashboard')
    stagiaire = get_object_or_404(Stagiaire, user=request.user)
    notifications = Notification.objects.filter(user=request.user, lu=False).order_by('-date')
    form = StagiaireForm(request.POST or None, request.FILES or None, instance=stagiaire)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profil mis à jour ✅")
        return redirect('profil_stagiaire')
    notifications.update(lu=True)
    return render(request, 'stagiaire/profil.html', {
        'stagiaire': stagiaire, 'form': form, 'notifications': notifications,
    })


@login_required
def liste_stages(request):
    if request.user.is_staff:
        return redirect('dashboard')
    stages = Stage.objects.all()
    q = request.GET.get('q', '').strip()
    if q:
        stages = stages.filter(Q(titre__icontains=q) | Q(description__icontains=q) | Q(localisation__icontains=q))
    if request.GET.get('type') in ['PFE', 'ETE']:
        stages = stages.filter(type_stage=request.GET['type'])
    if request.GET.get('paye') == '1':
        stages = stages.filter(est_paye=True)
    elif request.GET.get('paye') == '0':
        stages = stages.filter(est_paye=False)
    page_obj = Paginator(stages, 6).get_page(request.GET.get('page'))
    candidatures_ids = list(Candidature.objects.filter(stagiaire=request.user).values_list('stage_id', flat=True))
    notif_count = Notification.objects.filter(user=request.user, lu=False).count()
    return render(request, 'stages/liste.html', {
        'stages': page_obj, 'page_obj': page_obj,
        'is_paginated': page_obj.has_other_pages(),
        'candidatures_ids': candidatures_ids, 'notif_count': notif_count,
    })


@login_required
def postuler_stage(request, id):
    if request.user.is_staff:
        return redirect('dashboard')
    stage = get_object_or_404(Stage, id=id)
    if not Candidature.objects.filter(stagiaire=request.user, stage=stage).exists():
        Candidature.objects.create(stagiaire=request.user, stage=stage)
        messages.success(request, f"Candidature envoyée pour « {stage.titre} »")
    return redirect('liste_stages')


@login_required
def annuler_postulation(request, id):
    Candidature.objects.filter(stagiaire=request.user, stage_id=id).delete()
    messages.info(request, "Candidature annulée.")
    return redirect('liste_stages')


# ─── SOCIÉTÉ ──────────────────────────────────────────────────────────────────
@login_required
def dashboard(request):
    if not request.user.is_staff:
        return redirect('liste_stages')
    stages = Stage.objects.filter(societe=request.user)
    candidatures = Candidature.objects.filter(stage__societe=request.user)
    societe = Societe.objects.filter(user=request.user).first()
    return render(request, 'stages/dashboard.html', {
        'stages': stages,
        'stages_count': stages.count(),
        'candidatures_count': candidatures.count(),
        'societe': societe,
    })


@login_required
def profil_societe(request):
    if not request.user.is_staff:
        return redirect('liste_stages')
    societe = get_object_or_404(Societe, user=request.user)
    form = SocieteForm(request.POST or None, request.FILES or None, instance=societe)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Profil entreprise mis à jour ✅")
        return redirect('profil_societe')
    return render(request, 'societe/profil.html', {'societe': societe, 'form': form})


@login_required
def voir_candidatures(request):
    if not request.user.is_staff:
        return redirect('home')
    candidatures = Candidature.objects.filter(
        stage__societe=request.user
    ).select_related('stagiaire', 'stage').order_by('-date')
    return render(request, 'stages/candidatures.html', {'candidatures': candidatures})


@login_required
def changer_statut_candidature(request, id):
    if not request.user.is_staff:
        return redirect('home')
    candidature = get_object_or_404(Candidature, id=id, stage__societe=request.user)
    statut = request.POST.get('statut')
    if statut in ['acceptee', 'refusee']:
        candidature.statut = statut
        candidature.save()
        msg = (f"🎉 Félicitations ! Votre candidature pour « {candidature.stage.titre} » a été acceptée !"
               if statut == 'acceptee'
               else f"Votre candidature pour « {candidature.stage.titre} » n'a pas été retenue.")
        Notification.objects.create(user=candidature.stagiaire, message=msg)
        messages.success(request, f"Candidature {'acceptée' if statut=='acceptee' else 'refusée'}.")
    return redirect('candidatures')


# ─── CRUD STAGE ───────────────────────────────────────────────────────────────
@login_required
def ajouter_stage(request):
    if not request.user.is_staff:
        return redirect('home')
    form = StageForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        s = form.save(commit=False); s.societe = request.user; s.save()
        messages.success(request, f"Stage « {s.titre} » publié ✅")
        return redirect('dashboard')
    return render(request, 'stages/ajouter.html', {'form': form})


@login_required
def modifier_stage(request, id):
    if not request.user.is_staff:
        return redirect('home')
    stage = get_object_or_404(Stage, id=id, societe=request.user)
    form = StageForm(request.POST or None, instance=stage)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Stage « {stage.titre} » modifié ✅")
        return redirect('dashboard')
    return render(request, 'stages/modifier.html', {'form': form})


@login_required
def supprimer_stage(request, id):
    if not request.user.is_staff:
        return redirect('home')
    stage = get_object_or_404(Stage, id=id, societe=request.user)
    nom = stage.titre; stage.delete()
    messages.success(request, f"Stage « {nom} » supprimé.")
    return redirect('dashboard')

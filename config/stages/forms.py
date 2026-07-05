from django import forms
from .models import Stage, Stagiaire, Societe, Feedback


class StageForm(forms.ModelForm):
    class Meta:
        model = Stage
        fields = ['titre', 'description', 'type_stage', 'localisation', 'est_paye', 'pre_embauche']


class StagiaireForm(forms.ModelForm):
    class Meta:
        model = Stagiaire
        fields = ['linkedin', 'github', 'date_naissance', 'telephone', 'cv']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }


class SocieteForm(forms.ModelForm):
    class Meta:
        model = Societe
        fields = ['nom', 'description', 'secteur', 'site_web', 'telephone', 'logo']


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['nom_affiche', 'note', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Partagez votre expérience avec InternHub...'}),
            'nom_affiche': forms.TextInput(attrs={'placeholder': 'Votre prénom ou pseudonyme'}),
        }

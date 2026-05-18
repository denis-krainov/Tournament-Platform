from django import forms
from django.utils import timezone

from .models import Match, Participant, Registration, Tournament


class ParticipantRegistrationForm(forms.Form):
    tournament = forms.ModelChoiceField(
        queryset=Tournament.objects.all(),
        label="Турнір",
    )
    full_name = forms.CharField(max_length=200, label="ПІБ учасника")
    email = forms.EmailField(label="Email")
    team_name = forms.CharField(max_length=200, required=False, label="Команда")

    def save(self):
        tournament = self.cleaned_data["tournament"]
        participant, _ = Participant.objects.get_or_create(
            email=self.cleaned_data["email"],
            defaults={
                "full_name": self.cleaned_data["full_name"],
                "team_name": self.cleaned_data["team_name"],
            },
        )
        if participant.full_name != self.cleaned_data["full_name"] or participant.team_name != self.cleaned_data["team_name"]:
            participant.full_name = self.cleaned_data["full_name"]
            participant.team_name = self.cleaned_data["team_name"]
            participant.save(update_fields=["full_name", "team_name"])

        registration, _ = Registration.objects.get_or_create(
            tournament=tournament,
            participant=participant,
        )
        return registration


class MatchResultForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ["winner", "score_text"]
        labels = {
            "winner": "Переможець",
            "score_text": "Рахунок",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        players = Participant.objects.filter(
            id__in=[self.instance.participant1_id, self.instance.participant2_id]
        )
        self.fields["winner"].queryset = players

    def clean_winner(self):
        winner = self.cleaned_data.get("winner")
        if winner and winner not in [self.instance.participant1, self.instance.participant2]:
            raise forms.ValidationError("Переможцем може бути лише учасник цього матчу.")
        return winner

    def save(self, commit=True):
        match = super().save(commit=False)
        if match.winner and not match.played_at:
            match.played_at = timezone.now()
        if commit:
            match.save()
        return match

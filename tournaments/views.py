from django.contrib import messages
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views.generic import DetailView, FormView, ListView, TemplateView, UpdateView

from .forms import MatchResultForm, ParticipantRegistrationForm
from .models import Match, Tournament


class TournamentListView(ListView):
	model = Tournament
	template_name = "tournaments/tournament_list.html"
	context_object_name = "tournaments"


class TournamentDetailView(DetailView):
	model = Tournament
	template_name = "tournaments/tournament_detail.html"
	context_object_name = "tournament"

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["registrations"] = self.object.registrations.select_related("participant")
		context["matches"] = self.object.matches.select_related(
			"participant1", "participant2", "winner"
		)
		return context


class ParticipantRegistrationView(FormView):
	template_name = "tournaments/participant_registration.html"
	form_class = ParticipantRegistrationForm

	def form_valid(self, form):
		registration = form.save()
		messages.success(
			self.request,
			f"Учасника {registration.participant.full_name} зареєстровано на турнір {registration.tournament.name}.",
		)
		return redirect("tournaments:detail", pk=registration.tournament_id)


class BracketView(TemplateView):
	template_name = "tournaments/bracket.html"

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		tournament = get_object_or_404(
			Tournament.objects.prefetch_related(
				Prefetch(
					"matches",
					queryset=Match.objects.select_related(
						"participant1", "participant2", "winner"
					),
				)
			),
			pk=self.kwargs["pk"],
		)

		rounds = {}
		for match in tournament.matches.all():
			rounds.setdefault(match.round_number, []).append(match)

		context["tournament"] = tournament
		context["rounds"] = sorted(rounds.items(), key=lambda x: x[0])
		return context


class ResultsView(TemplateView):
	template_name = "tournaments/results.html"

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		tournament = get_object_or_404(Tournament, pk=self.kwargs["pk"])
		results = (
			tournament.matches.select_related("participant1", "participant2", "winner")
			.exclude(winner__isnull=True)
			.order_by("round_number", "bracket_position")
		)
		context["tournament"] = tournament
		context["results"] = results
		return context


class MatchResultUpdateView(UpdateView):
	model = Match
	form_class = MatchResultForm
	template_name = "tournaments/match_result_form.html"

	def get_success_url(self):
		return reverse("tournaments:bracket", kwargs={"pk": self.object.tournament_id})

	def form_valid(self, form):
		messages.success(self.request, "Результат матчу оновлено.")
		return super().form_valid(form)

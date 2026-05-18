from django.contrib import admin

from .models import Match, Participant, Registration, Tournament


@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
	list_display = ("name", "status", "start_date", "end_date")
	search_fields = ("name", "location")
	list_filter = ("status", "start_date")


@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
	list_display = ("full_name", "email", "team_name")
	search_fields = ("full_name", "email", "team_name")


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
	list_display = ("tournament", "participant", "seed_number", "registered_at")
	list_filter = ("tournament",)
	search_fields = ("participant__full_name", "participant__email", "tournament__name")


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
	list_display = (
		"tournament",
		"round_number",
		"bracket_position",
		"participant1",
		"participant2",
		"winner",
		"score_text",
	)
	list_filter = ("tournament", "round_number")
	search_fields = ("tournament__name", "participant1__full_name", "participant2__full_name")

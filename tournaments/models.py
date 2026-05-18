from django.db import models


class Tournament(models.Model):
	class Status(models.TextChoices):
		PLANNED = "planned", "Запланований"
		ONGOING = "ongoing", "Триває"
		FINISHED = "finished", "Завершений"

	name = models.CharField(max_length=200)
	description = models.TextField(blank=True)
	location = models.CharField(max_length=200, blank=True)
	start_date = models.DateField()
	end_date = models.DateField()
	status = models.CharField(
		max_length=20,
		choices=Status.choices,
		default=Status.PLANNED,
	)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-start_date", "name"]

	def __str__(self):
		return self.name


class Participant(models.Model):
	full_name = models.CharField(max_length=200)
	email = models.EmailField(unique=True)
	team_name = models.CharField(max_length=200, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["full_name"]

	def __str__(self):
		if self.team_name:
			return f"{self.full_name} ({self.team_name})"
		return self.full_name


class Registration(models.Model):
	tournament = models.ForeignKey(
		Tournament,
		on_delete=models.CASCADE,
		related_name="registrations",
	)
	participant = models.ForeignKey(
		Participant,
		on_delete=models.CASCADE,
		related_name="registrations",
	)
	seed_number = models.PositiveIntegerField(blank=True, null=True)
	registered_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["seed_number", "registered_at"]
		constraints = [
			models.UniqueConstraint(
				fields=["tournament", "participant"],
				name="unique_registration_per_tournament",
			)
		]

	def __str__(self):
		return f"{self.participant} -> {self.tournament}"


class Match(models.Model):
	tournament = models.ForeignKey(
		Tournament,
		on_delete=models.CASCADE,
		related_name="matches",
	)
	round_number = models.PositiveIntegerField(default=1)
	bracket_position = models.PositiveIntegerField(default=1)
	participant1 = models.ForeignKey(
		Participant,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="matches_as_first",
	)
	participant2 = models.ForeignKey(
		Participant,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="matches_as_second",
	)
	winner = models.ForeignKey(
		Participant,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="wins",
	)
	score_text = models.CharField(max_length=50, blank=True)
	played_at = models.DateTimeField(blank=True, null=True)

	class Meta:
		ordering = ["round_number", "bracket_position"]
		constraints = [
			models.UniqueConstraint(
				fields=["tournament", "round_number", "bracket_position"],
				name="unique_match_slot",
			)
		]

	def __str__(self):
		return (
			f"{self.tournament} R{self.round_number} M{self.bracket_position}: "
			f"{self.participant1} vs {self.participant2}"
		)

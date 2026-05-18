from django.test import TestCase
from django.urls import reverse

from .models import Registration, Tournament


class TournamentViewsTests(TestCase):
	def setUp(self):
		self.tournament = Tournament.objects.create(
			name="Kyiv Cup",
			description="Test tournament",
			location="Kyiv",
			start_date="2026-05-18",
			end_date="2026-05-20",
		)

	def test_tournament_list_page(self):
		response = self.client.get(reverse("tournaments:list"))
		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "Kyiv Cup")

	def test_registration_flow_creates_registration(self):
		response = self.client.post(
			reverse("tournaments:registration"),
			data={
				"tournament": self.tournament.pk,
				"full_name": "John Player",
				"email": "john@example.com",
				"team_name": "Falcons",
			},
		)
		self.assertEqual(response.status_code, 302)
		self.assertEqual(Registration.objects.count(), 1)

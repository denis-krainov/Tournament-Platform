from django.urls import path

from . import views

app_name = "tournaments"

urlpatterns = [
    path("", views.TournamentListView.as_view(), name="list"),
    path("registration/", views.ParticipantRegistrationView.as_view(), name="registration"),
    path("tournament/<int:pk>/", views.TournamentDetailView.as_view(), name="detail"),
    path("tournament/<int:pk>/bracket/", views.BracketView.as_view(), name="bracket"),
    path("tournament/<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("match/<int:pk>/result/", views.MatchResultUpdateView.as_view(), name="match_result"),
]

from django.urls import path

from tournaments.views import TournamentDetailView, TournamentListView

urlpatterns = [
    path('', TournamentListView.as_view(), name='tournament-list'),
    path('<int:pk>/', TournamentDetailView.as_view(), name='tournament-detail'),
]

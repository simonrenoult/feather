from django.urls import path

from championships.views import ChampionshipDetailView, ChampionshipListView, MatchDetailView

urlpatterns = [
    path('', ChampionshipListView.as_view(), name='championship-list'),
    path('<int:pk>/', ChampionshipDetailView.as_view(), name='championship-detail'),
    path('matches/<int:pk>/', MatchDetailView.as_view(), name='championship-match-detail'),
]

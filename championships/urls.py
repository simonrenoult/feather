from django.urls import path

from championships.views import ChampionshipDetailView, ChampionshipListView

urlpatterns = [
    path('', ChampionshipListView.as_view(), name='championship-list'),
    path('<int:pk>/', ChampionshipDetailView.as_view(), name='championship-detail'),
]

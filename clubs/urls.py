from django.urls import path

from clubs.views import ClubDetailView, ClubListView, MemberDetailView, TeamDetailView

urlpatterns = [
    path('', ClubListView.as_view(), name='club-list'),
    path('<int:pk>/', ClubDetailView.as_view(), name='club-detail'),
    path('members/<int:pk>/', MemberDetailView.as_view(), name='member-detail'),
    path('teams/<int:pk>/', TeamDetailView.as_view(), name='team-detail'),
]

from django.urls import path

from clubs.views import ClubListView

urlpatterns = [
    path('', ClubListView.as_view(), name='club-list'),
]

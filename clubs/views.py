from django.views.generic import ListView

from clubs.models import Club


class ClubListView(ListView):
    model = Club
    template_name = 'clubs/club_list.html'
    context_object_name = 'clubs'

    def get_queryset(self):
        return Club.objects.prefetch_related('members', 'teams__members')

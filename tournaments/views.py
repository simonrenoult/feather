from django.views.generic import DetailView, ListView

from tournaments.models import Tournament


class TournamentListView(ListView):
    model = Tournament
    template_name = 'tournaments/tournament_list.html'
    context_object_name = 'tournaments'

    def get_queryset(self):
        return Tournament.objects.prefetch_related(
            'participants',
            'matches__player_1',
            'matches__player_2',
        )


class TournamentDetailView(DetailView):
    model = Tournament
    template_name = 'tournaments/tournament_detail.html'
    context_object_name = 'tournament'

    def get_queryset(self):
        return Tournament.objects.prefetch_related(
            'participants__club',
            'matches__player_1',
            'matches__player_2',
            'matches__winner',
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        tournament = self.object
        participants = list(tournament.participants.all())

        standings = []
        for player in participants:
            matches = tournament.matches.filter(
                player_1=player
            ) | tournament.matches.filter(
                player_2=player
            )
            played_qs = matches.filter(winner__isnull=False).distinct()
            total = matches.distinct().count()
            wins = played_qs.filter(winner=player).count()
            losses = played_qs.exclude(winner=player).count()
            standings.append({
                'player': player,
                'played': total,
                'wins': wins,
                'losses': losses,
                'pending': total - wins - losses,
            })

        standings.sort(key=lambda r: (-r['wins'], r['losses']))
        ctx['standings'] = standings
        return ctx

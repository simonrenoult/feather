from django.views.generic import DetailView, ListView

from championships.models import Championship, Match


class ChampionshipListView(ListView):
    model = Championship
    template_name = 'championships/championship_list.html'
    context_object_name = 'championships'

    def get_queryset(self):
        return Championship.objects.prefetch_related(
            'teams__members',
            'matches__home_team',
            'matches__away_team',
        )


class ChampionshipDetailView(DetailView):
    model = Championship
    template_name = 'championships/championship_detail.html'
    context_object_name = 'championship'

    def get_queryset(self):
        return Championship.objects.prefetch_related(
            'teams__club',
            'teams__members',
            'matches__home_team',
            'matches__away_team',
            'matches__winner',
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        championship = self.object
        teams = list(championship.teams.all())

        standings = []
        for team in teams:
            played_qs = championship.matches.filter(
                winner__isnull=False
            ).filter(
                home_team=team
            ) | championship.matches.filter(
                winner__isnull=False
            ).filter(
                away_team=team
            )
            played = championship.matches.filter(
                home_team=team
            ) | championship.matches.filter(
                away_team=team
            )
            total = played.distinct().count()
            wins = played_qs.filter(winner=team).distinct().count()
            losses = played_qs.exclude(winner=team).distinct().count()
            standings.append({
                'team': team,
                'played': total,
                'wins': wins,
                'losses': losses,
                'pending': total - wins - losses,
            })

        standings.sort(key=lambda r: (-r['wins'], r['losses']))
        ctx['standings'] = standings
        return ctx


class MatchDetailView(DetailView):
    model = Match
    template_name = 'championships/match_detail.html'
    context_object_name = 'match'

    def get_queryset(self):
        return Match.objects.select_related(
            'championship', 'home_team', 'away_team', 'winner',
        ).prefetch_related(
            'rubbers__home_players',
            'rubbers__away_players',
        )

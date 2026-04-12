from django.db.models import Q
from django.views.generic import DetailView, ListView

from clubs.models import Club, Member, Team


class ClubListView(ListView):
    model = Club
    template_name = 'clubs/club_list.html'
    context_object_name = 'clubs'

    def get_queryset(self):
        return Club.objects.prefetch_related('members', 'teams__members')


class ClubDetailView(DetailView):
    model = Club
    template_name = 'clubs/club_detail.html'
    context_object_name = 'club'

    def get_queryset(self):
        return Club.objects.prefetch_related(
            'members',
            'teams__members',
            'teams__championships',
        )


class MemberDetailView(DetailView):
    model = Member
    template_name = 'clubs/member_detail.html'
    context_object_name = 'member'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        member = self.object
        team_ids = list(member.teams.values_list('id', flat=True))

        from championships.models import Match
        champ_matches = (
            Match.objects
            .filter(Q(home_team_id__in=team_ids) | Q(away_team_id__in=team_ids))
            .select_related('championship', 'home_team', 'away_team', 'winner')
        )
        champ_played = champ_matches.filter(winner__isnull=False)
        champ_wins = champ_played.filter(winner_id__in=team_ids).count()
        champ_losses = champ_played.exclude(winner_id__in=team_ids).count()

        from tournaments.models import TournamentMatch
        tourn_matches = (
            TournamentMatch.objects
            .filter(Q(player_1=member) | Q(player_2=member))
            .select_related('tournament', 'player_1', 'player_2', 'winner')
        )
        tourn_played = tourn_matches.filter(winner__isnull=False)
        tourn_wins = tourn_played.filter(winner=member).count()
        tourn_losses = tourn_played.exclude(winner=member).count()

        total_played = champ_played.count() + tourn_played.count()
        total_wins = champ_wins + tourn_wins
        total_losses = champ_losses + tourn_losses

        match_history = []
        for m in champ_matches:
            my_team_id = next((tid for tid in team_ids if tid in (m.home_team_id, m.away_team_id)), None)
            opponent = m.away_team if m.home_team_id == my_team_id else m.home_team
            if m.winner_id is None:
                result = None
            else:
                result = 'W' if m.winner_id == my_team_id else 'L'
            match_history.append({
                'type': 'Championship',
                'match_pk': m.pk,
                'match_url_name': 'championship-match-detail',
                'competition_name': m.championship.name,
                'competition_pk': m.championship.pk,
                'competition_url_name': 'championship-detail',
                'opponent_name': opponent.name,
                'opponent_pk': opponent.pk,
                'opponent_url_name': 'team-detail',
                'result': result,
            })
        for m in tourn_matches:
            opponent = m.player_2 if m.player_1_id == member.pk else m.player_1
            if m.winner_id is None:
                result = None
            else:
                result = 'W' if m.winner_id == member.pk else 'L'
            match_history.append({
                'type': 'Tournament',
                'match_pk': None,
                'match_url_name': None,
                'competition_name': m.tournament.name,
                'competition_pk': m.tournament.pk,
                'competition_url_name': 'tournament-detail',
                'opponent_name': str(opponent),
                'opponent_pk': opponent.pk,
                'opponent_url_name': 'member-detail',
                'result': result,
            })

        ctx.update({
            'match_history': match_history,
            'member_teams': member.teams.select_related('club'),
            'championships': member.teams.prefetch_related('championships').values_list('championships__id', 'championships__name').distinct(),
            'tournaments': member.tournaments.all(),
            'ranks': [
                ('Singles', member.singles_rank, member.singles_elo),
                ('Doubles', member.doubles_rank, member.doubles_elo),
                ('Mixed doubles', member.mixed_doubles_rank, member.mixed_doubles_elo),
            ],
            'stats': {
                'total_played': total_played,
                'wins': total_wins,
                'losses': total_losses,
                'win_pct': round(total_wins / total_played * 100) if total_played else None,
                'loss_pct': round(total_losses / total_played * 100) if total_played else None,
            },
        })
        return ctx


class TeamDetailView(DetailView):
    model = Team
    template_name = 'clubs/team_detail.html'
    context_object_name = 'team'

    def get_queryset(self):
        return Team.objects.select_related('club').prefetch_related(
            'members',
            'championships',
            'home_matches__championship',
            'home_matches__away_team',
            'home_matches__winner',
            'away_matches__championship',
            'away_matches__home_team',
            'away_matches__winner',
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        team = self.object
        matches = list(team.home_matches.all()) + list(team.away_matches.all())
        played = [m for m in matches if m.winner_id is not None]
        wins = sum(1 for m in played if m.winner_id == team.pk)
        losses = len(played) - wins
        ctx['matches'] = sorted(matches, key=lambda m: m.pk)
        ctx['stats'] = {
            'total': len(matches),
            'wins': wins,
            'losses': losses,
            'pending': len(matches) - len(played),
            'win_pct': round(wins / len(played) * 100) if played else None,
        }
        return ctx

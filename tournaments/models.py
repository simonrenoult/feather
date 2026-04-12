from django.db import models


class Tournament(models.Model):
    name = models.CharField(max_length=255)
    participants = models.ManyToManyField('clubs.Member', related_name='tournaments', blank=True)

    def __str__(self):
        return self.name


class TournamentMatch(models.Model):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE, related_name='matches')
    player_1 = models.ForeignKey('clubs.Member', on_delete=models.CASCADE, related_name='tournament_matches_as_player_1')
    player_2 = models.ForeignKey('clubs.Member', on_delete=models.CASCADE, related_name='tournament_matches_as_player_2')
    winner = models.ForeignKey('clubs.Member', on_delete=models.SET_NULL, null=True, blank=True, related_name='won_tournament_matches')
    set1_p1 = models.PositiveSmallIntegerField(null=True, blank=True)
    set1_p2 = models.PositiveSmallIntegerField(null=True, blank=True)
    set2_p1 = models.PositiveSmallIntegerField(null=True, blank=True)
    set2_p2 = models.PositiveSmallIntegerField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['tournament', 'player_1', 'player_2'],
                name='unique_tournament_match',
            )
        ]

    def __str__(self):
        return f"{self.tournament} — {self.player_1} vs {self.player_2}"

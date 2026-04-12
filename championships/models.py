from itertools import permutations

from django.db import models


class Championship(models.Model):
    name = models.CharField(max_length=255)
    teams = models.ManyToManyField('clubs.Team', related_name='championships', blank=True)

    def __str__(self):
        return self.name

    def generate_matches(self):
        """Create home/away fixtures for every pair of teams. Idempotent."""
        existing = set(
            self.matches.values_list('home_team_id', 'away_team_id')
        )
        to_create = [
            Match(championship=self, home_team=home, away_team=away)
            for home, away in permutations(self.teams.all(), 2)
            if (home.pk, away.pk) not in existing
        ]
        Match.objects.bulk_create(to_create)


class Match(models.Model):
    championship = models.ForeignKey(Championship, on_delete=models.CASCADE, related_name='matches')
    home_team = models.ForeignKey('clubs.Team', on_delete=models.CASCADE, related_name='home_matches')
    away_team = models.ForeignKey('clubs.Team', on_delete=models.CASCADE, related_name='away_matches')
    winner = models.ForeignKey('clubs.Team', on_delete=models.SET_NULL, null=True, blank=True, related_name='won_matches')
    date = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['championship', 'home_team', 'away_team'],
                name='unique_fixture',
            )
        ]

    def __str__(self):
        return f"{self.championship} — {self.home_team} vs {self.away_team}"


class Rubber(models.Model):
    DISCIPLINE_CHOICES = [
        ('MS1', "Men's singles 1"),
        ('MS2', "Men's singles 2"),
        ('WS',  "Women's singles"),
        ('MD',  "Men's doubles"),
        ('WD',  "Women's doubles"),
        ('MX1', "Mixed doubles 1"),
        ('MX2', "Mixed doubles 2"),
    ]
    WINNER_CHOICES = [
        ('home', 'Home'),
        ('away', 'Away'),
    ]

    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='rubbers')
    discipline = models.CharField(max_length=3, choices=DISCIPLINE_CHOICES)
    home_players = models.ManyToManyField('clubs.Member', related_name='home_rubbers', blank=True)
    away_players = models.ManyToManyField('clubs.Member', related_name='away_rubbers', blank=True)
    winner = models.CharField(max_length=4, choices=WINNER_CHOICES, null=True, blank=True)
    set1_home = models.PositiveSmallIntegerField(null=True, blank=True)
    set1_away = models.PositiveSmallIntegerField(null=True, blank=True)
    set2_home = models.PositiveSmallIntegerField(null=True, blank=True)
    set2_away = models.PositiveSmallIntegerField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['match', 'discipline'],
                name='unique_rubber',
            )
        ]

    def __str__(self):
        return f"{self.match} — {self.get_discipline_display()}"

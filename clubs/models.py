from django.db import models

_ELO_RANKS = [
    (400,  600,  'P12'),
    (600,  800,  'P11'),
    (800,  1000, 'P10'),
    (1000, 1200, 'D9'),
    (1200, 1400, 'D8'),
    (1400, 1600, 'D7'),
    (1600, 1800, 'R6'),
    (1800, 2000, 'R5'),
    (2000, 2200, 'R4'),
    (2200, 2400, 'N3'),
    (2400, 2600, 'N2'),
    (2600, 2800, 'N1'),
]


def elo_rank(elo):
    for low, high, alias in _ELO_RANKS:
        if low <= elo < high:
            return alias
    return None


class Club(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Member(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='members')
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    singles_elo = models.IntegerField(default=1000)
    doubles_elo = models.IntegerField(default=1000)
    mixed_doubles_elo = models.IntegerField(default=1000)

    @property
    def singles_rank(self):
        return elo_rank(self.singles_elo)

    @property
    def doubles_rank(self):
        return elo_rank(self.doubles_elo)

    @property
    def mixed_doubles_rank(self):
        return elo_rank(self.mixed_doubles_elo)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Team(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='teams')
    name = models.CharField(max_length=255)
    members = models.ManyToManyField(Member, related_name='teams', blank=True)

    def __str__(self):
        return self.name

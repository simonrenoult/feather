from django.db import models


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

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Team(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='teams')
    name = models.CharField(max_length=255)
    members = models.ManyToManyField(Member, related_name='teams', blank=True)

    def __str__(self):
        return self.name

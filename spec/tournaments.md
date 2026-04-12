# Tournaments

A tournament is an individual competition between players (no teams involved).

## Models

### Tournament
- `name` — string
- `participants` — M2M to `clubs.Member`

### TournamentMatch
- `tournament` — FK to Tournament (cascade delete)
- `player_1`, `player_2` — FK to `clubs.Member`
- `winner` — FK to `clubs.Member`, nullable
- `set1_p1`, `set1_p2`, `set2_p1`, `set2_p2` — nullable positive integers (points per set, p1/p2 perspective)
- Unique constraint on `(tournament, player_1, player_2)`

Matches are best of 2 sets to 21 points.

# Tournaments

A tournament is an individual competition between players (no teams involved).

## Models

### Tournament
- `name` — string
- `participants` — M2M to `clubs.Member`

### TournamentMatch
- `tournament` — FK to Tournament (cascade delete)
- `player_1`, `player_2` — FK to `clubs.Member`
- Unique constraint on `(tournament, player_1, player_2)`

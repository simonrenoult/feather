# Championships

A championship is a competition between a fixed set of teams. Each team plays every other team twice — once at home, once away (full round-robin).

## Models

### Championship
- `name` — string
- `teams` — M2M to `clubs.Team`

Call `championship.generate_matches()` after the team list is finalised to create all fixtures. The method is idempotent.

### Match
- `championship` — FK to Championship (cascade delete)
- `home_team`, `away_team` — FK to `clubs.Team`
- Unique constraint on `(championship, home_team, away_team)`

For N teams, a championship produces N × (N − 1) matches.

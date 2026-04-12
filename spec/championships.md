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
- `winner` — FK to `clubs.Team`, nullable
- `date` — DateField, nullable
- Unique constraint on `(championship, home_team, away_team)`

For N teams, a championship produces N × (N − 1) matches.

### Rubber
A rubber is one of the 7 individual games within a Match.

- `match` — FK to Match (cascade delete)
- `discipline` — choice: `MS1`, `MS2`, `WS`, `MD`, `WD`, `MX1`, `MX2`
- `home_players` — M2M to `clubs.Member`
- `away_players` — M2M to `clubs.Member`
- `winner` — `'home'` / `'away'` / null
- `set1_home`, `set1_away`, `set2_home`, `set2_away` — nullable positive integers (points per set, 0–21+)
- Unique constraint on `(match, discipline)`

Matches are best of 2 sets, each played to 21 points.

The 7 disciplines per match: 2 men's singles (MS1, MS2), 1 women's singles (WS), 1 men's doubles (MD), 1 women's doubles (WD), 2 mixed doubles (MX1, MX2).

## Match detail page

URL: `/championships/matches/<pk>/` — name `championship-match-detail`. Shows result (home/away teams, winner) and a rubbers table (discipline, home players, away players, H/A/— result).

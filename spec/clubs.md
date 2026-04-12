# Clubs

A club is the central entity. It has members and teams.

## Models

### Club
- `name` — unique string

### Member
- `club` — FK to Club (cascade delete)
- `first_name`, `last_name` — strings
- `singles_elo`, `doubles_elo`, `mixed_doubles_elo` — integer ELO scores, default 1000
- `singles_rank`, `doubles_rank`, `mixed_doubles_rank` — computed alias properties (e.g. `D9`, `R6`)

## ELO rank aliases

| Alias | ELO range     |
|-------|---------------|
| P12   | 400 – 600     |
| P11   | 600 – 800     |
| P10   | 800 – 1000    |
| D9    | 1000 – 1200   |
| D8    | 1200 – 1400   |
| D7    | 1400 – 1600   |
| R6    | 1600 – 1800   |
| R5    | 1800 – 2000   |
| R4    | 2000 – 2200   |
| N3    | 2200 – 2400   |
| N2    | 2400 – 2600   |
| N1    | 2600 – 2800   |

### Team
- `club` — FK to Club (cascade delete)
- `name` — string
- `members` — M2M to Member (optional)

## Seed data

5 clubs, 25 members, 6 teams. Each team has 2 men and 2 women to support all 7 rubber disciplines.

## Club detail page

URL: `/clubs/<pk>/` — name `club-detail`. Shows two cards: Members (name + ELO ranks, linked to member detail) and Teams (name linked to team detail, championships listed, members listed).

## Member detail page

Displays: ELO rankings, overall stats (played/wins/losses), match history, and competitions.

**Match history** card combines championship matches (team vs team) and tournament matches (1v1) into a single list. Each row shows: type (Championship / Tournament), competition name (linked), opponent (linked), result (W / L / pending).

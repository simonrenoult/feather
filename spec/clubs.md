# Clubs

A club is the central entity. It has members and teams.

## Models

### Club
- `name` — unique string

### Member
- `club` — FK to Club (cascade delete)
- `first_name`, `last_name` — strings
- `singles_elo`, `doubles_elo`, `mixed_doubles_elo` — integer ELO scores, default 1000

### Team
- `club` — FK to Club (cascade delete)
- `name` — string
- `members` — M2M to Member (optional)

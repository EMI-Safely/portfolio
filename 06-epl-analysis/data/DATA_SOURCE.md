# Data Source & Copyright Notice

Raw match-by-match Premier League CSV files are **not included** in this repository and are excluded via `.gitignore` (`data/*.csv`) to respect data licensing and redistribution terms.

## Required Local File

Place your own cleaned CSV file at:

```
data/epl_2025_26_matches.csv
```

## Expected Schema (380 rows, 1 row per match)

| Column | Type | Description | Example |
|---|---|---|---|
| `date` | `YYYY-MM-DD` | Match date | `2026-05-24` |
| `matchweek` | `int` | Official matchweek (`1`–`38`) | `38` |
| `home_team` | `str` | Home club name | `Crystal Palace` |
| `away_team` | `str` | Away club name | `Arsenal` |
| `home_goals` | `int` | Full-time home goals | `1` |
| `away_goals` | `int` | Full-time away goals | `2` |
| `note` | `str` (optional) | Postponement / context flag | `Postponed MW31` |

## Public Reference Sources (2025/26 Season)

- **Official Standings & Title Run-In:** Premier League (`premierleague.com`) — season `15 Aug 2025 – 24 May 2026`, Champion: **Arsenal** (`85 pts`, `W26 D7 L5`, `GD +44`)
- **Historical CSV Format:** Commonly available as season downloads from public football results archives (e.g., `football-data.co.uk`)
- **Postponed Fixture Example:** `2026-05-13` — MW31 `Man City 3–0 Crystal Palace` (played between MW36 and MW37)

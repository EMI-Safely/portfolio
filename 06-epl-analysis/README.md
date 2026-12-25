# English Premier League Data Analysis

**Status:** Done  |  **Date:** May 2026  |  **Type:** personal project

## Summary

Analysis of match results and team performance for the **2025/26 English Premier League season** (15 August 2025 – 24 May 2026, 380 matches, 1,045 goals), with regression and basic machine learning (`scikit-learn`) to predict the champion. Completed right after **Arsenal** clinched the title with **85 points** (W26 D7 L5, GD +44).

## Tools

Excel, Python, pandas, scikit-learn

## Key results

Trained a simple `LogisticRegression` match-outcome model (plus a `LinearRegression` goal-difference baseline) on home/away goals scored & conceded per game, PPG, and GD/game, then **masked the final 30, 20, and 10 matchweeks** (`MW1–8`, `MW1–18`, and `MW1–28` visible — hiding `300`, `200`, and `100` matches). Expanding the visible sample from 8 to 28 matchweeks cuts **sample noise** dramatically: final-table **MAE drops from 10.68 to 3.80 points**, match-outcome accuracy improves from **45.0% to 48.0%**, and exact rank matches rise from **3/20 to 5/20**.

| Masked Matchweeks | Cutoff | Visible Matches | Masked Matches | Champion Pick | Pred. Pts | Table MAE (pts) | Match Accuracy | Exact Ranks |
|---:|---:|---:|---:|---|---:|---:|---:|---:|
| **30 MW** | MW1–8 | 80 | 300 | Man City | 81.6 | 10.68 | 45.0% | 3/20 |
| **20 MW** | MW1–18 | 180 | 200 | Man City | 78.5 | 5.98 | 46.0% | 4/20 |
| **10 MW** | MW1–28 | 280 | 100 | Arsenal | 78.4 | 3.80 | 48.0% | 5/20 |

![preview](images/preview.png)

## Files

- `notebooks/` : analysis and model notebook (`epl_2025_26_prediction.ipynb`)
- `data/` : source notes and CSV schema (`DATA_SOURCE.md`) — raw `.csv` excluded via `.gitignore` for data copyright
- `images/` : league table and prediction charts (`preview.png`, `actual_table_2025_26.png`, `masking_comparison.png`)

## Run it

```bash
pip install -r requirements.txt
jupyter notebook
```

> **Data setup:** Because the raw matchweek CSV is excluded via `.gitignore` (`data/*.csv`), place your local `epl_2025_26_matches.csv` inside `data/` following `data/DATA_SOURCE.md` before re-running the notebook.

## Assumptions and limitations

- **Plug-and-play on real data (results subject to change):** The notebook has zero hardcoded team names and runs directly on **any real full-season `.csv`** matching the schema in `data/DATA_SOURCE.md`. Outputs and charts update automatically if you drop in real **Premier League**, **Serie A**, **La Liga**, or other league match data — the pre-rendered May 2026 preview uses the **exact official 2025/26 final standings** and all **40 real May 2026 scores** (MW35–MW38 + postponed MW31), with MW1–MW34 mathematically reconstructed strictly to illustrate the pipeline since raw `.csv` files are excluded via `.gitignore`.
- **Designed for EPL & Serie A:** Built primarily with the **Premier League and Serie A** in mind, where title races and European qualification usually stay competitive into the final matchweeks — unlike leagues that often lose competitiveness early and are dominated by the usual suspects.
- The model uses only basic team-level **home/away goals, PPG, and GD per game**—it omits injuries, suspensions, managerial changes, European fixture congestion, and expected goals (xG).
- Official 2025/26 season milestones referenced: Arsenal crowned champions on **24 May 2026** (beating Crystal Palace 2–1 away after Man City's 1–1 draw at Bournemouth on 19 May); relegated: West Ham (39 pts), Burnley (22 pts), Wolves (20 pts).

## What I learned

How **postponed matches** and **small-sample noise** affect predictions:
- **Sample noise fades slowly:** At just **8 matchweeks** (80 matches), one or two high-scoring games or random upsets skew each team's attack/defense rates heavily, producing large final-table errors (**10.68 pts MAE**). By **18 matchweeks** (halfway, 180 matches) and **28 matchweeks** (280 matches), team strength estimates stabilize and error drops sharply (**3.80 pts MAE**).
- **Postponed fixtures complicate mid-season snapshots:** In the 2025/26 run-in, the postponed **MW31** fixture (**Man City 3–0 Crystal Palace**, played **13 May 2026** between MW36 and MW37) sits inside all three masked windows, illustrating why uneven games-played counts distort raw league tables until catch-up games are played.

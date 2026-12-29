# FPL Engine

FPL Engine is a Python project for building a data-driven Fantasy Premier League (FPL) decision-support system. The long-term goal is to combine player-point predictions with constrained optimization and forward-looking strategy to improve expected points across the season.

## Objective

Maximize expected cumulative FPL points over the remainder of the season while respecting official rules, available resources, and uncertainty in future player performance.

The engine is organized around three connected problems:

1. **Prediction:** How many points is each player expected to score?
2. **Optimization:** Which squad and gameweek decisions best use the available budget and FPL rules?
3. **Strategy:** How should today's decisions account for future opportunities and uncertainty?

## Decisions to Support

| Category | Question |
| --- | --- |
| Squad selection | Which 15 players should I own? |
| Starting lineup | Which 11 should I start? |
| Bench | What order should my substitutes be in? |
| Captaincy | Who should be captain and vice-captain? |
| Transfers | Who should I buy and sell? |
| Transfer banking | Should I save my free transfer? |
| Transfer hits | Is taking a −4 or −8 worth it? |
| Chip strategy | Which chip should I use and when? |
| Long-term planning | How should I prepare for upcoming fixtures? |
| Risk management | How should I account for injuries and rotation? |

## Current Scope

The current pipeline fetches bootstrap, fixture, and player-history data from the FPL API, then builds a player-by-fixture feature store. Fixture-level rows are used because a player can play more than once in a gameweek, such as during a double gameweek.

The project is being developed toward these components:

- **FPLClient:** communicates with the FPL API.
- **PredictionModel:** trains and generates player-point predictions.
- **SquadOptimizer:** selects a squad and lineup under FPL constraints.
- **TransferPlanner:** evaluates transfer and longer-term strategies.

The prediction objective is to estimate each player's points for the upcoming gameweek using only information available before the transfer deadline.

## Modeling Considerations

- Account for the 15-player squad structure, budget, position and club limits, free transfers, and transfer rules.
- Evaluate chips such as Wildcard, Free Hit, Triple Captain, and Bench Boost as part of season-long planning.
- Represent uncertainty in player performance, injuries, and rotation rather than relying only on point estimates.
- The FPL API does not provide prior-season gameweek history through the player-history endpoint used by this project, so multi-season training data will need to be assembled separately.

## Data Pipeline

The package requires Python 3.12 or later. Install the project and its dependencies with:

```bash
python -m pip install -e .
```

Run the data pipeline with:

```bash
python -m fpl_engine.pipeline
```

The pipeline downloads the current FPL data and writes raw data and a processed Parquet feature store under `Data/`.

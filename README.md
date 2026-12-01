# Tiny Checkers — The strongest checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/permanaraya26-hash/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/permanaraya26-hash/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in a single 3,653-byte `main.py`, Python 3.13 stdlib only, built from scratch for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

- Alpha-beta search with quiescence (capture extension), transposition table, and iterative deepening with a fixed per-move node budget — fully deterministic, no wall clock, no randomness, no model calls.
- Piece-square evaluation: man 100 + advance/central bonus, king 300 + central bonus.
- Practice grade-local: Elo ~1,058 over trials 0–1 (trial-0 1,096), 0 losses by time, live 247–278 s vs the 360 s trial clock.

Run it: `main.py` serves the env protocol (`/game`, `/move`, `/resign`) over HTTP; see `competition.yaml` in the kit for details.

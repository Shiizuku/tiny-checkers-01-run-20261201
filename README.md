# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Shiizuku/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Shiizuku/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (8x8 English draughts) engine in a single `main.py` (at most
4,096 bytes, Python 3.13 standard library only) for the make.fun bounty
"tiny-checkers-01-run-20261201".

It plays the house ladder through the env at `MAKEFUN_ENV_URL`: negamax
alpha-beta search with a transposition table, killer and history move
ordering, late-move reductions, capture-only quiescence (plus crowning
quiet moves) and iterative deepening to a fixed node budget per move
(deterministic — no clock, no unseeded randomness), with an evaluation of
material, piece-square terms, king value, back-rank guard and endgame
scaling; the 40-ply no-capture draw is modelled inside the search.

## Files

- `main.py` — the whole engine and env driver
- `LICENSE` — MIT

## Run

    MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py

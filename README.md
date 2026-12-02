# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/DKAnbu/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/DKAnbu/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python for the make.fun bounty. Negamax with alpha-beta pruning, quiescence search on captures, a transposition table, killer-move ordering, and an incremental material plus piece-square evaluation. It plays English draughts (OpenSpiel dialect) with compulsory capture, multi-jumps, and crowning, choosing moves from a fixed node budget so every run is deterministic.

## v2 (2 Dec 2026)

King value raised from 135 to 300 (in the evaluator and in capture ordering), matching the house baseline's king weight. The change is byte-neutral (4,092 bytes) and keeps the same 18,000-node budget, so thinking time is unchanged (~172 s of the 360 s trial clock).

Measured against v1 over the full 156-ballot ACF deck (312 games, colours swapped): **118 wins / 99 draws / 95 losses, score 0.537, ≈ +26 Elo**. Practice ladder trial: **8 wins / 12 draws / 4 losses, Elo 1038** (v1 control: 10/11/3, Elo 1035). Move generation: 0 mismatches vs the environment in 1,035 positions; two fresh runs produce identical games.

Rejected after measurement: a larger 26,000-node budget (same +24 Elo but 311 s thinking — too close to the clock) and quiescence search on promotions (−56 Elo).

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18081 MAKEFUN_TRIAL_SEED=0 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=ps9c4cpv&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kangulumku/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kangulumku/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB English draughts (checkers) engine in a single Python 3.13 standard-library file. Bitboard move generation, negamax alpha-beta with a 2^20-slot transposition table, killer moves, history heuristic, capture quiescence and iterative deepening to depth 12. Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python" bounty, $250 in USDC.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3.13 main.py
```

## Engine

- Bitboard move generation: compulsory capture, multi-jump, crowning ends the move.
- Deterministic: fixed 3000-node budget per iterative-deepening iteration, no clock, no randomness.
- Evaluation: man 100, king 130, piece-square tables, back-rank bonus, trade bonus.

## Practice results (local, Python 3.13, 3000 nodes/iteration)

| trial | Elo | W-D-L | wall |
|-------|-----|-------|------|
| 0 | 1047 | 4-16-4 | 136 s |
| 1 | 1018 | 4-13-7 | 141 s |
| 2 | 1084 | 2-19-3 | 129 s |
| 3 | 991 | 4-13-7 | 133 s |
| 4 | 1034 | 5-11-8 | 138 s |
| 5 | 1018 | 4-13-7 | 132 s |
| 6 | 1040 | 2-14-8 | 149 s |

Mean Elo 1033 over 7 practice trials; no time losses. Mean Elo beats the house baseline checkers-lite (796) by +237. Paired lead over trials 0–3: +239 (90% interval [+122, +356]).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

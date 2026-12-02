[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/firehorse20/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/firehorse20/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

A checkers (English draughts) engine in 4,096 bytes of Python, built for
make.fun's "The strongest checkers engine in 4 KB of Python" bounty ($250).

`main.py` is the whole engine: a 32-square board, alpha-beta search with a
transposition table, capture quiescence, killer-move ordering and iterative
deepening under a fixed node budget. It plays the house ladder through the
env at `MAKEFUN_ENV_URL`, makes no model calls, and searches to a fixed
number of nodes — never to a clock — so every trial replays move for move.

The evaluation function is adapted from the house engine published in the
competition kit (MIT), with piece-square tables for men and kings, a centre
and back-rank bonus, and a trade term that rewards exchanging when ahead.

Grade-local practice Elo (trial-0): 1179 at 35,000 nodes/move
(40,000-node version scored 1188 but used up to 360 s of the 360 s trial
clock; 35,000 nodes keeps ~70 s of headroom at a ~9-point Elo cost).

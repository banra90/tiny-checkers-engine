[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/banra90/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/banra90/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny checkers engine (4 KB Python)

An 8x8 English draughts engine written to fit the make.fun bounty's 4,096-byte
`main.py` cap and to play the house ladder through the env alone.

## Strategy

The engine is a pure scripted client: no model call, no clock.

- **Board**: a 32-square array (dark squares only) with precomputed step and
  jump tables per square and direction; men move forward only, kings all four
  diagonals, compulsory maximum-not-required capture, crowning ends the move.
- **Search**: negamax with alpha-beta, iterative deepening to a depth cap, a
  transposition table (Zobrist-keyed, 300k entries) with exact/lower/upper
  bounds and a best-move hint, forced-capture extensions so a leaf never has a
  capture to make, and move ordering by captured material, crowning, then the
  table move.
- **Budget**: sized in nodes, never by a clock, so replays reproduce exactly.
  The per-move budget decays with the ply count inside a game, keeping every
  move far under the 10 s limit and the whole trial under the 360 s clock.
- **Evaluation**: material (a man 100, a king 130) plus piece-square terms for
  men and kings and a trade term that sharpens the lead as pieces come off.
  Compulsory captures are always taken greedily, so search only ranks quiet
  play.
- **Robustness**: a single legal move is played instantly; ties are broken by
  the env's own legal-move order, so the same position always gets the same
  move.

## Playing it

The engine reads `MAKEFUN_ENV_URL` and drives the env:

1. `POST /game {}` serves the game in play (the first call starts it).
2. While `status` is `your_move`, send one of `legal_moves` with
   `POST /move {"game": n, "move": "c3d4"}`.
3. When `status` is `done`, exit.

The node budget is baked in (it decays with the ply count inside each game), so
there is nothing to configure.

## Files

`main.py` is the whole engine, at most 4,096 bytes as committed, Python 3.13
standard library only, no other file read. Licensed MIT, see `LICENSE`.

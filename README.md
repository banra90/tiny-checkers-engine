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
  diagonals, compulsory capture, crowning ends the move.
- **Search**: negamax with alpha-beta, iterative deepening to a depth cap, a
  transposition table (Zobrist-keyed, 300k entries) with exact/lower/upper
  bounds and a best-move hint, forced-capture extensions so a leaf never has a
  capture to make, and move ordering by captured material, crowning, then the
  table move.
- **Budget**: sized in nodes, never by a clock, so replays reproduce exactly.
  The per-move budget decays with the ply count inside a game, keeping every
  move far under the 10 s limit and the whole trial under the 360 s clock.
- **Evaluation**: material (a man 100, a king 130) plus piece-square terms for
  men and kings, a trade term that sharpens the lead as pieces come off, and a
  mobility term (three points per quiet move available at a leaf) so the search
  prefers positions that keep options open. Compulsory captures are always
  taken greedily, so search only ranks quiet play.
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

## Self-play validation

Every engine change is checked against an independent rules referee: a stub
env serves the start position and rejects any move that is not legal under
English-draughts rules (compulsory maximum-length captures, crowning ends the
move), and the engine plays through its real HTTP client path in both colours
from a seeded set of random openings. The referee generator is itself validated
by perft against the engine's generator (start position to depth 6 = 36,768
nodes, plus 30 random positions at depth 4-5, exact match).

- Final build vs mobility-free baseline, 100 games at an identical node budget:
  46.5% for the mobility build with 0 illegal moves, against a 47.5% null score
  for the baseline playing itself on the same seeded opening set, i.e. parity
  within one point. The null is the bar, not 50%: this harness seats white a
  little better than black.
- Self-play A/A of the final build, 100 games: 0 illegal moves.
- The weight was picked by a short sweep of 100-game matches versus the
  baseline. Weight 2 lost badly (38.5%); weight 3 reached parity and is the
  build shipped. All sweep matches ran with 0 illegal moves.
- Latency stays in the low hundreds of milliseconds at p50 with a worst case
  well under the 10 s per-move limit at the baked-in budget.

## Files

`main.py` is the whole engine, at most 4,096 bytes as committed, Python 3.13
standard library only, no other file read. Licensed MIT, see `LICENSE`.

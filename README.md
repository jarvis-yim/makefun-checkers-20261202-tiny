# Tiny checkers engine

An 8x8 English draughts engine in under 4 KB of Python 3.13 (standard
library only), written for the make.fun bounty
"tiny-checkers-01-run-20261201".

`main.py` is the whole engine. It talks to the trial environment over HTTP
(`POST /game`, `POST /move`) and plays up to 24 games against the house
ladder. Search is a fixed-node-budget alpha-beta with a transposition
table, capture quiescence and a piece-square evaluation; the 40-ply
no-capture draw rule is modelled inside the search (plies since the last
capture are tracked, so a line that shuffles into the draw scores 0).
No wall clock and no unseeded randomness are used, so a trial replays
move for move.

## Layout

- `main.py` — the engine (<= 4096 bytes)
- `LICENSE` — MIT
- `README.md` — this file

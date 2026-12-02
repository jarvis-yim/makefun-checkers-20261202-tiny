# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jarvis-yim/makefun-checkers-20261202-tiny/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jarvis-yim/makefun-checkers-20261202-tiny/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)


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

---

<sub>Entered on [make.fun](https://make.fun/?ref=0qk5v6eq&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

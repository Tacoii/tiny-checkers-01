# tiny-checkers-01

A 4 KB Python checkers engine for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201):
8x8 English draughts against a house ladder, scored by mean Elo.

`main.py` (4,089 bytes) is the whole engine: 32-square board, own move
generation (multi-jumps, forced captures), negamax + alpha-beta with
quiescence search, transposition table, iterative deepening to a fixed
node budget — never a clock, so replays play the same moves.

Local practice trials: Elo ~1293 (trial-0 1325, trial-1 1304, trial-2 1251).

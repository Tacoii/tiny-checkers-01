# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Tacoii/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Tacoii/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201):
8x8 English draughts against a house ladder, scored by mean Elo.

`main.py` (3,826 bytes) is the whole engine: 4-int bitboards, own move
generation (recursive multi-jumps, forced captures, crowning ends the
move), negamax + alpha-beta with capture quiescence, transposition
table, iterative deepening to a fixed node budget (18,000 / 9,000 nodes
a move) — never a clock, so replays play the same moves. Evaluation is
the house family: men 100 / kings 130, piece-square tables, and a
trade term that grows the material lead as pieces come off.

Local practice trial-0 (house redraws its variation every run, so
single-trial numbers move): 1,110 Elo on the first build, 1,051 after
a move-preserving move-generation speedup; no timeout losses in either
run, all losses by no_moves and most draws by the 40-ply no-capture
rule.

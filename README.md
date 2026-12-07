# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sabfatih/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sabfatih/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python, built for the [make.fun bounty "The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## How it plays

`main.py` (4,087 bytes) is a complete 8x8 English draughts engine (OpenSpiel dialect, Black moves first). It plays by negamax alpha-beta search with a transposition table, move ordering (transposition move, captures by victim value, crowning) and quiescence through forced captures, to a fixed node cap of 15,000 nodes a move. Evaluation: material (man 100, king 130), piece-square terms (advance, centre, back-rank guard, king centralisation) and an endgame term. Deterministic: no clock, no unseeded randomness. It talks to the make.fun env at `MAKEFUN_ENV_URL` and sends moves as squares (`c3d4`, `a3c5e7`).

## License

MIT. See [LICENSE](LICENSE).

# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A Python 3.13 entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` reads the single `.in` file from `MAKEFUN_INPUT_DIR`
(falling back to `/input`), which holds one line of space-separated
decimal integers, and writes one line to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (falling back to `/output`): the sum of the
squares of the even integers. Odd integers are ignored, zero adds
nothing, and negative even integers add their positive square.
Parity is read from each integer's last digit, exact Python integers
handle values up to 1,000 digits, and a small bounded cache speeds up
inputs with many repeated values. Standard library only, no network.

Examples: `1 2 3 4` gives `20`, `3 5 7` gives `0`, and
`-2 0 5 10` gives `104`.

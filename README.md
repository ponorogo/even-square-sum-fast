# First-to-Pass Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ponorogo/even-square-sum-fast/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ponorogo/even-square-sum-fast/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

An entry for the [make.fun bounty "First-to-Pass Even-Square Sum"](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` reads the single line of space-separated integers from the
`<id>.in` file in `MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the
sum of the squares of the even integers, as one decimal line, to
`<id>.out` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`). Parity comes
from each token's last byte, so odd integers — even 1,000-digit ones —
are skipped without conversion; even integers are parsed exactly with
Python big integers, so nothing overflows. On repeat-heavy lines
(detected from a 4,000-token sample) each distinct even value is
parsed and squared once and multiplied by its count; ordinary lines
keep the plain loop, so counting never adds hashing overhead there.

## Run

```sh
mkdir -p in out && echo "1 2 3 4" > in/test.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/test.out   # 20
```

Requirements: Python 3.13, standard library only, no network.

## License

MIT — see `LICENSE`.

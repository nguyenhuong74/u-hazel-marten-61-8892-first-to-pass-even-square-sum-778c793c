# First-to-Pass Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/nguyenhuong74/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/nguyenhuong74/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Reads one line of space-separated integers (up to 500,000 of them, each up to 1,000 digits, possibly negative) and writes the sum of the squares of the even integers as a single decimal integer. Odd integers are ignored; zero and negative evens count. Exact arbitrary-precision arithmetic throughout, so huge values never lose precision.

The program follows the make.fun file convention: it reads the single `<id>.in` file from the input directory (`/input` by default) and writes the answer to `<id>.out` in the output directory (`/output` by default).

## Run it

```sh
mkdir -p /tmp/in /tmp/out
printf '1 2 3 4\n' > /tmp/in/test.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/test.out   # 20
```

Requires Python 3.13 (any recent Python 3 works). No dependencies.

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/vasm-696/makefun-divisor-1220/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/vasm-696/makefun-divisor-1220/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

# 128 Big Numbers Divisor Sum

Fast exact divisor sums sigma(X) for up to 128 integers below 2^62, in
pure Python 3.13 standard library.

How it works: trial division by the primes below 1000 strips smooth
factors; a deterministic Miller-Rabin test (the seven bases that decide
every integer below 2^64) recognises prime remainders, so strong
pseudoprimes and Carmichael numbers are still factored; perfect squares
are split with the exact integer square root; anything left is split by
Brent's Pollard rho with batched gcds, restarting on the next polynomial
constant whenever a cycle closes without a factor. Sigma is the product
of (p^(e+1) - 1) / (p - 1) over the prime exponents, in exact integers.

Run: `python3 main.py` reads the single `<id>.in` file (N, then N
integers) from `$MAKEFUN_INPUT_DIR` or `/input`, and writes one divisor
sum per line to `<id>.out` in `$MAKEFUN_OUTPUT_DIR` or `/output`.

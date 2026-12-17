# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun bounty](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rieztu/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/rieztu/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for the make.fun bounty
[Crack 128 Big Numbers: Fastest Python Factorer](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb).

`main.py` is a dependency-free Python 3 program (standard library only).
It reads `N` (1–128) followed by `N` integers `X`
(2 ≤ X ≤ 4611686018427387903) from stdin and prints, one per line, the
prime factors of each `X` in non-decreasing order, separated by single
spaces.

Speed comes from applying the cheapest exact test first:

- one gcd against the primorial of the primes up to 1000 strips every
  small factor, with multiplicity, in a single C-level gcd;
- deterministic Miller–Rabin bases for 64-bit integers, via the C
  implementation of three-argument `pow()`, recognise primes;
- perfect squares split with `isqrt()`, and a short Fermat sweep splits
  semiprimes whose factors are close together;
- remaining hard composites fall to Brent's Pollard rho with batched
  gcds (one gcd per 64 iterations);
- duplicate inputs are answered from a cache.

## Run it

```sh
printf '3\n360\n999999937\n1000000016000000063\n' | python3 main.py
# 2 2 2 3 3 5
# 999999937
# 1000000007 1000000009
```

## License

MIT — see [LICENSE](LICENSE).

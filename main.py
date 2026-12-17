#!/usr/bin/env python3
"""Factor up to 128 integers below 2^62, fastest-first.

Strategy, cheapest test first:
  * one gcd against the primorial of the primes <= 1000 strips every
    small factor (with multiplicity) in a single C-level gcd;
  * deterministic Miller-Rabin for 64-bit integers (the seven bases
    below are proven for n < 2^64) recognises primes, using the C
    implementation of three-argument pow();
  * perfect squares split via isqrt();
  * anything left is a hard composite and falls to Brent's variant of
    Pollard's rho with batched gcds (one gcd per 64 steps), which
    finds a factor p in about sqrt(p) iterations.

Only the Python standard library is used.  Input is N followed by N
integers on stdin; output is one line per integer listing its prime
factors in non-decreasing order, separated by single spaces.
"""

import sys
from math import gcd, isqrt, prod


def _primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(limit + 1) if sieve[i]]


_SMALL = _primes_upto(1000)
_PRIMORIAL = prod(_SMALL)

# Deterministic for n < 2^64.
_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64 (n coprime to _PRIMORIAL)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n):
    """Return a non-trivial factor of composite n (Brent's Pollard rho)."""
    # Deterministic seeds: retry with the next polynomial constant if a
    # run collapses onto n itself (rare).
    for c in range(1, 1000):
        y = 2
        r = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r:
                ys = y
                q = 1
                steps = 64 if r - k > 64 else r - k
                for _ in range(steps):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += steps
                if g > 1:
                    break
            r <<= 1
        if g == n:
            # Backtrack one step at a time through the final batch.
            while True:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
                if g > 1:
                    break
        if g != n:
            return g
    raise AssertionError("Pollard rho failed to split %d" % n)


def _factor(n, out):
    """Append the prime factors of n > 1 to out (unordered)."""
    g = gcd(n, _PRIMORIAL)
    if g > 1:
        for p in _SMALL:
            if g % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                while g % p == 0:
                    g //= p
                if g == 1:
                    break
        if n == 1:
            return
    # n is now coprime to every prime <= 1000.
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if _is_prime(m):
            out.append(m)
            continue
        root = isqrt(m)
        if root * root == m:
            stack.append(root)
            stack.append(root)
            continue
        # A short Fermat sweep splits semiprimes whose factors are
        # close together (a - sqrt(m) steps) far cheaper than rho;
        # 128 steps is negligible overhead when it does not apply.
        a = root + 1
        b2 = a * a - m
        d = 0
        for _ in range(128):
            b = isqrt(b2)
            if b * b == b2:
                d = a - b
                break
            b2 += 2 * a + 1
            a += 1
        if not 1 < d < m:
            d = _rho(m)
        stack.append(d)
        stack.append(m // d)


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    count = int(data[0])
    values = [int(tok) for tok in data[1 : 1 + count]]
    cache = {}
    lines = []
    for value in values:
        line = cache.get(value)
        if line is None:
            factors = []
            _factor(value, factors)
            factors.sort()
            line = " ".join(map(str, factors))
            cache[value] = line
        lines.append(line)
    sys.stdout.write("\n".join(lines))
    if lines:
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()

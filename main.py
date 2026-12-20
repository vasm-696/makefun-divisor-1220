import os
from math import gcd, isqrt

# Small primes by trial division, for stripping smooth factors cheaply.
SMALL = []
for _i in range(2, 1000):
    if all(_i % _p for _p in SMALL if _p * _p <= _i):
        SMALL.append(_i)

# Deterministic Miller-Rabin bases for every integer below 2**64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    # Callers only pass numbers coprime to every small prime, so the
    # Miller-Rabin rounds below are the whole test.
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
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


def rho(n):
    """One nontrivial factor of composite n, by Brent's Pollard rho."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, mult, out):
    """Add the prime exponents of n**mult into the dict out."""
    if n == 1:
        return
    root = isqrt(n)
    if root * root == n:
        factor(root, mult * 2, out)
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + mult
        return
    d = rho(n)
    factor(d, mult, out)
    factor(n // d, mult, out)


def sigma(x):
    result = 1
    rest = x
    for p in SMALL:
        if rest == 1:
            break
        if rest % p == 0:
            power = p
            while rest % p == 0:
                rest //= p
                power *= p
            result *= (power - 1) // (p - 1)
    if rest > 1:
        exponents = {}
        factor(rest, 1, exponents)
        for p, e in exponents.items():
            result *= (pow(p, e + 1) - 1) // (p - 1)
    return result


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        numbers = list(map(int, handle.read().split()))
    count = numbers[0]
    cache = {}
    answers = []
    for x in numbers[1:1 + count]:
        if x not in cache:
            cache[x] = str(sigma(x))
        answers.append(cache[x])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()

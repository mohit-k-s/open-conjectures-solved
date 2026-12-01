#!/usr/bin/env python3
"""Standalone 50-digit precision verification of the refutation of
Conjecture 2.1 of Zhi-Wei Sun (arXiv:1208.2683, 2012).
"""
from decimal import Decimal, getcontext
import math

getcontext().prec = 50


def main() -> None:
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    n = 9
    p9 = Decimal(23)

    # 1. Verify primorial inequality 23# > (23/e)^9
    primorial = 1
    for p in primes:
        primorial *= p
    assert primorial == 223_092_870
    e = Decimal(1).exp()
    rhs_prim = (p9 / e) ** n
    assert Decimal(primorial) > rhs_prim, "Primorial inequality failed"
    print(f"23# = {primorial} > (23/e)^9 = {rhs_prim:.6f}")

    # 2. Verify explicit counterexample at alpha = 1/1000, n = 9
    alpha = Decimal(1) / Decimal(1000)
    assert math.ceil(float(alpha)) == 1
    threshold = 2 * (1 ** 2) + 1 + 6
    assert n >= threshold

    lhs = sum((Decimal(p) / p9) ** alpha for p in primes) / Decimal(n)
    rhs = Decimal(1) / (alpha + 1)
    diff = lhs - rhs
    assert diff > 0, f"Expected lhs > rhs, got diff={diff}"
    print(f"n=9, alpha=1/1000: lhs - rhs = +{diff:.12e} > 0 -> COUNTEREXAMPLE VERIFIED!")


if __name__ == "__main__":
    main()

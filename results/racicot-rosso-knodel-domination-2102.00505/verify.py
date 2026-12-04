#!/usr/bin/env python3
"""Verify the counterexamples to Conjecture 4.1 of Racicot and Rosso
(arXiv:2102.00505 / DMTCS 2022).

Conjecture 4.1: For even n >= 6 and an odd prime p <= ceil(log2(n)) such that
2 is a primitive root mod p, gamma(KG_n) <= ceil(n / p).

Counterexample: n = 22, p = 5 -> gamma(KG_22) = 6 > 5 = ceil(22 / 5).
"""

from itertools import combinations


def build_knodel_closed_nbrs(n: int) -> list[int]:
    """Return closed-neighborhood bitmasks for KG_n."""
    assert n >= 6 and n % 2 == 0
    d = n.bit_length() - 1  # floor(log2(n))
    nbr = [1 << x for x in range(n)]
    for x in range(n):
        for t in range(1, d + 1):
            y = ((1 << t) - 1 - x) % n
            assert y != x
            nbr[x] |= 1 << y
    assert all(m.bit_count() == d + 1 for m in nbr), "Expected d-regular graph"
    return nbr


def verify_domination_lower_bound(n: int, k: int) -> bool:
    """Return True iff NO subset of size k dominates KG_n."""
    nbr = build_knodel_closed_nbrs(n)
    full = (1 << n) - 1
    for comb in combinations(range(n), k):
        cov = 0
        for v in comb:
            cov |= nbr[v]
        if cov == full:
            return False
    return True


def verify_dominating_set(n: int, dom: tuple[int, ...]) -> bool:
    nbr = build_knodel_closed_nbrs(n)
    full = (1 << n) - 1
    cov = 0
    for v in dom:
        cov |= nbr[v]
    return cov == full


def main() -> None:
    # Check p = 5 is a primitive root base 2
    assert {pow(2, k, 5) for k in range(1, 5)} == {1, 2, 3, 4}

    # Check the algebraic difference-set property for n = 22
    diffs = {(2**t2 - 2**t1) % 22 for t1 in range(1, 5) for t2 in range(1, 5) if t1 != t2}
    assert diffs == set(range(2, 22, 2)), f"Unexpected diffs: {diffs}"

    # Exhaustively verify gamma(KG_22) = 6 > 5 = ceil(22 / 5)
    assert verify_domination_lower_bound(22, 5)
    assert verify_dominating_set(22, (0, 1, 4, 5, 16, 17))
    print("PASS: n=22, p=5: gamma(KG_22) = 6 > 5 = ceil(22/5) (all C(22,5)=26334 5-sets checked).")

    # Also verify n = 24 (gamma = 6 > 5)
    assert verify_domination_lower_bound(24, 5)
    assert verify_dominating_set(24, (0, 2, 4, 9, 17, 19))
    print("PASS: n=24, p=5: gamma(KG_24) = 6 > 5 = ceil(24/5) (all C(24,5)=42504 5-sets checked).")

    print("ALL CHECKS PASSED: Conjecture 4.1 of arXiv:2102.00505 is refuted.")


if __name__ == "__main__":
    main()

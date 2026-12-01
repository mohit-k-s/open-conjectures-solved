#!/usr/bin/env python3
"""Verify the counterexample to the Even Monotonicity Conjecture of
Hanusa and Nath (arXiv:1201.6629 / J. Number Theory 133, 2013).

Conjecture: sc_{2t+2}(n) > sc_{2t}(n) for all n >= 20 and
            6 <= 2t <= 2 * floor(n / 4) - 4.

Counterexample: n = 40, 2t = 10 -> sc_12(40) = 16 = sc_10(40).
"""


def distinct_odd_partitions(n: int, max_odd: int | None = None):
    if max_odd is None:
        max_odd = n if n % 2 == 1 else n - 1
    if n == 0:
        yield ()
        return
    hi = min(max_odd, n if n % 2 == 1 else n - 1)
    for p in range(hi, 0, -2):
        for rest in distinct_odd_partitions(n - p, p - 2):
            yield (p,) + rest


def sc_partition_from_principal_hooks(odds: tuple[int, ...]) -> list[int]:
    """Reconstruct the Ferrers diagram rows of a self-conjugate partition
    from its principal diagonal hook lengths (distinct odd parts)."""
    d = len(odds)
    rows = [(odds[i] + 1) // 2 + i for i in range(d)]
    max_len = rows[0] if rows else 0
    for r in range(d, max_len):
        rows.append(sum(1 for x in rows[:d] if x > r))
    return rows


def is_t_core(rows: list[int], t: int) -> bool:
    """Return True iff the self-conjugate partition has no hook length divisible by t."""
    for i, rlen in enumerate(rows):
        for j in range(rlen):
            hook = (rlen - j) + (rows[j] - i) - 1
            if hook % t == 0:
                return False
    return True


def sc_via_gf(m: int, n: int) -> int:
    """Compute sc_m(n) via the Garvan-Kim-Stanton generating function
    prod_{i=1}^{m//2} sum_{x in Z} q^{m*x^2 + (2*i - 1)*x}."""
    poly = [0] * (n + 1)
    poly[0] = 1
    for i in range(1, m // 2 + 1):
        exps = []
        x = 0
        while True:
            e1 = m * x * x + (2 * i - 1) * x
            e2 = m * x * x - (2 * i - 1) * x
            if e1 > n and e2 > n:
                break
            if e1 <= n:
                exps.append(e1)
            if x > 0 and e2 <= n:
                exps.append(e2)
            x += 1
        new_poly = [0] * (n + 1)
        for e in exps:
            for j in range(n + 1 - e):
                if poly[j]:
                    new_poly[j + e] += poly[j]
        poly = new_poly
    return poly[n]


def main() -> None:
    n = 40
    two_t = 10
    upper = 2 * (n // 4) - 4
    assert n >= 20, "n must be >= 20"
    assert 6 <= two_t <= upper, f"2t={two_t} must be in [6, {upper}]"

    # Method 1: Direct enumeration of all self-conjugate partitions of 40
    total_sc = 0
    c10_direct = 0
    c12_direct = 0
    for odds in distinct_odd_partitions(n):
        rows = sc_partition_from_principal_hooks(odds)
        assert sum(rows) == n
        total_sc += 1
        if is_t_core(rows, 10):
            c10_direct += 1
        if is_t_core(rows, 12):
            c12_direct += 1

    # Method 2: Garvan-Kim-Stanton generating function
    c10_gf = sc_via_gf(10, n)
    c12_gf = sc_via_gf(12, n)

    assert c10_direct == c10_gf == 16
    assert c12_direct == c12_gf == 16
    assert not (c12_direct > c10_direct)

    print(
        f"PASS: n={n}, 2t={two_t} (6 <= {two_t} <= {upper}), "
        f"total self-conjugate partitions of {n} = {total_sc}."
    )
    print(
        f"      sc_10({n}) = {c10_direct} (direct) = {c10_gf} (GF), "
        f"sc_12({n}) = {c12_direct} (direct) = {c12_gf} (GF)."
    )
    print(
        "ALL CHECKS PASSED: Even Monotonicity Conjecture of arXiv:1201.6629 is refuted."
    )


if __name__ == "__main__":
    main()

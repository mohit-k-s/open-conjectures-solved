#!/usr/bin/env python3
"""Verify the counterexamples to Conjecture 1.1 of Zhi-Wei Sun (arXiv:1312.1166).

Conjecture 1.1 asserts that for any integers a and m > 0, the set
{a^n - n : n = 1, ..., 2*p_m - 3} contains a complete system of residues mod m,
where p_m is the m-th prime.
"""


def sieve_primes(limit: int) -> list[int]:
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(limit**0.5) + 1):
        if is_prime[i]:
            is_prime[i * i : limit + 1 : i] = [False] * len(
                range(i * i, limit + 1, i)
            )
    return [i for i, v in enumerate(is_prime) if v]


def verify_counterexample(m: int, a: int, primes: list[int], expected_pm: int) -> None:
    pm = primes[m - 1]
    assert pm == expected_pm, f"Expected p_{m} = {expected_pm}, got {pm}"
    L = 2 * pm - 3
    seen = set()
    pw = 1
    for n in range(1, L + 1):
        pw = (pw * a) % m
        seen.add((pw - n) % m)
    missing = sorted(set(range(m)) - seen)
    assert len(missing) >= 1, f"No missing residue for m={m}, a={a}"

    # Find the first n > L that actually hits missing[0]
    target = missing[0]
    n_first = L
    while True:
        n_first += 1
        pw = (pw * a) % m
        if (pw - n_first) % m == target:
            break

    # Double-check with direct modular exponentiation
    assert (pow(a, n_first, m) - n_first) % m == target
    for n in range(1, L + 1):
        assert (pow(a, n, m) - n) % m != target

    print(
        f"PASS: m={m}, a={a}, p_m={pm}, 2*p_m-3={L}: "
        f"covered {len(seen)}/{m} residues, missing={missing}, "
        f"first hit of {target} at n={n_first} > {L}."
    )


def main() -> None:
    primes = sieve_primes(10000)
    verify_counterexample(m=619, a=184, primes=primes, expected_pm=4567)
    verify_counterexample(m=829, a=525, primes=primes, expected_pm=6361)
    print("ALL CHECKS PASSED: Conjecture 1.1 of arXiv:1312.1166 is refuted.")


if __name__ == "__main__":
    main()

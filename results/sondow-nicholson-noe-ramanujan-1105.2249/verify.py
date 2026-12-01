#!/usr/bin/env python3
"""Standalone verification of the refutation of Conjecture 5 of
Sondow, Nicholson, and Noe (arXiv:1105.2249 / JIS Vol. 14, 2011).
"""


def sieve_pi(limit: int):
    is_p = bytearray([1]) * (limit + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i : limit + 1 : i] = bytearray(len(range(i * i, limit + 1, i)))
    pi = [0] * (limit + 1)
    c = 0
    for i in range(limit + 1):
        if is_p[i]:
            c += 1
        pi[i] = c
    return is_p, pi


def main() -> None:
    is_p, pi = sieve_pi(10000)

    # 1. Verify R_9 = 71 (checked up to 10000; x > 1000 covered by Rosser-Schoenfeld in PROOF.md)
    assert pi[70] - pi[35] == 8 < 9
    assert all(pi[x] - pi[x // 2] >= 9 for x in range(71, 10001))
    assert is_p[71] and pi[71] == 20
    print(f"Verified R_9 = 71, pi(R_9) = {pi[71]}, 22 * pi(R_9) = {22 * pi[71]}")

    # 2. Verify pi(3166) - pi(1583) = 197 < 198, forcing R_198 >= 3167 and pi(R_198) >= 448
    assert pi[3166] == 447
    assert pi[1583] == 250
    assert pi[3166] - pi[1583] == 197 < 198
    assert is_p[3167] and pi[3167] == 448
    assert pi[3167] > 22 * pi[71]
    print(f"Verified pi(3166) - pi(1583) = 197 < 198 => R_198 >= 3167 => pi(R_198) >= 448 > 440.")
    print("COUNTEREXAMPLE (m=22, n=9) VERIFIED!")


if __name__ == "__main__":
    main()

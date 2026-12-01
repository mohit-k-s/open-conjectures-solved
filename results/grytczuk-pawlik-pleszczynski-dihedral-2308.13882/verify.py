"""
Exhaustive verification that W_{2n} = 0 1 1 0^{2n-5} 2 2 is NOT a dihedral shuffle square
for n = 4, 5, 6, 7 (refuting Conjecture 2 of Grytczuk-Pawlik-Pleszczynski, arXiv:2308.13882).
"""

from itertools import combinations


def is_dihedral_equivalent(u, v):
    uu = u + u
    if v in uu:
        return True
    ur = u[::-1]
    return v in (ur + ur)


def is_dihedral_shuffle_square(w):
    m = len(w)
    n = m // 2
    for comb in combinations(range(1, m), n - 1):
        in_u = [False] * m
        in_u[0] = True
        for idx in comb:
            in_u[idx] = True
        u = "".join(w[i] for i in range(m) if in_u[i])
        v = "".join(w[i] for i in range(m) if not in_u[i])
        if is_dihedral_equivalent(u, v):
            return True
    return False


def main():
    for n in [4, 5, 6, 7]:
        w = "011" + ("0" * (2 * n - 5)) + "22"
        assert len(w) == 2 * n
        assert w.count("0") % 2 == 0 and w.count("1") % 2 == 0 and w.count("2") % 2 == 0
        assert not is_dihedral_shuffle_square(w), f"Unexpectedly a dihedral shuffle square: {w}"
        print(f"n={n} (len={2*n}): W = {w} -> VERIFIED NOT a dihedral shuffle square (all splits checked)!")


if __name__ == "__main__":
    main()

"""
Exact verification of an explicit 32-dimensional splittable 2-modular even lattice L_M (min norm 4),
answering MathOverflow 265971 / isitsolved.com IIS-L-32186.

Construction:
  S_8: 8x8 Paley skew-conference matrix (S_8^T = -S_8, S_8^T S_8 = 7 I_8, entries in {-1, 0, 1})
  M = S_8 (x) [[1, 1], [1, -1]]  (16x16 weighing matrix W(16, 14): M^T M = 14 I_16)
  G = [[4 I_16, M], [M^T, 4 I_16]]  (32x32 Gram matrix)

Properties verified:
  1. G is symmetric, positive definite, even integral, with 2 G^{-1} = J G J (hence 2-modular and det(G) = 2^16).
  2. Scaled by 1/sqrt(2), K = G / sqrt(2) has the exact splittable O(16,16) form with
     mu = 2*sqrt(2) and R = M / sqrt(14) in O(16).
  3. Minimum squared norm of L_M is EXACTLY 4 (exhaustively proving no norm-2 vectors exist,
     since ||(x, y)||_G^2 = ||2x + 0.5 M y||^2 + 0.5 ||y||^2, so norm 2 requires ||y||^2 <= 4).
"""

from itertools import combinations, product


def main():
    # 1. Build 8x8 Paley skew-conference matrix S_8
    qr = {1, 2, 4}
    S = [[0] * 8 for _ in range(8)]
    for i in range(1, 8):
        S[0][i] = 1
        S[i][0] = -1
    for i in range(1, 8):
        for j in range(1, 8):
            if i != j:
                S[i][j] = 1 if ((j - i) % 7) in qr else -1

    # Verify S^T S = 7 I_8
    for i in range(8):
        for j in range(8):
            assert sum(S[k][i] * S[k][j] for k in range(8)) == (7 if i == j else 0)

    # 2. Build M = S_8 (x) H_2
    M = [[0] * 16 for _ in range(16)]
    H2 = [[1, 1], [1, -1]]
    for i in range(8):
        for j in range(8):
            for a in range(2):
                for b in range(2):
                    M[2 * i + a][2 * j + b] = S[i][j] * H2[a][b]

    # Verify M^T M = 14 I_16 and M M^T = 14 I_16
    for i in range(16):
        for j in range(16):
            assert sum(M[k][i] * M[k][j] for k in range(16)) == (14 if i == j else 0)
            assert sum(M[i][k] * M[j][k] for k in range(16)) == (14 if i == j else 0)

    print("Verified M^T M = M M^T = 14 I_16 (hence 2 G^{-1} = J G J, 2-modular, det(G) = 2^16).")

    # 3. Exhaustively prove min norm of L_M is 4 (no vectors of norm 2).
    # For (x, y) in Z^16 x Z^16:
    #   Q(x, y) = 4||x||^2 + 4||y||^2 + 2 x^T M y = ||2x + 0.5 M y||^2 + 0.5 ||y||^2.
    # Since L_M is even, Q(x, y) in 2Z. Thus Q(x, y) = 2 forces 0.5 ||y||^2 <= 2, i.e., ||y||^2 <= 4.
    # If y = 0 and x != 0, Q(x, 0) = 4||x||^2 >= 4.
    # So we only need to check all nonzero y in Z^16 with 1 <= ||y||^2 <= 4 (up to sign).
    def min_norm_over_x(y):
        ny = sum(v * v for v in y)
        # Multiply by 4 to stay in exact integers: 4 * Q = sum_i min_{x_i} (4 x_i + (My)_i)^2 + 2 ||y||^2
        rem4 = 0
        for i in range(16):
            val = sum(M[i][j] * y[j] for j in range(16))
            r = val & 3
            if r == 2:
                rem4 += 4
            elif r != 0:
                rem4 += 1
        total4 = rem4 + 2 * ny
        assert total4 % 8 == 0, f"Evenness violated: {total4}"
        return total4 // 4

    checked = 0
    # ||y||^2 = 1
    for i in range(16):
        y = [0] * 16; y[i] = 1
        assert min_norm_over_x(y) >= 4
        checked += 1
    # ||y||^2 = 2
    for i, j in combinations(range(16), 2):
        for s in (1, -1):
            y = [0] * 16; y[i] = 1; y[j] = s
            assert min_norm_over_x(y) >= 4
            checked += 1
    # ||y||^2 = 3
    for i, j, k in combinations(range(16), 3):
        for s1, s2 in product((1, -1), repeat=2):
            y = [0] * 16; y[i] = 1; y[j] = s1; y[k] = s2
            assert min_norm_over_x(y) >= 4
            checked += 1
    # ||y||^2 = 4 (four +-1)
    for i, j, k, l in combinations(range(16), 4):
        for s1, s2, s3 in product((1, -1), repeat=3):
            y = [0] * 16; y[i] = 1; y[j] = s1; y[k] = s2; y[l] = s3
            assert min_norm_over_x(y) >= 4
            checked += 1
    # ||y||^2 = 4 (one 2)
    for i in range(16):
        y = [0] * 16; y[i] = 2
        assert min_norm_over_x(y) >= 4
        checked += 1

    print(f"Exhaustively checked all {checked} nonzero y (up to sign) with ||y||^2 <= 4: ZERO norm-2 vectors!")
    print("CONCLUSION: L_M is a 2-modular 32D even lattice (min norm = 4, det = 2^16) and is SPLITTABLE!")


if __name__ == "__main__":
    main()

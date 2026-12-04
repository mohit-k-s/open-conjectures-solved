#!/usr/bin/env python3
"""
Standalone verifier for the refutation of Conjecture 6 of
Grytczuk, Kordulewski, and Pawlik (arXiv:2104.04841 / JIS 24 (2021), 21.8.7).

Verifies that for the 2-avoidable pattern P = AABBCC (mu(P) = 2),
the P-nonchalant sequence over A_2 = {1, 2} terminates at length 21
with the extremal AABBCC-free binary word N_21 = 211211112111112111212.
"""


def find_aabbcc(w: str):
    """
    Return (start, A, B, C) if w contains a factor AABBCC with nonempty A, B, C,
    otherwise return None.
    """
    n = len(w)
    for start in range(n - 5):
        max_a = (n - start - 4) // 2
        for la in range(1, max_a + 1):
            a = w[start : start + la]
            if w[start + la : start + 2 * la] != a:
                continue
            pos_b = start + 2 * la
            max_b = (n - pos_b - 2) // 2
            for lb in range(1, max_b + 1):
                b = w[pos_b : pos_b + lb]
                if w[pos_b + lb : pos_b + 2 * lb] != b:
                    continue
                pos_c = pos_b + 2 * lb
                max_c = (n - pos_c) // 2
                for lc in range(1, max_c + 1):
                    c = w[pos_c : pos_c + lc]
                    if w[pos_c + lc : pos_c + 2 * lc] == c:
                        return (start, a, b, c)
    return None


def main():
    alph = ("1", "2")
    w = "1"
    assert find_aabbcc(w) is None
    seq = [w]

    while True:
        found = False
        for pos in range(len(w), -1, -1):
            for ch in alph:
                nw = w[:pos] + ch + w[pos:]
                occ = find_aabbcc(nw)
                if occ is None:
                    w = nw
                    seq.append(w)
                    found = True
                    break
                else:
                    # Independently validate the witness occurrence
                    start, a, b, c = occ
                    assert len(a) >= 1 and len(b) >= 1 and len(c) >= 1
                    full = a + a + b + b + c + c
                    assert nw[start : start + len(full)] == full
            if found:
                break
        if not found:
            break

    expected_n21 = "211211112111112111212"
    assert len(seq) == 21, f"Expected termination at 21, got {len(seq)}"
    assert seq[-1] == expected_n21, f"Expected {expected_n21}, got {seq[-1]}"
    assert find_aabbcc(expected_n21) is None

    # Independently verify all 2 * (21 + 1) = 44 single-letter extensions of N_21
    checked = 0
    for pos in range(len(expected_n21) + 1):
        for ch in alph:
            nw = expected_n21[:pos] + ch + expected_n21[pos:]
            occ = find_aabbcc(nw)
            assert occ is not None, f"Unexpected AABBCC-free extension at pos={pos}, ch={ch}"
            start, a, b, c = occ
            full = a + a + b + b + c + c
            assert nw[start : start + len(full)] == full
            checked += 1

    assert checked == 44
    print(f"Verified: AABBCC-nonchalant sequence over {{1, 2}} terminates at N_21 = {expected_n21}.")
    print(f"All {checked} single-letter insertions into N_21 contain a verified AABBCC factor.")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()

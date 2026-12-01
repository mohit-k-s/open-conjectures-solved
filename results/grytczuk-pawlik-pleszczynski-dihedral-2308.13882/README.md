# Refutation of Grytczuk–Pawlik–Pleszczyński's Dihedral Shuffle Square Conjecture (`arXiv:2308.13882`, 2023)

**Status:** Refuted (minimal 8-letter counterexample `01100022` + infinite family for every even length $2n \ge 8$)  
**Source:** J. Grytczuk, B. Pawlik, M. Pleszczyński, *Variations on shuffle squares* ([arXiv:2308.13882](https://arxiv.org/abs/2308.13882), Aug 2023, Conjecture 2)

## Conjecture
> Every even ternary word is a shuffle $\gamma$-square for a dihedral permutation $\gamma \in D_n$.

## Counterexample
The 8-letter even ternary word $W_8 = \mathtt{01100022}$ — and more generally $W_{2n} = \mathtt{0\,1\,1\,0^{2n-5}\,2\,2}$ for every $n \ge 4$ — is **not** a dihedral shuffle square.

## Files
- [PROOF.md](PROOF.md) — Complete 5-line proof for all $n \ge 4$.
- [verify.py](verify.py) — Exhaustive verification over all $\binom{2n}{n}$ splits for $n = 4, 5, 6, 7$.

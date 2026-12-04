# Refutation of Conjecture 6 of Grytczuk–Kordulewski–Pawlik (arXiv:2104.04841)

- **Status:** Refuted (counterexample)
- **Paper:** Jarosław Grytczuk, Hubert Kordulewski, and Bartłomiej Pawlik, *Square-free Extensions of Words*, `arXiv:2104.04841` (April 2021); published in *Journal of Integer Sequences* **24** (2021), Article 21.8.7.
- **Conjecture:** Conjecture 6 (`Conjecture Nonchalant Patterns`): *For every avoidable pattern $P$ and any integer $n \ge \mu(P)$, the sequence of $P$-nonchalant words over $\mathbb{A}_n$ is infinite and converges to a unique infinite word $\mathcal{N}_n^{(P)}$.*
- **Counterexample:** $P = \mathtt{AABBCC}$ and $n = \mu(\mathtt{AABBCC}) = 2$ over $\mathbb{A}_2 = \{\mathtt{1}, \mathtt{2}\}$.
- **Result:** The $\mathtt{AABBCC}$-nonchalant sequence over $\mathbb{A}_2$ **terminates at length $21$** with the extremal $\mathtt{AABBCC}$-free binary word
  $$N_{21} = \mathtt{211211112111112111212}.$$
  Every one of the $2 \times 22 = 44$ single-letter insertions into $N_{21}$ produces an occurrence of $\mathtt{AABBCC}$.

## Files
- [PROOF.md](PROOF.md) — Complete self-contained refutation with the full 21-step nonchalant trace and verification.
- [verify.py](verify.py) — Standalone zero-dependency Python 3 verifier that reproduces $N_1, \dots, N_{21}$ and checks all 44 single-letter insertions into $N_{21}$.

## Verification
```bash
python3 verify.py
```

# Disproof of the Even Monotonicity Conjecture of Hanusa and Nath (`arXiv:1201.6629`)

- **Paper:** Christopher R. H. Hanusa and Rishi Nath, *The number of self-conjugate core partitions*, [arXiv:1201.6629](https://arxiv.org/abs/1201.6629) (January 2012; published in *Journal of Number Theory*, Vol. 133, 2013).
- **Conjecture (Even Monotonicity Conjecture):** Let $sc_m(n)$ denote the number of self-conjugate $m$-core partitions of $n$. Then
  $$sc_{2t+2}(n) > sc_{2t}(n) \quad \text{for all } n \ge 20 \text{ and } 6 \le 2t \le 2\lfloor n/4 \rfloor - 4.$$
- **Result:** **Refuted.**
- **Counterexample:** $n = 40$, $2t = 10$ (so $t = 5$, $2t+2 = 12$).
  - Both hypotheses are satisfied: $n = 40 \ge 20$ and $6 \le 10 \le 2\lfloor 40/4 \rfloor - 4 = 16$.
  - However,
    $$sc_{12}(40) = 16 = sc_{10}(40),$$
    violating the strict inequality $sc_{12}(40) > sc_{10}(40)$.

## Verification

Run the standalone zero-dependency verification script (which independently verifies $sc_{10}(40) = sc_{12}(40) = 16$ both by direct hook-length enumeration of all self-conjugate partitions of $40$ and by the Garvan–Kim–Stanton generating function):

```bash
python3 verify.py
```

See [PROOF.md](PROOF.md) for the self-contained proof.

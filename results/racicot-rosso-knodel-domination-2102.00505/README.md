# Disproof of Conjecture 4.1 of Racicot and Rosso (`arXiv:2102.00505`)

- **Paper:** Jesse Racicot and Giovanni Rosso, *Domination in Knödel Graphs*, [arXiv:2102.00505](https://arxiv.org/abs/2102.00505) (February 2021; published in *Discrete Mathematics and Theoretical Computer Science*, 2022).
- **Conjecture (Conjecture 4.1):** Let $n \ge 6$ be even, and let $KG_n$ be the Knödel graph on $V = \{0, 1, \dots, n-1\}$ with edges $\{x, y\}$ whenever $x + y \equiv 2^t - 1 \pmod n$ for some $t \in \{1, 2, \dots, \lfloor \log_2 n \rfloor\}$. If $p \le \lceil \log_2 n \rceil$ is an odd prime such that $2$ is a primitive root modulo $p$, then
  $$\gamma(KG_n) \le \left\lceil \frac{n}{p} \right\rceil.$$
- **Result:** **Refuted** (with a 5-line elementary proof, plus additional counterexamples at $n = 24$ and $n = 26$).
- **Minimal Counterexample:** $n = 22$, $p = 5$.
  - $n = 22$ is even, $\lceil \log_2 22 \rceil = 5$, and $p = 5 \le 5$ is an odd prime with $2$ a primitive root modulo $5$.
  - The conjecture predicts $\gamma(KG_{22}) \le \lceil 22/5 \rceil = 5$.
  - However, $\gamma(KG_{22}) = 6 > 5$, because in the $4$-regular bipartite graph $KG_{22} = (X \sqcup Y, E)$ ($|X| = |Y| = 11$), every pair of distinct vertices in $Y$ shares a common neighbor in $X$, so any $5$-vertex set leaves at least one vertex undominated.

## Verification

Run the standalone zero-dependency verification script:

```bash
python3 verify.py
```

See [PROOF.md](PROOF.md) for the self-contained proof.

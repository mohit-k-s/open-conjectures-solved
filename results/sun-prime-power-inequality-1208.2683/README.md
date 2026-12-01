# Refutation of Conjecture 2.1 of Zhi-Wei Sun (`arXiv:1208.2683`)

- **Source:** Zhi-Wei Sun, *Conjectures involving arithmetical sequences*, [arXiv:1208.2683](https://arxiv.org/abs/1208.2683) (2012; published in *Number Theory: Arithmetic in Shangri-La*, World Scientific, 2013), Conjecture 2.1.
- **Status:** **Refuted** (explicit counterexample at $n = 9$ for all sufficiently small $\alpha > 0$, e.g. $\alpha = 1/1000$).

## Conjecture Statement
For any real $\alpha > 0$,
$$\frac{1}{n} \sum_{k=1}^n p_k^\alpha < \frac{p_n^\alpha}{\alpha + 1} \qquad \text{for all } n \ge 2\lceil \alpha \rceil^2 + \lceil \alpha \rceil + 6,$$
where $p_k$ denotes the $k$-th prime.

## Result
The conjecture is **false** at $n = 9$ ($p_9 = 23$) for all sufficiently small $\alpha > 0$ (for instance $\alpha = 1/1000$):
- For any $\alpha \in (0, 1]$, $\lceil \alpha \rceil = 1$, so $2\lceil \alpha \rceil^2 + \lceil \alpha \rceil + 6 = 9 \le n$.
- Setting $f(\alpha) = \frac{1}{9}\sum_{k=1}^9 (p_k/23)^\alpha - \frac{1}{\alpha + 1}$, we have $f(0) = 0$ and
  $$f'(0) = \frac{1}{9}\log\left(\frac{23\#}{(23/e)^9}\right) \approx +4.057 \times 10^{-4} > 0,$$
  since the primorial $23\# = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 \cdot 17 \cdot 19 \cdot 23 = 223{,}092{,}870 > 222{,}279{,}897.08\dots = (23/e)^9$.
- Hence $f(\alpha) > 0$ for all sufficiently small $\alpha > 0$, violating the conjectured inequality.

## Files
- [PROOF.md](PROOF.md) — complete self-contained proof (including an elementary rational bound on $e$).
- [verify.py](verify.py) — standalone zero-dependency Python 3 verification script using 50-digit exact decimal arithmetic.

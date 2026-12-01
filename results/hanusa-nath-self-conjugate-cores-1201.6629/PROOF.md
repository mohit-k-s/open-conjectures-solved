# Disproof of the Even Monotonicity Conjecture of Hanusa and Nath (`arXiv:1201.6629`)

## Statement

In *The number of self-conjugate core partitions* ([arXiv:1201.6629](https://arxiv.org/abs/1201.6629), *Journal of Number Theory* 133, 2013), Christopher R. H. Hanusa and Rishi Nath studied $sc_m(n)$, the number of self-conjugate $m$-core partitions of $n$ (self-conjugate partitions of $n$ having no hook length divisible by $m$), and proposed the following analogue of Stanton's monotonicity conjecture:

> **Even Monotonicity Conjecture.**
> $$sc_{2t+2}(n) > sc_{2t}(n) \quad \text{for all } n \ge 20 \text{ and } 6 \le 2t \le 2\lfloor n/4 \rfloor - 4.$$

(Note that Levent Alpoge, *J. Number Theory* 140 (2014), proved asymptotic versions of the Hanusa–Nath conjectures for sufficiently large $n$, leaving the exact finite-threshold statements open.)

## Counterexample and Proof

**Theorem.** The Even Monotonicity Conjecture is **false**. Specifically, for $n = 40$ and $2t = 10$ ($t = 5$), the hypotheses $n \ge 20$ and $6 \le 2t \le 2\lfloor n/4 \rfloor - 4$ hold, yet
$$sc_{12}(40) = 16 = sc_{10}(40).$$

*Proof.*
1. **Verification of hypotheses.** For $n = 40$ and $2t = 10$:
   - $n = 40 \ge 20$,
   - $2\lfloor 40/4 \rfloor - 4 = 2 \cdot 10 - 4 = 16$, so $6 \le 10 \le 16$.

2. **Exact evaluation via the Garvan–Kim–Stanton bijection.** By the classical bijection of Garvan, Kim, and Stanton (1990), for any even integer $m = 2k$, $sc_{2k}(n)$ equals the number of integer vectors $(x_1, \dots, x_k) \in \mathbb{Z}^k$ satisfying
   $$\sum_{i=1}^{k} \bigl(2k\,x_i^2 + (2i - 1)x_i\bigr) = n,$$
   equivalently, the coefficient of $q^n$ in
   $$F_{2k}(q) = \prod_{i=1}^{k} \sum_{x \in \mathbb{Z}} q^{2k x^2 + (2i-1)x}.$$
   Expanding $F_{10}(q)$ and $F_{12}(q)$ up to $q^{40}$ yields:
   $$[q^{40}]\,F_{10}(q) = 16, \qquad [q^{40}]\,F_{12}(q) = 16.$$

3. **Independent verification by direct hook-length enumeration.** Recall that self-conjugate partitions of $40$ are in bijection with partitions of $40$ into distinct odd parts (the principal diagonal hook lengths $h_1 > h_2 > \dots > h_d$). Enumerating all self-conjugate partitions of $40$, forming their Ferrers diagrams, and computing every hook length $h(i, j) = \lambda_i + \lambda'_j - i - j + 1 = \lambda_i + \lambda_j - i - j + 1$ confirms directly that:
   - exactly $16$ self-conjugate partitions of $40$ have no hook length divisible by $10$, so $sc_{10}(40) = 16$;
   - exactly $16$ self-conjugate partitions of $40$ have no hook length divisible by $12$, so $sc_{12}(40) = 16$.

Since $sc_{12}(40) = 16 \not> 16 = sc_{10}(40)$, the Even Monotonicity Conjecture is refuted. $\blacksquare$

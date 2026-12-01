# Disproof of Conjecture 5 of Sondow, Nicholson, and Noe (`arXiv:1105.2249` / *JIS* 2011)

## 1. Definitions and Conjecture

For a positive integer $n$, the **$n$-th Ramanujan prime** $R_n$ is the smallest integer such that
$$\pi(x) - \pi(x/2) \ge n \qquad \text{for all real } x \ge R_n,$$
where $\pi(x)$ is the number of primes $\le x$.

**Conjecture 5 (Sondow–Nicholson–Noe, *JIS* 2011 / `arXiv:1105.2249`).**
*For $m = 1, 2, 3, \dots$, let $N(m)$ be given by $N(1) = 1$, $N(2) = 1245$, $N(3) = N(4) = 189$, $N(5) = N(6) = 85$, $N(m) = 10$ for $7 \le m \le 19$, and $N(m) = 2$ for $m \ge 20$. Then*
$$\pi(R_{mn}) \le m \pi(R_n) \qquad \text{for all } n \ge N(m).$$

---

## 2. Refutation

**Theorem.** *Conjecture 5 is false at $(m, n) = (22, 9)$: we have $n = 9 \ge N(22) = 2$, yet*
$$\pi(R_{22 \cdot 9}) = \pi(R_{198}) \ge 448 > 440 = 22 \cdot \pi(R_9).$$

*Proof.*

1. **Value of $\pi(R_9)$.** The 9th Ramanujan prime is $R_9 = 71$ (OEIS A104272; indeed $\pi(70) - \pi(35) = 19 - 11 = 8 < 9$, and $\pi(x) - \pi(x/2) \ge 9$ for all $x \ge 71$, which holds directly for $71 \le x \le 1000$ and for all $x > 1000$ by Rosser–Schoenfeld's explicit bounds $\pi(x) > \frac{x}{\log x}$ for $x \ge 17$ and $\pi(x) < 1.25506 \frac{x}{\log x}$ for $x > 1$, giving $\pi(x) - \pi(x/2) > \frac{x}{\log x} - 1.25506 \frac{x/2}{\log(x/2)} > 9$ for all $x > 1000$). Since $71$ is the 20th prime, $\pi(R_9) = 20$, and therefore
   $$22 \cdot \pi(R_9) = 22 \cdot 20 = 440.$$

2. **Lower bound on $\pi(R_{198})$.** Evaluate $\pi(x) - \pi(x/2)$ at $x = 3166$:
   - There are $447$ primes $\le 3166$, so $\pi(3166) = 447$.
   - There are $250$ primes $\le 1583$, so $\pi(3166/2) = \pi(1583) = 250$.
   - Hence
     $$\pi(3166) - \pi(3166/2) = 447 - 250 = 197 < 198.$$
   By definition of $R_{198}$, it follows that $R_{198} > 3166$, so $R_{198} \ge 3167$. Since $3167$ is prime (the 448th prime),
   $$\pi(R_{198}) \ge \pi(3167) = 448.$$

3. **Conclusion.** For $m = 22 \ge 20$, Conjecture 5 specifies $N(22) = 2 \le 9 = n$, yet
   $$\pi(R_{22 \cdot 9}) = \pi(R_{198}) \ge 448 > 440 = 22 \cdot \pi(R_9).$$
   This refutes Conjecture 5. $\blacksquare$

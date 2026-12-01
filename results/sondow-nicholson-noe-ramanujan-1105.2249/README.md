# Refutation of Conjecture 5 of Sondow–Nicholson–Noe (`arXiv:1105.2249` / *JIS* 2011)

- **Source:** Jonathan Sondow, John W. Nicholson, and Tony D. Noe, *Ramanujan Primes: Bounds, Runs, Twins, and Gaps*, [arXiv:1105.2249](https://arxiv.org/abs/1105.2249) (*Journal of Integer Sequences*, Vol. 14, 2011, Article 11.6.2), Conjecture 5 (`CONJ: R vs p`).
- **Status:** **Refuted** (explicit counterexample at $m = 22, n = 9$, and also $m = 23, 24, 25, 26$ at $n = 9$).

## Conjecture Statement
Let $R_n$ denote the $n$-th Ramanujan prime (the smallest integer such that $\pi(x) - \pi(x/2) \ge n$ for all $x \ge R_n$). Conjecture 5 states that for $m \ge 1$ and all $n \ge N(m)$ (where $N(m) = 2$ for all $m \ge 20$),
$$\pi(R_{mn}) \le m \pi(R_n).$$

## Result
The conjecture is **false** for $m = 22$ and $n = 9 \ge N(22) = 2$ (so $mn = 198$):
- $R_9 = 71$, so $\pi(R_9) = \pi(71) = 20$ and $22 \pi(R_9) = 440$.
- At $x = 3166$, $\pi(3166) - \pi(1583) = 447 - 250 = 197 < 198$, so $R_{198} \ge 3167$.
- Since $3167$ is prime, $\pi(R_{198}) \ge \pi(3167) = 448 > 440 = 22 \pi(R_9)$.

(In fact $R_{198} = 3167$ and $\pi(R_{198}) = 448$; at $n = 9$ the inequality also fails for $m = 23, 24, 25, 26$, before hitting equality $\pi(R_{243}) = 540 = 27\pi(R_9)$ at $m = 27$.)

## Files
- [PROOF.md](PROOF.md) — complete self-contained proof.
- [verify.py](verify.py) — standalone zero-dependency Python 3 verification script.

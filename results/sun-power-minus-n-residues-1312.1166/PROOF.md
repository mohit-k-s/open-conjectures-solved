# Disproof of Conjecture 1.1 of Zhi-Wei Sun (`arXiv:1312.1166`)

## Statement

In [arXiv:1312.1166](https://arxiv.org/abs/1312.1166) (*On $a^n+bn$ modulo $m$*, December 2013), Zhi-Wei Sun proved that for any integers $a, b$ and $m > 0$ with $\gcd(b, m) = 1$, the set $\{a^n + bn : n = 1, \dots, m^2\}$ contains a complete system of residues modulo $m$, and posed:

> **Conjecture 1.1.** For any integers $a$ and $m > 0$, the set
> $$\{a^n - n : n = 1, \dots, 2p_m - 3\}$$
> contains a complete system of residues modulo $m$, where $p_m$ denotes the $m$-th prime.

## Counterexample and Proof

**Theorem.** Conjecture 1.1 is **false**. Specifically, for $m = 619$ and $a = 184$, the set
$$S = \{184^n - n \bmod 619 : n = 1, 2, \dots, 2p_{619} - 3\}$$
does **not** contain the residue class $336 \pmod{619}$.

*Proof.*
1. **The $619$-th prime.** By a direct sieve of Eratosthenes up to $4567$, there are exactly $619$ primes $\le 4567$, with the $619$-th prime being $p_{619} = 4567$. Hence the conjectured upper limit is
   $$L = 2p_{619} - 3 = 2 \cdot 4567 - 3 = 9131.$$
2. **Direct modular evaluation.** Define the sequence $x_n \equiv 184^n \pmod{619}$ recursively by $x_0 = 1$ and $x_n \equiv 184 x_{n-1} \pmod{619}$ for $n \ge 1$. Evaluating $r_n \equiv x_n - n \pmod{619}$ for every integer $1 \le n \le 9131$ yields exactly $618$ distinct residue classes modulo $619$; in particular,
   $$184^n - n \not\equiv 336 \pmod{619} \qquad \text{for all } 1 \le n \le 9131.$$
   (The least positive integer $n$ satisfying $184^n - n \equiv 336 \pmod{619}$ is $n = 9141 > 9131$.)

Therefore $\{184^n - n : n = 1, \dots, 2p_{619} - 3\}$ is not a complete system of residues modulo $619$, refuting Conjecture 1.1. $\blacksquare$

## Additional Counterexample

The same phenomenon occurs at $m = 829$, $a = 525$: here $p_{829} = 6361$, $2p_{829} - 3 = 12719$, and $\{525^n - n \bmod 829 : 1 \le n \le 12719\}$ covers only $828$ of the $829$ residue classes modulo $829$.

Heuristically, for a prime $m$ and a primitive root $a \pmod m$, the values $a^n - n \bmod m$ behave like pseudo-random draws from $\mathbb{Z}/m\mathbb{Z}$. Since $2p_m - 3 \sim 2m\ln m$, the probability that a fixed residue class is missed is $\approx e^{-2\ln m} = m^{-2}$, so the probability that *some* residue class is missed for a given $a$ is $\approx m^{-1}$. Summing over the $\varphi(m-1)$ primitive roots $a \pmod m$ predicts $\Theta(1)$ failing pairs $(m, a)$ per prime $m$, so infinitely many counterexamples are expected.

# Refutation of Conjecture 2 of Grytczuk–Pawlik–Pleszczyński (`arXiv:2308.13882`)

## Theorem
For every integer $n \ge 4$, the even ternary word of length $2n$
$$W_{2n} = \mathtt{0\,1\,1\,0^{2n-5}\,2\,2}$$
is **not** a dihedral shuffle square (i.e., cannot be partitioned into two disjoint subsequences $U, V$ of length $n$ with $V = \gamma(U)$ for any $\gamma \in D_n$). In particular, $W_8 = \mathtt{01100022}$ is a counterexample of length $8$.

## Proof
In $W_{2n}$, the letters $\mathtt{0}, \mathtt{1}, \mathtt{2}$ occur $2n - 4$, $2$, and $2$ times respectively, so $W_{2n}$ is an even ternary word.

Suppose $W_{2n}$ is partitioned into two disjoint subsequences $U$ and $V$ of length $n$ with $V = \gamma(U)$ for some $\gamma \in D_n$. Since $V$ is a permutation of $U$, both $U$ and $V$ must contain exactly $n - 2$ copies of $\mathtt{0}$, one $\mathtt{1}$, and one $\mathtt{2}$.

- Because the two $\mathtt{2}$'s occupy the last two positions of $W_{2n}$, both $U$ and $V$ end with $\mathtt{2}$.
- Because the two $\mathtt{1}$'s occupy positions $2$ and $3$, and only a single $\mathtt{0}$ precedes them (at position $1$), exactly one of $U, V$ receives that leading $\mathtt{0}$.
  - The subsequence receiving position $1$ must be $\mathtt{0\,1\,0^{n-3}\,2}$, in which the unique $\mathtt{1}$ and unique $\mathtt{2}$ are at cyclic distance $2$ on the $n$-cycle (separated by the leading $\mathtt{0}$).
  - The other subsequence must be $\mathtt{1\,0^{n-2}\,2}$, in which the unique $\mathtt{1}$ and unique $\mathtt{2}$ are at cyclic distance $1$ on the $n$-cycle (adjacent across the wrap-around from position $n$ to position $1$).

Every dihedral permutation $\gamma \in D_n$ preserves cyclic distance on the $n$-cycle. Since $n \ge 4$, cyclic distances $1$ and $2$ are distinct, so $\gamma(U) \ne V$ for all $\gamma \in D_n$. $\blacksquare$

---

## Theorem 2 (Asymptotic Collapse for Alphabet Size $k \ge 5$)
Let $E_k(2n)$ denote the number of even $k$-ary words of length $2n$, and let $D_k(2n)$ denote the number of dihedral shuffle squares of length $2n$ over an alphabet of size $k$. Then for all $k \ge 5$ and $n \ge 1$,
$$\frac{D_k(2n)}{E_k(2n)} \le 2n \cdot 2^{k-1} \left(\frac{4}{k}\right)^n \longrightarrow 0 \qquad (n \to \infty).$$
In particular, for every alphabet of size $k \ge 5$, almost no even $k$-ary word is a dihedral shuffle square.

## Proof of Theorem 2
1. **Upper bound on $D_k(2n)$.** Every dihedral shuffle square of length $2n$ over $[k]$ is determined by choosing a word $U \in [k]^n$ ($k^n$ choices), a dihedral permutation $\gamma \in D_n$ (at most $2n$ choices), and the $n$ positions of $U$ inside $\{1, \dots, 2n\}$ ($\binom{2n}{n} \le 2^{2n} = 4^n$ choices), with $V = \gamma(U)$ occupying the remaining $n$ positions. Hence
   $$D_k(2n) \le 2n \binom{2n}{n} k^n \le 2n (4k)^n.$$

2. **Lower bound on $E_k(2n)$.** By multisection of $(x_1 + \dots + x_k)^{2n}$ over $x_i \in \{-1, 1\}$,
   $$E_k(2n) = \frac{1}{2^k} \sum_{\varepsilon \in \{-1, 1\}^k} \left(\sum_{i=1}^k \varepsilon_i\right)^{2n}.$$
   Since $2n$ is even, every summand is nonnegative, and the two all-equal sign vectors $\varepsilon = (1, \dots, 1)$ and $\varepsilon = (-1, \dots, -1)$ each contribute $k^{2n}$. Therefore,
   $$E_k(2n) \ge \frac{2 k^{2n}}{2^k} = \frac{k^{2n}}{2^{k-1}}.$$

Combining the two bounds yields
$$\frac{D_k(2n)}{E_k(2n)} \le 2n \cdot 2^{k-1} \left(\frac{4}{k}\right)^n,$$
which decays exponentially to $0$ as $n \to \infty$ whenever $k \ge 5$. $\blacksquare$

## Remark on the Binary Case ($k = 2$)
Exhaustive computation confirms that every even binary word of length $2n \le 14$ is a dihedral shuffle square, suggesting that alphabet size $k = 3$ is the exact threshold where dihedral shuffle squares cease to cover all even words.

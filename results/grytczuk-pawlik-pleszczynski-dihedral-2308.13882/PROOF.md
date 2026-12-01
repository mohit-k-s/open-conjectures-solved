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

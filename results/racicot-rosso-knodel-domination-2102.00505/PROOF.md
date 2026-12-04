# Disproof of Conjecture 4.1 of Racicot and Rosso (`arXiv:2102.00505`)

## Statement

In *Domination in Knödel Graphs* ([arXiv:2102.00505](https://arxiv.org/abs/2102.00505), *Discrete Mathematics and Theoretical Computer Science*, 2022), Jesse Racicot and Giovanni Rosso define, for even $n \ge 6$, the Knödel graph $KG_n = (V, E)$ with vertex set $V = \{0, 1, \dots, n-1\}$ and edge set
$$E = \bigl\{\{x, y\} : x + y \equiv 2^t - 1 \pmod n \text{ for some } t \in \{1, 2, \dots, \lfloor \log_2 n \rfloor\}\bigr\},$$
and pose:

> **Conjecture 4.1.** Let $n$ be even and let $p \le \lceil \log_2 n \rceil$ be an odd prime such that $2$ is a primitive root modulo $p$. Then
> $$\gamma(KG_n) \le \left\lceil \frac{n}{p} \right\rceil.$$

## Counterexample and Proof

**Theorem.** Conjecture 4.1 is **false**. For $n = 22$ and $p = 5$, all hypotheses hold, yet $\gamma(KG_{22}) = 6 > 5 = \lceil 22/5 \rceil$.

*Proof.*
1. **Hypotheses.** $n = 22$ is even, $\lfloor \log_2 22 \rfloor = 4$, $\lceil \log_2 22 \rceil = 5$, and $p = 5 \le 5$ is an odd prime with $2^1 \equiv 2$, $2^2 \equiv 4$, $2^3 \equiv 3$, $2^4 \equiv 1 \pmod 5$, so $2$ is a primitive root modulo $5$. The conjectured upper bound is $\lceil 22/5 \rceil = 5$.

2. **Bipartite structure.** Since $2^t - 1$ is odd for all $t \ge 1$ and $n = 22$ is even, every edge of $KG_{22}$ joins an even vertex to an odd vertex. Thus $KG_{22}$ is a $4$-regular bipartite graph with bipartition $V = X \sqcup Y$, where $X = \{0, 2, 4, \dots, 20\}$ and $Y = \{1, 3, 5, \dots, 21\}$ ($|X| = |Y| = 11$). Moreover, the map $\phi(x) = (1 - x) \bmod 22$ is an automorphism of $KG_{22}$ swapping $X$ and $Y$.

3. **Every two distinct vertices in $Y$ share a common neighbor in $X$.** For any $y \in Y$, its neighborhood in $X$ is
   $$N(y) = \{(2^t - 1 - y) \bmod 22 : t = 1, 2, 3, 4\} = \{1 - y,\; 3 - y,\; 7 - y,\; 15 - y\} \pmod{22}.$$
   Two distinct vertices $y_1, y_2 \in Y$ have a common neighbor in $X$ if and only if $y_2 - y_1 \equiv 2^{t_2} - 2^{t_1} \pmod{22}$ for some $t_1 \neq t_2 \in \{1, 2, 3, 4\}$. Computing these differences modulo $22$:
   - $4 - 2 = 2$, $\quad 2 - 4 \equiv 20$,
   - $8 - 4 = 4$, $\quad 4 - 8 \equiv 18$,
   - $8 - 2 = 6$, $\quad 2 - 8 \equiv 16$,
   - $16 - 8 = 8$, $\quad 8 - 16 \equiv 14$,
   - $16 - 4 = 12$, $\quad 4 - 16 \equiv 10$,
   - $16 - 2 = 14$, $\quad 2 - 16 \equiv 8$.

   These differences cover **all ten** nonzero even residues $\{2, 4, 6, 8, 10, 12, 14, 16, 18, 20\} \pmod{22}$. Since $y_1, y_2 \in Y$ are distinct odd integers, $y_2 - y_1 \pmod{22}$ is a nonzero even residue, so $|N(y_1) \cap N(y_2)| \ge 1$ and hence
   $$|N(y_1) \cup N(y_2)| \le 4 + 4 - 1 = 7.$$

4. **Proof that $\gamma(KG_{22}) \ge 6$.** Suppose for contradiction that $D = D_X \sqcup D_Y$ is a dominating set of size $|D| = 5$. By the automorphism $\phi$ swapping $X$ and $Y$, we may assume $|D_X| \ge |D_Y|$, so $(|D_X|, |D_Y|) \in \{(5, 0), (4, 1), (3, 2)\}$. In all three cases, the number of vertices of $X$ dominated by $D$ is $|D_X \cup N(D_Y)|$:
   - If $(|D_X|, |D_Y|) = (5, 0)$: $|D_X \cup N(D_Y)| = 5 < 11$.
   - If $(|D_X|, |D_Y|) = (4, 1)$: $|D_X \cup N(D_Y)| \le 4 + 4 = 8 < 11$.
   - If $(|D_X|, |D_Y|) = (3, 2)$: by Step 3, $|N(D_Y)| \le 7$, so $|D_X \cup N(D_Y)| \le 3 + 7 = 10 < 11$.

   In every case at least one vertex of $X$ is not dominated by $D$. Therefore $\gamma(KG_{22}) \ge 6$.

5. **Exact value.** The set $D = \{0, 1, 4, 5, 16, 17\}$ of size $6$ dominates all $22$ vertices of $KG_{22}$, so $\gamma(KG_{22}) = 6 > 5 = \lceil 22/5 \rceil$. $\blacksquare$

## Additional Counterexamples

For $p = 5$, Conjecture 4.1 also fails at $n = 24$ ($\gamma(KG_{24}) = 6 > 5 = \lceil 24/5 \rceil$) and $n = 26$ ($\gamma(KG_{26}) = 7 > 6 = \lceil 26/5 \rceil$).
